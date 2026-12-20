# Standalone HyperFrames Slideshow Harness

## 1. Interim framing — why this exists

These patterns are a **temporary workaround** for standalone demos, not the blessed authoring model. The durable solution is engine-hosted: a future `hyperframes preview --slideshow` / studio present mode will host the composition over the real HyperFrames engine, which drives seek-timelines frame-by-frame, owns the gesture frame, and reads the slideshow island directly from the composition. When that ships, most of what follows collapses and normally authored compositions just work.

Until then, a standalone slideshow opened via the bare player bundle must work around three facts:

1. The composition must expose a seekable `window.__timelines.root` timeline. Anything outside that seek path, such as Three.js loops or imperative entrance effects, must be self-driving.
2. `<hyperframes-slideshow>` reads the slideshow island from its **own innerHTML** (the wrapper element), not from the composition the player loads. The island must be duplicated into the wrapper.
3. The composition runs in the player's **iframe**; user keypresses and pointer events land on the **parent page**. Wrapper-owned SFX/global audio should live in the parent, where the activation token is reliable. Normal slide media stays in the composition and is stopped by the slideshow player on slide exit.

Full code for the larger patterns lives in the detail files listed at the end; this document keeps the rules.

## 2. The parent wrapper

The parent page hosts the two dist bundles, wraps the components, duplicates the island, and owns all wrapper audio. For public or user-facing generated projects, make it the root `index.html` so opening the project runs the slideshow, and put the raw composition at `composition/index.html`. Repo examples may call it `demo.html`; that is a reference pattern, not the preferred handoff.

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>My Deck — Slideshow Demo</title>
    <!-- Global builds register both elements; no import map needed. -->
    <script src="../../../packages/player/dist/hyperframes-player.global.js"></script>
    <script src="../../../packages/player/dist/slideshow/hyperframes-slideshow.global.js"></script>
    <style>
      *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
      html, body { width: 100%; height: 100%; overflow: hidden; background: #111; }
    </style>
  </head>
  <body>
    <!-- tabindex="0" is critical: keydown (ArrowLeft/Right, Space,
         Backspace) binds to the element; without focus arrows are dead. -->
    <hyperframes-slideshow tabindex="0"
      style="display: block; position: relative; width: 100vw; height: 100vh">
      <hyperframes-player interactive
        style="position: absolute; inset: 0"
        src="composition/index.html"></hyperframes-player>

      <!-- DUPLICATED ISLAND — keep in sync with the composition's island.
           Update this copy whenever slides/fragments/hotspots/sequences change. -->
      <script type="application/hyperframes-slideshow+json">
        {
          "slides": [
            { "sceneId": "scene-one", "notes": "..." },
            { "sceneId": "scene-two", "notes": "...", "fragments": [8.3, 8.6] }
          ],
          "slideSequences": [
            { "id": "branch-one", "label": "Branch label",
              "slides": [{ "sceneId": "branch-scene", "notes": "..." }] }
          ]
        }
      </script>
    </hyperframes-slideshow>
    <!-- Built-in nav capsule renders Present; add no wrapper-level button.
         Wrapper audio player lives here — see §6. -->
  </body>
</html>
```

`interactive` is required for decks with clickable page content or media controls. Without it, iframe pointer events are disabled by the player shell and a click on the composition can be read as a player play/pause toggle instead of a slide interaction.

### Per-slide `autoplay`

`"autoplay": true` on a slide plays that slide's first `<video>` from the start when the presenter lands on it. The slideshow still holds — it never auto-advances — so autoplay only saves a manual play click. Use it when the video **is** the slide's primary content and its natural end is the cue to advance (cold-open promo, demo clip). Do not use it for background/ambient loops or footage the presenter talks over; those start on the presenter's own cue via `interactive`. One autoplay clip per slide.

### Presenter media bridge, visualizers, notes

Presenter/audience mode syncs slide position over a deck-scoped `BroadcastChannel`. If the presenter must play, pause, seek, mute, or change rate on composition media, mirror those **native media events** over the same channel (`"hf-slideshow:" + location.pathname`); the media element is the source of truth, never a custom button's private state, and only the presenter publishes. A `BroadcastChannel` message carries no user activation into the audience window, so audience playback tries muted first; if `media.play()` still rejects while `currentTime` updates land, stop chasing `timeupdate`, show an audience-side unlock control, store the latest play intent, and retry it after a click/key gesture. Audience muted autoplay is a local workaround, never published back. Full bridge code: `standalone-media-bridge.md`.

Custom waveform/beat-grid/canvas/timeline visualizers wire to the native media element, keeping native and custom controls, presenter sync, slide-exit cleanup, and global mute in one event path. Do not use `requestAnimationFrame` in compositions for media sync (lint rejects wall-clock loops); prefer `requestVideoFrameCallback()` with native `timeupdate`/seek events as fallback. Use a dedicated marker such as `data-media-sync-wired` — never reuse one flag (e.g. `data-wired`) for both "timeline DOM rendered" and "media listeners attached", or pre-rendered HTML skips listener setup. Code: `standalone-media-bridge.md`.

The shared `<hyperframes-slideshow>` presenter already renders notes as an editable textarea stored in `localStorage`; do not add deck-specific note editors when it is available. Interim custom wrappers must use the exact storage contract in `standalone-media-bridge.md` so notes migrate cleanly: prefix `hf-slideshow:presenter-notes:v1:`, deck key from `notes-storage-key` or page/title/player-src, and clearing the textarea saves an empty string rather than removing the value (a presenter may intentionally blank a manifest note).

## 3. Playhead-driven scene visibility

Without the engine, a `root` GSAP timeline on the composition's own clock drives scenes: the visibility controller reads `window.__timelines.root.time()` via `onUpdate` and shows only the active scene (`opacity`/`visibility`/`pointerEvents`; `opacity: 0` alone still blocks clicks). Scene frames are 1920×1080 and hidden at rest; the first scene's elements carry their final non-hidden state (`content-visible-at-rest`), and the controller calls `updateVisibility(0)` synchronously on load so the deck is never blank. The root timeline is paused with a single `tl.to({}, { duration: totalSeconds })` establishing the seekable range. Scene backgrounds must be `transparent` if a Three.js canvas sits behind them; body/html background and scene inline `background` set the visual fill. Full scene/root/controller code: `standalone-composition.md`.

For converted source pages, preserve the original visual design, motion language, interactive and media behavior, and presentation affordances as closely as practical. Port source widgets exactly where practical — custom canvas players, waveform/timeline decorations, expanding rings, playheads, hover states, event wiring are source material, not optional polish. Audit for atypical movement: scroll-scrubbed cameras, parallax, pinned sections, horizontal scrollers, section snapping, translated/scaled world layers, zoom-to-element navigation. Scroll is often the transition trigger, so extract its progress stops, easing, and camera/focus states and re-host that motion on slideshow navigation (timeline positions, fragments, reusable harness hooks). Do not recreate literal page-scroll inside a slide; translate it into camera travel/zoom between focus areas. If the same mechanics recur across decks, move them into the player or this harness instead of copying a fragile one-off.

Navigation seeks straight to each slide's hold frame, bypassing in-timeline interpolation, so a scroll/camera deck can compute correct positions and still jump. Add an explicit standalone navigation-camera transition for manual slide changes (CSS transform transition on `#world`, animated only on a between-slide jump while `window.__hfCameraTransitionsEnabled` is set by the wrapper after the iframe is available), while keeping timeline seeks static and deterministic: disable it for measurement, initial load, resize, and validation/render seeks, and never depend on CSS transitions for rendered video. Code: `standalone-composition.md`.

Before validation, resolve source font variables. Lint accepts concrete generic stacks (`system-ui, sans-serif`, `ui-monospace, monospace`) or real `@font-face` declarations pointing at local files — not `font-family: var(--f-body)` / `var(--f-mono)`.

## 4. Imperative entrances and fragments

Seek-timeline tweens never fire without the engine, so fire imperative `gsap.from()` entrances each time a scene becomes active; they run on GSAP's own ticker, independent of the playhead. Mark entrants `[data-anim]` (eyebrows, headlines, subheads, card grids), animate with `overwrite: true` so rapid slide changes cancel in-flight tweens.

Fragment reveals use playhead-crossing: the controller fires an animation the first time the playhead passes each fragment's absolute hold-time, and resets fragment state on scene re-entry. Fragment items start `opacity: 0` in CSS and the entrance driver does not touch them until crossing. Bunch hold-times within the first 300–500 ms of the scene so successive ArrowRight presses feel like snappy sequential reveals. Code: `standalone-composition.md`.

## 5. The scenes bootstrap postMessage

`<hyperframes-slideshow>` needs each scene's time range to map a `sceneId` to a playhead position; without the engine injecting it, the composition posts it manually ~300 ms after load — from the composition, not the wrapper:

```js
parent.postMessage(
  { source: "hf-preview", type: "timeline",
    durationInFrames: totalSeconds * 30, scenes },
  "*",
);
```

`scenes` lists **every** scene — main line, branch, and hotspot-only — with `id` matching `data-composition-id` and `start`/`duration` in seconds; branch scenes go last and are not in the island's main `slides` array. Omitting any scene means the component cannot seek to it. Full code: `standalone-composition.md`.

## 6. Audio/SFX — built-in mute via `<hyperframes-slideshow sound>`

Wrapper-owned SFX lives in the parent: browsers require user activation for `AudioContext`/`play()`, an unclicked iframe is often autoplay-blocked, and the user's keypress lands on the parent. Normal slide media stays in the composition; the player stops it automatically on slide/sequence changes via `hyperframes-player.stopMedia()` (iframe `<video>`/`<audio>`, runtime WebAudio, parent proxies adopted from iframe media). Same-slide fragment reveals do not stop media, and global/deck-level parent audio such as `audio-src` is left alone — do not hand-roll per-slide cleanup for regular players.

Every copied `<video>`/`<audio>` with a `src` must be timed for HyperFrames ownership — `data-start`, `data-duration`, `controls playsinline preload="metadata"` — with `data-has-audio="true"` only for audible media (muted loops omit it) and never `preload="none"`. Iframe media belongs to the iframe's DOM realm: parent fallback code must not use the parent's `el instanceof HTMLMediaElement` (it fails in real browsers and leaves videos audible); use `el.ownerDocument.defaultView.HTMLMediaElement` or a tag/duck-type guard before setting `muted` or calling `pause()`.

Add the `sound` attribute to `<hyperframes-slideshow>` and the component renders a speaker button as the leftmost nav-capsule item, tracks `muted` (default `false`, getter exposed, reflected as `data-hf-muted`), applies it globally to child player media and top-level page media, and dispatches `CustomEvent("hf-sound", { detail: { muted }, bubbles: true, composed: true })` on toggle. Browser-check that every composition media element reports `muted: true` after clicking it. Without `sound`, the control is hidden. Never add a mute button inside the composition (the `#sfx-mute` coral pattern is removed).

The composition posts cues unconditionally — `parent.postMessage({ type: "hf-sfx", name }, "*")` with names `advance`, `back`, `branch-enter`, `fragment` — and the parent gates on mute. Wrapper `new Audio(...)` clips are not in the DOM, so the parent mirrors `hf-sound` onto each clip, preloads them (`sfx/*.mp3`, volumes ~0.4–0.45), and primes them on the first parent keydown/pointerdown/click (play at volume 0, pause, reset, restore) so later plays are instant and allowed. Full code: `standalone-audio-threejs.md`.

Source SFX with `npx hyperframes media-use resolve --type sfx --intent "<whoosh | click | transition>" --project .` (Openverse CC0/CC BY, bundled library offline; CC BY credits land in `CREDITS.md` beside the files), copy them to a local `sfx/` directory next to the wrapper, and reference by relative path. Never fetch SFX at render time — the determinism rule forbids runtime network requests; pre-download and commit them.

## 7. Three.js (optional)

Ambient Three.js behind the slides follows these rules (full setup and scrim CSS in `standalone-audio-threejs.md`):

- **Own rAF loop**, independent of the seek timeline and playhead.
- **One persistent canvas**, created once; update geometry/materials in place per scene.
- **Guard renderer creation**: WebGL may be unavailable (software-GL, some CI). Create inside try/catch once, silence `console.error` during creation and restore it in `finally`; on failure hide the canvas, expose no-op stubs, and do not start the loop.
- **Full-bleed behind content**: canvas fixed at `z-index: 0`, `pointer-events: none`; scene frames at `z-index: 1` with `transparent` backgrounds.
- **Scrim on the text container**, not the scene frame: a radial gradient opaque where type sits, transparent at the edges so 3D shows in the margins.
- **Mood hook**: expose `window.__threeApplyMood(sceneKey)` so the visibility controller switches particle colors, sub-objects, or clear color per active scene, with a fallback mood and an initial application.

## 8. Foot-gun checklist

| Failure | Symptom | Fix |
| --- | --- | --- |
| Island not duplicated in wrapper | No chrome, counter, or prev/next | Copy the island `<script>` verbatim into `<hyperframes-slideshow>` in the wrapper |
| Wrapper SFX in the iframe | Transition sounds silent | Move SFX + unlock to the parent; post `{type:'hf-sfx',name}` from the composition |
| No self-clock in composition | Frames stacked / wrong slide at load | Add root timeline + `onUpdate` visibility controller (§3) |
| Content `opacity:0` with no engine | Blank slides | Call `updateVisibility(0)` synchronously on load |
| Keydown element without focus | Arrow keys dead | Add `tabindex="0"` to `<hyperframes-slideshow>` |
| Opaque scene background over Three.js | 3D never visible | `background: transparent` on `.scene-frame`; fill on the text scrim |
| WebGL creation spams headless errors | Console noise, loop starts anyway | Silence `console.error` during renderer creation, restore in `finally`, guard loop on success |
| Branch scene missing from manifest | Hotspot navigates to blank slide | Include every scene in the `postTimeline()` `scenes` array |
| Bright 3D/content in nav-capsule zone | Element bleeds behind the nav pill | Keep bottom-right ~360×140px clear; add a background-matching gradient where a mood is bright there |
| Visualizer on its own timer | Canvas/playhead drifts from video | Drive from media events and `media.currentTime`, no independent clock |
| One `data-wired` flag, two meanings | Pre-rendered HTML skips media listeners | Separate markers, e.g. `data-timeline-rendered` / `data-media-sync-wired` |
| Presenter media not bridged | Audience follows slides, not play/seek/mute | Mirror native media events over `BroadcastChannel("hf-slideshow:" + location.pathname)` |
| Remote play blocked in audience | Time jumps, video never plays | Muted first; on rejection show audience unlock, stop chasing `timeupdate` |
| Audience muted autoplay publishes back | Presenter audio mutes/cuts out | Publish only from presenter; audience mute is local |
| Copied media lacks timing | Lint errors, preview/render diverge | `data-start`, `data-duration`, `data-has-audio="true"` if audible; no `preload="none"` |
| Source font CSS variables kept | StaticGuard font-family errors | Concrete render-safe stacks or local `@font-face` |
| Converted scroll/camera source jumps | Correct focal points, snapping nav | Standalone camera transition; off for measurement, load, resize, validation seeks |

## Detail Files

- `~/workspace/custom-skills/slideshow/references/standalone-media-bridge.md` — full presenter/audience media-bridge, media-visualizer, and editable-notes code; open with `muse.read` when implementing any of those (§2).
- `~/workspace/custom-skills/slideshow/references/standalone-composition.md` — full camera-transition, scene-visibility, entrance/fragment, and scenes-postMessage code; open with `muse.read` when building the composition (§3–5).
- `~/workspace/custom-skills/slideshow/references/standalone-audio-threejs.md` — full mute/SFX parent player and Three.js setup/scrim code; open with `muse.read` when wiring wrapper audio or a 3D background (§6–7).
