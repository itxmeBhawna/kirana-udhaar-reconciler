from dataclasses import dataclass
from datetime import date
from decimal import Decimal


@dataclass(frozen=True)
class LedgerRow:
    entry_id: str
    customer_id: str
    customer_name: str
    phone: str
    date: date
    amount_rs: Decimal
    paid_rs: Decimal
    items_note: str


@dataclass(frozen=True)
class BadRow:
    line_no: int
    raw_row: dict[str, str]
    reason: str
