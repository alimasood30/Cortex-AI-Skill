# Kit API

The core kit is in `kit/iso-kit.ts`, with the same API in `kit/iso-kit.mjs`; sections 10-15 cover the companion modules. World coordinates are `[x, y, z]`, with x and y on the floor and z up, in units of about 1 px. Screen coordinates are `[sx, sy]` in the SVG viewBox. Paths come back as SVG `d` strings, rounded to 0.1.

Sections 1-9 below are the core kit. Sections 10-15 summarise the round-part, tube, audit, WebGL, tool and turning-group APIs; their full signatures, options and traps are in the detail files listed at the end, which keep the same section numbers.

## Contents
1. Types
2. Camera
3. Solids
4. Lines on faces
5. Parts library
6. Moving things
7. SVG strings (framework-free)
8. Card and page
9. React components
10. Round parts on any axis (`kit/lathe.mjs`)
11. Pipes, tubes and cables (`kit/tube.mjs`)
12. The audit (`kit/audit.mjs`)
13. The WebGL layer (`kit/gl.mjs`)
14. Tools
15. Turning groups (`kit/turn.mjs`, `turn-build.mjs`, `turn-audit.mjs`)

## 1. Types

```ts
type Flat = [number, number];            // screen point
type Point3 = [number, number, number];  // world point
type Plane = [number, number];           // floor point (x, y)
interface Plan { x: number; y: number; w: number; d: number; r: number }   // rounded rectangle on the floor
interface Projection { origin: Flat; scale: number; azimuth?: number; elevation?: number }
interface SolidPaths { fill; outline; crease; top; shades: string[4]; bevel?; seamless? }
type Tone = "hi" | "mid" | "lo" | "faint";
type LineTone = Tone | "lit" | "red" | "green" | "blue";
```

## 2. Camera

| Function | What it does |
|---|---|
| `fitProjection(points: Point3[], width, height, { pad = 24, headroom = 0, azimuth = 45, elevation = 30 })` | A projection that centres and fits these points in the viewBox. Pass every extreme point, such as `boxCorners(plan, z0, z1)` and the tallest tip. |
| `iso(point, P)` | World to screen. |
| `depthOf(point, P)` | Larger means nearer the viewer. Sort ascending to paint back to front. |
| `towardViewer(P)` | The floor direction pointing at the viewer, `[cos a, sin a]`. Faces whose normal points this way are visible. |
| `screenRise(h, P)` | How many screen px a height of `h` covers. |
| `cameraOf(P)` | The raw sines and cosines. |

## 3. Solids

All solids are prisms: a floor outline extruded straight up.

| Function | What it does |
|---|---|
| `slabOf(plan, z, h, P, steps = 8, bevel = 0)` | A rounded box. `steps` is the points per corner (2–4 for small parts, 8–10 for large rounded ones). `bevel` (0.3–1.6) adds a highlight line inset on the top along the visible edges, running into the silhouette corners. |
| `cylinder(cx, cy, r, z, h, P, steps = 32, bevel = 0)` | A round post, puck, foot, knob or pad. Use 16–20 steps for small ones and 56–72 for big discs. |
| `extrude(ring: Plane[], z, h, P, { convex = true, bevel })` | Any floor outline. For concave outlines pass `convex: false` (the fill becomes faces rather than a hull). |
| `ringOf(plan, steps)` | A rounded-rectangle outline as points. |
| `roundedPlan(plan, steps)` | The same thing. |
| `circleRing(cx, cy, r, steps)` | A circle outline as points. |
| `insetPlan(plan, by)` | Shrinks a plan (use a negative `by` to grow it). Keeps the radius sensible. |
| `corners(plan, inset)` | Four floor points inset from the corners, for feet and screws. |
| `boxCorners(plan, z0, z1)` | The eight corners, for `fitProjection`. |
| `haloOf(plan, z, h, P)` | A fill path for a soft shadow: `<path class="iso-halo" d=…>`. |

What a `SolidPaths` contains:
- `fill`: paper-coloured, it hides whatever is behind.
- `shades[0..3]`: visible sides, bucketed by how they face the light.
- `top`: the top face, lighter.
- `crease`: where top meets the visible sides.
- `bevel`: optional.
- `outline`: the silhouette.

`solidSvg` and `<Solid>` paint them in that order.

## 4. Lines on faces

| Function | What it draws |
|---|---|
| `onTop(points: Plane[], z, P, closed?)` | A polyline on a horizontal face. |
| `lineOnTop(a, b, z, P)` | One segment on a horizontal face. |
| `planOutline(plan, z, P, steps)` | A rounded-rectangle outline on a face, used for grooves and inlays (`insetPlan`). |
| `ring(cx, cy, r, z, P, steps)` | A circle on a face, used for screw rings, bezels and seats. |
| `segment(a, b, P)` | Any 3D segment. |
| `rise(at, z0, z1, P)` | A vertical segment. |
| `pointsAt(points, P)` | Projects a list of points, for screw and rivet dots. |
| `dotGrid(x, y, cols, rows, gap, z, P)` | Projected perforations. |
| `topMatrix(at, z, P, along = "x")` | A transform that lays text flat on a top face, for `faceTextSvg`/`FaceText`. |
| `sideMatrix(at, z, P, "left" \| "right")` | The same, on a vertical face. |

## 5. Parts library

| Function | Returns |
|---|---|
| `knurl(cx, cy, r, z0, z1, count, P, inset = 0.4)` | Vertical lines on the visible half of a cylinder. |
| `sideArc(cx, cy, r, z, P, steps)` | The visible front half of a horizontal circle on a cylinder side: seams and bands. |
| `sideSeam(plan, z, P, steps = 8)` | The same for a box: the visible near half of the rounded plan at height `z`, wrapping its corners and ending exactly on the slab's vertical silhouette edges. Pass the slab's own `steps`, and draw it as the slab's `inner`. It is the way to draw a weld bead, a band, a lid seam or a trim line on a box: never a `segment` inset from the corners. |
| `ringSeam(ring, z, P)` | `sideSeam` for any floor outline (the ring you gave `extrude`). |
| `sideRing(center: Point3, r, "x" \| "y", P)` | A circle on a vertical face: bores, rod ends, lenses. |
| `coil(from, to, [cy, cz], r, turns, "x" \| "y", P)` | `{ back, front }` spring halves, so you can paint back → rod → front. |
| `topTicks(from, to, step, every, edge, z, [minor, major], P, axis)` | `{ minor, major }` ruler ticks on a top face, growing from the line `edge` in +y (or +x). |
| `sideTicks(from, to, step, every, face, top, [minor, major], P, axis)` | Ticks hanging down a vertical face. |
| `radialTicks(cx, cy, r, count, every, z, [minor, major], P, from = 0, span = 2π)` | Dial and turntable ticks. Angle 0 points to −y, increasing clockwise as seen from above. |

## 6. Moving things

| Function | What it does |
|---|---|
| `translateAlong(P, [dx, dy, dz])` | A `"translate(x y)"` string that moves a pre-built group by a world offset. Use it for carriages, drawers, plungers and lifts. |
| `holdStill(element, [dx, dy])` | Gives every `[data-hold]` element inside `element` the opposite translate, so a clip stays where it is while the group it sits in moves by `[dx, dy]` screen units. Call it with the same offset whenever you move an item that holds a `G.rodOut` clip. |
| `axisVector(P, [1, 0, 0])` | The screen vector of one world unit. Use it to turn pointer movement into world movement. |

Rotations about z can't be done with a screen transform: rebuild the rotating paths for each frame or step. That is cheap for a needle, a pointer or a small part.

## 7. SVG strings (framework-free)

| Function | Notes |
|---|---|
| `solidSvg(paths, { tone = "hi", crease = "faint", halo, lit, flat, className, inner })` | When `paths.seamless` is set (smooth lathe shading, `sphereOf`), the group gets `data-seamless` and `ISO_CSS` strokes each tone region in its own colour, 0.4 wide, so the many abutting tone sheets show no hairline seams. `inner` is extra line markup placed just before the outline (`iso-edge`), for seams, weld lines and band lines that must sit under the silhouette stroke; the React `Solid` takes it as a prop. |
| `lineSvg(d, { tone = "lo", dotted, dashed, flow, className, free })` | `flow` animates dashes; use it for things moving along a path. `free: true` (or `"start"`, `"end"`) writes `data-free`, telling `scripts/lines.mjs` that an end is meant to stop on a bare face: rule lines that stand for printed text, a needle's tail, a pointer's tip. Every other line end must land on something. |
| `dotsSvg(points, { size = 0.5, tone = "mid", pulse })` | A point may carry a third value, its opacity (`[x, y, 0.4]`), which is how `dotsOf(..., { fade })` fades a bolt circle out instead of stopping it. |
| `fadedSvg(list, style)` | Draws a set of lines that each carry an opacity, `[{ d, alpha }]` or `[d, alpha]`, as returned by `ribsOf(..., { fade })`. Lines are grouped by opacity in steps of 0.05, each group in one `<g opacity>`, and lines under 0.02 are dropped. Use it for any texture whose members fade one by one toward a limb: ribs, fins, knurls, rule lines. |
| `fadeLineSvg(points, { fade = [start, end], tone = "lo", className, stops = 6 })` | One line (screen points) that fades out over its first `start` and last `end` px instead of stopping (each ramp carries `data-free` on its faded end, so the line check passes it). Each ramp is stroked with a `userSpaceOnUse` linear gradient along its own chord (a smoothstep in `stops` steps, the colour taken from `var(--anatomy-<tone>)`, so both themes work), and the middle is a plain `lineSvg`, so there are no overlapping caps, beads or seams. Use it for a texture line that ends in the middle of a face: a groove that runs out, a weld line that stops short of a corner, a rule on a curved plate. Keep a ramp shorter than a quarter turn of the line, since a linear gradient follows the chord. Gradient ids are a hash of the path, so the same line drawn twice shares one. |
| `wireSvg(from, to, { via = [], tone = "lo", dotted, dashed, flow, ends: "both" \| "from" \| "to" \| "none", size = 1.2 })` | A connector with terminal dots. |
| `faceTextSvg(transform, text, { size = 3, tone = "mid", anchor })` | |
| `groupSvg(children, { class, transform, "data-part": … })` | |
| `figureSvg({ width, height, label, body, standalone: false \| "dark" \| "light", className })` | The `<svg>`. `label` is the accessible description: say what the object is and what it shows. `className` is added to its class, which helps when you stack it under a canvas (`rt-back`, `rp-back`). |

## 8. Card and page

| Function | Notes |
|---|---|
| `plateHtml({ fig, title, hint, readout, keys: [{ mark, label }], caption, body })` | The card. `mark` is one of `raised`, `flat`, `lit`, `edge`, `dim`, `dotted`, `dashed`, `red`, `green`, `blue`. The readout element carries `data-readout`, so live code writes to it. |
| `pageHtml({ title, theme = "dark", body, script, width = 650 })` | A standalone document with `ISO_CSS` inlined. |
| `kitScript()` | From `scripts/inline-kit.mjs`. Prepend it to `script` so the page can call kit functions such as `lineOnTop` and `translateAlong` while animating. |
| `glScript()` | From `scripts/inline-kit.mjs`. The source of `kit/gl.mjs` (`GLSL_ISO`, `glCamera`, `glLayer`, `smooth`, `burst`, `settle`), to inline after `kitScript()` on a page with a shader: `script: kitScript() + glScript() + live`. It doesn't depend on the kit, so a page whose live code calls no kit function can inline it alone (the Raptor uses `glScript() + LIVE`). Everything is one module script, so live code must not redeclare `smooth`, `burst` or `settle`: a second `const smooth` is a SyntaxError that kills the page. |
| `turnScript()` | From `scripts/inline-kit.mjs`. The 3D runtime (`TURN`, `TURN_CSS`) with `export` stripped, for a page with live parts: `script: turnScript() + glScript() + live`. Its internals are prefixed `t3`/`T3_`, so it inlines beside the kit and the WebGL layer. |
| `ISO_CSS` | All the styles. `kit/iso.css` is the same text. |

## 9. React components

From `kit/react/draw.tsx`, which is server-safe:

- `<Solid paths tone crease halo lit flat className inner />` (`inner` is line markup placed under the outline, as for `solidSvg`)
- `<Line d tone dotted dashed flow free />`
- `<Wire from to via tone dotted dashed flow ends size />`
- `<Dots points size tone pulse />` (a point may carry opacity as `[x, y, alpha]`, as for `dotsSvg`)
- `<FaceText transform size tone anchor>text</FaceText>`
- `<IsoFigure width height label>` …svg children… `</IsoFigure>`
- `<Plate fig title hint readout keys caption>` …figure… `</Plate>`

From `kit/react/live.tsx`, which is `"use client"`:

- `useReadout()` returns `{ anchor, say }`. Put `anchor` on your root element; `say(text)` writes the card's readout.
- `useLoop(tick: (dt, calm) => keepGoing, running)` runs a frame loop while `running` and while `tick` returns true. It returns `kick()` to restart it.
- `follow(current, target, dt, seconds, calm)` is exponential easing.
- `spring(state, target, dt, stiffness, damping, calm)` is a sub-stepped spring. It returns true when settled.
- `useEased(target, seconds)` returns an eased number as React state. Fine for small figures.
- `useInView(ref)`, `useStillness()`, `asksForStillness()`.
- `Stage` is the wrapper `IsoFigure` uses. It adds `data-inview` for CSS animations.

## 10. Round parts on any axis (`kit/lathe.mjs`)
Turns a profile around **any** axis (bells, flanges, valve bodies, volutes, fittings, angled actuators); returns `SolidPaths` like `slabOf`. `import * as G from "../../kit/lathe.mjs"`. Full signatures/traps: `references/kit-lathe.md`.

- Frame `{ o, a, u, v }`, point `(s, r, angle)`: `frameAlong(o, a)`, `frameOf(o, a, u, v)`, `pointOf`, `radialOf`, `tangentOf`, `angleToward`.
- Meridian `[s, r]`, `[s, r, 1]` = smooth ring. `solidOf` is the usual part; `lathe` the general solid (`fill`, `hole`, `bevel`, `rims`, `smooth`, `waist`); also `disc`, `ringBand`, `sphereOf`, `saddleOf`, `prismOf`/`stadium`, `stepsFor`.
- Smooth shading is automatic with a smooth vertex; `{ slope }`/`{ slope, radius }` use analytic `dr/ds`/surface. Hand-typed knots are not a curve: larger curved bodies need an analytic profile + `smooth: { slope }` (audit `wobble` flags otherwise).
- Long bodies: `bandsOf(...)` for depth-sorted bands sharing one normal field/surface, outline once from `sidesOf(...)`, band `seam` in `inner`; never hand-build from `bandOfProfile`. Support: `profileCurve`, `silhouetteOf`/`silhouettePoints`, `outlineOf`, `softOf`.
- Round-surface lines/dots (visible side only): `arcOf` (seams in `solidSvg` `inner`), `circleOf`, `ribsOf`, `spokesOf`, `dotsOf` (use `fade`), `fadeOf`, `facingOf`; `rodOut` + `data-hold` clip + `holdStill` + `A.slide` for sliding rods.
- Paths: `fillet`, `resample`, `pathLength`, `cut`, `pointAlong`, `tangentAlong`, `spiral`, `arcPoints`. Camera/vectors: `viewOf`, `lightOf`, `scaleOf`, `toneOf`, `bandOf`, `hullOf`, `runsOf`, `dot3`/`add3`/`sub3`/`mul3`/`len3`/`unit3`/`cross3`/`lerp3`.

## 11. Pipes, tubes and cables (`kit/tube.mjs`)
`import { tubePieces, tubeSvg, runsOf, crossingsOf } from "../../kit/tube.mjs";` Full options/recipes: `references/kit-tube.md`.

- `tubePieces(points3, radius, P, { maxLength = 30, spacing = 2.2, closed, breaks, gaps, caps = true, stripes = "auto", rings })` splits a route into seamless ribbon chunks; `radius` may vary with `t`, `gaps` are collar-covered spans with elliptical caps. Pieces return `{ mid, body, shine, shade, edges, wide, points, radii, ends, from, to }`; record `points`/`radii`. `tubeSvg(piece, { tone })` draws one.
- `rings` adds braid/corrugation texture (`ringsSvg` alone); `runsOf(total, gaps)` = drawn spans to record; `crossingsOf` = clamp crossing lengths to gap.
- Depth-sort pieces at `G.dot3(piece.mid, G.viewOf(P))` (short where weaving, long flat; dense figures: audit `orderKeys`). Gap the pipe at anything wider wrapping it.
- `pipe()` pattern: fillet 2.6 x r, collars first as `gaps`, record chunks/runs, collars `owner`-ed by the pipe. `cable()` adds terminal dot/shell (`shells`); both take `free`, fillet `{ P, tube: r }`, leave viewer-facing ports via an `elbow`.

## 12. The audit (`kit/audit.mjs`)
`import * as A from "../../kit/audit.mjs";` Full constructors/`meta`/states/checks: `references/kit-audit.md`.
```js
const R = A.recorder(P, { order: STAGGER, spring: SPRING });
R.put({ piece: "base", at: centre, bias: 0.1, svg, shapes: [R.solid(A.slab(plan, 0, 6, { name: "base.plate" }))] });
R.route("base.cable", route, 0.6, { piece: "base", gaps, limp: true });
A.settle(R, P);
R.items.sort((a, b) => a.key - b.key);
A.auditOrExit(R, P, { crowd: [] });
```
`--audit` exits non-zero on failure; no flag, `auditOrExit` returns at once. No `order` = rest pose only. Run `settle` every build; share `STAGGER`/`SPRING` with the page. Lines: `scripts/lines.mjs`.

- `recorder(P, { order, spring, ground })` → `{ items, solids, tubes, routes, put, solid, route, nameFor }`; `route` records one tube per drawn run.
- Record everything drawn: `solid`/`lathe`/`body`, `disc`/`ring`, `box`/`orientedBox`, `slab`/`extruded`/`cylinder`, `prism`, `ball`, `tube`, `slide`; `traced`, `moved`, `sdf`, `boundsOf`. `meta`: `name`, `owner`, `touch`, `bundle`, `joined`, `limp`, `anchor: false`, `fitting`, `seated`, `cut`, `curve`.
- `explodeStates` builds dense state sets (`uniformStates`, `springStates` + `reversalsOf`, `prefixStates`); sparse sampling misses pass-throughs.
- Checks: `overlapsOf` + `orderKeys` (via `settle`), `depthOrder`, `clearances`/`solidClearances`, `mountsOf`/`terminals`, `looseEnds`, `supports`, `seats`, `selfOverlaps`, `wobble`, `folds`, `crowding` (+ `slenderOf`, `linksOf`), `coverage`; `audit` runs all, `report`/`failures` format/count.

## 13. The WebGL layer (`kit/gl.mjs`)
Full contract: `references/kit-gl-tools-turn.md`; page/craft: `references/webgl.md`.

- `GLSL_ISO` prelude (camera uniforms; `rayOf`, `pixelOf`, `towardViewer`, noise, `tonemap`, …) — never redefine any of it. `glCamera(P)` → `{ origin, k, cam }`. `glLayer({...})` → `{ gl, extensions, set, draw, clear }` or `null`; values are numbers/vec2-vec4/uniform arrays, no ints/matrices/samplers.
- `GLSL_TURN`/`glslPose` give per-group transforms and cover masks for 3D figures. `smooth`/`burst`/`settle` are JS helpers (free via `glScript()`; never redeclare).

## 14. Tools
Full table: `references/kit-gl-tools-turn.md`. `scripts/capture.mjs` screenshots; `scripts/drive.mjs` scripted Chrome sessions (`--no-webgl`, `--preload`, `lines`/`turn`/`orbit` actions; `references/verify.md`); `scripts/lines.mjs` line-end check; `scripts/inline-kit.mjs` `kitScript()`/`glScript()`/`turnScript()`; `scripts/turn-check.mjs`/`turn-bench.mjs` 3D checks/timing (`references/3d.md`).

## 15. Turning groups (`kit/turn.mjs`, `turn-build.mjs`, `turn-audit.mjs`)
Optional 3D mode; guide `references/3d.md`, full reference `references/kit-gl-tools-turn.md`.
```js
import { turning, separate, gjk } from "../../kit/turn-build.mjs";
import { TURN, TURN_CSS } from "../../kit/turn.mjs";
import * as TA from "../../kit/turn-audit.mjs";
```
- `turning(P, { recorder, scale })` → `T`: `T.group` (turn/slide/hinge/free), `T.layer`/`T.stack`, parts `T.prism`/`round`/`lathe`/`ball`/`tube`/`fixed`/`plane`/`billboard`/`split`, `T.build(...)`, scene fields for audit. `details`: `seams`, `ribs`, `bolts`, `dots`, `rings`, `rules`, `bevel`; materials `gold`, `chrome`, `steel`, `gunmetal`, `rubber`, `brass`, `copper`. `separate`/`gjk` → `{ n, d, margin }`.
- `TURN.mount(stage, data, {...})` controller (`set`, `render`, `pose`, `cover`, `order`, …; `window.__isoTurn`); `TURN.cover`/`poseUniforms`/`anchor`/`floorOf`/rotation helpers/material CSS; pipeline pieces for tools.
- Orbit audit: `orbitOrExit(T, R, P, options)` under `--audit` (exit 1 on failure; `passed`/`partial`/`quick` endings), `orbitReport`, `orbitFailures`, `posed`, `eventsOf`.

## Detail Files
- `references/kit-lathe.md` — full section 10. Open with `muse.read` for a turned part, banded body, or round-surface lines/dots.
- `references/kit-tube.md` — full section 11. Open with `muse.read` when routing a pipe, tube or cable.
- `references/kit-audit.md` — full section 12. Open with `muse.read` when recording shapes or reading an audit failure.
- `references/kit-gl-tools-turn.md` — full sections 13-15. Open with `muse.read` for a shader, a verification script, or a 3D figure.
