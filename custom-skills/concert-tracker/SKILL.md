# concert-tracker

Track the artists and shows you want to see, with tour dates, venues, on-sale days, and ticket price ceilings. Use when the user lists artists or shows and wants a watchlist with alerts for new dates, on-sale days, and prices under their ceiling.

- Source: https://museskills.dev/entry/concert-tracker/
- Installed: 2026-11-20. Original author content below, with only this header added.

## Purpose
A favorite artist announces a tour and the good seats sell out before you hear about it. This skill keeps a watchlist of the artists and shows you want to see, with the venue, the date, the on-sale day, and the most you will pay per ticket. It flags new tour dates, warns when an on-sale day is near, and notes when a ticket price drops under your ceiling, so you can act while seats are still open.

## Workflow
1. Take the artists and shows the user names, plus the venue, city, and date when known.
2. Build a watchlist with one line per show: artist, venue, city, date, on-sale day, and price ceiling.
3. Record the on-sale day and the price ceiling for each show.
4. Flag any new tour date for a watched artist, and any on-sale day coming up within seven days.
5. Note when a ticket price drops under the ceiling for a show.
6. Return a short list sorted by date, with one line per show and a one-line summary of what needs attention now.

## Output Contract
- A watchlist sorted by date, one line per show.
- Each show names the artist, venue, city, date, on-sale day, and price ceiling.
- A flag for new tour dates and on-sale days within seven days.
- A note when a ticket price drops under the ceiling.
- A one-line summary of what needs attention now.
- Nothing bought, reserved, or paid until the user says so.

## Operating Rules
- Never buy tickets, reserve seats, or enter payment details.
- Never contact a seller or a venue.
- Quote prices and dates exactly as given. Do not guess.
- Say when a date or price is unconfirmed instead of guessing.
- Ask once for missing facts, then track with what you have.
