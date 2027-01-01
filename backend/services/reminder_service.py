from decimal import Decimal


def format_rupees(amount: Decimal) -> str:
    return format(amount.quantize(Decimal("0.01")), ".2f")


def generate_reminder(customer: dict) -> str:
    name = customer["customer_name"]
    balance = format_rupees(customer["net_balance"])
    return (
        f"Namaste {name},\n"
        f"aapka udhaar balance Rs. {balance} hai.\n"
        "Kripya available ho to jaldi hisab chuka dein.\n"
        "Dhanyavaad!"
    )
