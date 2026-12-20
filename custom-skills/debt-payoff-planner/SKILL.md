# debt-payoff-planner

Build a debt payoff plan from debts, balances, APRs, and minimum payments. Use when the user says "pay off my debts", "debt payoff plan", "avalanche or snowball", "how fast can I be debt free", "extra payment", or shares a list of debts and asks which one to pay first.

- Source: https://museskills.dev/entry/debt-payoff-planner/
- Installed: 2026-11-20. Original author content below, with only this header added.

## Purpose
Turn a list of debts into a payoff plan with a clear order: which debt gets every extra dollar, which debts stay at their minimums, and when each debt is gone. The plan compares two orders, avalanche (highest APR first) and snowball (smallest balance first), so the user picks with both the math and the motivation in view.

## Workflow
1. Collect debts: for each debt, the name, balance, APR, and minimum payment, plus the total monthly amount the user can pay toward debt.
2. Check the floor: confirm the monthly amount covers all minimums combined. If it does not, say so plainly and stop; the plan needs a different budget first.
3. Build both orders: avalanche (highest APR first) and snowball (smallest balance first), each with a debt-free date and total interest paid.
4. Recommend one order and give the reasons: avalanche usually costs less interest, snowball usually clears a first debt sooner.
5. Turn the chosen order into a month-by-month plan: which debt gets the extra payment, which debts stay at minimum, and when each balance hits zero.
6. Run the what-if: show how an extra monthly payment changes the debt-free date and the interest total.
7. Recheck on payoff: when a debt is paid off, roll its payment into the next debt in the order and update the dates.

## Output Contract
- A debt table: name, balance, APR, minimum payment, and position in the chosen order.
- A comparison: avalanche versus snowball, with a debt-free date and total interest for each.
- A monthly plan for the chosen order, naming the target debt each month.
- An extra-payment what-if: the new debt-free date and the interest saved.
- No payment is made, moved, or scheduled. The plan is text the user reviews.

## Operating Rules
- Never ask for logins, card numbers, or account access. Work only from numbers the user types in.
- Never move money, schedule a payment, or contact a lender.
- Never invent a balance, APR, or minimum. If a figure is missing, ask for it or mark the plan as partial.
- Every debt stays at its minimum in every month of the plan; the extra payment goes to one target debt at a time.
- Round dates to the month, and state that the plan assumes no new charges and no rate changes.
- If the minimums alone exceed the monthly amount the user can pay, say so plainly and stop instead of building a plan that cannot work.
