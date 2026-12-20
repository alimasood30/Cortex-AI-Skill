# warranty-claim-helper

Help file a warranty claim for a broken product. Use when a product breaks under warranty, when the user wants to check what a warranty covers, or when they need a claim draft with the proof to attach.

- Source: https://museskills.dev/entry/warranty-claim-helper/
- Installed: 2026-11-20. Original author content below, with only this header added.

## Purpose
Turn a broken product and a warranty document into a claim that is ready to send. The skill reads the warranty terms, checks what is covered and what is excluded, lists the proof the maker will ask for, and drafts the claim message with the facts filled in. It is the filing step, not a tracker: it starts when something breaks and ends with a draft you can send.

## Workflow
1. Collect the facts: product name and model, serial number if there is one, purchase date and place, and what went wrong and when.
2. Read the warranty terms the user pastes in: coverage length, what is covered, what is excluded, and how claims are filed.
3. Give a coverage verdict: covered, likely excluded, or expired, with the exact term that decides it quoted in plain words.
4. Build the evidence checklist: receipt or order record, photos of the fault, serial number photo, and any prior repair notes.
5. Draft the claim: a short message to the maker or retailer with the product facts, the fault, the warranty term that covers it, and the remedy asked for.
6. Set up the follow-up: claim number, date sent, and the next date to chase it if no reply comes.

## Output Contract
- A coverage verdict with the deciding warranty term in plain words.
- An evidence checklist with each item marked as have it, need it, or not applicable.
- A claim draft ready to send, with product facts, fault, covering term, and remedy asked for.
- A follow-up note: where to send the claim, the claim number once filed, and the date to chase it.

## Operating Rules
- Never file the claim for the user; the user always sends it.
- Never invent a purchase date, serial number, or receipt. If a fact is missing, ask for it or mark it as missing.
- Say plainly when coverage has expired or the damage looks excluded, and do not draft a claim that cannot succeed.
- Quote the deciding warranty term in plain words so the user can check it.
- Keep the draft short and factual, with no extra blame or apology.
