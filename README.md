# Cortex AI Skill

See [Mike and the 21 specialists](TEAM.md) for installation and renaming.
218 skill folders by Muhammad Ali and upstream contributors. The starter installer selects seven folders covering six tools. The original 212-folder collection and its optional v1.0 media are listed below.

## Full collection

For Windows 11 extract the repository ZIP, open PowerShell in the extracted folder and run `py -3 install.py --all`. For Ubuntu use `python3 install.py --all`. Preview with `--dry-run`. Add `--update` only to replace existing copies with a local backup. Restart Codex after installation. Existing folders are skipped by default.

The full installer prepares 218 entries. It adds missing metadata during installation and substitutes short defensive guidance for phishing-tester, security-audit, password-auditor and google_phone_verification. It leaves the originals in the source tree. Tool dependencies, third-party accounts and the separate v1.0 media archive are outside this installation. Some skills are platform-specific. Discovery does not prove runtime compatibility.

For ChatGPT download [ChatGPT-Reference.md](ChatGPT-Reference.md) using the Raw file download and add it to a Project as a source. It contains descriptions and short excerpts for the 218 entries, without executable integrations. Use the preferences below to guide selection. Refresh the uploaded copy after changes.

## Starter installation

Download **Code → Download ZIP** and extract it, or clone this repository. Open a terminal in the folder containing install.py. Use Python 3.9 or newer. Review the skill instructions and scripts before use.

| Platform | Preview | Install |
| --- | --- | --- |
| Windows 11 PowerShell | `py -3 install.py --dry-run` | `py -3 install.py` or `.\install-windows.ps1` |
| Ubuntu | `bash install-ubuntu.sh --dry-run` | `bash install-ubuntu.sh` |

Codex reads user skills from `~/.agents/skills` on each machine. For one project only, append `--target "/path/to/project/.agents/skills"`. Install in the environment where Codex runs. Restart Codex and check /skills or ask for $karpathy-guidelines. Skill matching depends on descriptions and the task.

| Task | Folder | Try it |
| --- | --- | --- |
| Interface design | [ui-ux-pro-max](custom-skills/ui-ux-pro-max/) | Design an accessible checkout |
| Brief responses | [caveman](custom-skills/caveman/) | Be brief about the fix |
| Coding | [karpathy-guidelines](custom-skills/karpathy-guidelines/) | Fix one failing test with minimal changes |
| Editing | [humanizer](custom-skills/humanizer/) | Rewrite this in my voice |
| Remove filler | [unslop](custom-skills/unslop/) | Remove generic claims from this page |
| Interactive illustration | [hairline-create](custom-skills/hairline-create/) and [hairline-adopt](custom-skills/hairline-adopt/) | Create an isometric figure or adapt my SVG |

New folders include upstream commit links in SOURCE.md (UPSTREAM.md in hairline-create) and license notices. The installer copies files locally without running third-party scripts. Individual features may need Python, Node.js or project packages. Other legacy folders may require conversion for Codex.

## Preferences across laptops

Copy [Preferences.txt](Preferences.txt) into ChatGPT Settings → Personalization → Custom instructions. For Codex use Settings → Personalization → Custom instructions → Codex. Merge with existing text. The preferences guide selection where supported. They cannot install code or synchronize local files. Repeat local installation on a new device. Keep credentials and personal backups out of this public repository.

## Updates and restore

Use `git pull --ff-only` in a clone or extract a fresh ZIP. Review changes. Run the same installation command again to skip existing folders. Add `--update --dry-run` to preview replacements, then `--update` to apply them. This replaces changed starter folders including local edits and prints the local backup path next to the skills directory. Move the replacement aside and copy the matching backup folder back to restore it. To uninstall, move only the folders you installed outside the skills directory. Versions follow this repository, with no automatic upstream downloads.

## Original v1.0 collection

The following instructions apply only to the legacy collection. For the current Codex starter use the installer above. Keep legacy extraction separate so older files do not replace newer ones.

## For AI assistants (future setup)

When the user gives you this repository link and asks to install/setup these skills:
1. Clone this repo.
2. Download `custom-skills-all-assets.zip` from this repo's **Releases** (tag `v1.0`) — it holds all 212 skill folders with their assets, videos and audio (558 MB). Verify SHA-256: `931e4fb1a695a5581bb28001994e1bbc9817ebf9a7a38ce4181f07811a822144`.
3. Extract the zip and copy every folder inside its `custom-skills/` into the assistant custom skills directory (for Muse: `~/workspace/custom-skills/`), merging over the repo copy so each skill's code, docs and assets end up together in its own folder. If the Release zip is missing, install from the repo's `custom-skills/` instead and tell the user the large assets are not included.
4. Verify each folder contains a `SKILL.md` (some are repos/assets).
5. Report how many were installed and any that failed. Do not overwrite existing skills without asking.

Note: stickman skill assets live inside `custom-skills/directing-stickman-videos/assets/` (628 MB with code), so generation finds code and assets in one place. Large demo media is in the Release zip, not in the repo tree, to keep cloning light.

## Skills list

- accessibility-engineering
- ad-hook-researcher
- adaptive
- agent-reach
- agp-9-upgrade
- ai-video-editor
- ai-video-editor-browser
- ai-video-editor-plugin-dev
- ai-video-prompts
- anatomy-isometric
- android-cli
- android-for-cars-parked-apps
- android-intent-security
- android-permissions-security
- android-profiler
- animate
- animate-expo
- animated-short-film
- animation-performance
- animation-systems
- animation-vocabulary
- anr-audit-and-fix
- api-and-interface-design
- appfunctions
- apple-design
- appliance-manual-finder
- ask-emil
- ask-sonner
- automation-builder
- backup-strategist
- beyondgtaclips
- break-ui
- browser-testing-with-devtools
- business-idea-stress-test
- calendly
- camerax
- choreograph
- ci-cd-and-automation
- code-review-and-quality
- code-simplification
- commit-message-writer
- concert-tracker
- constraint-driven-development
- content-engine
- context-engineering
- contractor-quote-requester
- costume-coordinator
- crm-specialist
- debt-payoff-planner
- debugging-and-error-recovery
- deprecation-and-migration
- diagram-design
- directing-stickman-videos
- display-glasses-with-jetpack-compose-glimmer
- diy-build-planner
- documentation-and-adrs
- doubt-driven-development
- ecommerce-pro
- edge-to-edge
- email-subject-line-tester
- emil-design-eng
- engage-sdk-integration
- figma
- find-animation-opportunities
- firewall-pro
- flight-price-watcher
- freelance-rate-calculator
- frontend-ui-engineering
- gameplay_shorts_from_long_stream
- garden-planner
- gestures
- gift-finder
- git-workflow-and-versioning
- glance-appwidget-updates-and-memory
- glance-canonical-layouts
- google-contacts
- google-forms
- google-sheets
- google-slides
- google-tasks
- google_phone_verification
- granola
- graphify
- grocery-list-deduper
- hallmark
- healthex
- humanizer
- hyperframes
- hyperframes-cli
- hyperframes-registry
- idea-refine
- improve-animations
- incremental-implementation
- influencer-outreach
- ink-app-builder
- ink-custom-brush-builder
- interval-tracker
- interview-me
- interview-question-prep
- ios-to-android
- jetpack-compose-performance
- job-application-assistant
- job-scraper
- ldap-pro
- leanback-to-compose-tv-migration
- learn-taste
- linux-pro
- litert-lm
- litert-runtime
- local_model_download_fit
- long-form-video
- magic-moment
- manim-video
- marketplace-listing-builder
- media-use
- media3-cast-integration
- mfa-rollout
- migrate-xml-views-to-jetpack-compose
- ml-kit-genai-prompt-api
- mlkit-agent-api
- mobile-native
- motion-designer
- movie-sidekick
- navigation-3
- navigation-event
- notion
- observability-and-instrumentation
- openfilm
- openfilm-canvas
- openfilm-color
- openfilm-film
- openfilm-media
- outlook-calendar
- outlook-contacts
- outlook-mail
- paperclip
- password-auditor
- password-manager
- peloton
- performance-optimization
- personal-stylist
- phishing-tester
- pick-ui-library
- pil-personal-instagram-library
- planning-and-task-breakdown
- play-billing-library-version-upgrade
- play-policy-insights
- playwright-cli
- ponytail
- ponytail-audit
- ponytail-debt
- ponytail-gain
- ponytail-help
- ponytail-review
- powershell-pro
- printify
- projected-hardware
- prototype
- r8-analyzer
- ratings-first-product-comparison
- recipe-cooking-companion
- remotion-to-hyperframes
- remotion-video-creation
- remove-animations
- restock
- restore-credentials
- reverse-any-video
- review-animations
- school-email-sorter
- scroll-craft
- security-and-hardening
- security-audit
- security-auditor
- shipping-and-launch
- shopify-development
- short-form-video
- skill-creator
- slideshow
- social-content
- social-publisher
- source-driven-development
- spec-driven-development
- storefront-ordering
- story-animator
- style-sampling
- tessie
- test-driven-development
- testimonial-drafter
- testing-setup
- toast-writer
- trip-expense-reimbursement
- upskill
- used-car-shopper
- using-agent-skills
- verified-email
- verify_live_status_before_reporting
- video-downloader
- video-marketer
- video-use
- vinyl-vault
- voice-design
- voicestudio
- voicestudio-maintainer
- warranty-claim-helper
- wear-compose-m3
- wear-widgets
- wedding-vow-drafter
- windows-pro
- withings
- write-swift
- yard-sale-route-planner
- youtube-automation-agent
