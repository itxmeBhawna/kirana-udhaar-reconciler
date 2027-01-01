from datetime import date
from decimal import Decimal, InvalidOperation

from .row import LedgerRow


def _parse_decimal(value: str, field_name: str) -> Decimal:
    try:
        amount = Decimal(value.strip())
    except (InvalidOperation, AttributeError):
        raise ValueError(f"{field_name} must be a valid number") from None
    if not amount.is_finite():
        raise ValueError(f"{field_name} must be a valid number")
    return amount


def validate_row(raw_row: dict[str, str], line_no: int) -> LedgerRow:
    entry_id = (raw_row.get("entry_id") or "").strip()
    customer_id = (raw_row.get("customer_id") or "").strip()
    customer_name = (raw_row.get("customer_name") or "").strip()
    phone = (raw_row.get("phone") or "").strip()
    date_text = (raw_row.get("date") or "").strip()
    amount_text = (raw_row.get("amount_rs") or "").strip()
    paid_text = (raw_row.get("paid_rs") or "").strip()
    items_note = (raw_row.get("items_note") or "").strip()

    if not entry_id:
        raise ValueError("entry_id is blank")
    if not customer_id:
        raise ValueError("customer_id is blank")
    if not customer_name:
        raise ValueError("customer_name is blank")
    if not date_text:
        raise ValueError("date is blank")

    try:
        entry_date = date.fromisoformat(date_text)
    except ValueError:
        raise ValueError("date must use YYYY-MM-DD format") from None
    if entry_date > date.today():
        raise ValueError("date cannot be in the future")

    if not amount_text:
        raise ValueError("amount_rs is blank")
    amount_rs = _parse_decimal(amount_text, "amount_rs")
    if amount_rs < 0:
        raise ValueError("amount_rs cannot be negative")

    if not paid_text:
        raise ValueError("paid_rs is blank")
    paid_rs = _parse_decimal(paid_text, "paid_rs")
    if paid_rs < 0:
        raise ValueError("paid_rs cannot be negative")
    if paid_rs > amount_rs:
        raise ValueError("paid_rs cannot be greater than amount_rs")

    return LedgerRow(
        entry_id=entry_id,
        customer_id=customer_id,
        customer_name=customer_name,
        phone=phone,
        date=entry_date,
        amount_rs=amount_rs,
        paid_rs=paid_rs,
        items_note=items_note,
    )
