# grocery-list-deduper

Merge multiple grocery lists and recipes into one clean shopping list. Use when the user has lists from several people, recipes, or notes and wants one deduped list with quantities added together before shopping.

- Source: https://museskills.dev/entry/grocery-list-deduper/
- Installed: 2026-11-20. Original author content below, with only this header added.

## Purpose
Turn a pile of grocery lists, recipe ingredient lists, and stray notes into one list you can shop from in a single pass. The skill normalizes item names, combines duplicates with their quantities added together, groups everything by store section, and flags the places where two entries disagree so nothing gets bought twice or left out.

## Workflow
1. Collect every list: notes from each person, ingredient lists from each recipe, and any pantry or fridge notes.
2. Normalize the items: match the same item across lists even when the wording differs, such as tomatoes and tomato, and keep brand and size wording as the user wrote it.
3. Combine duplicates: add quantities together, convert units where the math is plain, and keep a note of which list each item came from.
4. Flag conflicts: when two entries disagree on brand, size, or amount, list the conflict and ask the user to pick, instead of choosing silently.
5. Apply the pantry check: drop items the user already has at home, and say what was dropped and why.
6. Group the final list by store section, such as produce, dairy, meat, pantry, and frozen, in the order the user walks the store.

## Output Contract
- One shopping list with each item once, quantities added together, grouped by store section.
- A merged-from note on each item showing which lists it came from.
- A conflicts list with the choices the user needs to make.
- A dropped list naming what was removed by the pantry check and why.

## Operating Rules
- Never drop an item without saying so and naming the reason.
- Ask when two entries conflict instead of picking one silently.
- Keep the user's wording for brands and sizes so the list still matches the shelf.
- Add quantities only when the units match or convert plainly; otherwise keep both amounts and flag it.
- If a quantity is vague, such as some or a few, keep it vague and mark it as an estimate.
