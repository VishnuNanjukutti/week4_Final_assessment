from customer_tool import get_customer
from order_tool import get_order_status


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_customer",
            "description": "Retrieve customer details and subscription plan using customer ID.",
            "parameters": {
                "type": "object",
                "properties": {
                    "customer_id": {
                        "type": "integer",
                        "description": "Unique customer ID"
                    }
                },
                "required": ["customer_id"],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_order_status",
            "description": "Retrieve order details and delivery status using order ID.",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "integer",
                        "description": "Unique order ID"
                    }
                },
                "required": ["order_id"],
                "additionalProperties": False
            }
        }
    }
]


def execute_tool(name, arguments):
    if name not in ("get_customer", "get_order_status"):
        return {
            "status": "error",
            "message": "Unknown tool name"
        }

    if not isinstance(arguments, dict):
        return {
            "status": "error",
            "message": "Invalid tool arguments"
        }

    if name == "get_customer":
        customer_id = arguments.get("customer_id")

        if type(customer_id) is not int or customer_id <= 0:
            return {
                "status": "error",
                "message": "Invalid customer ID"
            }

        return get_customer(customer_id)

    if name == "get_order_status":
        order_id = arguments.get("order_id")

        if type(order_id) is not int or order_id <= 0:
            return {
                "status": "error",
                "message": "Invalid order ID"
            }

        return get_order_status(order_id)