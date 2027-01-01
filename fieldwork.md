# Fieldwork Notes: Local Kirana Shop Udhaar Tracking

## Visit Overview
- **Place:** Local neighborhood kirana shop
- **People spoken to:** Shop owner (Bhaiya) and his mother (Aunty)
- **Date:** December 30, 2026 (20+ minute visit / observation)

## How Credit (Udhaar) Works Today
- **Bhaiya:** Tracks udhaar on his phone via chat/WhatsApp summaries sent to customers whose numbers he already has.
- **Aunty:** Covers the counter when Bhaiya is away and writes udhaar entries on paper because she does not use a phone for tracking.
- **No shared view:** Because entries live across chat and paper slips, it is easy to miss aging balances when reminding customers politely.

## 3 Things I Heard / Observed
1. Bhaiya sends itemized chat messages with the total owed to regulars whose numbers he saves.
2. Aunty only gives credit to known regulars and records those transactions on paper rather than on a phone.
3. Delayed supplier deliveries (traffic/delays) sometimes cause stockouts and lost sales, though credit tracking is the clearer local data problem.

## 1 Surprise
I originally assumed Bhaiya vs. Aunty tracking needed separate verification workflows (`verified = yes/no`). In reality, they run the shop together and confirm paper slips verbally before entering anything—so adding a separate verification status in software would just create extra busywork.

## Data Collection & Privacy Note
- During my visit (spanning more than 20 minutes), I logged customer transactions and items observed at the counter, stopping once I recorded 20 entries to use for the dataset.
- Real customer names and phone numbers were intentionally omitted for privacy; `data.csv` uses anonymized IDs (`Customer_01`–`Customer_14`) and blank `phone` fields.
- Items observed on the counter/shelves (Amul cake, Britannia cake, atta, dhoopbatti, Britannia bread, Clinic Plus shampoo pouches, kali mirch masala, Vim soap, Mom's Magic biscuit, Colgate brush, pao, Kurkure, cow milk, cigarette pack, sanitary pad) were paired with estimated standard local prices and 5 everyday kirana staples (sugar, salt, Maggi, Parle-G, tea leaf) to test the 20-row CLI pipeline end to end.
- Two intentional bad rows (`U21` negative amount, `U22` future date) were added strictly to verify error handling.

## Photos
- **Photo 1 (taken Dec 30, 2026 — 5:15 PM):** ![Shop visit start](photos/Photo1.jpeg)
- **Photo 2 (taken Dec 30, 2026 — 5:41 PM):** ![Shop visit end](photos/Photo2.jpeg)