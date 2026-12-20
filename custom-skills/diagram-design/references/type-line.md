# Line Chart

**Best for:** continuous trends over time or a sequential index — signups over weeks, revenue by month, latency over releases. Use when the direction and rate of change between points is the primary message.

Four variants cover the neighbouring readings — two states only, distributions, total-plus-composition, and rank movement. Each has its own full spec in a detail file below; this file holds the base chart, the choice between variants, and the rules they share. Open the variant's detail file before drawing it: its layout constants, honest-data rule, binding vocabulary and checker scope live there, not here.

## Layout conventions

- **Plot area margins:** left 80px, bottom 60px, top 40px, right 40px — inside `0 0 1000 500` viewBox.
- **Points:** 4–12 data points. Fewer → consider a summary stat; more → aggregate into periods.
- **X-axis:** evenly spaced time/index labels below the plot. Use the `arrow-label` role at 8px, centered on each point x.
- **Y-axis gridlines:** 4–6 horizontals at regular intervals. Same faint treatment as bar chart.
- **Lines:** `<polyline>` with `fill="none"`. Focal series `stroke-width="1.8"`, others `"1.2"`.
- **Vertex dots:** only on the focal series (`r=4`, filled). Other series: line only.
- **Area fill (optional):** `<polygon>` closing back to `y=420` (x-axis baseline) at 0.08 opacity. Use for the focal series only when the area meaning is important.
- **Multi-series:** up to 5 series. Focal = `accent`. Others = `series-1`, `series-2`, `series-3`, `series-4` from style-guide.md. Apply series palette in order — don't skip.
- **Legend:** horizontal strip at the bottom, one entry per series. Key = a 24px line plus its dot, as `example-line.html` ships — the key has to show stroke weight, because weight is what marks the focal series. (The streamgraph is the exception: its layers are areas, so its keys are 16×8 rects.)

### Polyline pattern

```svg
<!-- Focal series -->
<polyline points="x0,y0 x1,y1 x2,y2 ..."
          fill="none" stroke="{accent}" stroke-width="1.8" stroke-linejoin="round"/>
<!-- Dots at each point (focal only) -->
<circle cx="x0" cy="y0" r="4" fill="{accent}"/>

<!-- Non-focal series -->
<polyline points="x0,y0 x1,y1 ..."
          fill="none" stroke="{series-1}" stroke-width="1.2" stroke-linejoin="round"/>
```

## Anti-patterns

- More than 5 series (visual mush — reduce or split).
- Lines that don't start at a shared zero baseline unless explicitly annotated.
- Smoothed/spline curves when the underlying data is sampled — polyline is honest.
- Dots on every series when there are 4+ series (only focal gets dots).
- Y-axis that doesn't include zero when the absolute magnitude matters.
- Connecting discontinuous data segments without a visual gap.

## Variants

- **Slopegraph** — change between exactly two comparable states across 4–10 series; reads direction, steepness and crossings, with both endpoint values printed. Not for 3+ states (line chart or bump), a single series (write the sentence), ranking at one moment (bar chart), or unlike units (scatter plot). Its shared quantitative scale must be finite and nonzero; a flat value axis cannot encode distinct values.
- **Ridgeline** — one distribution per series, 3–12 ridges of 8–40 bins, stacked at a fixed pitch with deliberate overlap on one shared amplitude; the silhouette (where mass sits, tightness, second peaks) is the story. Not for a single distribution (histogram), unlike units or x-ranges, time series, or near-identical shapes (a percentile table is shorter).
- **Streamgraph** — how a total and its composition breathe across 3–24 periods in 2–6 layers; the symmetric envelope's height is the total. Not for exact per-period values (bar chart or table), two or three periods (line chart or slopegraph), a single series (the area fill above), or ranking stories (bump chart).
- **Bump chart** — rank movement across 3–6 ordered snapshots for 4–8 series, position only; a flat line means nothing displaced it, not that nothing changed. Not for exactly two snapshots (slopegraph) or magnitude stories (line chart).

## Shared variant rules

The variants depart from the base chart in the same ways; each detail file states its own exceptions.

- **Colour:** one `accent` on the editorially focal series — the one the story is about, not the best, biggest or worst — and an `ink` opacity ramp for the rest, never the series palette: every variant names its series in labels or the legend, so hue would re-encode what the labels already say. The ramp runs 0.80 → 0.62 with a hard floor of 0.53 (3.03:1 on light paper; 0.52 measures 2.95:1), except the streamgraph, whose area fills run 0.78 → 0.30 and which carries no text on its layers. In the slopegraph, ridgeline and bump chart, focus is carried by stroke weight (2.4px against 1.2px), not tone, and labels stay `ink` (names) and `muted` (values or ranges) on every series, including the focal one.
- **Legend wording is skin-neutral:** "strongest tone", never "darkest" — the ink-at-opacity ramp inverts on dark paper, so "darker" ships false in one skin while rendering perfectly in both. Where a variant has a legend (slopegraph, streamgraph), the house rhythm holds: rule at `y=462`, `LEGEND` at `478`; key and text rows are in its detail file.
- **Binding contract:** every visible string that carries meaning is bound to an attribute stating the same thing, and the drawn geometry must put every mark where its declared values say. Each variant takes its own attribute vocabulary (`data-from`/`data-to`, `data-bins`, `data-values`, `data-ranks`) so no two checkers hold one figure to two contracts; the detail file names its checker script and what it gates. An unbound visible string is an anti-pattern in every variant.
- **No `transform`** on any verified mark, bound label, ancestor `<g>`, or in CSS — checkers read raw coordinates, so a transform moves the rendered mark away from the number that was verified. Bake offsets into the coordinates. Rotated axis captions are exempt: neither verified geometry nor bound labels.
- **4px grid** applies to designed constants (axis positions, gutters, caption baselines); data-scaled coordinates are exempt — snapping them would move the data. The bump chart is the exception: rank is ordinal, so every vertex lands exactly on the grid.
- **Never move a mark to make room for its label** or to tame a curve. Crowded labels are data; moving the point converts a legibility problem into a false statement.

## Examples

Each form ships minimal light, minimal dark and full editorial in `assets/`:

- Line: `example-line.html`, `example-line-dark.html`, `example-line-full.html`
- Slopegraph: `example-slopegraph.html`, `example-slopegraph-dark.html`, `example-slopegraph-full.html`
- Ridgeline: `example-ridgeline.html`, `example-ridgeline-dark.html`, `example-ridgeline-full.html`
- Streamgraph: `example-streamgraph.html`, `example-streamgraph-dark.html`, `example-streamgraph-full.html`
- Bump: `example-bump.html`, `example-bump-dark.html`, `example-bump-full.html`

## Detail Files

- `~/workspace/custom-skills/diagram-design/references/type-line-slopegraph.md` — full slopegraph spec: two-axis layout and gutters, colour ramp contrast measurements, same-scale/same-origin honest-data rule, `data-from`/`data-to` binding table and `verify-slopegraph.py` scope, anti-patterns. Open with `muse.read` before drawing or checking a slopegraph.
- `~/workspace/custom-skills/diagram-design/references/type-line-ridgeline.md` — full ridgeline spec: baseline pitch and bin run, fill opacities, one-amplitude honest-data rule, `data-bins`/`data-baseline` binding and `verify-ridgeline.py` scope, anti-patterns. Open with `muse.read` before drawing or checking a ridgeline.
- `~/workspace/custom-skills/diagram-design/references/type-line-streamgraph.md` — full streamgraph spec: symmetric baseline, Catmull-Rom boundary grammar, stack order and legend totals, zero-sum honest-data rule, `data-values` binding and `verify-streamgraph.py` scope, anti-patterns. Open with `muse.read` before drawing or checking a streamgraph.
- `~/workspace/custom-skills/diagram-design/references/type-line-bump.md` — full bump chart spec: rank-row grid, first/last label placement on both axes, ranking-key and tie-break rule, `data-ranks` binding and `verify-bump.py` scope. Open with `muse.read` before drawing or checking a bump chart.
