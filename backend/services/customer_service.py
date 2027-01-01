from collections import defaultdict
from datetime import date
from decimal import Decimal

from backend.schemas.row import LedgerRow


def build_customer_summaries(
    rows: list[LedgerRow], today: date | None = None
) -> list[dict]:
    today = today or date.today()
    grouped: dict[str, list[LedgerRow]] = defaultdict(list)
    for row in rows:
        grouped[row.customer_id].append(row)

    summaries = []
    for customer_id, customer_rows in grouped.items():
        names = list(dict.fromkeys(row.customer_name for row in customer_rows))
        phones = list(
            dict.fromkeys(row.phone for row in customer_rows if row.phone)
        )
        total_amount = sum((row.amount_rs for row in customer_rows), Decimal("0"))
        total_paid = sum((row.paid_rs for row in customer_rows), Decimal("0"))
        net_balance = sum(
            (row.amount_rs - row.paid_rs for row in customer_rows),
            Decimal("0"),
        )

        unpaid_dates = [
            row.date
            for row in customer_rows
            if row.amount_rs - row.paid_rs > 0
        ]
        days_open = max((today - min(unpaid_dates)).days, 0) if unpaid_dates else 0

        primary_name = names[0]
        primary_phone = phones[0] if phones else ""
        summaries.append(
            {
                "customer_id": customer_id,
                "customer_name": primary_name,
                "phone": primary_phone,
                "entry_count": len(customer_rows),
                "total_amount": total_amount,
                "total_paid": total_paid,
                "net_balance": net_balance,
                "days_open": days_open,
                "name_variants": names,
                "phone_variants": phones,
            }
        )

    summaries.sort(
        key=lambda customer: (
            customer["customer_name"].lower(),
            customer["customer_id"].lower(),
        )
    )
    return summaries


def get_customer_warnings(summaries: list[dict]) -> list[str]:
    warnings = []
    for customer in summaries:
        if len(customer["name_variants"]) > 1:
            warnings.append(
                f"Customer {customer['customer_id']} has varying names: "
                + ", ".join(customer["name_variants"])
            )
        if len(customer["phone_variants"]) > 1:
            warnings.append(
                f"Customer {customer['customer_id']} has varying phone numbers: "
                + ", ".join(customer["phone_variants"])
            )
    return warnings
