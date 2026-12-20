[**🇺🇸 EN**](README.en.md) · [🇨🇳 简中](README.zh-CN.md) · [🇯🇵 日本語](README.ja.md) · [🇰🇷 한국어](README.ko.md) · [🇫🇷 FR](README.fr.md) · [🇧🇷 PT-BR](README.pt-BR.md) · [🇹🇷 TR](README.tr.md) · [🇮🇩 ID](README.id.md) · [🇪🇸 ES](README.es.md)

# 🎬 Stickman Video Director

**Send your AI agent one message — get back a finished stickman video** for a faceless channel: script, voiceover, captions, and sound, in 18 styles (A1–A9 and B1–B9), for Claude Code, Codex, and other agents that can read and write files and run commands. No After Effects and no monthly SaaS subscription. Source at https://github.com/kaomei/stickman-video-director. A detailed tutorial is in the [X guide](https://x.com/AveryRunsAI/status/2124444676937621723).

Flow: one message → approve script and preview → finished video. Start from an idea, an article, a web link, or a complete script; both modes support short and longer videos, `16:9` landscape or `9:16` portrait, with captions, voiceover, background music, and sound effects configured to the style.

<a id="creation-modes"></a>

## Two creation modes

| | A · Model Engine | B · Code Engine |
|---|---|---|
| Concept | Prompts and storyboards go into video generation models that render fluid clips directly | Layered visual assets are generated, then code animates, composes, and renders locally |
| Strengths | Fluid natural motion, cinematic lighting and dynamics | Stable character consistency, reusable assets, precise pacing and layout, easy local fine-tuning |
| Best for | Creators with video generation access (Google Flow, affordable APIs, self-hosted local models), especially visually striking short-form | Users with Codex or Claude Code subscriptions putting surplus coding quota to work, without video model credits |
| Workflow | Approve script and style, get scene prompts; generate manually or let the agent use its browser, then stitch scenes and add captions and audio | Approve the script and a 20-second preview, then the agent handles assets, code, animation, captions, audio, and local rendering |
| Output | Storyboard script + scene prompts + (full video file) | Layered asset library (characters/scenes/props) + full video file |
| Cost | Video model credits/points; longer videos scale in cost and re-roll overhead | Zero video model credits; renders locally on existing agent quota plus basic image/TTS tools |

For results closest to the samples, use an agent with strong coding capability such as Codex or Claude Code; results with other agents vary by model, tool setup, and execution approach. Model Engine samples were created with [Google Flow](https://flow.google.com/) — before asking an agent to produce automatically, be logged in with credits available. Code Engine samples were made with Codex, whose built-in image model `gpt-image-2` generates the assets before code drives the layered animation; before asking another agent to produce automatically, make sure it can read and write files, execute terminal commands, and has the required tools configured.

API partners that sponsor the project (DeepTime, APIMart, SJolt, Renoise) are listed in [sponsors-detail.md](sponsors-detail.md).

<a id="quick-start"></a>

## Get started

### Step 1: Install the skill

On first use, your agent checks the required setup and helps install or configure anything missing. Send your AI agent:

```text
Help me install this skill:
https://github.com/kaomei/stickman-video-director

After installation, read SKILL.md and tell me you're ready.
```

If you prefer the terminal or installation times out, see the [manual installation guide](skills/directing-stickman-videos/references/installation-troubleshooting.md).

### Step 2: Choose a style and mode, then start

Pick a style from the catalog below, adapt the matching prompt, and send it to your agent.

<a id="director-start"></a>

**A · Model Engine**

```text
Use Model Engine (A) to turn the following topic or text into a stickman video:
[Enter a topic, paste your text, or describe your idea]

Requirements: 16:9 landscape, style A3 "Prehistoric Cave." Start with a 30-second video.

First, give me a story outline, an audio plan, and a storyboard.
After I approve them, provide self-contained video generation prompts for each scene.
```

After approving the storyboard, generate the clips manually or ask your agent to generate them with its browser tools. Start with a low-resolution test; once approved, the agent can handle the remaining clips and assemble the full video with captions and audio. A generated clip is source footage, not necessarily one finished shot — choose its length to suit the story and the model, then trim, split, and combine clips in the edit. Google Flow gets closest to the sample results.

<a id="autopilot-start"></a>

**B · Code Engine**

```text
Use Code Engine (B) to turn the following topic or article into an engaging stickman video:
[Paste an article, a news story, or a link, or describe your topic]

Requirements: 16:9 landscape, 8 minutes, style B1 "Minimal Line Art," with voiceover, captions, and sound effects.

First, check that the local tools for image generation and rendering are set up. Then provide a complete script and a preview of the opening 20 seconds with audio.
After I approve both, automatically prepare all assets, write the code, and render the complete video locally.
```

After you approve the script and the 20-second preview with audio, the agent prepares assets, animation, captions, and audio to match the style, renders the full video locally, and provides a preview. If part of the visuals or audio is wrong, ask for a targeted edit to just that section while keeping the approved parts.

### Step 3: Thumbnail, title, and description

Once the video is finished, continue with the Thumbnail & Publishing Kit below, in the same workflow without switching modes or reconfiguring your setup:

```text
Create a thumbnail, video title, description, and pinned comment for the video we just made, using the approved visual style.
```

<a id="style-gallery"></a>
<a id="a-styles"></a>

## Style catalog

One line per style; full look, motion, sound, inspirations, and sample videos are in [styles-detail.md](styles-detail.md). Preview images and sample files live under `assets/readme/` in this repo.

**A · Model Engine**

- **A1 Classic Black & White** — black ink on white or white on black, a few bright accents; science, psychology, personal growth, business breakdowns.
- **A2 Modern Pop** — red-beanie, yellow-shirt character; Minimal Tech (white space, cyan glow) or Colorful Story (cinematic settings); AI tools, tutorials, personal growth, adventures.
- **A3 Prehistoric Cave** — rough hand-drawn cavemen, earthy settings, big reactions; workplace satire, human nature, dark comedy, fables.
- **A4 Cozy Storytelling** — colorful everyday settings, gentle light, understated gestures; relationships, emotions, habits, warm stories.
- **A5 Historical Cartoon** — white round heads, bold ink, colorful period settings; world history, everyday life in the past, humorous history shorts.
- **A6 Amber Noir** — orange-hooded figure, amber highlights, deep plum shadows, layered city scenes; what-ifs, modern fables, psychology, twist stories.
- **A7 Rubber Hose Animation** — fine-line stickman in vintage scenery, elastic gestures, muted sage and ivory; absurd comedy, fables, music-led shorts.
- **A8 Studio Ghibli** — hand-painted gouache skies, seas, and stone walls, flat cel-color figures; travel, everyday adventures, whimsical fables.
- **A9 Voxel Sandbox** — cube-headed figure in a block-built world; short adventures, building puzzles, rescues, game-like stories.

<a id="b-styles"></a>

**B · Code Engine**

- **B1 Minimal Line Art** — near-white paper, expressive hand-drawn faces, key headline text; explainers, education, psychology, product introductions.
- **B2 Colorful Hand-Drawn** — fine ink, warm paper, soft colors, ivory captions; everyday psychology, sleep, habits, attention.
- **B3 Retro TV** — rounded white-and-gray characters, bloom, scanlines, dark screens; everyday science, animal behavior, curious facts, short mysteries.
- **B4 Survival Thriller** — round white heads, white gloves, stark light and shadow, ambient tension; survival rules, urban legends, disaster escapes.
- **B5 Avatar Explainer** — a distinctive presenter in the corner, stickmen acting out visual metaphors, bold black-and-red type; explainers, pop culture, witty commentary. Using a well-known character requires permission.
- **B6 Meme Story Animation** — expressive meme faces, loose hand-drawn lines, soft colors, better in portrait; historical oddities, con stories, absurd comedy.
- **B7 Pixel Theater** — crisp pixel art, white stick-figure cast, game worlds; choice-driven stories, ironic life lessons, dark comedy, emotional fables.
- **B8 Greek Mythology** — consistent 2D cartoon cast, painterly temples, warm golden light; Greek myths, power, fate, difficult choices.
- **B9 Whiteboard Animation** — white canvas, fine black lines, diagrams drawn stroke by stroke; knowledge explainers, processes, comparisons.
- **B10 Coming soon** — new Code Engine styles and procedural animations in preparation (as of Dec 2026).

<a id="thumbnail-publishing-kit"></a>

## Thumbnail & Publishing Kit

An optional finishing pack for both engines, matched to the video's approved character, art style, palette, and core conflict. After you confirm the final video, your agent asks whether you want it; skip it without delaying delivery, or ask directly:

```text
Generate the Thumbnail & Publishing Kit for this video:
- 1 landscape 16:9 thumbnail image matching the approved art style
- 5 YouTube title options
- A description, relevant tags, and verified timestamps if available
- 1 engagement question for the pinned comment
- A pre-publish checklist with any pending checks clearly marked
```

It delivers:

- **Thumbnail image:** one landscape 16:9 cover, generated directly when a suitable image tool is available and any required cost is approved; if image generation is unavailable, the agent explains the gap and still delivers the text pack.
- **5 title variants:** built for search intent, curiosity gaps, and broad appeal, backed by 30 built-in [YouTube title frameworks](skills/directing-stickman-videos/references/youtube-title-formats.md).
- **Description and SEO:** topic summary, relevant tags, and timestamps only when supported by the final cut or a verified timeline.
- **Pinned comment hook:** one relevant question inviting genuine discussion.
- **Pre-publish checklist:** mobile safe zones, contrast, content accuracy, and media-rights review status. Content-ID clearance and monetization eligibility are not guaranteed.

An early request based on an approved script produces drafts with final-cut checks pending. Download the cover and copy the text into YouTube Studio or TikTok as appropriate; nothing is uploaded or published automatically. Example thumbnail concepts are in [styles-detail.md](styles-detail.md).

<a id="faq"></a>

## FAQ

**Is it really free?** The skill itself is free and open-source under MIT, for personal and commercial projects, with no subscription fee. Connected services have their own costs: your AI agent's plan (such as Codex or Claude Code), third-party image or voice APIs (such as Google Gemini or ElevenLabs), and, in Model Engine, video generation credits on platforms such as Google Flow.

**How is character consistency maintained?** In Code Engine, character assets are created before production and reused across scenes, so consistency is relatively stable. In Model Engine, which relies on text-to-video, add a stick-figure character reference image and keep using it for subsequent clips when a hairstyle, outfit, or other feature is hard to reproduce from text alone.

**Do I need a specific image model?** No, you can choose your own image generation model. The Code Engine demos used Codex's built-in image tool, so that setup needs no separate image API; other agents can use your choice of image and voiceover tools. Start with a short sample with audio to check style, captions, and sound before producing the full video.

**Can I make a video without a script?** Yes: paste a rough idea, a shower thought, a news link, or a blog post. The director extracts the core conflict, writes a 3-second hook, and structures story and shots for your topic, target length, and style, with comedic timing and voiceover cues.

**How does it keep retention up?** A 3-second hook turns the opening into a visual contradiction or curiosity gap; visual metaphors convert abstract concepts into comedic visual jokes (anxiety as a shrinking hamster wheel, burnout as a 1% battery bar); pacing, comic pauses, reaction shots, and sound-effect cues mirror creators like Casually Explained.

**Can I monetize the videos?** Yes, the videos are yours to publish and monetize; each gets its own script, pacing, and visual staging instead of reused footage, which is what YouTube's reused-content policy targets. YouTube Partner Program or TikTok Creator Rewards approval is still decided by each platform based on your channel as a whole: add your own ideas and voice, publish consistently, and follow each platform's rules on AI-generated content.

**Do I need programming skills or an expensive GPU?** No. Model Engine clips are generated on online platforms; in Code Engine your agent writes the code and renders locally. Your computer's performance affects production speed, but it is not the deciding factor.

## Roadmap and planned styles

Star milestones reached: 1,000 (Model Engine + 5 core styles), 3,000 (Code Engine end-to-end generation), 6,000 (10+ new styles), and 10,000 (1,000+ YouTube script prompts shared by modes A and B, plus the [B sound library](skills/directing-stickman-videos/references/b-audio-library.md): 774 sound effects and transitions, 31 music tracks, and 85 short musical stingers, licensed and ready to use).

At 20,000 stars: Channel Autopilot (give it a niche, get a week of ready-to-publish videos with thumbnails and titles in one run) and Stickman AI Studio (open-source desktop app: paste a script, pick a style, preview and tweak every scene on a visual timeline, then render, no terminal). [Star the repo](https://github.com/kaomei/stickman-video-director) to follow the next style drop and milestone.

Planned visual styles for requested faceless niches:

- **OverSimplified History & Lore** — tiny historical figures, conquest arrows, satirical battle maps
- **Stickman Combat & Speedlines** — Alan-Becker-style dynamic combat, martial arts, impact frames
- **Dark Psychology & Stoic Noir** — moody silhouettes, glowing eyes, 48-Laws-of-Power storytelling
- **Wall Street & Silicon Valley Parody** — suit-and-tie stickmen, crashing charts, corporate roasts
- **Two-Mic Podcast & Stand-Up** — snappy dialogue comedy, interview repurposing, character banter
- **Internet Mysteries & Urban Legends** — eerie pencil sketches, analog glitch, Reddit mystery lore

<a id="community"></a>

## Community

Join the [Telegram community](https://telegram.me/stickmanskill) to request a style (send a visual reference link plus the niche) or get featured (send a video made with this tool to be showcased in the README and on the official YouTube channel). Follow [@AveryRunsAI](https://x.com/AveryRunsAI) on X for tutorials, workflows, automation tools, and channel growth tips.

For 3D worlds, data visualizations, or repo launch films instead of 2D characters, see the sister project [Explainer Video](https://github.com/kaomei/explainer-video): 100 pure-code Three.js and WebGL styles at $0 API cost, with a [live 60fps studio](https://kaomei.github.io/explainer-video/).

## License

Released under the [MIT License](LICENSE): free to use, modify, distribute, and use commercially; keep the original copyright and license notice when distributing the project or substantial portions of it. Third-party music, sound effects, and other assets remain subject to their own licenses and attribution requirements; see the corresponding asset notices. Provided "as is," without warranty.

## Detail Files

- `~/workspace/custom-skills/stickman-video-director/styles-detail.md` — full look, motion, sound, best topics, inspirations with subscriber counts as stated in Dec 2026, and the sample videos for styles A1–B9, plus the six example thumbnail concepts; open with `muse.read` when choosing a style, matching a sample, or writing style-specific prompts.
- `~/workspace/custom-skills/stickman-video-director/sponsors-detail.md` — API partners DeepTime, APIMart, SJolt, and Renoise with their offers and links as stated in Dec 2026 (prices and limited-time offers change; verify before relying); open with `muse.read` when comparing generation APIs or sponsor terms.
