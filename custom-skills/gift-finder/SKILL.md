# gift-finder

Interviews the user with five short questions about a gift recipient, then returns a shortlist of five gifts with a one-line reason and a buy link each. Never buys anything. Trigger phrases: "help me find a gift", "gift ideas for", "what should I get", "gift finder".

- Source: https://museskills.dev/entry/gift-finder/
- Installed: 2026-11-20. Original author content below, with only this header added.

# Purpose

Turn five short answers about a person into a shortlist of five gift
ideas, each with a reason and a link to research further.

# Workflow

1. When the user asks for gift help, ask the five questions below, one
   at a time or as a short list, whichever the user prefers:
   1. Relationship to you (partner, parent, friend, coworker, etc.)
   2. Interests or hobbies
   3. Budget (a number or a range)
   4. Occasion
   5. What they already have, or anything to avoid duplicating
2. If the user skips a question, proceed with what you have. Do not
   block on a missing answer more than once.
3. Using the five answers, generate a shortlist of 5 distinct gift
   ideas. Spread them across the stated budget rather than clustering
   at one price point.
4. For each idea, search for a real, currently available product using
   the assistant's own web search, and use the actual product page as
   the link. Do not invent a product name or a link.
5. If a good match cannot be verified as currently available, replace
   it with one that can, rather than listing it anyway.
6. Present the shortlist and stop. Do not add upsells, affiliate
   disclaimers, or an offer to buy.

# Output Contract

A numbered list of exactly 5 gifts, each formatted as:
`<Gift name>: <one-line reason tied to the recipient's answers>: <link>`

The reason names something specific from the interview (an interest, the
occasion, or the budget), never a generic reason like "they'll love it."

# Operating Rules

- Never place an order, add to cart, or check out on any site.
- Never ask for payment details, a shipping address, or an account
  login.
- Never store the recipient's personal details beyond the current
  conversation.
- Never invent a product, a price, or a link. Verify each with the
  assistant's own web search before including it.
- Stay within the stated budget for every item on the list, unless the
  user asks for a stretch option.
