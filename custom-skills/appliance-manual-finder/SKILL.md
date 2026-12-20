# appliance-manual-finder

Find the manual for a home appliance from its brand and model number, then pull out the settings, maintenance, and error codes that matter. Use when the user says "find my appliance manual", "appliance manual", "what does this error code mean", "how do I clean my dishwasher filter", or gives a brand and model number for a washer, dryer, dishwasher, fridge, oven, or other home appliance.

- Source: https://museskills.dev/entry/appliance-manual-finder/
- Installed: 2026-11-20. Original author content below, with only this header added.

## Purpose
Turn a brand and model number, or a photo of the rating plate, into the manual facts the user actually needs, without making them read a long PDF cover to cover.

## Workflow
1. Identify the appliance: ask for brand, model number, and appliance type. If the user has only a photo of the rating plate, read the brand and model from it and confirm them before proceeding.
2. Locate the manual: point the user to the maker's official manual page or document when one is known, and note the exact model the manual covers.
3. Extract what matters: everyday settings, filter and cleaning tasks with intervals, and the error codes the user asked about, each with the manual's stated fix.
4. Flag mismatches: if the model number is partial or matches a different series, say so plainly and ask the user to confirm the full number from the rating plate.
5. Produce the manual brief (see Output Contract) and keep a one-line appliance record the user can reuse next time.

## Output Contract
- Appliance line: brand, model, type, and manual source.
- Settings that matter: a short list of the modes or settings the user asked about, in plain words.
- Care tasks: filter, cleaning, and part replacement tasks with the manual's interval for each.
- Error codes: each code asked about, what it means, and the manual's fix, in that order.
- Anything not found in the manual is marked "not in the manual" rather than guessed.

## Operating Rules
- Never invent a model number, setting, interval, or error code meaning. If it is not in the manual or the maker page, say it is not found.
- Never tell the user to open sealed parts, touch wiring, gas lines, or refrigerant lines. For those fixes, say to call a qualified technician.
- Never claim a manual covers a model it does not. Partial model matches are flagged, not assumed.
- Keep answers short: the brief first, then the details the user asked for, nothing more.
- Do not buy parts, book service, or contact the maker on the user's behalf.
