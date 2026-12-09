import json
from types import SimpleNamespace
from unittest.mock import patch
from extract_ticket import extract_ticket


def mock_response(urgency):
    data = {
        "customer_name": "Arun",
        "product": "CloudDesk Pro",
        "issue_type": "Billing",
        "urgency": urgency,
        "summary": "Duplicate subscription charge"
    }

    return SimpleNamespace(
        choices=[
            SimpleNamespace(
                message=SimpleNamespace(
                    content=json.dumps(data)
                )
            )
        ]
    )


print("--- Test 1: Validation Error and Successful Retry ---")

with patch(
    "extract_ticket.client.chat.completions.create",
    side_effect=[mock_response(8), mock_response(4)]
) as mocked_api:

    result = extract_ticket("Arun was charged twice.")

    assert result["status"] == "success"
    assert result["attempts"] == 2
    assert mocked_api.call_count == 2

    print(json.dumps(result, indent=4))
    print("Test 1: PASSED")


print("\n--- Test 2: Failure After Three Attempts ---")

with patch(
    "extract_ticket.client.chat.completions.create",
    side_effect=[
        mock_response(8),
        mock_response(9),
        mock_response(10)
    ]
) as mocked_api:

    result = extract_ticket("Arun was charged twice.")

    assert result["status"] == "failed"
    assert result["attempts"] == 3
    assert mocked_api.call_count == 3

    print(json.dumps(result, indent=4))
    print("Test 2: PASSED")


print("\nAll validation tests passed.")