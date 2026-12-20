# ratings-first-product-comparison

Compare products by ratings and reviews before price. Use when the user says "compare products", "which one is better rated", "check reviews", "best reviewed", or asks which product to buy and wants ratings checked first.

- Source: https://museskills.dev/entry/ratings-first-product-comparison/
- Installed: 2026-11-20. Original author content below, with only this header added.

## Purpose
Put ratings and reviews first when comparing products, so a low price on a weak product does not win by default. The skill checks the star rating and the review count for each candidate, reads what buyers actually complain about, and only then looks at price, so the pick rests on how the product holds up in real use.

## Workflow
1. Collect the candidates: product names or links, plus what matters to the user, such as size, fit, or durability.
2. Pull the ratings: star rating and review count for each candidate, from the merchant page, and note the source.
3. Read the reviews: common praise, common complaints, and recurring defects, with the worst recurring complaint named plainly.
4. Flag thin evidence: a rating built on only a handful of reviews, or a high rating with no written reviews behind it.
5. Build the table: rating, review count, price, and key specs side by side, with the source for every number.
6. Recommend: the best-reviewed pick that fits the budget, with the reasons in plain language, and say when no candidate earns a recommendation.

## Output Contract
- A ratings table: star rating and review count for each candidate, with the source.
- A review summary: common praise, common complaints, and the worst recurring defect.
- A thin-evidence flag for any product with too few reviews to trust.
- A side-by-side comparison: rating, review count, price, and key specs.
- A pick with the reasons, or a plain statement that no candidate earns one.

## Operating Rules
- Never invent a rating, a review count, or a price. If a number cannot be found, say so and mark the row as unverified.
- Treat a small review sample as a soft signal, never as proof; say how many reviews the rating rests on.
- Check the price only after the ratings are in, so a cheap price cannot hide a weak product.
- Note when a listing looks sponsored or the reviews look planted, and say the final buy is the user's call.
- Keep one currency and one unit through the table, and state both.
