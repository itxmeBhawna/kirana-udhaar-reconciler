from backend.services.reminder_service import format_rupees


def _print_table(headers: list[str], rows: list[list[str]], widths: list[int]) -> None:
    header = " | ".join(
        str(value).ljust(width) for value, width in zip(headers, widths)
    )
    print(header)
    print("-+-".join("-" * width for width in widths))
    for row in rows:
        print(" | ".join(str(value).ljust(width) for value, width in zip(row, widths)))


def print_customer_summary(customers: list[dict]) -> None:
    print("\nCUSTOMER SUMMARY")
    headers = ["Customer", "Phone", "Entries", "Amount", "Paid", "Net", "Days open"]
    rows = [
        [
            f"{customer['customer_name']} ({customer['customer_id']})",
            customer["phone"] or "-",
            str(customer["entry_count"]),
            format_rupees(customer["total_amount"]),
            format_rupees(customer["total_paid"]),
            format_rupees(customer["net_balance"]),
            str(customer["days_open"]),
        ]
        for customer in customers
    ]
    widths = [28, 16, 8, 12, 12, 12, 10]
    _print_table(headers, rows, widths)


def print_overdue_queue(overdue: list[dict], reminders: dict[str, str]) -> None:
    print("\nOVERDUE QUEUE")
    if not overdue:
        print("No customers are overdue.")
        return

    headers = ["Customer", "Phone", "Net", "Days open"]
    rows = [
        [
            f"{customer['customer_name']} ({customer['customer_id']})",
            customer["phone"] or "-",
            format_rupees(customer["net_balance"]),
            str(customer["days_open"]),
        ]
        for customer in overdue
    ]
    _print_table(headers, rows, [28, 16, 12, 10])

    print("\nCOPYABLE REMINDER DRAFTS")
    for customer in overdue:
        print(f"\n--- {customer['customer_name']} ({customer['customer_id']}) ---")
        print(reminders[customer["customer_id"]])


def print_totals(totals: dict) -> None:
    print("\nSTORE GRAND TOTALS")
    print(f"Valid rows: {totals['valid_row_count']}")
    print(f"Customers: {totals['customer_count']}")
    print(f"Total amount: Rs. {format_rupees(totals['total_amount'])}")
    print(f"Total paid: Rs. {format_rupees(totals['total_paid'])}")
    print(f"Net unpaid: Rs. {format_rupees(totals['net_balance'])}")


def print_bad_rows(bad_rows: list) -> None:
    print("\nBAD ROW WARNINGS")
    if not bad_rows:
        print("None")
        return
    for bad_row in bad_rows:
        print(f"Line {bad_row.line_no}: {bad_row.reason}")
        print(f"  Raw row: {bad_row.raw_row}")


def print_customer_warnings(warnings: list[str]) -> None:
    if not warnings:
        return
    print("\nCUSTOMER DATA WARNINGS")
    for warning in warnings:
        print(f"- {warning}")
