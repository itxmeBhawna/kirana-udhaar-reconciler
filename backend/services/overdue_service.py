def build_overdue_queue(customers: list[dict], threshold: int) -> list[dict]:
    overdue = [
        customer
        for customer in customers
        if customer["net_balance"] > 0
        and customer["days_open"] >= threshold
    ]
    overdue.sort(
        key=lambda customer: (
            -customer["days_open"],
            -customer["net_balance"],
            customer["customer_name"].lower(),
            customer["customer_id"].lower(),
        )
    )
    return overdue
