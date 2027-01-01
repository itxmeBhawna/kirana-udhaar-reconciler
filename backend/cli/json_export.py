import json
from decimal import Decimal
from pathlib import Path

from backend.services.reminder_service import format_rupees


def _decimal_value(value: Decimal) -> str:
    return format_rupees(value)


def export_json(
    path: str,
    totals: dict,
    customers: list[dict],
    overdue: list[dict],
    bad_rows: list,
) -> None:
    data = {
        "totals": {
            "valid_row_count": totals["valid_row_count"],
            "customer_count": totals["customer_count"],
            "total_amount": _decimal_value(totals["total_amount"]),
            "total_paid": _decimal_value(totals["total_paid"]),
            "net_balance": _decimal_value(totals["net_balance"]),
        },
        "customers": [
            {
                "customer_id": customer["customer_id"],
                "customer_name": customer["customer_name"],
                "phone": customer["phone"],
                "entry_count": customer["entry_count"],
                "total_amount": _decimal_value(customer["total_amount"]),
                "total_paid": _decimal_value(customer["total_paid"]),
                "net_balance": _decimal_value(customer["net_balance"]),
                "days_open": customer["days_open"],
                "name_variants": customer["name_variants"],
                "phone_variants": customer["phone_variants"],
            }
            for customer in customers
        ],
        "overdue_queue": [
            {
                "customer_id": customer["customer_id"],
                "customer_name": customer["customer_name"],
                "phone": customer["phone"],
                "net_balance": _decimal_value(customer["net_balance"]),
                "days_open": customer["days_open"],
            }
            for customer in overdue
        ],
        "bad_rows": [
            {
                "line_no": bad_row.line_no,
                "raw_row": bad_row.raw_row,
                "reason": bad_row.reason,
            }
            for bad_row in bad_rows
        ],
    }

    output_path = Path(path)
    try:
        output_path.write_text(
            json.dumps(data, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
    except OSError as exc:
        raise RuntimeError(f"could not write JSON export: {exc}") from exc
