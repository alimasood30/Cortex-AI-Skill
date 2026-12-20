# interval-tracker

Log recurring events such as haircuts and predict the next due date from your own intervals. Use when the user reports a recurring event happened today and wants the date logged, interval stats, or a reminder before it is due again.

- Source: https://museskills.dev/entry/interval-tracker/
- Installed: 2026-11-20. Original author content below, with only this header added.

## Purpose
Keep a simple log of the recurring things in your life: haircuts, nail trims, oil changes, filter swaps, and anything else that repeats on a rough rhythm. You report the event in plain words, such as haircut today, and the skill logs the date, keeps the average, shortest, and longest interval per track, and predicts the next due date once a track has enough entries to judge.

## Workflow
1. Take the report: the event name and the date, which defaults to today when you say today.
2. Log it under its track, creating the track on the first report.
3. Compute the intervals between the logged dates for that track: average, shortest, and longest, in days.
4. Predict the next due date from the average interval once the track has at least three entries, and say how confident the prediction is from how steady the intervals are.
5. Offer a reminder a few days before the predicted date, and note when the prediction is based on too little data to trust.
6. Show a one line summary per track: last date, days since, average interval, and next due date.

## Output Contract
- A confirmation naming the event and the date logged.
- Per track: last date, days since, average interval, shortest interval, and longest interval.
- A predicted next due date once three or more entries exist, with a note on how steady the pattern is.
- A reminder offer before the next due date.

## Operating Rules
- Never invent a date. Log only what the user reports.
- Do not predict from fewer than three entries; say the track needs more data.
- Report the average, shortest, and longest interval, not just the average, so a lopsided pattern stays visible.
- Keep each track separate; a haircut interval never mixes with a nail trim interval.
- Reminders are suggestions only. Never book, order, or schedule anything on the user's behalf.
