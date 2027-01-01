from decimal import Decimal


def build_totals(rows: list, customers: list[dict]) -> dict:
    total_amount = sum((row.amount_rs for row in rows), Decimal("0"))
    total_paid = sum((row.paid_rs for row in rows), Decimal("0"))
    net_balance = sum(
        (customer["net_balance"] for customer in customers),
        Decimal("0"),
    )
    return {
        "valid_row_count": len(rows),
        "customer_count": len(customers),
        "total_amount": total_amount,
        "total_paid": total_paid,
        "net_balance": net_balance,
    }
