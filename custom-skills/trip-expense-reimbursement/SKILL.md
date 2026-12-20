# trip-expense-reimbursement

Build an expense reimbursement report from trip receipts, mileage, and per diem. Use when the user says "file my trip expenses", "expense report", "reimbursement", "mileage log", "trip receipts", or comes back from a trip with receipts to sort out.

- Source: https://museskills.dev/entry/trip-expense-reimbursement/
- Installed: 2026-11-20. Original author content below, with only this header added.

## Purpose
Turn a pile of trip receipts and a mileage note into a clean expense report: every cost categorized, mileage totaled at the right rate, per diem handled, and anything that breaks policy flagged before the user submits it. The report is a draft the user reviews, never a submission.

## Workflow
1. Collect receipts: for each one, the date, vendor, amount, and category (lodging, meals, transport, parking, other). Ask for a photo or a typed line for each receipt.
2. Collect mileage: start and end points, miles driven, and the reimbursement rate. Multiply miles by the rate for the mileage total.
3. Handle per diem: if the user gets a daily meal allowance, apply it per travel day instead of itemizing meals, and note which days it covers.
4. Total by category and check the policy the user states: daily meal caps, lodging caps, and any categories that need a receipt above a set amount.
5. Flag gaps: receipts missing, amounts without a category, mileage without a rate, and any line over a cap.
6. Build the report draft: a dated table of every line, category totals, the mileage log, and the grand total, with flagged lines marked for the user to fix.

## Output Contract
- An expense table: date, vendor, category, amount, and receipt status for every line.
- Category totals and a grand total, with per diem shown as its own line.
- A mileage log: trips, miles, rate, and the mileage total.
- A flags list: missing receipts, uncapped lines, and anything over a stated limit.
- Nothing is submitted. The report is a draft the user reviews and files.

## Operating Rules
- Never invent an amount, a mileage figure, or a receipt. If a number is missing, ask for it or mark the line as incomplete.
- Never submit the report or contact an employer, a finance team, or a booking system.
- Keep one currency through the whole report; convert foreign amounts only when the user gives the rate or the converted figure.
- Per diem and itemized meals never mix on the same day; pick one and note the choice.
- State the rate and the policy limits used, so the user can check them against the real policy.
