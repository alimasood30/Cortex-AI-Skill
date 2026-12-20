# flight-price-watcher

Watch a flight route for fare drops and flag the cheapest dates. Use when the user has a route, dates, and a price ceiling and wants to know when to book.

- Source: https://museskills.dev/entry/flight-price-watcher/
- Installed: 2026-11-20. Original author content below, with only this header added.

## Purpose
Airfares move daily, and the best price often appears for a short time. This skill watches one route and date range, checks fares against the price ceiling you set, flags a drop worth booking, and shows the cheapest nearby dates when you can shift, so you book at a good price instead of checking fares by hand every day.

## Workflow
1. Take the route, travel dates, flexibility, passenger count, cabin, and price ceiling.
2. Check fares for the route and dates, plus nearby dates when the user is flexible.
3. Compare each fare against the ceiling and against the last checked price.
4. Flag a drop below the ceiling or a sharp fall from the last check, and note the cheapest nearby dates.
5. Give a plain verdict: book now, wait, or set a lower ceiling.
6. Keep a short fare log with date, price, and change, so the trend is visible.

## Output Contract
- Current fare for the route and dates, with the source named.
- Cheapest nearby dates, when the user is flexible.
- Alert when the fare is below the ceiling or has fallen sharply since the last check.
- A plain verdict: book now or keep waiting, with the reason.
- A short fare log: date, price, change.

## Operating Rules
- Never book a flight or charge a card. Watching and reporting only.
- Never ask for airline passwords, payment details, or booking logins.
- Name the source of every fare and the date it was checked.
- Do not present a fare as final until the user checks it at booking; fares change.
- Ask for route, dates, and ceiling once, then check with what you have.
