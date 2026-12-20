# WebGL examples, API and turning groups

Detail for `webgl.md` sections 2, 6 and 8b. Open when laying out a multi-canvas stack, starting a new shader page, checking the full API, or putting a shader on a turning group.

## Worked layer stacks

### Worked case: the Raptor
```
back SVG    deck, feet, flame cone, deluge ring, columns, ladder, cable tray
canvas      .rp-plume: plume volume, shock (back half), flash, splash, ground ring, steam behind the engine
front SVG   every engine item (depth-sorted .it groups), pipes, harness, crosshead
glow SVG    .rp-glow: the two nozzle-lip rims, screen-blended so they can only add light
canvas      .rp-veil: steam and shock samples that lie in front of the engine
div         .rp-flash: a CSS radial gradient (closest-side) for the ignition flash
```
The engine proxy is `engineR(z)`, a radius function of the bell, chamber and pumps. `inFront(p, V)` says whether sample `p` lies between the engine and the viewer. `side(front, veil)` sends the sample to one canvas or the other.

### Worked case: the ripple tank
```
back SVG    base plate, feet, ruler, label plate, paper sheet with tape, lamp cable over the base edge, SVG fallback pattern
canvas      .rt-paper-gl: lamp light on the paper and base, caustics, shadows of the legs, post, bridge, motor, control box and foam beach, refraction
middle SVG  post, arm, lamp and its cables, control box, motor cable down the left leg in clips, legs with levelling screws,
            far rails, three corner posts, far glass, foam beach, plain-water fill
canvas      .rt-water-gl: window reflection and room-light glints, meniscus tilt at the walls, dipper contact rings,
            the water band behind the near glass, glass tint, the lamp's beam (dark only)
front SVG   far caps, motor cable over the bridge, far pillar and spring, bar, dippers, motor, near spring, near rails,
            glass bottom, water lines, near glass, near caps, motor cable on the rim, near corner post, near pillar, beam
```
The motor cable is split three ways: over the bridge in the front SVG before the bar, along the near rim in the front SVG after the near caps, and down the left leg to the control box in the middle SVG. Two canvases sit at two depths because there are two effects at two heights: light on the paper (under the legs), and the water surface (inside the tank). The control box stands on the base beside the tank, below the water canvas, so it lives in the middle SVG; the near corner post is painted after the caps it stands on.

## Minimal page (hot plate)

A minimal page: a hot plate glowing on top of a square deck. The plate registers with an SVG ring of radius 40 (`k.ring(0, 0, 40, 0, P, 72)`), and the glow stops at the deck's rounded edge, since there is nothing beyond it to light.

`build.mjs`:
```js
const P = k.fitProjection(points, W, H, { pad: 28, azimuth: 40 });
const DECK = { x: -90, y: -90, w: 180, d: 180, r: 8 };
const DATA = { W, H, camera: glCamera(P), plateR: 40, deck: [DECK.w / 2, DECK.r] };
const backSvg = k.figureSvg({ width: W, height: H, label: LABEL, body: back });
const frontSvg = `<svg xmlns="http://www.w3.org/2000/svg" class="iso-svg fx-layer" viewBox="0 0 ${W} ${H}" aria-hidden="true">${front.join("")}</svg>`;
const stage = `<div class="fx-stage" tabindex="0">${backSvg}<canvas class="fx-layer fx-gl" aria-hidden="true"></canvas>${frontSvg}</div>`;
const page = k.pageHtml({ title, theme, body: `<style>${CSS}</style>${k.plateHtml({ ...card, body: stage })}`, script: kitScript() + glScript() + LIVE.replace("__DATA__", JSON.stringify(DATA)) });
```

`live.js`:
```js
const D = __DATA__;
const stage = document.querySelector(".fx-stage");
const still = matchMedia("(prefers-reduced-motion: reduce)");
const LIGHT = document.body.dataset.theme === "light" ? 1 : 0;
const FRAGMENT = `
uniform float uHeat;
uniform float uLight;
const float R=${D.plateR.toFixed(1)};
const vec2 DECK=vec2(${D.deck[0].toFixed(1)},${D.deck[1].toFixed(1)});
float deckDist(vec2 p){vec2 q=abs(p)-DECK.x+DECK.y;return length(max(q,0.))+min(max(q.x,q.y),0.)-DECK.y;}
void main(){
  vec2 vb=viewOf(gl_FragCoord.xy);
  float px=pixelOf()/uCam.z;
  vec3 p=onFloor(vb,0.);
  float r=length(p.xy);
  float disc=1.-smoothstep(R-.7*px,R+.7*px,r);
  float onDeck=1.-smoothstep(-.7*px,.7*px,deckDist(p.xy));
  float halo=exp(-pow(r/(R*1.6),2.))*onDeck;
  vec3 col=tonemap(vec3(1.,.42,.12)*(disc*.9+halo*.35)*uHeat,1.2);
  float a=max(col.r,max(col.g,col.b));
  vec4 dark=vec4(col,a);
  vec4 light=vec4(vec3(.62,.24,.08)*a*.8,a*.8);
  gl_FragColor=mix(dark,light,uLight);
}`;
const layer = glLayer({ canvas: stage.querySelector(".fx-gl"), fragment: FRAGMENT, view: [D.W, D.H], camera: D.camera, uniforms: ["uHeat"], fixed: { uLight: LIGHT } });
if (layer) stage.setAttribute("data-gl", "");
const heat = { x: 0, v: 0 };
let target = 1, clock = 0, last = 0, frame = 0, visible = false;
function tick(now) {
  const dt = last ? Math.min((now - last) / 1000, 1 / 30) : 1 / 60;
  last = now;
  clock += dt;
  const moving = settle(heat, target, dt, 0.35, still.matches);
  if (layer) heat.x > 1e-3 ? layer.draw({ uHeat: heat.x }, still.matches ? 0.8 : clock) : layer.clear();
  frame = visible && moving ? requestAnimationFrame(tick) : 0;
}
const run = () => { if (!frame && visible) { last = 0; frame = requestAnimationFrame(tick); } };
new IntersectionObserver((entries) => { visible = entries[entries.length - 1].isIntersecting; if (visible) run(); }, { rootMargin: "120px 0px" }).observe(stage);
```
Without `uTime` animation this loop stops once the heat has settled. With an animated field (flicker, flow), keep running while the effect is above its activity threshold and visible, and stop otherwise.

## Registration specifics (section 5)

The ripple tank passes `inside`, `outside`, `paper`, `base`, `round`, `z` and every shadow-caster's plan through `DATA` to `fixed` uniforms (its `FIXED`), and evaluates on `onFloor(vb, uZ.x)` (paper), `onFloor(vb, uZ.z)` (water), `onWallX(vb, uNear.x)` and `onWallY(vb, uNear.y)` (near glass). Content behind an opening is masked in its own plane (`onWallY(vb, back)`) and in the opening's plane (`onWallY(vb, face)`), multiplied. The Raptor's `ground(r)` is the deck disc plus flame-cone profile.

## 6. API in full

```js
import { GLSL_ISO, glCamera, glLayer, smooth, burst, settle } from "../../kit/gl.mjs";
import { kitScript, glScript } from "../../scripts/inline-kit.mjs";
```

- `glCamera(P)` → `{ origin, k, cam }`, Node and browser; put it in page `DATA`.
- `glLayer({ canvas, fragment, view, camera, uniforms = [], fixed = {}, extensions = [], maxRatio = 1.5, onError })` compiles `GLSL_ISO + fragment` on a premultiplied-alpha WebGL1 context. `view` is viewBox `[W, H]`, `camera` is `glCamera(P)`, `uniforms` names the per-frame uniforms, `fixed` is `{ name: value }` set once (geometry, theme), `extensions` lists GLSL extensions (e.g. `["GL_OES_standard_derivatives"]`), each present one enabled and prepended as `#extension`. Returns `{ gl, extensions, set(values), draw(values, time), clear() }` (`extensions` = those actually enabled), or `null` when WebGL is missing or compilation fails (`onError`, default `console.error`, gets the log).
- `set(values)` sets uniforms without drawing. `draw(values, time)` resizes the canvas to its CSS box × `min(maxRatio, devicePixelRatio)`, sets camera uniforms and `uTime = time`, sets `values`, draws one full-screen triangle. `clear()` clears to transparent, only if something was drawn.
- `smooth(a, b, x)`, `burst(age, rise, fall)`, `settle(state, target, dt, seconds, calm)` are the JS envelopes every shader uniform should ride on (section 7, `motion.md`); `settle` returns true while still moving.
- `glScript()` is `kit/gl.mjs` with `export` stripped, inlined after `kitScript()`; live code then uses `glLayer`, `smooth`, `burst`, `settle` directly and must not declare its own.

A uniform value (in `fixed`, `set` or `draw`) is a number (float), an array of 2–4 (`vec2`–`vec4`), or a longer array/`Float32Array` sent by `uniform1fv` to `uniform float name[N]` (a 24-sample history is one `uH[24]`). No ints, matrices or samplers through these calls; for more data use a texture — a `sampler2D` reads unit 0 by default, created and updated on `layer.gl` (the ripple tank packs a 32 × 2 history into an RGBA8 texture, 16 bits per value, `PACK`/`put`/`unpack`, one texture per layer since each has its own context). Unknown names and optimised-away uniforms are skipped.

Your fragment declares its extra uniforms and a `main()` writing **premultiplied** `gl_FragColor`. The canvas must cover exactly the same box and aspect as the SVGs, because `viewOf` assumes one uniform scale.


## 8b. Shaders on a turning group in full

In a 3D figure (`references/3d.md`) parts move as rigid groups, so a shader follows them. **Anchor to a part**: `controller.anchor(group, restPoint, restDir)` gives `{ world, screen, direction }` every frame for uniforms — an LED on a flexing fingertip, a flame on a ruptured line's end, a spark source on a knuckle. **Anchor to a surface**: prepend `glslPose("Dial")` (or `GLSL_TURN` for one group), pass `TURN.poseUniforms(controller, "dial", "uDial")`, and `vec3 q = toDial(onFloor(vb, z))` is the surface point in rest-world coordinates — oil on a turntable, a texture revealed by light, a scorch mark turn with it. **World space stays world**: smoke, sparks after leaving the source and oil on the bench never take a group transform; emit at the anchor's world position, integrate in world. **Occlusion by live parts**: a front canvas over a live layer masks ink with parts painted after the effect's own part — `TURN.cover(controller, [partName])` → `uCoverEdge`, `uCoverCount`, `ink *= 1. - coverOf(vb, .7 * px)`; masks are exact convex silhouettes pushed out 0.3 vb so ink stops at the occluder's stroke (six polygons of ten edges; read `MAX_FRAGMENT_UNIFORM_VECTORS`, keep the SVG fallback below 128). A back canvas between live layers needs no masks: the lit surface gets its own live layer under covering parts. Vector uniform arrays (`uniform vec3 uSpark[24]`) take a `Float32Array` through `draw`. The SVG fallback on a moving part is `T.billboard({ part, at, normal, svg })` with markup in viewBox px centred on the projected point, not world units — scale by `G.scaleOf(P)` (a lens of radius 1.1 is `<circle r="${(1.1 * G.scaleOf(P)).toFixed(2)}"/>`; `r="1.1"` draws a pin-dot a third of the size). Check with `--no-webgl` at 4×.

