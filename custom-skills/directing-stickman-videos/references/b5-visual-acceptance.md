# B5 optional strict visual acceptance: candidate, evidence, independent review

## Scope: explicit formal QA, not the default preview

Ordinary previews use the [default first-preview workflow](b5-first-preview.md): one candidate playback review, compact findings, local repair. Do not load this protocol or its receipts merely for a 10-second preview. Use it only when the user explicitly requests strict independent QA or a stated delivery contract requires formal evidence-bound acceptance. It never implies user acceptance.

It applies to the **new B5 candidate selected for formal acceptance**, any language/ratio, strengthening B5 without creating a Skill or changing B1–B4. Accepted baseline composites keep their historical acceptance; reusing assets/code does not transfer it to a new encode.

## Separate technical success from visual acceptance

`check`, `validate` and `frames` establish only their stated technical checks. Hashes, fixed-length bones, a valid cue ledger, changing pixels and a successful encode cannot establish a good visual-event relay, causal acting, natural arms or readable animated captions. Do not describe any of them as visual approval.

`encode` creates a candidate MP4 and `candidate.json` with status `pending_visual_review`; it does **not** create `delivery.json`. An optional `--approval-note` records a real request or approval origin, with its actual scope. It cannot approve unseen media, certify review or change candidate status. Never fabricate one to make a command run.

Technical quality, independent visual acceptance and final user acceptance are separate records. The user's approval of a face, script, preview, budget or previous version must not be relabeled as approval of the final film. A film remains pending whenever review is missing, unavailable, inconclusive or failing. Templates start `unknown`; a seal, plan text, masked picture or old render never passes — every result requires actual observation of current media.

## Strict execution recipe

Route: **study latest filled Mei example + approved relay film + CrazyMei + Spider → independent storyboard rehearsal → pre-code plan-lock → author → final-PNG review → encode internal candidate → extract evidence → independent media review → preview-ready → user preview / full accept**. Both ratios use the same three targets; Jensen is historical only. Approved references are landscape — in portrait apply the same standard with native geometry (vertical trajectories/depth, reserved caption/presenter space), never a scaled/cropped landscape stage; author and review each ratio separately, reusing approved identity, narration and semantic timing.

1. **Study and design before code.** Read the filled Mei example in full; study its exact approved film, the worked takeover implementation, and CrazyMei and Spider complete — not posters or code alone. Run `reference-study` and record actual observation (playback vs decoded frames, listening truthfully; a contact sheet is not watching), complete `current_story_sequence` per action (`referent`, `preserved_identity_cues`, `visible_information_gain`), lock the actor model against the source at the same head diameter, and write the scene template, action cards, `scene/visual-plan.json` and `scene/preview-plan.json` before implementation. Fields, quality table, design rules and preview-plan schema: [study/design detail](../../../b5-strict-study-design-detail.md).
2. **Rehearsal, then plan-lock.** A fresh reviewer reads neutral-ID storyboard images before script/brief/plans/intended nouns, saves that reading, then compares it with intent and the three targets. Every event, the whole sequence and every disposition must pass, or revise and re-review; unavailable review stays unperformed/internal. Run `plan-lock` before choreography code — never retroactively pre-code; revisions lock with `--previous` before editing. Schema and older-project rules: [rehearsal/plan-lock detail](../../../b5-strict-rehearsal-planlock-detail.md).
3. **Author, then exact final PNGs before encode.** Fix weak staging internally; stills locate defects, continuous playback judges them. One fresh reviewer sees only neutral crops from the current final PNGs, saves/seals that reading (`png-review-pack`, `png-first-read-seal`), then receives brief/plans and exact full compositions (`png-review-check`), including caption reveal/settled states and both sides of every replacement. Masked images, `qualityFrame` and plan text cannot establish caption grouping or composition. Commands, masks and phase-2 completion: [PNG/preview/revision detail](../../../b5-strict-png-preview-revision-detail.md).
4. **Encode, evidence, media review, preview-ready.** Strict PNG arguments make `encode` validate that review before FFmpeg; output is still only `pending_visual_review`. `review-pack` extracts evidence from the final MP4, a separate reviewer does the two-stage review below, and `preview-ready` binds candidate/evidence hashes and the plan checkpoint. Only a passing receipt makes it eligible as the requested preview, user acceptance pending. No plan lock means internal diagnostics only.

### Independent storyboard rehearsal before plan-lock

Step 2 above; schema in the [rehearsal/plan-lock detail](../../../b5-strict-rehearsal-planlock-detail.md). The image-first discipline recurs at storyboard, final-PNG and encoded-candidate stages: save the unprompted reading before revealing intent, never replace it, and disposition every `unknown`/`fail` separately citing image and neighbors. A reasonable transitional fragment or still's limit can be nonblocking when the sequence supports it; ambiguous principal shape, missing connection or failed contact is a defect intent text, a label or an inset cannot repair.

### Review the exact final PNGs before encode

Step 3 above; commands and completion in the [PNG/preview/revision detail](../../../b5-strict-png-preview-revision-detail.md). PNG review does not establish dynamics, listening or AV synchronization; those remain required on the encoded candidate, including its own fresh image-first reading.

## Plan complete coverage before extraction

`scene/visual-plan.json` is tied to the approved original-speed voice, actual word timings and exact native ratio, and covers the **entire timeline** (no gap over one project frame):

- Every main left-stage event: stable ID, narration anchor, continuous interval, kind — `physical` for force/contact with before/anticipation/contact/extreme consequence/delayed response/recovery, explicit `visual` for reveals/replacements/transformations/emphasis/transitions with ordered samples and before/after/handoff, never fictional mechanics. Actor/support/grip/deformation where present; readable holds inside their event with purpose/exit; no cherry-picked clips or invented motion.
- Every caption group: actual text, language, speech interval and semantic reveal units tied to consecutive transcript word indices covering the source exactly once, in order, with entrance, emphasis and hold defined and verified in continuous playback. Headings are separate.
- The full film: transitions, uncovered moments, pacing, composition, sound, continuity. Contact sheets and selected clips do not establish whole-film viewing. Manifest `reason`/`semantic_review`/`sound_review` text is context, not a substitute for coverage, media or observations.

## Build evidence from the final candidate

`review-pack` extracts from the **final encoded MP4** only — not substitute renders, a checker animation or an earlier preview. Full extraction rules: [schemas detail](../../../b5-visual-acceptance-schemas-detail.md).

- Per event: kind-specific samples plus a continuous silent left-stage crop with lead-in/out, watched at normal speed after the samples, containing the complete visual, actors/props and extremes. Hiding a bad contact, path or transition invalidates the evidence.
- Per caption group: before/reveal frames per unit, peak/settle samples for marked emphasis, and a continuous caption clip **with actual audio**; a sample named “peak” or a static glyph proves neither emphasis, animated reveal nor speech timing.
- The candidate itself for complete audiovisual playback; local clips diagnose, they do not replace it.

Preserve `evidence.json`, exact candidate/project/plan/transcript/file hashes and command outputs; artifact IDs/paths come from the ledger (`source-video` binds the complete candidate path/hash) and are never invented. Do not edit extracts, swap in a better take, or trim a failing phase while keeping its manifest. Keep candidate, evidence, review and delivery **outside the production project** (a `review.json` inside changes the fingerprint), in fresh output directories, preserving prior versions.

## Review record and binding

Exact field tables, label/timing rules, unknown templates and observation requirements: [schemas detail](../../../b5-visual-acceptance-schemas-detail.md). Essentials:

- Plan locks transcript `{path, sha256}` (relative to `scene/`), `stage_region` and caption region; unique action/group IDs. Physical phases: six strictly increasing times, distinct frames, `consequence` is the extreme. Visual phases: at least two ordered samples, first `before`, last `after`, distinct visible states. Caption unit text matches its consecutive transcript tokens; flattened word indices equal the complete source order exactly.
- Review (`schema: 1`) records actual reviewer (`id` ≠ `author_id`, `kind`, `method`, `independent: true` — labels alone do not make self-review independent), candidate/evidence SHA-256, all three baseline comparisons with concrete observations, and `full_playback` (`silent_stage`, `complete_mix`, `captions_with_audio`) whose merged viewed ranges cover `0` to duration at frame precision.
- Every action/group appears with kind-specific checks (physical `causality/body_motion/arms_pose/contact/effects/recovery/pacing`; visual `meaningful_change/composition/richness/effects/readability/pacing`; captions `segmentation/reveal/emphasis/shaping/timing/readability`); `blocking_issues` empty to accept.
- Every result: `status` plus concrete `observations` (`at`, `detail`, existing ledger `evidence_ids`, inside the interval), each action criterion citing `action-<id>-continuous` and each caption criterion `caption-<id>-continuous`; phase PNGs are additional only. Pure status words (“pass”, “ok”, “通过”, “正常”, “已检查”) are rejected.
- Start unperformed checks `unknown` with empty observations (copy `review-template.json` to external `review.json`); replace only after real inspection. Never copy another film's timestamps, hashes, IDs, ranges or observations, or edit hashed evidence.

## Independent reviewer: observe, then decide

Two stages. First, before script, brief, plans/cards, intended nouns or prior verdicts, view neutral-ID images extracted from this encoded candidate (titles, captions, intent labels, descriptive filenames hidden; retain words that are themselves the event) and save an unprompted subject/relation/action-state/alternate-readings record bound to the actual extracted-image IDs, covering each event's result. Never replace that first reading with a later corrected one. The reviewer must be fresh to this render's intended reading; every render needs new observation, not “unchanged relative to v3” or an inherited pass.

Second, reveal files, brief, action cards and language context; record whether the saved reading needed correction; inspect the evidence, the three complete target composites and the complete encoded film. Author, renderer, tests or a generated checklist cannot self-certify. Record identity/type and playback coverage; an Agent uses visual/audio capability, not code, metadata or filenames. PNG/relay observation does not certify motion, pacing or sound — unperformed AV checks remain `unknown`.

Mark `pass` only what was observed, `fail` a visible defect, `unknown` anything unavailable, ambiguous or unperformed, with concrete observations located in the evidence. Any `unknown`, `fail`, missing item, blocking issue or incomplete playback prevents acceptance. Never paste preset “all pass” wording or copy another version's review.

### Every main event must pass

Full wording: [review-criteria detail](../../../b5-strict-review-criteria-detail.md). Gates:

- **Relay and meaning:** the pictured lead actually takes over from the former tableau (silhouette/scale/hierarchy evidence, not a JSON label, local gesture, zoom, repeated action or new labels). Judge handoff, visible state/action change and explanatory result separately. Graphic/part-only leads are valid with compact ownership cues; no whole actor or fixed event quota is required. Storyboard rehearsal does not prove the renderer implemented it.
- **Whole duration:** through the picture end, including after speech ends — supported consequence, delayed tails and a readable result or next handoff. Recap/comparison graphics need a purpose in the current words; parking the same tableau to fill time fails, an earned result hold does not. Never invent events or motives to fill time.
- **Visual events:** the declared transformation/reveal/path, hierarchy, secondary motion, readable result/hold and exit must actually appear; words/graphics may lead and need no fictional force, but `kind: visual` never exempts real physical action from anatomy/contact review.
- **Referent and relation:** crops, enlargements and substitutions retain distinguishing contours and ownership/support/contact context, resolved in the dominant image at delivery size — a label, inset, fine connector or earlier wide shot cannot repair a significant alternate reading, which fails or stays `unknown`. Check the continuous handoff, not only thumbnails.
- **Information gain:** a relevant observable state, temporal relationship or unresolved comparison becomes legible against `visible_information_gain`; a magnifier, arrow or time label on an unchanged tableau is not enough. Preserve spoken uncertainty; record defects under the existing checks.
- **Physical acting and any figures present:** setup → anticipation → contact/constraint → consequence → delayed response → recovery as one chain, with visible body/balance/location/silhouette/freedom change; weight, direction, hand/prop/ground contact, material response and effects agree (floating grip, teleportation, uniform bounce, unexplained shake fail). Arms/hands have a visible task, support or force with credible entry, follow-through and exit — no both-arms-raised, pinned-angle or repeated-wave defaults, duplicate limbs, sliding shoulders or rigid symmetry; normal stillness is allowed, random motion is not a repair. Squash/stretch recovers cleanly or is story-justified; extremes, titles, captions and presenter stay legible and uncropped.

### Every caption group must pass, in every language

Full wording: [review-criteria detail](../../../b5-strict-review-criteria-detail.md). Gates:

- **Semantic continuity:** group at speech pauses and complete dependencies — noun phrases, modifiers, verb–object, phrasal verbs, names and number–unit pairs stay together; never clear a preposition or subordinate introducer before its continuation (e.g. clearing `Wait until` before `the light turns green` strands the thought). Split only at genuine semantic breaks, never by fixed characters/words/duration or English tokens, and inspect adjacent full-composition states across every replacement.
- **Reveal, emphasis, hold:** semantic units reveal progressively in the actual voice rhythm, the key phrase gets a readable motivated emphasis that develops and settles, and the hold is long enough to read. A static whole sentence, per-character flashing, constant/equal popping, abrupt disappearance or effect obstruction fails.
- **Shaping and timing:** actual script and licensed glyphs (CJK, Arabic joining/bidirectional order, combining marks), complete shaped units never fragmented, no missing-glyph boxes, separated marks or wrong reading order. Match the approved audio with no omitted, duplicated, reordered or overlapping words; safe bounds, contrast, scale, unobscured text, maximum three semantic lines.

The reviewer must also check the complete encoded film with sound: presenter identity and acting, narration continuity, material SFX at contacts, speech intelligibility, native-ratio composition and transitions. Record actual listening; waveform analysis or metadata cannot substitute for it.

## Accept or return for local repair

Run `accept` only with the candidate, evidence directory, completed independent review and `--preview-ready /absolute/preview-ready-directory`; the receipt binds the same candidate/evidence and a genuinely pre-implementation plan checkpoint. Preview readiness is a prerequisite, not a substitute for the full review. Mismatched fingerprints, altered/missing evidence, incomplete coverage, any non-pass criterion or unresolved blocking issues must reject. Only then is `delivery.json` created (`visual_review_passed`, `user_acceptance: not_inferred`), bound to the exact reviewed bytes and report. A command cannot authenticate honesty; truthful actual-media review remains mandatory.

Any change to candidate, relevant project input, plan, evidence or review invalidates the binding. Repair the failed interval/language within scope, reuse unaffected approved assets/audio, encode a new candidate, and rebuild/review affected evidence plus the full film — never rename a file or copy approval text to make an old report current.

After a real strict review, a local pose/shape repair may use incremental `png-revision-review-pack`: inherit only individually passed items whose full dependencies (complete image, neutral crop, necessary states, adjacent images) are unchanged — never an old `unknown`/`fail` or overall result. Script, timing, plan, layout or crop changes require full re-review; the same independent reviewer confirms local scope and that the original blocker is resolved in current context; a direct wrapper runs updated `png-review-check ... --png-revision REVISION_JSON` last before FFmpeg. That receipt allows only the current internal encode, not a cold-start pass, user approval or proof of full playback/listening. Full rules: [PNG/preview/revision detail](../../../b5-strict-png-preview-revision-detail.md).

If required material cannot be watched/heard, leave the candidate pending and state the missing check. Record the user's real response separately; never claim acceptance of an unseen film. Deliver MP4/preview with its verified absolute folder link, review status and remaining gaps; publishing needs its own authorization.

## Detail Files

- [b5-strict-review-criteria-detail.md](../../../b5-strict-review-criteria-detail.md) — full main-event and caption criteria; open with `muse.read` when judging events/captions or disputing a pass/fail call.
- [b5-visual-acceptance-schemas-detail.md](../../../b5-visual-acceptance-schemas-detail.md) — plan-coverage/evidence rules and exact `visual-plan.json`/`review.json` schemas; open with `muse.read` when planning, extracting evidence, writing either file or fixing a validator rejection.
- [b5-strict-study-design-detail.md](../../../b5-strict-study-design-detail.md) — target study, quality table, actor-model lock, pre-code design/caption grouping and `preview-plan.json` schema; open with `muse.read` at the start of strict QA, before choreography or code.
- [b5-strict-rehearsal-planlock-detail.md](../../../b5-strict-rehearsal-planlock-detail.md) — rehearsal procedure, `relay-rehearsal.json`/disposition fields, `plan-lock` rules; open with `muse.read` when rehearsing/locking.
- [b5-strict-png-preview-revision-detail.md](../../../b5-strict-png-preview-revision-detail.md) — final-PNG review commands/completion, `preview-ready` binding, local `png-revision` rules (Chinese); open with `muse.read` before first strict encode, preview-ready, or a local repair.
