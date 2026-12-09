import os
import json
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import ValidationError
from ticket_schema import TicketInfo

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url=os.getenv("OPENROUTER_BASE_URL"),
    timeout=60.0,
    max_retries=2
)

MODEL = os.getenv("OPENROUTER_MODEL")

SYSTEM_PROMPT = """
You are a customer support data extraction assistant.

Extract the following fields from the support ticket:

- customer_name: Customer's name
- product: Product name
- issue_type: Billing, Technical, or Account
- urgency: Integer between 1 and 5
- summary: Short summary of the issue

Urgency levels:
1 = Not urgent
2 = Low
3 = Moderate
4 = High
5 = Critical

Return only a valid JSON object.
Do not include markdown or explanations.
Do not invent missing information.
Use "Unknown" for missing text fields.
"""


def extract_ticket(ticket):
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": ticket}
    ]

    for attempt in range(1, 4):
        try:
            response = client.chat.completions.create(
                model=MODEL,
                temperature=0,
                response_format={"type": "json_object"},
                messages=messages
            )

            raw_output = response.choices[0].message.content or ""

            validated = TicketInfo.model_validate_json(raw_output)

            print(f"Attempt {attempt}: Success")

            return {
                "status": "success",
                "attempts": attempt,
                "data": validated.model_dump()
            }

        except ValidationError as error:
            print(f"Attempt {attempt}: Validation error")
            print(error)

            messages.append({
                "role": "assistant",
                "content": raw_output
            })

            messages.append({
                "role": "user",
                "content": (
                    f"Validation failed: {error}. "
                    "Correct the errors and return valid JSON only."
                )
            })

        except Exception as error:
            print(f"Attempt {attempt}: API error")
            print(type(error).__name__)

    return {
        "status": "failed",
        "attempts": 3,
        "error": "Extraction failed after 3 attempts."
    }


if __name__ == "__main__":
    tickets = json.loads(
        (BASE_DIR / "sample_tickets.json").read_text(
            encoding="utf-8"
        )
    )

    results = []

    for index, ticket in enumerate(tickets, start=1):
        print(f"\n--- Ticket {index} ---")

        result = extract_ticket(ticket)
        results.append(result)

        print(json.dumps(result, indent=4))

    output_path = BASE_DIR / "extraction_results.json"

    output_path.write_text(
        json.dumps(results, indent=4),
        encoding="utf-8"
    )

    successful = sum(
        result["status"] == "success" for result in results
    )

    print("\n--- Extraction Summary ---")
    print(f"Total tickets: {len(tickets)}")
    print(f"Successful: {successful}")
    print(f"Failed: {len(tickets) - successful}")
    print("Results saved to extraction_results.json")