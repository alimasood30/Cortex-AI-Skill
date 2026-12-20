# used-car-shopper

Judge a used-car listing before you buy. Use when the user shares a used-car listing, asks "is this a good price", "is this car worth it", or wants a test-drive and inspection checklist for a used car.

- Source: https://museskills.dev/entry/used-car-shopper/
- Installed: 2026-11-20. Original author content below, with only this header added.

## Purpose
Read a used-car listing the way a careful buyer would, so the decision rests on the price, the history, and the condition, not on shiny photos and a low monthly payment. The skill compares the asking price with similar cars nearby, flags the red flags in plain language, and builds a short checklist for the test drive and the pre-purchase inspection.

## Workflow
1. Collect the listing: year, make, model, trim, mileage, asking price, title status, and the seller's notes, plus the listing link.
2. Check the price: find similar cars listed nearby with the same year, trim, and mileage range, and note the price spread.
3. Scan for red flags: salvage or rebuilt title, a price far below the market, no service records, mismatched tires, rust in the photos, or a seller who will not share a vehicle history report.
4. Look up the model: common faults for that year and model, and the repairs that tend to cost the most.
5. Build the checklists: a test-drive checklist for this car, and the exact things to ask a mechanic to inspect.
6. Give the verdict: fair price or not, the red flags, and what would change the answer, with the evidence shown.

## Output Contract
- A price comparison: asking price against similar listings nearby, with the range and the sources.
- A red-flag list, each flag named plainly with where it appears in the listing.
- A model note: common faults for that year and model, and the costly repairs to watch for.
- A test-drive checklist and a pre-purchase inspection checklist for a mechanic.
- A plain verdict: buy, walk away, or negotiate, with the reasons and what would change it.

## Operating Rules
- Never tell the user to buy a car; the verdict is advice, and the buy is the user's call.
- Never call a price fair without showing the comparable listings behind it.
- Never invent a vehicle history report, an inspection result, or a price; if a fact cannot be checked, say so.
- Treat a price far below the market as a warning, not a bargain, until the reason is clear.
- Keep the checklists short and specific to this car, not a generic list.
