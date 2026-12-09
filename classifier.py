import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url=os.getenv("OPENROUTER_BASE_URL"),
    timeout=60.0,
    max_retries=2
)

MODEL = os.getenv("OPENROUTER_MODEL")

PROMPT = (
    BASE_DIR / "prompts" / "classifier_v2.txt"
).read_text(encoding="utf-8")

VALID_CATEGORIES = {"Billing", "Technical", "Account"}


def classify_ticket(ticket):
    response = client.chat.completions.create(
        model=MODEL,
        temperature=0,
        messages=[
            {"role": "system", "content": PROMPT},
            {"role": "user", "content": ticket}
        ]
    )

    category = (
        response.choices[0].message.content or ""
    ).strip()

    if category not in VALID_CATEGORIES:
        raise ValueError("Invalid classification result")

    return {
        "category": category
    }


if __name__ == "__main__":
    print(classify_ticket("I was charged twice."))