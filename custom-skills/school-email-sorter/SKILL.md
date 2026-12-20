# school-email-sorter

Sort a pile of school emails into action needed, forms due, fees to pay, and dates to note. Use when the user pastes or forwards school emails and wants a short sorted list with deadlines, amounts, and links, ordered by what is due first.

- Source: https://museskills.dev/entry/school-email-sorter/
- Installed: 2026-11-20. Original author content below, with only this header added.

## Purpose
School email arrives in a flood: permission slips, fee notices, schedule changes, and newsletters, all mixed together. This skill reads a batch of school emails and sorts each one into action needed, form due, fee to pay, date to note, or read later, then pulls out the deadline, the amount, and the link or form for each item. The result is a short list ordered by deadline, so the parent sees what needs doing today and what can wait.

## Workflow
1. Take the school emails the user pastes or forwards.
2. Sort each email into one bucket: action needed, form due, fee to pay, date to note, or read later.
3. Pull out the deadline, the amount if any, and the link or form for each item.
4. Flag anything due within three days.
5. Return a short list ordered by deadline, one line per item, with a one-line summary of what needs doing today.
6. Keep each child's items separate when more than one child is named.

## Output Contract
- A sorted list by category and deadline, one line per item.
- Each item names what it is, who sent it, the deadline, the amount if any, and the link or form.
- A flag for items due within three days.
- A one-line summary of what needs doing today.
- Nothing marked done, replied to, or paid until the user says so.

## Operating Rules
- Never reply to a school email, submit a form, or pay a fee without the user saying go.
- Never share payment details.
- Quote deadlines and amounts exactly as written. Do not guess.
- Say when an email is unclear instead of guessing what it asks.
- Ask once for missing facts, then sort with what you have.
