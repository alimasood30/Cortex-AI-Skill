# WebGL inside the drawing

Putting a shader effect (fire, water, light, glow) inside an isometric figure so it reads as part of the same object, through the same camera. Shipped examples: `examples/raptor-engine/` (plume, shock, splash, steam) and `examples/ripple-tank/` (caustics, shadows, rippled water) — read their `live.js` beside this page.

The user loved the first shader figure but noticed the colour changed instantly between phases, as if the effect had been cut. So the bar is: **nothing pops, nothing is cut, and everything sits in the drawing's perspective.** Every rule below came from a bug that broke that bar.

## 1. When a shader earns its place

Use one for things lines can't draw: emitted light and glow, fire and exhaust, water surfaces, caustics, soft shadows from a real lamp, smoke and steam — continuous fields that are the subject or what the subject does.

Don't use one for solids (parts, edges, ticks, screws stay SVG from the kit; the shader never draws a part SVG could draw), for decoration (shimmer, background gradients, bloom on every edge — if deleting it leaves the explanation intact, delete it), or for something SVG already shows well (a glowing LED is a `lit` dot).

The SVG must read on its own: the Raptor without WebGL still shows the engine (rim light, CSS deck glow); the ripple tank draws SVG crests/nodal lines (`patternOf`), clipped to the tank shadow's outline, hidden by `.rt-stage[data-gl] .rt-fallback { display: none }` once WebGL runs.

## 2. The layer stack

A shader can't be depth-tested against SVG, so order layers: back SVG (what the effect covers; `k.figureSvg`, label), canvas (the effect), front SVG (what covers it; `aria-hidden`) — one `position: relative` stage, same viewBox. For every part ask: **covered by the effect, or covering it?** If both: **split the art** into pieces per layer/slot (ripple motor cable: three `tubePieces` groups); **model it in the shader** as an occluder if a simple shape (Raptor columns are opaque boxes, air integrals start at `max(tGround, tColumn)`; deluge ring is a torus in `groundHit`, lit inside, dark outside); or **split the effect** onto a second canvas above the front SVG, an analytic proxy routing each sample once (weights `1 − f` / `f`, proxy generous so no seam). Full Raptor and ripple-tank stacks are in `webgl-examples.md`.

```css
.fx-stage { position: relative; touch-action: pan-y; }
.fx-stage > svg, .fx-stage > canvas { display: block; width: 100%; height: auto; }
.fx-stage > .fx-layer { position: absolute; inset: 0; height: 100% !important; pointer-events: none; }
.iso:not([data-theme="light"]) .fx-gl { mix-blend-mode: screen; }
```

Screen only brightens: a canvas that must darken (ripple water tinting paper) stays normal premultiplied in dark too. A hoverable front SVG gets `pointer-events: none`, its items `visiblePainted`.

## 3. The camera contract

`kit/gl.mjs` prepends `GLSL_ISO` to your fragment: the uniforms and functions that make the shader see the same camera as `iso()`.

| Name | What it is |
|---|---|
| `uCanvas` / `uView` | Canvas size in device pixels / viewBox size `[W, H]`. |
| `uOrigin`, `uK` | Projection origin and screen units per world unit (`glCamera(P).k` = `scaleOf(P)`). |
| `uCam` | `(sinA, cosA, sinE, cosE)` of azimuth and elevation. |
| `uTime` | The time you pass to `draw`. |
| `viewOf(gl_FragCoord.xy)` | Device pixel to viewBox point (flips y). |
| `project(vec3 p)` | World to viewBox, identical to `iso()`. |
| `towardViewer()` | Unit 3D view direction `(cosA·cosE, sinA·cosE, sinE)`; every `p + t·towardViewer()` lands on the same pixel. Not the kit's JS `towardViewer(P)`, a 2D floor direction. |
| `rayOf(vb)` | World point under `vb` on the vertical plane through the origin facing the camera; `rayOf(vb) + t·towardViewer()` is the pixel's ray. |
| `pixelOf()` | World units per canvas pixel across the screen, `(uView.x / uCanvas.x) / uK`. |
| `lightDir()` | The kit's light, equal to `lightOf(P)`, so shader shading agrees with SVG tones. |
| `onFloor(vb, z)` | World point on the horizontal plane at height `z` under this pixel. |
| `onWallX(vb, x)`, `onWallY(vb, y)` | Same for vertical planes `x = const`, `y = const`. |
| `hash12`, `hash13`, `noise2`, `noise3`, `fbm2`, `fbm3` | Hashes, value noise, 4-octave fbm. |
| `window(x, a, b, soft)` | 1 inside `[a + soft, b − soft]`, 0 outside `[a − soft, b + soft]`; smoothstep `2·soft` wide centred on each bound, 0.5 at `a` and `b`. |
| `tonemap(c, exposure)` | `1 − exp(−c·exposure)`. Use instead of `clamp`. |

`onFloor` and the wall functions round-trip exactly: `project(onFloor(vb, z)) == vb`. That is what registers shader content with SVG lines.

**World space, always.** The figure's perspective is the projection; a screen-space effect (an ellipse sized by eye, a glow column in pixels) floats above the floor, runs through the deck, or keeps its shape when the camera changes. Build from world points and sizes; screen sizes come only from world units times `uK`.

Antialias in world units: `pixelOf()` across screen, `/ uCam.z` (sinE) for floor depth, `/ uCam.w` (cosE) up a wall; soften registered edges ~`0.7 * px`. Where refraction stretches the image, widen penumbra by `length(fwidth(q.xy)) / length(fwidth(rest))` (1 at rest) via `GL_OES_standard_derivatives`, with `#ifdef` fallback.

## 4. Ray-marching in the iso camera

Orthographic, uniform scale, both projection rows orthonormal. **Every pixel is a ray** `p0 + t·V`, `V = towardViewer()`, `p0` from `onFloor(vb, h)` or `rayOf(vb)`; larger `t` is nearer. **Screen distance / `uK`** is the exact perpendicular distance from ray to a world point (spherical flash/shock/glow stay world-correct; closest approach `tc = dot(C − p0, V)`). A Gaussian at `tc`, width `sigma`, behind an occluder at `tLow` is visible by `1/(1 + exp(2.41·(tLow − tc)/sigma))` — soft but geometric.

Marching a volume: find the first opaque hit (floor plus drawn heightfields; Raptor: 28 steps then 7 bisections on `ground(r)` from the SVG lathe numbers; only `t > tLow` is air); bound the march (radius-132 cylinder) with every term windowed to zero before the bound; dither samples `t = ta + (i + hash12(gl_FragCoord.xy))·dt`; normalise by chord (vertical-axis Gaussian weight `dt·cosE/(σ·1.772)`). A uniform cylinder projects sqrt-shaped and soft: dark adds a limb shell (`0.9·Re`), light weights toward the axis instead (8.4). No marching needed for a thin disc (exact ellipse, Mach disks `u² + ((s0 − sc)/tanE)² < rm²`) or thin shell (limb-brightened ∝ `rs·w / sqrt(rs² − d² + 2·rs·w)`; square the normalised profile or it reads milky).

## 5. Registering shader content to the SVG

- **Same numbers:** SVG plans/heights via `DATA` to `glLayer` `fixed` uniforms; same rounded rectangles via signed-distance `sdRect`, so lit corners end on drawn radii.
- **Same plane:** `onFloor` at paper/water height, `onWallX/Y` at near glass. Never screen offsets.
- **Through an opening, masked twice:** own plane × opening plane. One mask spilled ~0.4 px past a sight-glass rim and showed bare body below; recess inner walls go in the front SVG, shaded by facing (`craft.md` section 10).
- **Only the deviation moves:** refraction applies bent-minus-flat sight line, so rest state aligns; fade to zero near legs (`legClear`) so paper never slides out from behind them.
- **Heightfields match the lathe:** `ground(r)` uses the `G.solidOf` radii/heights; hard edges only at real silhouettes. Check at 4×.

## 6. API and a minimal page

```js
import { GLSL_ISO, glCamera, glLayer, smooth, burst, settle } from "../../kit/gl.mjs";
import { kitScript, glScript } from "../../scripts/inline-kit.mjs";
```

`glCamera(P)` → `{ origin, k, cam }` for page `DATA`. `glLayer({ canvas, fragment, view, camera, uniforms = [], fixed = {}, extensions = [], maxRatio = 1.5, onError })` compiles `GLSL_ISO + fragment` premultiplied WebGL1 and returns `{ gl, extensions, set, draw, clear }`, or `null` if WebGL/compilation fails (`onError` gets the log). `draw(values, time)` resizes to CSS box × `min(maxRatio, devicePixelRatio)`, sets camera uniforms and `uTime`; `set` sets without drawing; `clear` only if drawn. `smooth`/`burst`/`settle` are the envelopes uniforms ride on. `glScript()` inlines `kit/gl.mjs` (exports stripped) after `kitScript()`; don't redeclare its names. Uniform values: number, 2–4 array (`vec2`–`vec4`), or longer array/`Float32Array` via `uniform1fv` to `float name[N]`; no ints/matrices/samplers — more data goes in a texture on `layer.gl` (ripple: 32 × 2 history, RGBA8, 16 bits/value, one per layer). Unknown/optimised-away names are skipped. Fragments declare extra uniforms and write premultiplied `gl_FragColor`; canvas box and aspect must match the SVGs exactly. Full API notes and a complete minimal page are in `webgl-examples.md`.

## 7. Craft rules

Full cases, with the bug behind each rule, are in `webgl-craft-cases.md`; open it before changing a spring, envelope or history mechanism.

**Nothing pops.** Every uniform rides a smooth envelope with attack and decay; never set a value to 1 in one frame. One-shots use `burst` (50–90 ms smoothstep attack, exponential decay; a CSS flash veil is `flash × 0.32`, not 0.9). Phase changes crossfade by the physical quantity (pressure on a spring), not a dying term beside a growing one. Colour gets its own `settle` envelope (`uHue` 0.32 s lit / 0.5 s out) and brightness a separate monotonic `uGlow` (1.15 → 1.0); springs are critically damped (pressure stiffness 20, preburner tongue 64). On shutdown freeze glow and scale only by falling quantities. One-shot flags belong to the event (per-burn `popped`).

**Changes travel through the medium.** The ripple tank keeps 32 history samples 50 ms apart (phase, ω, k, damping, 1/group speed) in a texture; each point reads k and damping at age `r / groupSpeed`, so a new wavelength spreads from the dippers. Phase stays continuous, `θ = kE·r − uPhase + Ψ(age)`; don't damp amplitude during sweeps. First light fades in over 0.9 s; in light it only brightens (8.2).

**No hard cut-offs.** Every term reaches zero before any `if`, bound, plane or canvas edge (last 10 rows/columns exactly 0); `if` only where provably about zero. Cell noise: `offset + wobble + radius + tail` under half a cell, or test 3 × 3 neighbours. No `atan` radial noise (seam) — `noise3(vec3(dir, r·k − t))`. CSS gradients use `circle closest-side`.

**World space and blending.** Shocks are spheres routed by proxy, splashes light occluders (`max(dot(n, toPlume), 0.)`), columns are opaque boxes. Dark emit-only canvases are `screen` with alpha = largest channel; darkening or light-theme canvases are normal-blended (section 8). Glow rims go in their own overlay SVG at the exact lip, not blurred over the core. `tonemap()`, never `clamp`; dither ±1 LSB after tonemap, gated so empty pixels stay 0; fade detail below 2.5–5 device px wavelength.

**Render only while it matters.** Cap ratio 1.5, clear and stop below 1e-3 envelopes, stop offscreen, redraw on `resize`; a never-resting effect gets its own loop (reduced rate if slow) while SVG work runs only on change. Gate costly terms on uniforms. Reduced motion: steady state, frozen `uTime`, zero event envelopes, redraw only on uniform change, still responsive. Fallback: guard `null`, mark `data-gl`, test stubbed (section 9).

## 8. Light theme

Light is the shipping theme: design for paper, don't convert dark glows. Seven figures (reactor, foundry, afterburner, glory hole, tokamak, plasma cutter, forge) were converted from dark, three review rounds each; every rule here is a finding. The Raptor's light plume is the anti-example — hue × dark red `vec3(.62,.34,.3)`, alpha = brightness, hottest gas darkest: "red ink smoke". The ripple tank's grey ink (`uPale` tone curve, water writing only the change from flat) models light that isn't a glow. Recipes (8.4) and fault table (8.7): `webgl-light-recipes.md`.

### 8.1 Ink on paper

Over white the canvas is normal-blended premultiplied, never `screen` (screen over white is white). Nothing can be brighter than paper, so light reads through **saturation and local contrast**: a glow is a saturated body, a pale near-white core and a coloured rim (the core reads hot only against the saturated body and darker ground); what light falls on takes a tint with capped alpha, never brightens; the volume holding the light is darker for a physical reason — soot, refractory, deep water, shadow (8.3) — never a black box.

**Design the colour the paper should show, then solve for the ink.** Ramp light energy to the seen colour over white, then invert normal compositing (which shows `rgb + (1 − a)`):

```glsl
vec4 inkFor(vec3 seen,float cover){
  vec3 absorbed=1.-seen;
  float a=max(max(absorbed.r,max(absorbed.g,absorbed.b)),cover);
  return vec4(vec3(a)-absorbed,a);
}
```

`cover` is an alpha floor at the hot end (`WASH·smoothstep(.6,.9,e)`, WASH .52, reactor; `COVER·smoothstep(.45,.92,m)`, COVER .94, afterburner): without it a near-white core has alpha near 0, SVG lines show through, and it reads as a hole. The reactor ramp runs white → `TINT (.85,.93,1)` → `BODY (.2,.46,.94)` (e .12–.5) → `RIM (.2,.68,1)` (.4–.65) → `ICE (.9,.98,1)` (.6–.9), `e = 1 − exp(−2.3·max(lin))`; the afterburner mixes white → body → pale core the same way. The other form, `vec4(colour·a, a)` with colour from a ramp and `a` from a saturating energy curve (tokamak `glowInk`), also works; `inkFor` additionally guarantees the seen colour.

**One ink per kind of light, composited in the shader.** Separate accumulators, each inked, stacked back to front with `over(top, under) = top + under*(1.-top.a)`: emission (ramp body, pale core, alpha to .96–.97), light on a surface (warm/cool hue, alpha capped .5–.8), haze (grey or lightly tinted, alpha `1 − exp(−density·k)`), sparks/streaks on top. The plasma cutter's `lightInkOf` is the clearest example. Summing energies first and inking the sum gives one hue and loses the pale core. Finish: clamp `rgb ≤ a` after every sum (a 1-LSB premultiply overflow showed), dither final premultiplied rgb and alpha gated by `smoothstep(0.,1.5/255.,a)`, keep canvas edges exactly 0, tonemap energy before any ramp, never `clamp`.

### 8.2–8.6 Ink growth, ground, fallback, lines

Detail and cases for 8.2, 8.3, 8.5 and 8.6 are in `webgl-light-recipes.md`, with the 8.4 recipes and 8.7 fault table; open it before converting or designing a light figure. The rules:

- **Ink grows with light (8.2).** Fade the finished premultiplied ink once (`ink *= u`), built from unfaded tones; per-term fades go pale, then dark. Fade glows by energy and alpha together, never alpha alone (milky grey). Take hue at steady brightness (`burn/lit`, alpha tied to energy, ember-matched at low cover) or a cavity gets heavier as the fire dies. Hand-offs are plain premultiplied mixes with each copy gated from the other's terms. Freeze first-light growth while the effect falls.
- **A ground for the light (8.3).** Cavities take darker SVG token sets (soot, refractory, deep water; `inherit` in dark, all four shades kept), tinted live toward the light's hue by a loop-written variable so they warm without WebGL. Shader-painted ground reads the token by probe, never retypes it. Tint around the source needs a long tail. No bloom in empty air in light. Light lands only where the source can see, tested against true occluders.
- **Fallback (8.5).** Theme read once from the nearest `[data-theme]`, passed as `fixed` `uLight`; every light change gated on it. No colour literals — tokens with dark overrides, shader constants by probe. Beware nested themes: `:not([data-theme="dark"])` matches through a light page round a dark plate. Fallback tints multiply, pale cores normal-blend, colours from the shader's ramp at saturated hues; shape changes crossfade (11 rings, weights summing to 1); nothing gappy under translucent ink. Handover is exact: fallback opacity `(1 − u)/(1 − u·α)`. Every shader body has a fallback.
- **Ink meets line (8.6).** Stop ink at the stroke's inner edge (0.3 vb for 0.6 px lines, measured not guessed) and pad tints by half a stroke. Never clear ink at an unstroked crease — draw it in ink (×0.72, ≥0.8 px). Supersample where neighbouring rays disagree. A body entering frame may fade in screen space, edge still 0.

## 8b. Shaders on a turning group

Detail in `webgl-examples.md`. Anchor to a part with `controller.anchor(...)` uniforms (LED, flame, spark source) or to a surface with `glslPose`/`GLSL_TURN` + `TURN.poseUniforms`, evaluating in rest-world coordinates so oil, texture or scorch turn with the part. World particles (smoke, departed sparks, bench oil) emit at the anchor and integrate in world, never taking the group transform. A front canvas masks ink by live occluders (`TURN.cover` → `uCoverEdge`/`uCoverCount`, `ink *= 1. - coverOf(vb, .7 * px)`, silhouettes pushed out 0.3 vb; keep fallback under 128 uniform vectors); a back canvas between live layers needs no masks. Vector arrays take `Float32Array` through `draw`. Moving-part fallbacks are `T.billboard` in viewBox px — scale world sizes by `G.scaleOf(P)` — checked `--no-webgl` at 4×.

## 9. Verify

Full procedure in `webgl-verify.md`; usage in `references/verify.md`. Contact-sheet every transition with the clock slowed (`["slow", 0.05]`, `--preload` `window.__driveSpeed=0.04` for first-frame events, `until` on the readout, idle tour held off). Log numbers per frame — uniforms and mean RGB read in the draw's own task (`preserveDrawingBuffer` is off) — with hue and luminance monotonic apart from bursts; canvas edges (last 10 rows/columns) read 0 in every phase. In light log ink `1 − lum(rgb + 1 − a)` per region (no hump, no dip), probe centre/rim colours along the ramp (dull red → orange → yellow → near-white, rim cooler, no salmon), and check the dark path and a dark plate in a light page. Crop 2×/4× at every effect–SVG join and opening (8–16× for ink–stroke in light), comparing front-SVG-hidden and canvas-hidden. Run `--no-webgl` (no `data-gl`, SVG reads alone, same inks and ground, every body present, handover filmed without a dip), `--reduced` (one still frame), and keep the console clean.

## 10. Performance

Cost is pixels × samples (detail: `webgl-verify.md`). Bound the march, start at the ground hit, gate terms on uniforms, clear empty canvases, don't animate `uTime` needlessly, and stop the loop when idle — a shader page at 60 fps with nothing happening is a bug. Know which GPU you measured (log `gl.getParameter(gl.RENDERER)`; headless may be SwiftShader) and measure in a real browser before shipping heavier; cut samples first, then `maxRatio`.

## Detail Files

- `references/webgl-examples.md` — the full Raptor and ripple-tank layer stacks, the complete minimal hot-plate page, registration specifics, API in full (6), turning groups (8b); open with `muse.read` when laying out a multi-canvas stack, starting a new shader page, or anchoring a shader to a moving part.
- `references/webgl-craft-cases.md` — section 7 in full, every craft rule with the bug that taught it; open with `muse.read` when a transition pops, a term is cut, blending misbehaves, or before changing a spring, envelope or history mechanism.
- `references/webgl-light-recipes.md` — section 8 detail: ink kinds (8.1), ink-growth (8.2), grounds and token sets (8.3), per-phenomenon recipes (8.4: hot metal and steel, glass, sparks, flame and exhaust, smoke and steam, plasma, Cherenkov, plasma arc), SVG/fallback (8.5), ink meeting a line (8.6), and the reviewers' symptom-to-fix table (8.7); open with `muse.read` before designing or converting any light-theme ink, and when a light figure shows a listed symptom.
- `references/webgl-verify.md` — sections 9 and 10 in full: slowed contact sheets, per-frame numbers and ink logging, crops, fallback and reduced-motion checks, and measured performance figures; open with `muse.read` when verifying a shader figure or measuring its cost.
