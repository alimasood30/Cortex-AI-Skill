# Craft

How a figure reads as a crafted object rather than a diagram. Every rule came from a figure a demanding reviewer rejected or approved.

## 1. What "crafted" means

The approved figures share five qualities.

1. **A real object you could build.** The reader names it at a glance: a test rig, a dial indicator, a chest of drawers, a gantry plotter, a lock. It is invented for the subject, never traced from a reference.
2. **Many small, precise parts.** A good inline figure has 30–60 solids and 300–500 paths. A hero subject can carry far more: the desk computer about 85 solids, the Raptor about 270 in 478 depth-sorted items. Every part rests on another part, aligns to its neighbours and has a job. Density comes from structure (feet, rails, stops, bushings, knobs), not from texture.
3. **Volume.** Parts have real thickness, sides shaded in four tones, lighter tops, bevels that catch light, and a soft halo underneath.
4. **Calm.** Thin 0.6 px lines and a restrained palette. One lit accent tells the eye where to look. Motion is eased and slow enough to follow.
5. **Truth.** The readout shows live, correct numbers, and the motion follows the real model: springs with real stiffness, true sizes and thresholds.

## 2. Anti-patterns

Don't do these:

- **Abstract stacks.** Floating plates, slabs or tiles standing for "layers" are too abstract to read as anything. If you need layers, make them drawers, trays in a rack, plates on guide pillars, or cards in a holder.
- **One big plain slab.** A large surface with a few lines is too flat and bland. Break it into a base, a carriage and parts; add a groove, screws, a ruler and a label plate.
- **Blueprint furniture.** Leader lines, balloons with numbers, dimension arrows, hatching, dashed hidden edges and floating labels belong in the legend and caption, not the drawing.
- **Lines that stop in mid-air.** Guide fans, connectors that end short of a part, or a crease that stops before the silhouette corner. Every line must land on something. `node scripts/lines.mjs page.html` fails every line end that touches nothing (`verify.md`, "Line ends").
- **Wireframes.** See-through boxes where the back edges show.
- **Colour everywhere.** Keep it monochrome unless colour is the subject: one lit accent plus true RGB only for colour channels. A fluid is not colour by default: oil in a sight glass, water in a tank and coolant in a pipe are tints of the figure's own inks, and the `--no-webgl` fallback draws the same tint the shader does. A blind-test bench painted its oil saturated orange in an otherwise grey figure, and its fallback oil was grey.
- **Text in the drawing.** Allow at most one tiny engraved label (`FaceText` on a face). Everything else goes in the card corners, legend or caption. Text a machine displays is part of the object (section 10).
- **Copying a reference.** Take mood and finish from a reference, then invent the object.
- **Raw pointer jumps.** Parts that snap to the cursor. Ease everything.
- **Pipes through pipes.** On the first Raptor the owner zoomed in and found cables and lines passing through the main ducts and through each other, "which makes no sense". At 1× it looked fine. Every pipe and cable keeps clear of everything but its own connection, every crossing is drawn in true depth order, and `kit/audit.mjs` proves both (section 8).
- **Textures that stop.** Bolt dots on the Raptor chamber stopped dead mid-surface; the bell and throat were a staircase of flat tone blocks. The owner's words: if a texture has to end, "we'd rather fade them out at the end than an instant stop". Same on flat faces: a weld seam inset 6 units from the corners, a face line inset 4, ticks floating with no ruler, ribs stopping 2 units short of seam arcs, a hose braid as a dashed centreline stroke breaking at chunk joints. Shade curved surfaces smoothly; a texture ends on a real edge or fades (`k.sideSeam` edge to edge, ribs on seams at the same `s`, ticks from a ruler's edge, pipe texture from `tubePieces(…, { rings })`; sections 3 and 8).
- **Stand-in shapes.** A builder recorded a 0.45-thick disc at the tip of each of five overlapping rod copies, and a sliver for a rod sunk into its cylinder head, to quiet the audit; it passed and said nothing about either rod, and the lit rod's outline notched every 12 units while moving. Record the true shape; the audit fails recorded shapes covering less than 60% of the drawing. A rod out of a gland is one rod (section 3).
- **Shaders that pop or are cut.** The first Raptor plume changed colour instantly between phases, "as if cut out", and a glow ended in a straight line at the canvas edge. Every shader term rides an envelope and reaches zero before any bound (`webgl.md`, section 7).
- **Dark-theme glows pasted on white.** Light ships for every site figure; seven dark-plate shader figures had to be converted. Darkening a dark glow gave "red ink smoke", flames as outlines, sparks like dirt, salmon glass, grey fades, cavities heavier as the fire went out. On paper, light reads through saturation and a darker physical ground (section 7, `webgl.md` section 8).
- **Fixing one close-up by eye.** Tuning a painter's key or nudging a waypoint until one screenshot looks right breaks another frame or theme. The Raptor's hand-set keys looked right at 1× and had 323 depth-order problems. Measure (sections 5 and 8), then look.

## 3. Parts vocabulary, with recipes

Full code recipes are in `craft-parts.md` (base plate, ruler/label plate, box seams, rod out of a gland, rails/carriage, post/clamp, knob, coil spring, dial gauge, drawer, turntable, dot grid, lamp/probe/finger). 

- **Ticks are rooted** on a ruler strip or dial face edge (`topTicks` from `edge` on the strip's edge; `sideTicks` from the face's top edge, not 2 units below). The label plate's rule lines are the one line allowed to stop on a bare face: `free: true`.
- **Box seams wrap.** A seam, weld bead, band or lid line on a box (`k.sideSeam`, passed as the slab's `inner` with the slab's own `steps`) wraps the visible corners and ends exactly on the vertical silhouette edges, like `sideArc` on a cylinder. A line belonging to one face only runs the full face, edge to edge — never inset a few units from its corners. Slots and vents are closed outlines, so they have no ends.
- **A rod out of a gland is one rod** at full length (visible plus stroke), clipped at the gland face: `G.rodOut`, clip with `data-hold`, `holdStill` moving the clip the other way, a faint seal ring, recorded with `A.slide`. Never overlapping copies — the outline notches while it moves.
- **Coil springs split**: back half (line `lo`) before the rod, front half (line `mid`) after it; rebuild each frame when it compresses — it is cheap.
- A drawer opening translates along its axis; its box (floor plus 3 walls) is drawn before the front, contents engraved on the floor.

## 4. Tones

| Element | Tone |
|---|---|
| Base, feet, floors | `lo` |
| Structure: posts, rails, frame, carriage, case | `mid` |
| The subject: the thing being explained | `hi` |
| The part the reader should watch now | `lit` (one only) |
| Grooves, inset outlines, floor grid | `faint` |
| Minor ticks | `lo` |
| Major ticks | `mid` |
| Zero mark, pointer line | `hi` |
| Screws and rivets | dots `mid` at 0.4–0.55 |
| Crease (top/side join) | `faint` (default), `lo` on hi parts |

A `Solid` with `lit` gets a white edge and a lighter top. Use it for the moving subject, the plunger or a picked drawer.

## 5. Painter's order

- Draw the base first, then everything resting on it. Within a level, sort by `depthOf(centre, P)`, ascending: far before near.
- **Split wrapping parts.** For a spring or a frame around a carriage, draw the back half, then the inner part, then the front half. In the test rig: back frame bars → rods with the back coil halves → carriage → glass → front coil halves → front bars → dial.
- **Moving parts** are drawn at their slot in the order, inside a `<g transform>` that moves them. If a moving part can pass in front of and behind the same neighbour, split the neighbour or bound the motion so the order never changes.
- **Things standing on a stepped surface:** order the steps so the taller ones are further back, so a probe on a lower step can't be hidden by a taller one in front.
- Vertical parts that pass through a horizontal one (a post through a clamp) are drawn in two segments, below and above, around the horizontal part.
- **A clip cut is an edge.** Where a clip ends one part against another, make its section flush with the joint plane and draw a stroked edge along the cut that moves with the clip (`data-clip`). On the plasma cutter a run was drawn 26 units into its loop's hollow and ended on an unstroked vertical cut — a line stopping in mid-air that no key re-ordering could fix.
- **Dense figures settle their keys from geometry.** Past a few dozen overlapping parts, hand-set biases fight. Give every item its true shape; `kit/audit.mjs` measures which surface is nearer at each overlap and `orderKeys` raises each key just enough (`kit.md`, section 12). What it can't satisfy interlocks and needs a split. The first Raptor's hand-set keys left 190 pairs wrong assembled, 133 apart; measured keys took both to zero.
- **Crossings sort per chunk.** A pipe or cable is drawn as `tubePieces` chunks, each its own item at its own depth, so one line can pass in front of one part and behind the next. Where two lines cross on screen the chunk nearer the camera is drawn later; a crossing can only be ordered if neither chunk also runs behind the other somewhere else, so break long chunks at a crossing (`breaks`).

## 6. Camera and composition

- Default camera: azimuth 45°, elevation 30°. Rotate the azimuth (35–60°) so the face that carries the mechanism points at the viewer; the test rig uses 57° to show the long side. Raise the elevation to look into something open: the ripple tank uses 44° so the water surface and the paper under the tank both read.
- Fit with `fitProjection(boxCorners(...) ∪ tallest points, width, height, { pad: 24–34, azimuth })`. Typical viewBoxes are 600 × 340–380.
- The object fills about 55–65% of the card. Leave air around it, don't let it touch the corner labels, and keep sizes consistent across a set of figures.
- On phones (390 px), check it still reads. If parts get too small, scale the SVG up to about 110–118% inside a card with `overflow: hidden` and a negative margin, as `stretch.css` does in the test-rig example.

## 7. Themes

`ISO_CSS` defines tokens on `.iso`, dark as the default and `.iso[data-theme="light"]` for light. Every fill and stroke reads a token, so a theme is just a token set. To tune one:

- **Paper** (`--anatomy-paper`) equals the card colour, so fills hide what is behind without showing as patches.
- **Shades:** four steps from darkest (0, facing away from the light) to lightest (3), kept close, about 3% apart in luminance.
- **Lines:** in dark mode `hi` is near-white and `faint` barely above the paper; light mode inverts this.
- **Halo:** a blurred dark fill under the base, strong in dark mode, about 30% in light.

**Light ships.** Every figure on the isometrics site is light, including its shaders. Design light first and keep dark working where that is cheap. What the seven shader conversions taught:

- **Every colour is a token.** A colour typed into a figure's CSS or shader is a theme bug waiting to happen. Give it a light value and a dark override (`.x { --x: … }`, then `.iso[data-theme="dark"] .x { --x: … }`); where the shader needs the same colour, read it from the token (`webgl.md`, section 8.3).
- **Cavities get their own token set.** A furnace mouth, ladle, cutaway vessel, water column or duct window is darker for a reason (soot, refractory, depth, shadow). Its group redefines paper, face, top, the four shades and line tones to darker, warmer or bluer greys — all tones kept so it still has form, mixed toward the light's hue by a live variable, `inherit` in dark. Glows then have a ground, without a black box.
- **Mind nested themes.** A dark plate can sit on a light page, and `.iso:not([data-theme="dark"]) .x` also matches through the page around it. Order the dark rule after the light one, or key on the plate's own theme.
- **Opacity fades a pale colour to grey.** Anything that fades by opacity in light (a fallback glow, a lit accent) gets a saturated token, and its tints are multiply-blended so the lines under them stay visible.

## 8. Round parts and pipes

Engines, pumps, valves, lamps and instruments are mostly turned parts and pipes (`kit/lathe.mjs`, `kit/tube.mjs`; `kit.md` sections 10–11; working recipes in `examples/raptor-engine/build.mjs`). Full detail is in `craft-round-pipes.md` and `craft-curved-harness.md`.

- **Turned parts are meridians**: `[s, r]` half-sections turned with `G.solidOf`. Steps make the creases that read as machining; curves are smooth-marked points (`[s, r, 1]`) shaded smoothly (`smooth: "auto"`), never facet by facet. A waisted body is never hulled. Curved seams are `G.arcOf` arcs passed as `inner`, ending at the limb. Long bodies are cut into bands (`G.bandsOf`) to depth-sort against wrapping pipes; a ring splits its band. Open ends are a `ringBand` lip, filled void inside, bolt dots round it.
- **Parts land truly.** A flange's back face sits on the route end; a boss is at least as wide as its flange; a flat flange on a curved body seats on a saddle pad where the rim gap would exceed about 0.15 — pad in its host's assembly, inside one host band, off the silhouette. An igniter plug carries one terminal. A valve sits on a straight leg, gapped under its body, actuator perpendicular. A volute wraps tangentially, never sunk. Ball joints and tees are spheres.
- **Pipes bend, they don't kink**: a few straight legs between real ports, `fillet`ed at about 2.6 × the pipe radius, ending on a port with a flange or on a block with a terminal dot, with bands, bellows and valves where a real line has them. Few sizes, clearly apart: main ducts r 5–8, feed lines r 2–4, sense lines r 0.9–1.5, cables r 0.5–0.65.
- **Route big lines first**, then feed, sense, cables. Start on the port's normal with room for the bend; follow structure (parallel, or round on a ring at skin + about 1.5 × line radius); stay on your side, never diagonally across the front; prefer legs across the screen; leave straight room for fittings; never land on a rod or rail; cross once, on straights, at a clear angle, well apart in depth. Where something wraps a pipe, gap the pipe: split, don't overlap.
- **Nothing is sunk into anything**: contacts are flat-on-flat, tangent, or a rim on a round body, or no painter's order can draw it. Branches leave from a tee or saddle pad, struts end in ball joints, moving balls get flats, and everything is held to the stand — a clamp touching only its cable floats.
- **Prove clearance, don't eyeball it.** A pipe keeps about 1.5 radii between its centreline and anything but its own connection. Record a true shape for every item and tube (`A.recorder`), settle with `A.settle(R, P)` over every resting state and explode frame, end with `A.auditOrExit(R, P)`, and run `node build.mjs --audit` until every failing line prints zero. An interlock is a geometry bug (split, gap or tangent contact); don't bias it away. No lines doubling back (`folds`), no bends pinching to a point (elbow ball, bend facing the viewer, or move the port), crossings on straights with a visible gap or not at all (`crowding`; excuse only after looking at 8×). The first Raptor: 54 clearance problems (39 pass-throughs), 323 depth-order; these routes took both to zero.
- **Textures end on an edge or fade**: ribs land on seam arcs at the same `s` (`seams: true`), bolt circles and ribs fade toward the limb, a lone mid-face line uses `fadeLineSvg`, pipe texture comes from `tubePieces(…, { rings })` by 3D arc length — never a `stroke-dasharray` centreline. Smooth tone bands are born at zero width and taper; shape and shading describe one monotone curve, and a curved body larger than a fitting needs an analytic profile with derivative (`smooth: { slope }`) or bands stall and lurch. Outlines are analytic ellipses; tube stripes run through chunk joints to the end.
- **Harnesses run in lanes**, never scribbled across the face: parallel lanes on a ring, entering and leaving in order, climbing beside pipes, short branches to plugs, clamps gapping each cable, ends landing on connectors or plugs. Count what you draw for the readout — the first Raptor claimed 8 cables, drew 11.

## 9. Exploded views

Full detail is in `craft-views.md`. An exploded view earns its place when the parts are the explanation. Choose the assemblies the real thing comes apart into (the Raptor has 11), not single solids, and move each along its real disassembly direction far enough that its silhouette clears its neighbours. Every part keeps a home: bridging parts (actuators, cables) go with the assembly they stay attached to and still end on something of their own when apart (flange, coupling nut, connector shell); strut ends are ball studs on their hosts, saddle pads stay on their hosts, and ends that come off their mount are marked `free` or the audit's `looseEnds` fails them. Highlight and motion are separate — a part highlights with one group but rides its host's spring (`ride`, `data-ride`), or it slides along its mount and sinks in mid-flight. Choose vectors and stagger so nothing passes through anything in any frame (`references/motion.md`); the audit replays the real springs opening, closing and reversing halfway. List assemblies in the legend as numbered buttons that select, the same as hovering.

## 10. Screens and things on faces

Full detail is in `craft-views.md`. Draw a screen or dial face in the plane of the face it sits on (`sideMatrix`, `examples/desk-computer/`), everything on it in flat face coordinates. A recess is clipped to its rounded outline with inner side quads shaded by facing; motion on the face is a transform in face coordinates (the CRT power-off scales to a line, then a dot). Text the machine displays is part of the object, not a label: cap height about 0.55 of the window height, the widest string (`8.88`) fitting the width with a margin of about a tenth of the height, clipped to the window. Content seen through an opening sits behind the face: draw the opening's inner walls and clip the content to the opening as well as its own plane, or a strip of bare face reads as a hole drawn on the surface (`webgl.md`, section 5, for a shader behind an opening).

## 11. Shaders

Fire, exhaust, water, caustics, lamp light and steam go in a WebGL layer *inside* the drawing, in world space and the same camera, between a back and a front SVG. `references/webgl.md` has the layer stack, camera contract, craft rules (nothing pops, no hard cut-offs, tonemap and dither, blending per theme) and verification; everything here still applies to the SVG around the effect. Its section 8 covers the shipping light theme: inks solved from the colour the paper should show, ink growing with the light, a dark ground for every glow, recipes for hot metal, glass, sparks, flame, steam, plasma and Cherenkov light, and a matching no-WebGL fallback.

## Detail Files

- `references/craft-parts.md` — parts vocabulary with full code recipes; open with `muse.read` when building a figure's parts.
- `references/craft-round-pipes.md` — round parts and pipes in full (profiles, flanges, saddle pads, routing, contacts, clearance audit); open with `muse.read` for any figure with turned parts or pipes.
- `references/craft-curved-harness.md` — curved-surface shading and textures, and harness lanes; open with `muse.read` when shading a curved body or routing cables.
- `references/craft-views.md` — exploded views and screens/things on faces in full; open with `muse.read` when exploding a figure or drawing a screen or opening on a face.
