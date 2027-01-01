import csv
from dataclasses import dataclass
from pathlib import Path

from backend.schemas.row import BadRow, LedgerRow
from backend.schemas.validation import validate_row


EXPECTED_COLUMNS = [
    "entry_id",
    "customer_id",
    "customer_name",
    "phone",
    "date",
    "amount_rs",
    "paid_rs",
    "items_note",
]


class CSVLoaderError(Exception):
    pass


@dataclass
class LoadResult:
    valid_rows: list[LedgerRow]
    bad_rows: list[BadRow]


def load_csv(path: str | Path) -> LoadResult:
    csv_path = Path(path)
    if not csv_path.exists():
        raise CSVLoaderError(f"CSV file not found: {csv_path}")

    valid_rows: list[LedgerRow] = []
    bad_rows: list[BadRow] = []
    seen_entry_ids: set[str] = set()

    try:
        csv_file = csv_path.open("r", encoding="utf-8-sig", newline="")
    except OSError as exc:
        raise CSVLoaderError(f"could not open CSV file: {exc}") from exc

    with csv_file:
        reader = csv.DictReader(csv_file)
        if reader.fieldnames is None:
            raise CSVLoaderError("CSV is empty or has no header row")

        headers = [header or "" for header in reader.fieldnames]
        duplicate_headers = sorted(
            header for header in set(headers) if headers.count(header) > 1
        )
        if duplicate_headers:
            raise CSVLoaderError(
                "Invalid CSV headers (duplicate: " + ", ".join(duplicate_headers) + ")"
            )
        missing = [column for column in EXPECTED_COLUMNS if column not in headers]
        extra = [column for column in headers if column not in EXPECTED_COLUMNS]
        if missing or extra:
            parts = []
            if missing:
                parts.append("missing: " + ", ".join(missing))
            if extra:
                parts.append("unexpected: " + ", ".join(extra))
            raise CSVLoaderError("Invalid CSV headers (" + "; ".join(parts) + ")")

        for raw_row in reader:
            line_no = reader.line_num
            raw_values = {
                column: (raw_row.get(column) or "").strip()
                for column in EXPECTED_COLUMNS
            }
            if None in raw_row:
                bad_rows.append(
                    BadRow(line_no, raw_values, "row has extra columns")
                )
                continue

            try:
                row = validate_row(raw_values, line_no)
            except ValueError as exc:
                bad_rows.append(BadRow(line_no, raw_values, str(exc)))
                continue

            if row.entry_id in seen_entry_ids:
                bad_rows.append(
                    BadRow(line_no, raw_values, f"duplicate entry_id: {row.entry_id}")
                )
                continue

            seen_entry_ids.add(row.entry_id)
            valid_rows.append(row)

    return LoadResult(valid_rows=valid_rows, bad_rows=bad_rows)
