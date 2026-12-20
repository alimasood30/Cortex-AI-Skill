# Verify

Look at the figure as a demanding reviewer would, before anyone else does. Rendering is cheap; guessing is expensive.

## Capture
`scripts/capture.mjs` starts its own headless Chrome (set `CHROME_PATH` if it can't find one), loads a file or URL, and clips to `.iso-plate` by default. It also prints the readout, any console errors or exceptions, and whether the page scrolls sideways.

```sh
node scripts/capture.mjs page.html --out shots/desk.png                         # desktop 1440, dpr 2
node scripts/capture.mjs page.html --out shots/phone.png --width 390            # phone
node scripts/capture.mjs page.html --out shots/tour.png --times 1200,2400,3600  # motion: extra shots over time
node scripts/capture.mjs page.html --out shots/hover.png --hover 0.7,0.5        # pointer at 70% across; --key ArrowRight,ArrowRight likewise
node scripts/capture.mjs page.html --out shots/joint.png --zoom 200,80,220,170  # close-up at 4x, in card px
node scripts/capture.mjs page.html --out shots/still.png --reduced              # reduced motion
node scripts/capture.mjs http://localhost:3000/docs --select "figure:nth-of-type(3) .iso-plate"   # one figure on a dev-server page
```
`--select` takes any CSS selector. `--times` delays count from the first shot (`1200,2400,3600` ≈ 1.2, 2.4, 3.6 s after it; a capture takes 60–200 ms, so closer delays run late), saved as `name-<ms>.png`. `--key` sends `drive.mjs` key codes (`Digit7`, `Period`; a comma is `Comma`). Other options: `--height` (1000), `--scale` (2), `--wait` (2500), `--zoom-scale` (4), `--theme dark|light`. Read every PNG you make.

Both scripts start Chrome with WebGL on (`--enable-unsafe-swiftshader --ignore-gpu-blocklist`), so shaders show in stills too. Use `drive.mjs` for anything timed or slowed.

## Drive
`scripts/drive.mjs` runs a scripted session in headless Chrome with WebGL on: sequences (hover, click, type, wait for a phase), slowed contact sheets that catch pops, the no-WebGL fallback. It prints the readout after each shot, then console errors and exceptions.

```sh
node scripts/drive.mjs page.html '[["wait",1500],["move",".rt-stage",0.7,0.4],["wait",600],["shot","shots/hover.png"]]'
node scripts/drive.mjs page.html --actions steps.json --height 1300
node scripts/drive.mjs page-light.html --actions steps.json --reduced   # --width 390 for phone
node scripts/drive.mjs page.html --actions steps.json --no-webgl
node scripts/drive.mjs page-light.html --actions steps.json --preload slow.js
```
Options: `--width` (1440), `--height` (1100), `--scale` (1), `--reduced`, `--theme dark|light`, `--no-webgl` (WebGL contexts return `null`: the SVG fallback), `--preload file.js` (runs before the page's scripts: hooks, stubs, `window.__driveSpeed=0.04`), `--actions file.json`. Selectors default to the first `.iso-plate`; fractions run 0..1 across it. Actions: `scroll`, `wait`, `move`, `click`, `drag`, `key`, `slow`, `until`, `eval`, `shot`, `sheet`, `turn`, `orbit`, `lines` — full table in `verify-drive.md`.

`--theme` (in both scripts) only emulates `prefers-color-scheme`. Kit pages choose their theme when they are built (`data-theme` on `<body>`) and ignore that media query, so to check the light theme, build with `--light` and drive the `-light.html` file.

Traps that bite often (the full table and traps are in `verify-drive.md`):
- **Wait for a phase, don't guess:** `["until", "document.querySelector('[data-readout]').textContent.includes('main stage')", 8000]`.
- **Slow mode doesn't slow timers.** `["slow", 0.05]` slows `requestAnimationFrame` and `performance.now` 20×, but `setTimeout` runs on the wall clock, so an idle tour's resume timer can restart the tour mid-sheet. Stop the tour and wait for rest before every slowed sheet; a sheet labelled "opening" that starts from an opened tour films a close.
- **Sheet spacing is `every` plus capture time** (60–200 ms); slow the page for faster transitions, and `--preload` `window.__driveSpeed=0.04` for an event that starts on load.
- **Drag with the `drag` action:** real input (pointer id 1), so `setPointerCapture` works; a dispatched `PointerEvent` throws. Top-level variables in `<script type="module">` aren't visible to `eval` — read the DOM, hook frames with `--preload`, and put long `eval`/`until` strings in `--actions steps.json`.

## Line ends
The audit sees recorded shapes, never line markup, so it can't see a seam, rule, rib or tick that stops in the middle of a face. `scripts/lines.mjs` checks the drawing itself, in headless Chrome:

```sh
node scripts/lines.mjs page.html --out shots/lines.png
node scripts/lines.mjs page-light.html --out shots/lines-light.png --reduced
node scripts/drive.mjs page.html '[["key"," "],["wait",2000],["lines","shots/lines-apart.png"]]'
```
```
line ends: 3 of 1148 ends on 295 lines float
  iso-line faint in it k -0.080  end  7.25 px from anything   at card 507.4,407.2   length 75.7   d M392.1 381.7L507.4 407.2…
```
Every open subpath of every `.iso-line` in the card (seams, grooves, ribs from `fadedSvg`, rule lines, ticks, needles, pointers, wires) must end within 1 viewBox px of another stroke, a dot or an outline, or under a fill painted after it. A short straight mark (up to 7 px: a tick) needs one end rooted within 2 px; both ends floating fails. The kit's own outlines, creases, bevels and tube edges aren't checked, and neither are ends that a `fadeLineSvg` ramp fades out. `lineSvg(d, { free: true })` (or `"start"`, `"end"`) marks an end that is meant to stop: rule lines that stand for printed text, a needle's tail, a pointer's tip. Use it for nothing else. It prints each floating end in card px, ready for `capture.mjs --zoom`, with the start of its `d` so you can find it in the build; `--out` rings them on a 2× shot of the card. Run it on both themes and in every pose the figure rests in, and fix every line until it prints 0.

Fixes by symptom are in `verify-faults.md`, "Line-end fixes" (seam inset from corners, stiffener inset at both ends, ribs short of seams, floating ticks, vent lines, a line stopping past a part, label rule lines).

## Audit
Screenshots catch what you think to look at; a cable through a duct is invisible at 1× and obvious at 4×. With pipes, cables or round parts, wire `kit/audit.mjs` into the build (`kit.md`, section 12): helpers put into one `A.recorder(P, { order, spring })`, then `A.settle(R, P)` and `A.auditOrExit(R, P)`, and run:

```sh
node examples/raptor-engine/build.mjs --audit
```

It prints one line per check (clearance, terminals, loose ends, folds, support, depth order, self-overlap, wobble, saddles, stand-in shapes, crowding), then `audit passed`, or `audit failed: n problems`, non-zero exit. Every line counts, mid-flight and `items with no shape` included, except the read-only `in passing` and `free ends apart`. Depth and pass-through run on replayed frames — springs opening and closing to settle, reversals 8 ms either side of each stagger boundary, prefix states — not sampled poses. Example output, frame sets, and each line's fix: `verify-audit.md`.

A zero audit is necessary, not sufficient: it can't see a seam, a staircase or a texture that stops, and it only checks what you recorded. A stand-in shape that silences it is a bug, which is why it fails one. Run the line check, then look.

## Orbit (3D figures)
A figure with turning groups (`references/3d.md`) adds the orbit audit and the browser checks, on the light page and the dark page. Commands, options, tolerances and every line's fix are in `3d-verify.md`; the shape of it:

```sh
node build.mjs --light --audit > audit.txt 2>&1 &   # full run, background: ends "turn audit passed"
node build.mjs --light --audit --quick              # ≈ 10× fewer states while iterating
node build.mjs --light --verify                     # window.__isoVerify page for --order
node ../../scripts/turn-check.mjs page-verify-light.html --order --step 1
node ../../scripts/turn-check.mjs page-light.html --pops --no-webgl --step 1 --out shots/pops
node ../../scripts/turn-check.mjs page-light.html --lines
node ../../scripts/turn-check.mjs page-light.html --perf --width 390 --throttle 4
node ../../scripts/drive.mjs page-light.html '[["orbit", "shots/orbit.png", 0, 345, 15]]'
```
**Time.** A 28-part figure took 85 s quick, 17 minutes full (past a 10-minute shell timeout): run full in the background. Quick undersamples (`continuity` 100 halving candidates vs 800), so it guides; only full `turn audit passed` counts, `--only=…` ends `partial`. Hinges/clips: `--order --states clip.json` (`--step` = first group only), `--pops --states tilt-path.json` (one hinge, continuous 0.02°). Also `turn-check.mjs build.mjs --fidelity`, `--perf --width 1440`.

**States and lines.** Each turn group is swept at 0.3° (order) and 0.05° (continuity), plus 2000 random states, every order-change event ± 0.001°, and clips frame by frame; free and hinge groups are proved only on given states, so give every clip at several turn angles. Lines: `separation`, `unseparated`, `cycles`, `forced`, `swaps`, `layers`, `rigid`, `swept`, `posed`, `folds`, `self`, `crowding`, `endon`, `coverage`, `depth`, `continuity` (fixes in `3d-verify.md`; a planted fault fails each).

**Browser checks** (control first; a control that doesn't fail means the check is broken): `--order` 0 live pairs with 4+ interior pixels; `--pops` 0 surviving regions, 0 cores of 6+ px (read the 1–5 px cores); `--lines` 0 floating ends at 24 angles; `--perf` the `3d.md` section 15 budgets at 1440 and 390 × 4.

**Orbit sheets.** 0–345° at 15°, then 0.1° steps across the three largest order changes (listed under "order changes"), then every clip slowed (`["slow", 0.05]`). Read for spider angles, parts vanishing behind others, and lines ending on another part's outline.

### Checklist for 3D figures
- [ ] `turn audit passed` with the full state set (not `--quick`, not `--only`), clips included.
- [ ] `turn-check` order, pops and lines at 0, fidelity passed, every control failing as designed; `--order` on `--states` for every hinge and clip, `--pops` on a 0.02° path for every hinge (`3d.md`, section 14).
- [ ] Orbit sheets read at 15°; 8× crops of every knuckle, crossing and texture end at 8 angles, light and dark.
- [ ] Materials read as metal on the light page (highlight bands move with the turn, no pop at a tone crossfade); group-anchored shaders follow at 0.1° steps, world effects don't turn, ink stops at occluding strokes (8× crop at a cover mask).
- [ ] Budgets measured at 1440 and 390 × 4, with the half-rate lever if a dense figure needs it.

## Close-ups
The owner found the Raptor's faults on a close-up of the light theme: cables over the main duct, a stepped bell, bolt rows that stopped dead. Shoot that close-up yourself, everywhere, before anyone else does.

1. **Build both themes** (`node build.mjs`, `--light`) and list the junctions: flanges, tees, elbows, ball joints, clamps, valves, bellows, bands, saddle pads, crossings, curved bodies, `bandsOf` joints, texture ends; on flat parts, box-face seams (both corners?), tick rows (ruler strip?), rib ends, hose joints and ferrules, sliding rods (rest/mid/full stroke), text and shader windows.
2. **Shoot each area at 4× in both themes, assembled:** `capture.mjs page.html --out shots/joint-dark.png --zoom 200,80,220,170`, then the same on `page-light.html` (`--zoom` is card px, scaled by `--zoom-scale`, 4).
3. **And apart**, if it comes apart: drive it there, wait for rest, shoot at scale 4. The Raptor toggles on Space and its readout starts `apart ·` only once every spring has arrived:
   ```json
   [["key", " "], ["until", "document.querySelector('[data-readout]').textContent.startsWith('apart')"], ["wait", 400],
    ["shot", "shots/apart-joint.png", null, 4, [200, 80, 220, 170]]]
   ```
   via `drive.mjs page.html --actions apart.json`, then again on `page-light.html`.
4. **Look at each PNG, in this order:** line through/into something; crossing in wrong order; bend/end/clamp on an outline; flange off/sunk; tone stepping, scallops, pale wedge; band on a straight cut; rows stopping mid-surface; hairline at a chunk joint; seam notching or stopping short; short mark touching nothing; hose texture hard-sided/restarting; rod outline breaking; text crossing its window; shader past a rim. Compare with last round.
5. **Shaders:** the same regions during the effect, plus sheets slowed with `["slow", 0.05]` (`webgl.md`, section 9).

**Detail pass.** Last, sweep at 4× in a grid of crops (subject and mechanism for a Figure, whole drawing for a Hero/Epic; `SKILL.md` step 1) for any face or corner with nothing true on it. Add real parts (screws, seams, bevels, label plates, scales, brackets), never decoration.

## Light-theme shaders
Light is the shipping theme, and on paper a glow is ink. Every light conversion so far failed review first on something one frame doesn't show: ink rising while the light fell, a pale flash, a salmon stage, a fringe beside a stroke. Measure the ink as well as looking (`webgl.md`, section 8; hook and measurements in full in `verify-light-shaders.md`).

- **Ink per frame** follows the physical quantity monotonically (up as light comes in, down as it goes; no hump, no dip). Log per region that matters (cavity, core, fallback-only area), slowed, across first light, phase changes, fade-out.
- **Colour along the ramp:** dull red → orange → yellow → near-white, rim cooler than centre, no salmon or grey stage; probe centre and rim at several temperatures.
- **Cross-sections:** one row of ink across a flame, jet or stream peaks on the axis and falls to translucent edges; an edge-heavy profile is a hollow, outlined flame.
- **Strokes at 8–16×:** crop where ink meets a stroke (cut faces, rims, mouths, creases, canvas edges) in light: no pale gap, no ink over the line, no cleared stroke.
- **Both paths, and nested:** dark matches its baseline (every light change gated on `uLight`); render a dark plate on a light page and a light plate alone, with and without WebGL — a `:not([data-theme="dark"])` rule can reach into a dark plate.

## The review checklist
**It is an object**
- [ ] At a glance, one real, well-made thing you can name; its mechanism maps to the concept in one sentence; not a stack of abstract plates, not one plain slab.

**Parts and volume**
- [ ] 30–60 solids inline; a hero with more real parts can go far past (Raptor ≈270). Every part rests on another and has a job.
- [ ] Sides shaded, tops lighter; bevels on main slabs; halo under base and lifted parts. Small details belong to parts: plate-corner screws, grooves, rulers, knurls, label plates.

**Lines**
- [ ] At 4×, every line ends on a face, another line or a terminal dot. Nothing stops in the air.
- [ ] No leader lines, balloons, dimension arrows or floating labels; at most one engraved label.
- [ ] Painter's order is right everywhere: nothing behind shows through, springs and frames are split.
- [ ] **Audit zero.** With pipes, cables or round parts, `node build.mjs --audit` ends `audit passed`, assembled, apart and in every replayed explode frame. No interlock hidden with a key bias; every excused pair (`allow`, `crowd`) looked at at 8×.
- [ ] No pipe or cable through another pipe, cable or solid; crossings in depth order, nearer line on top, on straights, well apart in depth.
- [ ] No line across the subject's face where it could run beside the structure; no bend pinching to a V; no bend, end or clamp on another line's outline, assembled or apart.
- [ ] Every flange sits on its port (saddle pad if curved); every collar, clamp, band, bellows and valve gaps the pipe it wraps, valves and bellows on straights; no route doubles back on screen; every end, apart too, ends on a flange, coupling, connector or terminal dot.
- [ ] **Junction close-ups.** Every junction area shot at 4× in both themes, assembled and apart (see "Close-ups"), and each PNG read.
- [ ] **No staircase.** Curved surfaces smooth-shaded at 4×: no stepped tone, scallops, pale wedge, band ending on a straight cut, or kink at a band joint; waisted bodies follow their true outline; seams meet the outline without a nick.
- [ ] **Line ends zero.** `node scripts/lines.mjs` prints `line ends: 0` on both themes and in every resting pose; every `free` end is a rule line standing for text, a needle tail or a pointer tip.
- [ ] **Shapes are true.** No stand-in shapes: what is recorded is what is drawn, including rods that slide.
- [ ] **No abrupt texture ends.** Rows of ribs, bolt dots, rule lines or grooves end on a real edge or fade out, never stop at full strength mid-surface. Box seams wrap corners, rib rows end on seams, ticks sit on a ruler strip, hose texture follows its cross-section through chunk joints, pipe stripes run onto end caps with no hairline at joints (volute included).

**Tone and colour**
- [ ] Base `lo`, structure `mid`, subject `hi`, exactly one `lit` accent; monochrome unless colour is the subject.

**Card and words**
- [ ] `Fig n` / title / hint / readout in the corners; legend keys and caption under the card.
- [ ] Every number is true, from the model, and the readout's words and numbers come from the same instant (a phase word beside a lagging gauge reads `relief 85 bar` before the valve cracked).
- [ ] Displayed text fits its window at its widest string, clipped to it.

**Motion and access**
- [ ] Eased, calm, no snapping; idle tour; pauses on interaction; stops offscreen; still under `--reduced`; no console errors (React key warnings included).
- [ ] Keyboard works, focus ring shows, `aria-valuetext` reads the state in words.

**Shaders (if the figure has one; `references/webgl.md`)**
- [ ] A slowed contact sheet (`["slow", 0.05]`, or `--preload` `window.__driveSpeed=0.04` if it starts on load) across every transition: no colour switch, one-frame flash or cut-out; brightness never rises in a fade-out.
- [ ] 2× and 4× crops where the effect meets the SVG: no seams, hard edges, banding, dark collars or double lines; things on a plane register with that plane's lines.
- [ ] The canvas's outer rows and columns read alpha 0 in every phase.
- [ ] Without WebGL (`--no-webgl`) the SVG alone reads; reduced motion gives one still, representative frame; the loop stops idle and offscreen.
- [ ] **Light theme** (above): glows through saturation (saturated body, pale core, coloured rim), never dark/brown ink; lit surfaces tinted, cavity a darker ground; blackbody order, no salmon; smoke/steam light grey; no halos in empty air; ink monotonic, stops at strokes' inner edge at 8–16×; fallback same inks/ground, no dip on handover; dark unchanged, dark plate on light page works.

**Composition**
- [ ] Centred, filling about 55–65% of the card; it doesn't touch the corner labels.
- [ ] Readable at 390 px, no sideways scroll, part selected and during a burn, not only at rest; longest readout clear of the controls.

## Common faults and fixes
Look a fault up in `verify-faults.md` (paint order, shader and light-ink faults, pipes, curved bodies, texture ends, seams, rods, digits, line-end fixes).

## Detail Files
- `~/workspace/custom-skills/anatomy-isometric/references/verify-drive.md` — full `drive.mjs` action table and traps; open with `muse.read` to script a session or debug a shot.
- `~/workspace/custom-skills/anatomy-isometric/references/verify-audit.md` — audit output, frame sets, every line's meaning and fix; open with `muse.read` when `--audit` fails.
- `~/workspace/custom-skills/anatomy-isometric/references/verify-light-shaders.md` — ink-per-frame hook and measurements; open with `muse.read` for a light-page shader.
- `~/workspace/custom-skills/anatomy-isometric/references/verify-faults.md` — common faults and line-end fixes; open with `muse.read` when you see a fault.
- `~/workspace/custom-skills/anatomy-isometric/references/3d-verify.md` — orbit audit, browser checks, performance in full; open with `muse.read` for a turning figure.
