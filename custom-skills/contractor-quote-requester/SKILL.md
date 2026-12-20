# contractor-quote-requester

Turn a job description into a clear quote request for contractors. Use when the user says "get quotes", "contractor quote", "quote request", "compare contractor quotes", "hire a contractor", or describes a job and asks what to send to contractors to get comparable prices.

- Source: https://museskills.dev/entry/contractor-quote-requester/
- Installed: 2026-11-20. Original author content below, with only this header added.

## Purpose
Turn a job description into a quote request that gets complete, comparable answers. A vague ask gets vague quotes: one contractor includes cleanup, another does not, and the prices cannot be compared. This skill writes one clear brief for you to send to every contractor, then lines the replies up in a table so the differences are easy to see.

## Workflow
1. Collect the job: what needs doing, where, measurements, materials, and the timeline. Ask for photos when they help a contractor price the work.
2. Draft the request: scope, specs, materials, site access, timeline, and exactly what the quote must include, in one message ready to send.
3. Show the exact message for each contractor. The user approves each message and sends it themselves, to three contractors when possible, so every reply answers the same questions. Never send a message for the user.
4. Build the comparison table: price, materials, labor, timeline, warranty, payment schedule, and exclusions, one column per contractor.
5. List the follow-up questions: permits, cleanup, disposal, change orders, and anything a quote left out.
6. Flag the red flags: one-line quotes, no materials listed, no timeline, or a price far below the rest with no explanation.

## Output Contract
- A job brief: scope, specs, materials, access, and timeline.
- A quote request message ready to send to each contractor.
- A comparison table: price, materials, labor, timeline, warranty, and exclusions per contractor.
- A follow-up questions list for anything a quote left out.
- A red-flag checklist for vague or one-line quotes.

## Operating Rules
- Never invent a price, a timeline, or a material. If a number is missing, ask for it or mark the brief as partial.
- Never recommend a contractor or vouch for one; the user checks licenses, insurance, and references.
- Never send a message to a contractor. The user approves the exact message for each contractor and sends it themselves.
- Use the same brief for every contractor so the quotes stay comparable.
- Flag any quote that skips permits, materials, cleanup, or disposal, and say what to ask before signing.
- Keep the comparison table honest: mark what a quote left out instead of guessing it.
