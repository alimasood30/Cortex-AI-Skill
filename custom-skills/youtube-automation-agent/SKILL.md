# YouTube Automation Agent (darkzOGx)

Open-source, self-hosted Node.js agent that runs a YouTube channel end to end:
researches topics, writes scripts, generates narration and visuals, assembles real
MP4s, writes titles/descriptions/tags, schedules approved videos, and learns from
analytics. Nothing is published without the user's approval.

- Repo (cloned): `~/workspace/youtube-automation-agent` — darkzOGx/youtube-automation-agent, MIT, v2.11.0, Node.js >= 18.17
- Upstream: https://github.com/darkzOGx/youtube-automation-agent

## Install

```bash
cd ~/workspace/youtube-automation-agent
npm install
npx playwright install chromium   # renders slideshow videos; on Linux add --with-deps
npm run walkthrough               # explains each provider, tests keys, connects the channel
npm start                         # dashboard at http://localhost:3456
```

FFmpeg comes with `npm install` via `ffmpeg-static`. Check readiness in the
dashboard under **Production readiness > Run verified check** — it makes small
live text/narration requests, checks channel access, and builds a test MP4
without uploading anything.

## Credentials needed (never ask for a password in chat)

- YouTube Data API v3 + YouTube Analytics API enabled in Google Cloud Console.
- OAuth 2.0 client of type **Desktop app**, saved as `config/credentials.json`.
- Under Google Auth Platform → Audience, add the channel owner's Google account
  as a **test user**, or sign-in fails with `Error 403: access_denied`. In Testing
  mode Google expires the sign-in after 7 days.
- At least one text provider key in `.env` (copy from `.env.example`):
  `GEMINI_API_KEY` (free tier for text and narration — the user has Google AI Pro),
  or OpenAI / OpenRouter / DeepSeek / Kimi / MiMo / GLM / MiniMax.
- Optional: `ELEVENLABS_API_KEY` for narration, image/video provider keys for
  generated clips. Default video is a free local slideshow (`VIDEO_PROVIDER=slideshow`).

## The seven agents (`agents/`)

- `content-strategy-agent.js` — topics, trends, competitors, content plan
- `script-writer-agent.js` — hook, narrative, CTA, metadata
- `production-management-agent.js` — narration, visuals, MP4 assembly
- `thumbnail-designer-agent.js` — thumbnails
- `seo-optimizer-agent.js` — titles, descriptions, tags
- `publishing-scheduling-agent.js` — schedule and upload approved videos
- `analytics-optimization-agent.js` — 24-hour and 7-day results, next move

Run one at a time with `npm run agent:strategy` etc., or use the dashboard's
**Autonomous operator**: describe the channel, choose **Activate & run now**.
Finished videos wait in **Pipeline** for review and approval.

## Built-in schedule (server local time, starts with `npm start`)

- 06:00 daily — content generation, per the active channel strategy
- Every 15 min — publishing queue
- 09:00 daily — analytics collection
- 22:00 daily — optimisation
- Every 4 hours — comment sync and growth-experiment refresh
- Sundays 08:00 — weekly strategy review

## Studios that matter for this user

- **Shorts Repurposing Studio**: turn an approved video into three 9:16 Short
  drafts with burned-in captions, reusing existing media — no new generation
  credits spent. Use this for the GTA 6 Shorts workflow.
- **Content review**: quality checks, metadata edit, approve / save / reject /
  regenerate per video. Simulated or placeholder media is marked and can never
  be approved or uploaded.
- **Scene Repair Studio**: edit, reorder, lock, replace, or regenerate one scene.
- **Evidence desk**: link each factual claim in the script to a verified source
  before approval.
- **Learning loop**: compares 24-hour and 7-day results with the channel's own
  history and proposes changes for the user to approve.
- **Audience Engagement Studio**: comment sync, reply drafts that post only
  after the user approves them.

## Rules for this user's channel (NextGen Insight)

- Channel: **NextGen Insight**, @NextGenInsightYT,
  https://www.youtube.com/@NextGenInsightYT, Gmail mam12140@gmail.com.
- Audience is US + Europe. Daily upload slot: 12:00 PM US Eastern =
  6:00 PM CET Europe = 10:00 PM PKT.
- **Never publish without the user's approval.** Every video waits for the user
  to review it first. Do not turn on full autonomy, and do not skip the
  fact-review and media-rights checks.
- **Only free tokens / free tiers.** Stop when the free limit ends; use no paid
  allowance, paid video seconds, or paid provider without explicit approval.
- **Commentary is in the user's own personal voice only.** Never clone another
  streamer's voice, and never substitute a TTS voice for the user's voice.
  The only way to get the user's voice in a video is their actual recorded
  voice note, mixed in as the commentary track. Write the script in their
  tone (first person, as if playing, short excited/impressed/curious bursts
  with gaps) and ask them to record it.
- Gameplay only, no intro/hook/end card unless the user asks. English
  subtitles, streamer facecam removed.
- Clips from another streamer's stream are reused content: they can draw a
  copyright claim or a monetization rejection. Added commentary and editing
  help but do not guarantee monetization. Never promise views or monetisation.
- Never ask for a password in chat; email only, secure sign-in.

## Troubleshooting (from the repo)

- `Missing credentials for: an AI provider` — configure any one text provider
  with `npm run walkthrough`. OpenAI is not required.
- Google sign-in `Error 403: access_denied` — add the Google account as a test
  user under Google Auth Platform → Audience.
- No video produced, or marked simulated — read the ✗ lines in the startup
  capability check, and make sure `npx playwright install chromium` ran.
- Full docs: `docs/features.md`, `docs/providers.md`, `docs/api.md`,
  `docs/troubleshooting.md` in the repo.

## Current state (2026-11-20 00:13 PKT)
- OAuth complete; server healthy, `setupRequired: false`, all 7 agents loaded, daily automation active. Nothing publishes without user approval.
- **Text model:** `gemini-3.8-flash` (default) returned 503 "high demand" on 2026-11-20 and both strategy + script fell back to generic template filler — that job was cancelled. `config/credentials.json` now has `"gemini": {"model": "gemini-3.5-flash-lite"}` (API key still from `.env`); server restarted and Gemini initializes with the lite model. Retry generation with this model.
- **Gemini image generation (`gemini-3.1-flash-image`) is NOT on the free tier** — 429 RESOURCE_EXHAUSTED, needs billing on the owning Cloud project. Visuals/thumbnails fall back to simulated/template assets. Use Canva (Pro) for real thumbnails instead.
- **Canva:** connector exists (`/opt/hatch/bin/canva`) but was `not_connected` as of 2026-11-20 00:19 PKT. Connect link: https://agent.meta.ai/connectors/connect/canva — user must connect their Canva Pro account first.
- **Antigravity:** no connector/skill exists; it is a desktop IDE on the user's own computer and cannot be used from this VM.
