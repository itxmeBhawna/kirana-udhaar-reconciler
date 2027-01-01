import argparse
import sys

from backend.loader.csv_loader import CSVLoaderError, load_csv
from backend.services.customer_service import (
    build_customer_summaries,
    get_customer_warnings,
)
from backend.services.overdue_service import build_overdue_queue
from backend.services.reminder_service import generate_reminder
from backend.services.totals_service import build_totals

from .json_export import export_json
from .output import (
    print_bad_rows,
    print_customer_summary,
    print_customer_warnings,
    print_overdue_queue,
    print_totals,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Reconcile kirana store udhaar ledger entries."
    )
    parser.add_argument(
        "--csv",
        default="data.csv",
        help="Path to data.csv (default: data.csv)",
    )
    parser.add_argument(
        "--days-threshold",
        type=int,
        default=7,
        help="Minimum days open for the overdue queue (default: 7)",
    )
    parser.add_argument(
        "--json",
        dest="json_path",
        help="Write a JSON export to this path",
    )
    return parser


def _threshold(value: int) -> int:
    if value < 0:
        raise ValueError("days-threshold cannot be negative")
    return value


def main() -> int:
    args = build_parser().parse_args()

    try:
        threshold = _threshold(args.days_threshold)
        load_result = load_csv(args.csv)
    except (CSVLoaderError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    customers = build_customer_summaries(load_result.valid_rows)
    overdue = build_overdue_queue(customers, threshold)
    totals = build_totals(load_result.valid_rows, customers)
    warnings = get_customer_warnings(customers)
    reminders = {
        customer["customer_id"]: generate_reminder(customer)
        for customer in overdue
    }

    print_customer_summary(customers)
    print_overdue_queue(overdue, reminders)
    print_totals(totals)
    print_customer_warnings(warnings)
    print_bad_rows(load_result.bad_rows)

    if args.json_path:
        try:
            export_json(
                args.json_path,
                totals,
                customers,
                overdue,
                load_result.bad_rows,
            )
            print(f"\nJSON export written to: {args.json_path}")
        except RuntimeError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
