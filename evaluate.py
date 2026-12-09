import os
import json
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


def run_eval(version):
    prompt_path = BASE_DIR / "prompts" / f"classifier_{version}.txt"
    prompt = prompt_path.read_text(encoding="utf-8")

    with open(BASE_DIR / "golden.jsonl", encoding="utf-8") as file:
        dataset = [json.loads(line) for line in file if line.strip()]

    correct = 0
    errors = 0
    total = len(dataset)

    print(f"\nEvaluating classifier {version}")
    print("-" * 50)

    for index, item in enumerate(dataset, start=1):
        try:
            response = client.chat.completions.create(
                model=MODEL,
                temperature=0,
                messages=[
                    {"role": "system", "content": prompt},
                    {"role": "user", "content": item["ticket"]}
                ]
            )

            predicted = (response.choices[0].message.content or "").strip()
            expected = item["expected"]

            if predicted == expected:
                correct += 1
                status = "Correct"
            else:
                status = "Incorrect"

            print(
                f"{index}. Expected: {expected} | "
                f"Predicted: {predicted} | {status}"
            )
            print(f"   Model: {response.model}")

        except Exception as error:
            errors += 1
            print(f"{index}. API request failed: {type(error).__name__}")

    if errors:
        print(f"\nIncomplete evaluation: {errors} API failures")
        print(f"Correct predictions: {correct}/{total - errors}")
        return None

    accuracy = (correct / total) * 100

    print(f"\n{version}: {correct}/{total} ({accuracy:.2f}%)")

    return accuracy


if __name__ == "__main__":
    v1_accuracy = run_eval("v1")
    v2_accuracy = run_eval("v2")

    print("\n--- Final Comparison ---")

    if v1_accuracy is not None and v2_accuracy is not None:
        print(f"V1 Accuracy: {v1_accuracy:.2f}%")
        print(f"V2 Accuracy: {v2_accuracy:.2f}%")
        print(f"Improvement: {v2_accuracy - v1_accuracy:.2f} percentage points")
    else:
        print("Comparison incomplete due to API failures.")