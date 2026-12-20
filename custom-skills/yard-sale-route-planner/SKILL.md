# yard-sale-route-planner

Plan a morning route across yard sales, garage sales, and estate sales from a list of listings. Use when the user says "plan my yard sale route", "yard sale route", "map my garage sales", "plan Saturday garage sales", or shares a list of sale listings with addresses and times.

- Source: https://museskills.dev/entry/yard-sale-route-planner/
- Installed: 2026-11-20. Original author content below, with only this header added.

## Purpose
Turn a pile of sale listings into one sensible driving route for a morning, ordered by opening time and geography, so the user hits the best sales first and wastes no time backtracking.

## Workflow
1. Collect listings: ask for or accept a pasted list, links, or screenshots with address, start time, end time, and any notes on what is for sale.
2. Normalize each listing: address, start time, rough category of goods, and any must-visit flag the user names.
3. Order the route: cluster sales that sit near each other, start with the earliest openers, and keep travel between stops short. Note any sale that opens later so the user can loop back if time allows.
4. Check for conflicts: flag sales that overlap in a way that forces a choice, and mark which one the user ranked higher.
5. Produce the route sheet (see Output Contract) plus a short note on what to skip if the morning runs short.

## Output Contract
- A numbered stop list, each stop with: address, start time, what to look for there, and drive time from the previous stop.
- A one-line total: number of stops, estimated start and finish times.
- A short "skip first" list for when time runs short, ordered by lowest priority.
- Nothing is sent, booked, or messaged to sellers. The route sheet is text only.

## Operating Rules
- Never invent addresses, times, or items for sale. If a listing lacks an address or time, mark it "details missing" and leave it off the ordered route until the user supplies them.
- Never message sellers, place holds, or negotiate prices.
- Never share the user's home address or route with anyone.
- Keep the route to what fits in a morning unless the user asks for a full day.
- If two sales open at the same time in opposite directions, ask the user which matters more instead of guessing.
