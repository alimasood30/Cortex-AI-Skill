# WebGL light-theme detail

Detail for `webgl.md` section 8: ink kinds and finish (8.1), ink-growth cases (8.2), grounds and token sets (8.3), recipes by phenomenon (8.4), SVG/fallback (8.5), ink meeting a line (8.6), and the reviewers' fault table (8.7). Open before designing any light-theme glow, hot body, spark, flame, steam, plasma or Cherenkov ink, converting a dark figure, or when a light figure shows a symptom in the fault table.

### 8.1 Ink kinds and finish

Emission inks: plasma cutter `bodyInk`, forge `barInk`, tokamak `glowInk`. Surface-light inks: foundry `castInk`/`tintInk`, tokamak `tintInk` (alpha cap .5), plasma cutter `tintInk` (.75–.8). Haze inks: plasma cutter `hazeInk`, tokamak `gasInk`, forge steam. Sparks: foundry and forge `sparks`, on top. The plasma cutter stacks them `over(arcCore, over(bodyInk(body), over(arc, over(fumeInk, over(steamInk, tintInk(tint))))))`. Dither examples: glass furnace `paperOut`, foundry `dithered`.

### 8.2 Ink grows with light

On paper more light means more ink, and careless formulas add ink as light falls. **Fade the finished ink once**: scaling premultiplied ink by `u` is an exact monotonic crossfade from bare paper (reactor `ink*=uFirst`; glass furnace `paperOut(overInk(gas, ink)*uLit)`). Fading terms before inking (the glory hole, `*uLit` in `holeOf`, the port bore and the ball) brought the pale core before its body, then darkened the ground — first light went pale, then dark. Build inks from unfaded tones (`litOf()` returns 1 in light) and fade only the result; likewise the ripple paper is drawn from the first frame at unlit grey (`off`) mixed toward lit ink by `uLight`, the plain-water fill hidden whenever WebGL runs, so first light only brightens — and for an emitter on paper, its ink only grows, never pale first or dipping dark.

**Fade a glow by energy and alpha together.** Alpha-only leaves a pale core milky grey (tokamak contact band); energy-only runs the ramp backwards. The tokamak scales energy to a floor and alpha the rest: `hot+=glowInk(c*level*(.3+.7*hold))*hold*(1.-hot.a)`, staying pink-mauve. **Take hue at steady brightness:** as energy falls the tonemap reddens hue while alpha holds near cap, and the afterburner's cavity got 55% heavier as the flame went out. Divide burn by local lit strength before hue (`burn/lit`, `lit = la.x·glowOf(la.y)/LIT_GLOW`), blend hues by energy share, tie alpha to energy (`cap·(1 − exp(−1.6·e/cap))`), and at low cover warm toward `EMBER` scaling alpha by `inkOf(hue)/inkOf(ember)`; the window's ink then fell monotonically 1894 → 155 on the cut. **Hand-offs are plain premultiplied mixes** (`mix(blue, warm, lift)`); a `max(alpha)` cover doubled the dry jet's ink, and each copy must be gated from the other's terms (the dry shock disc leaked into the warm copy as a cream patch). **Multiplying envelopes can rise during a fade:** freeze first-light growth while the effect falls (the tokamak brightened when Home was pressed in its first half second). The SVG-fallback handover is exact, or the scene dips (8.5).

### 8.3 A ground for the light

A glow on white with nothing around it reads as a stain. Cavities in the SVG take a darker token set — a group class redefining kit tokens (afterburner `.ab-inside` paper `#4a453f`, shades `#3c3833`–`#544e47`, lines `#5e5952`–`#9b958b`; tokamak `.tk-cavity` `#66646e`–`#8b8992`; foundry sooted bore tones (`--fd-bore-*-sooted`, a `color-mix` of `--anatomy-shade-0` with `--fd-soot-ink: #2f2a25`); glory hole `--gf-void`/`--gf-bore`; reactor water-column gradient (`--rx-water-top`, `-mid`, `-deep`, `#edf2f4` to `#c9d7e0`)), set to `inherit` in dark, all four shade tones kept so the inside has form. The ground takes the light's tint live: tokens `color-mix` toward the hue by a loop-written variable (`--ab-flame` 30% on faces, 55% on lines/back plates; `--tk-cold-mix`), so the SVG ground warms even without WebGL. Where the shader paints an opaque cavity its ground must equal the SVG's: read the token, don't retype it — the foundry adds a probe path, sets its fill to each `var(--fd-…)`, reads `getComputedStyle(probe).fill` and passes it as a `fixed` uniform (`paintOf` in its `mount.ts`); the glory hole's `holeOf = overInk(emberInk(t,1.), vec4(SOOT,1.))`.

Light around the source is a tint with a long tail: the tokamak vessel read grey until a wash `skin*(.14*exp(-gap/(.22*U))+.17*exp(-gap/(.9*U)))` tinted its walls magenta (column `#6e6c76` off, `#786778` at .17; .1 still grey). **No bloom in empty air in light** — a halo round a stream or sheet is a smudge (foundry stream and notch glows); keep the limb rim inside the body and tint on surfaces reached. **Light only lands where the source can see**, with the true occluder: the reactor's seal test needed the tank lip's true top (`RIMZ`), not the deck, and the plasma cutter's `bayLight` lights each slat bay by its share of the jet column so light crossfades as the jet moves.

### 8.4 Recipes by phenomenon
Hot bodies run dull red → orange → yellow → near-white, in that order and no other. Keep one stop table in the model, compile it to GLSL and use the same table for the fallback: the foundry's `INK_STOPS` (`inkRampGlsl`, and `glowInk` for the SVG), the forge's `STEEL_INK` (`steelInk`, `steelInkOf`).
- **Molten metal, forged steel, billets, kerfs.**
  - Index the table by brightness temperature, so a dim far wall and a bright pour read from the same table. The foundry's `brightOf` inverts Wien from the green channel.
  - The forge's stops: 560 °C `(.45,.09,.05)`, 680 `(.56,.07,.04)`, 780 `(.78,.10,.03)`, 950 `(.95,.38,.06)`, 1150 `(1,.78,.12)`, 1260 `(1,.93,.78)`.
  - Alpha opens at visible glow: `steelGlows` over 560–820 °C, or the foundry's `INK_FROM`/`INK_FULL` over 470–590 °C, crossfading from the metal's own ground tone.
  - The rim is cooler and darker (`steelInk(t − 140)`, the foundry's 150 K limb drop). A cream core appears only in the hottest centre (`steelPale` over 1050–1280 °C, at .8).
  - A dark skin sits under the glow and grows as the metal cools: the forge's `barInk` runs from oxide `(.28,.29,.32)` to skin `(.24,.22,.23)` with cover up to .86.
  - Reviewers' words for the foundry stream: "a cream core with an orange skin".
- **Glass gathers.**
  - Alpha is a luminance gate: `GLOW_SEEN` .008–.028, about 600–710 °C.
  - The colour is `pow(hue, mix(1.6,.8,warm))*mix(.62,1.,warm)`, which runs deep cherry → red → orange.
  - The pale core (`CORE_PALE (1,.88,.62)`) sits where the pixel's own emission is brightest (`cored`, luminance .14–.24), not at a fixed radius.
  - The cool skin (`SKIN_COOL (.3,.11,.07)`) only recedes.
  - The first version had a salmon stage. A red mixed toward white is salmon, and no temperature looks like that: go through orange and yellow before anything turns pale.
- **Sparks.**
  - A saturated head and a darker, cooler tail. The plasma cutter's `tailCooling` sets the tail at 0.62 of the head's temperature; the forge's tail ink is `(.42,.07,.02)`, alpha .75 capped at .8. Only the youngest third of a spark gets a pale core (`u < .35`).
  - Keep the streak at least about 1.25 device px wide (`max(.35+.6px, 1.25px)`), or diagonal streaks bead at 10–24×.
  - On white a spark is ink, so over a hotter emitter it must vanish. The foundry multiplies spark ink by `1 − cover·smoothstep(sparkT−60, sparkT+60, tb)`, against both the metal and the glowing bore.
  - A spark that passes behind a jet fades by depth: `cover*smoothstep(-.4,.4,tJet-tS)`.
- **Flame and exhaust.**
  - A saturated orange-yellow body with translucent edges, weighted toward the axis in light: `mix(1.,1.3-.6*smoothstep(0.,rf,r),uLight)`.
  - Cut the limb mantle (`mix(.8,.3,uLight)`). The limb shell that gives a dark plume its edge (section 4) draws an outline on paper and leaves the flame hollow.
  - Keep raggedness to the outer part, widen the hot axis, and put the pale core at the nozzle, fading out over .4–.9 of the length.
  - Check a cross-section. The afterburner's final flame reads `0 2 13 33 31 49 78 72 78 52 40 32 8` in ink from edge to edge.
  - The dry jet is a faint blue column. Shock diamonds are pale cream discs (`CREAM (1,.95,.86)`) with a warm rim and a soft edge (about .65 of the disc radius). Pushed stronger, a second diamond read as a knob or a washer, so it stays a faint lens.
- **Smoke and steam.**
  - Light grey, never with a dark glow ink laid over it. Edge `(.84,.87,.90)`, crown `(.97,.975,.98)`, and the underside `(.72,.76,.81)` by the cloud's own self-shadow; alpha `1 − exp(−density·k)`.
  - Near a hot source, warm the cloud toward pale amber (`mix(steelInk(T), CREAM, .5)`). The forge first laid glow ink over the cloud, and reviewers saw a salmon blob.
  - A quench puff is a `burst` that leaves the tub: it climbs from 4 to about 40 units above the water, slowing as it goes (`PUFF` in the forge's `shader.ts`), clears the rim within about 0.15 s, widens from 7 to 13, thins as it grows, and shares the column's height window, so it never cuts off.
- **Plasma (tokamak).**
  - Saturated magenta-violet: `inkBody(chroma)=pow(chroma,vec3(1.8))*vec3(.93,.86,.97)`.
  - Above m .55 the core goes pale, toward white with 8% of the chroma kept.
  - Alpha: `.97*smoothstep(.02,.42,m)*(1.-exp(-2.6*(m+2.*m*m)))`.
  - Breakdown gas is a violet haze, `(.52,.44,1)` to `(.74,.68,1)`, alpha at most .64. Seen through the cutaway, the vessel's interior uses the cavity token set.
- **Cherenkov (reactor).**
  - Vivid cyan-blue in a blue-tinted water column: the paper ramp in 8.1, over the SVG water gradient, with the hot end floored by `WASH` so the core covers the fuel lines behind it.
  - Compress the pulse above critical (`1.+.75*log(level)`), so a 1.5 GW pulse brightens the pool without flooding the card.
  - The glow on the hall wall uses a separate, weaker ink (`HALL_INK` .35).
- **Plasma arc (plasma cutter).**
  - A violet arc `vec3(.6,.34,1.)` with a pale core `vec3(.96,.95,1.)`.
  - Warm tint ink on the plate and water: `mix(vec3(1.,.5,.08),vec3(1.,.68,.3),…)`, alpha `.75*(1.-exp(-3.2*sqrt(m)))`.

### 8.5 The SVG and the fallback in light

Read the theme once: chosen at build (`pageHtml({ theme })`, `data-theme` on the React wrapper; on the isometrics site the figure returns `theme` and `LivePlate` wraps a dark plate in `.iso[data-theme="dark"]`), read live from the nearest `[data-theme]` (`root.closest("[data-theme]")?.getAttribute("data-theme") !== "dark"`), passed as `fixed` `uLight`. Gate every light-only change on `uLight` (`mix(dark, light, uLight)` or a branch on the uniform) so dark output is unchanged; keep dark working if cheap. No colour literals: hard-coded dark CSS becomes tokens with dark overrides (`.x { --x: light }`, `.iso[data-theme="dark"] .x { --x: dark }`); shader constants matching a token come from a probe (8.3). Nested themes trap: `.iso:not([data-theme="dark"]) .x` also matches through the light page around a dark plate (the reactor's dark fallback multiplied into black) — put the dark rule after the light one at equal specificity, or key on the plate (forge `.iso-plate[data-plate="light"]`).

Fallback blending: multiply saturated tints (darken, lines stay visible), normal-blend pale cores (multiply can't lighten; reactor core radial gradient `#fff` at .85 to `#dcefff` at .3). Fallback colours come from the shader's ramp (foundry `glowLightCss`; glass furnace `gatherInk` mirrors the shader exactly); opacity on a pale token fades to grey, so use saturated hues (tokamak `--anatomy-lit: #e0409c`, `--anatomy-hi: #f27ec0`). Shape changes crossfade: the tokamak's no-WebGL ring is 11 precomputed rings (`LIMITED_RINGS`), neighbours crossfaded with weights summing to 1 on the shader's eased radius (6 rings doubled mid-fade). Nothing with gaps goes under translucent ink: the forge's stroked heat band printed grey streaks through 14% transparency; it is now a face filled with the heat gradient. The handover is exact: canvas ink rises by `u` while fallback opacity is `(1 − u)/(1 − u·α)`, α the canvas alpha where it matters (glass furnace `--gf-gather-fade`); a linear `1 − u` makes mid-fade paler than either end. Other fallbacks stay full until the shader is nearly in (`clamp(0, calc(var(--gf-fallback, 1) * 12), 1)`). Every body the shader draws has a fallback (the foundry's tap stream, once missing without WebGL, is an SVG outline rebuilt each frame from the shader's history).

### 8.6 Where the ink meets a line

The canvas lies over the back SVG's 0.6 px strokes; in light a misregistered edge shows as a pale gap or coloured line over the stroke. Stop ink at the stroke's inner edge, half the line weight in — 0.3 vb for 0.6 px lines; measure the computed stroke width (a reviewer guessed 1.1). Reactor `cutFade=smoothstep(-SEAM-.5*px,-SEAM+.5*px,gap)`, `SEAM=.3`; forge `strokeMeet`; pad tints by the same half stroke (foundry `ringLight`) so they never paint over the line or leave a pale band. Don't clear ink where nothing is stroked: the forge's veil cleared at an unstroked crease and white seams showed — draw the crease in ink, ×0.72, at least 0.8 canvas px wide (sharper came out dotted). Supersample where neighbouring rays disagree: the reactor traces four sub-pixel rays and takes 16 samples when hit, depth, kind, normal or cut share differ (`apart`); at dpr 1 a canvas pixel is about a stroke wide, so one pixel of softness remains. A body entering from out of frame may fade in screen space: the foundry stream fades over 11 vb starting 10.5 device px below the canvas top, edge still 0, reading as coming from above.

### 8.7 What the reviewers saw, and the fix

| You see in light | Cause | Fix |
|---|---|---|
| A red-brown "ink smoke" plume | Hue × a dark multiplier, alpha set to brightness | A paper ramp: saturated body, pale core, alpha floor (8.1) |
| A flame drawn as an outline, hollow inside | The dark limb mantle | Weight the body toward the axis, cut the mantle (8.4) |
| First light goes pale, then dark | Terms faded one by one before inking | Fade the finished premultiplied ink once (8.2) |
| A glow fades out through milky grey | Alpha-only fade of a pale ink | Dim energy and alpha together (8.2) |
| A cavity gets darker as the fire goes out | Tonemap reddens the hue while alpha holds | Hue at steady brightness, alpha from energy, ember match (8.2) |
| A salmon stage as glass or steel cools | Red mixed toward white | A blackbody-ordered ramp, pale only past yellow, core where emission peaks (8.4) |
| Sparks look like dirt on the metal | Dark ink over a hotter emitter | Drown sparks over hotter bodies; saturated head, darker tail (8.4) |
| Spark streaks beaded at zoom | Tails too thin | At least about 1.25 px wide; thin the tail less (8.4) |
| A spark shows through the jet | No depth test against the jet | Fade it by depth behind the jet (8.4) |
| A halo stains the paper around a stream | Dark-theme bloom in empty air | No halos in air in light (8.3) |
| A salmon blob in the steam | Glow ink laid over the cloud | Tint the cloud toward pale amber (8.4) |
| The vessel reads grey with the plasma on | Tint falls off too fast | A long-range wash term (8.3) |
| A pale fringe or white seam along an edge | Ink stops short of the stroke, or clears an unstroked crease | End the ink at the stroke's inner edge; draw the crease in ink (8.6) |
| A cream patch in the jet | One copy picks up another copy's term | Gate each copy (8.2) |
| The dark plate's fallback is invisible | A `:not([data-theme="dark"])` rule matched through the light page | Order the dark rule last, or key on the plate (8.5) |
| A grey, washed-out fallback glow | Opacity on a pale token | Saturated tokens; multiply tints, normal pale cores (8.5) |
| Grey streaks through a hot face | SVG strokes with gaps under a translucent ink | Fill the face (8.5) |
| Light on a face the source can't see | A surface light without the true occluder | Use the same geometry the SVG draws (8.3) |
