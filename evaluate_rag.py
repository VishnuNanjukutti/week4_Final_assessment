import json
import time
import csv
from pathlib import Path
import requests

BASE_DIR = Path(__file__).resolve().parent
API_URL = "http://127.0.0.1:8000/ask"

test_cases = json.loads(
    (BASE_DIR / "rag_test_cases.json").read_text(
        encoding="utf-8"
    )
)

results = []

for case in test_cases:
    print(f"\n--- Test {case['id']} ---")
    print(f"Question: {case['question']}")

    start = time.perf_counter()

    answer = ""
    pages = []
    failure = ""

    try:
        response = requests.post(
            API_URL,
            json={"question": case["question"]},
            timeout=120
        )

        response.raise_for_status()

        data = response.json()
        answer = data["answer"]
        pages = [source["page"] for source in data["sources"]]

        if case["type"] == "answerable":
            keywords = case["expected"].lower().split("|")

            answer_correct = all(
                keyword in answer.lower()
                for keyword in keywords
            )

            if case["page"] not in pages:
                failure = "Expected source page missing"
            elif not answer_correct:
                failure = "Expected answer missing"
            elif set(pages) != {case["page"]}:
                failure = "Unnecessary source citations"

        else:
            if answer.strip() != "I don't know.":
                failure = "Failed to refuse unsupported question"
            elif pages:
                failure = "Unexpected sources for refusal"

    except Exception as error:
        failure = f"API error: {type(error).__name__}"

    elapsed = round(time.perf_counter() - start, 2)
    status = "FAIL" if failure else "PASS"

    print(f"Answer: {answer}")
    print(f"Sources: {pages}")
    print(f"Result: {status}")
    print(f"Response time: {elapsed} seconds")

    if failure:
        print(f"Failure reason: {failure}")

    results.append({
        "id": case["id"],
        "type": case["type"],
        "question": case["question"],
        "expected": case["expected"],
        "expected_page": case["page"],
        "answer": answer,
        "sources": str(pages),
        "result": status,
        "failure_reason": failure,
        "response_time_seconds": elapsed
    })

output_path = BASE_DIR / "rag_evaluation_results.csv"

with open(output_path, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=list(results[0].keys())
    )

    writer.writeheader()
    writer.writerows(results)

passed = sum(row["result"] == "PASS" for row in results)
total = len(results)

print("\n--- RAG Evaluation Summary ---")
print(f"Total tests: {total}")
print(f"Passed: {passed}")
print(f"Failed: {total - passed}")
print(f"Accuracy: {passed / total * 100:.2f}%")
print("Results saved to rag_evaluation_results.csv")