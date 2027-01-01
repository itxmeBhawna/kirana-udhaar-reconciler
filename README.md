# Kirana Udhaar Reconciler

A lightweight Python CLI tool that reconciles customer credit (*udhaar*) entries for a local kirana shop, calculates per-customer net balances, flags overdue accounts, and generates ready-to-copy polite reminder drafts. Built with the Python standard library only (no external packages, no AI calls, and no live WhatsApp/webhook integration).

## Context
- **Place:** Local neighborhood kirana shop
- **People:** Shop owner (Bhaiya) and his mother (Aunty)
- **Fieldwork Date:** December 30, 2026
- **Privacy:** Real customer names and phone numbers are omitted from `data.csv`; entries use anonymized IDs (`Customer_01`–`Customer_14`) and blank `phone` fields.

## Project Structure
```text
kirana-udhaar-reconciler/
├── backend/
│   ├── schemas/     # LedgerRow dataclass & validation rules
│   ├── loader/      # CSV reader separating valid vs. bad rows
│   ├── services/    # Grouping, overdue queue, draft templates, grand totals
│   └── cli/         # CLI entrypoint, console output, optional JSON export
├── photos/          # Timestamped shop visit photos
├── data.csv         # 20 udhaar entries + 2 intentional bad-row fixtures
├── research.md      # Problem framing, existing tools, and sources
├── fieldwork.md     # Visit notes and data collection details
└── README.md
```

## How to Run
Run from the repo root using Python 3:

```bash
python -m backend.cli.main --csv data.csv --days-threshold 7
```


## Sample Output
```text
CUSTOMER SUMMARY
Customer                     | Phone            | Entries  | Amount       | Paid         | Net          | Days open
-----------------------------+------------------+----------+--------------+--------------+--------------+-----------
Customer_01 (C01)            | -                | 2        | 110.00       | 0.00         | 110.00       | 12
Customer_02 (C02)            | -                | 2        | 60.00        | 0.00         | 60.00        | 11
Customer_03 (C03)            | -                | 2        | 236.00       | 100.00       | 136.00       | 10
Customer_04 (C04)            | -                | 1        | 120.00       | 0.00         | 120.00       | 10
Customer_05 (C05)            | -                | 2        | 53.00        | 0.00         | 53.00        | 8
Customer_06 (C06)            | -                | 1        | 20.00        | 20.00        | 0.00         | 0
Customer_07 (C07)            | -                | 2        | 60.00        | 0.00         | 60.00        | 7
Customer_08 (C08)            | -                | 2        | 74.00        | 30.00        | 44.00        | 6
Customer_09 (C09)            | -                | 2        | 30.00        | 10.00        | 20.00        | 6
Customer_10 (C10)            | -                | 2        | 70.00        | 0.00         | 70.00        | 5
Customer_11 (C11)            | -                | 1        | 170.00       | 0.00         | 170.00       | 4
Customer_12 (C12)            | -                | 1        | 45.00        | 0.00         | 45.00        | 3

OVERDUE QUEUE
Customer                     | Phone            | Net          | Days open
-----------------------------+------------------+--------------+-----------
Customer_01 (C01)            | -                | 110.00       | 12
Customer_02 (C02)            | -                | 60.00        | 11
Customer_03 (C03)            | -                | 136.00       | 10
Customer_04 (C04)            | -                | 120.00       | 10
Customer_05 (C05)            | -                | 53.00        | 8
Customer_07 (C07)            | -                | 60.00        | 7

COPYABLE REMINDER DRAFTS
--- Customer_01 (C01) ---
Namaste Customer_01,
aapka udhaar balance Rs. 110.00 hai.
Kripya available ho to jaldi hisab chuka dein.
Dhanyavaad!

STORE GRAND TOTALS
Valid rows: 20
Customers: 12
Total amount: Rs. 1048.00
Total paid: Rs. 160.00
Net unpaid: Rs. 888.00

BAD ROW WARNINGS
Line 22: amount_rs cannot be negative
  Raw row: {'entry_id': 'U21', 'customer_id': 'C13', 'customer_name': 'Customer_13', 'phone': '', 'date': '2026-12-29', 'amount_rs': '-50', 'paid_rs': '0', 'items_note': 'Bad row test: negative amount'}
Line 23: date cannot be in the future
  Raw row: {'entry_id': 'U22', 'customer_id': 'C14', 'customer_name': 'Customer_14', 'phone': '', 'date': '2027-01-10', 'amount_rs': '40', 'paid_rs': '0', 'items_note': 'Bad row test: future date'}
```

## Bad-Row Handling
Malformed rows are excluded from calculations and reported loudly with their physical CSV line number and raw row data:
- **Line 22 (`U21`):** `amount_rs cannot be negative` (`-50`)
- **Line 23 (`U22`):** `date cannot be in the future` (`2027-01-10`)

## Limitations & Future Work
- **Manual entry:** Paper slips still need to be typed into `data.csv` before running the script.
- **No automated sending:** Reminder drafts are copy-pasteable local text (no WhatsApp webhook/API).
- **Blank phone numbers:** Masked/omitted for privacy in this repo, so reminders show `-` under `Phone`.
- **Future ideas:** Voice-to-row entry (Hindi/Hinglish) or OCR scanning for paper slips, plus a thin read-only web viewer for `output/report.json`.

## Screen Recording
- **3-minute walkthrough:** https://youtu.be/3DjtPzahXEQ