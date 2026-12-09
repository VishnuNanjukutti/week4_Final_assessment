import json
from tools import execute_tool


test_cases = [
    (
        "Unknown customer ID",
        "get_customer",
        {"customer_id": 999}
    ),
    (
        "Unknown order ID",
        "get_order_status",
        {"order_id": 9999}
    ),
    (
        "Non-existent tool",
        "delete_customer",
        {"customer_id": 2}
    ),
    (
        "Invalid customer ID",
        "get_customer",
        {"customer_id": -1}
    ),
    (
        "Missing order ID",
        "get_order_status",
        {}
    )
]

passed = 0

for description, name, arguments in test_cases:
    print(f"\n--- {description} ---")

    result = execute_tool(name, arguments)

    print(json.dumps(result, indent=4))

    if result["status"] == "error":
        passed += 1
        print("PASSED")
    else:
        print("FAILED")

print("\n--- Test Summary ---")
print(f"Total tests: {len(test_cases)}")
print(f"Passed: {passed}")
print(f"Failed: {len(test_cases) - passed}")