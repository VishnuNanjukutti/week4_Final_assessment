CUSTOMERS = {
    1: {
        "name": "Arun",
        "plan": "Basic"
    },
    2: {
        "name": "Priya",
        "plan": "Premium"
    },
    3: {
        "name": "Rahul",
        "plan": "Standard"
    },
    4: {
        "name": "Divya",
        "plan": "Premium"
    },
    5: {
        "name": "Karthik",
        "plan": "Basic"
    }
}


def get_customer(customer_id: int):
    customer = CUSTOMERS.get(customer_id)

    if customer is None:
        return {
            "status": "error",
            "message": "Customer not found"
        }

    return {
        "status": "success",
        "customer_id": customer_id,
        **customer
    }