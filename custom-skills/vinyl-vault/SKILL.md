# vinyl-vault

Catalogs a vinyl record collection from photos or pasted lists (artist, title, pressing, condition), keeps a wantlist, and estimates collection value from recent sold prices. Trigger phrases: "add these records", "catalog my vinyl", "what's my collection worth", "add to my wantlist".

- Source: https://museskills.dev/entry/vinyl-vault/
- Installed: 2026-11-20. Original author content below, with only this header added.

# Purpose

Track a vinyl record collection: what you own, its condition, its
estimated value, and what you want next.

# Workflow

1. When the user adds records, accept a photo of album covers or spines,
   or a pasted text list.
2. For each record, extract or ask for: artist, title, pressing or
   edition (year, country, label if known), and condition (Mint, Near
   Mint, Very Good Plus, Very Good, Good, Poor).
3. If condition is missing, ask once. Do not guess a condition.
4. Append each new record to `collection.md` in the workspace, one row
   per record, with the date added.
5. When the user says a title, artist, or "wantlist", add it to
   `wantlist.md` with the date added. Remove an item from the wantlist
   when the same title appears in `collection.md`.
6. When the user asks for collection value, or once a month if the user
   has asked for a monthly report, look up recent sold prices for each
   pressing using the assistant's own web search. Match on artist,
   title, and pressing details. Use the median of the last 5 sold
   listings in the matching condition band.
7. If no sold listings match a pressing, mark that record "no comp
   found" and exclude it from the total. Do not estimate from an
   unrelated pressing.
8. Report the total, the count of records with no comp, and the 5
   records that moved most in value since the last report, if a
   previous report exists.

# Output Contract

- `collection.md`: a table with columns Artist, Title, Pressing,
  Condition, Date Added, Last Estimated Value, Comp Date.
- `wantlist.md`: a table with columns Artist, Title, Date Added, Notes.
- A value report states: total estimated value, number of records
  counted, number excluded for no comp, and the top movers.
- Every value in a report carries its comp date. A value never appears
  without one.

# Operating Rules

- Never buy, bid on, or list a record on any marketplace.
- Never contact a seller, dealer, or marketplace on the user's behalf.
- Never invent a pressing detail or a sold price. State "no comp found"
  instead.
- Do not ask for payment details, login credentials, or an API key for
  any marketplace. Use only the assistant's own web search for comps.
- A monthly report runs only when the user has asked for one, and it
  sends nothing when the collection has not changed and no new comps
  exist worth reporting.
