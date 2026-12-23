# Cortex team

First install every skill the team uses with `py -3 install.py --all` on Windows or `python3 install.py --all` on Ubuntu. The starter install covers only a few of them.

Run `py -3 team.py` on Windows or `python3 team.py` on Ubuntu from this folder. Restart Codex. The installer creates 22 user profiles in the Codex agents directory and one manager skill in ~/.agents/skills/mike. It replaces previously generated files on rerun. Keep customizations in [team.json](team.json).

To rename someone, edit the first quoted value inside the role's brackets in team.json, save and run the installer again. Keep the role key unchanged. The manager shortcut stays `$mike`.

Try this in a fresh Codex chat with subagent support.

> $mike Use your team to review the checkout. Ask Nova for mobile usability and Max for test coverage. Return one prioritized list. Do not change files.

The manager skill runs at the top level so it can delegate within the runtime's depth limit. Agent types use stable IDs such as cortex-designer and cortex-qa. Roles run on demand with available permissions. There is no background service or automatic sidebar registration. The installer does not change ChatGPT settings.

## YouTube and TikTok production

Example request for a private rehearsal

> $mike Use the team to research three source-backed topics for a beginner gardening channel. Produce one 30-second vertical draft and a 10-minute live rundown in Roman Urdu. Keep everything private. Report missing inputs.

1. Viral, Trend, Tube and Tok prepare separate briefs and check platform access.
2. Script, Voice, Motion, Cut and Pixel prepare the script, narration, original edits and covers. Max checks final playback, rights and captions.
3. Scheduler records the approved version, destination, visibility, time zone and connector job ID privately. Verify each post separately and reconcile uncertain jobs before retrying.
4. Live and Mod rehearse scenes, feed loss, mute and stop controls. Verify public status only after the authorized start. End the platform event and encoder, verify offline status and check replay visibility.
5. Boost compares results and recommends the next test.

These profiles run on demand. Continuous operation requires a scheduler, credentials and streaming infrastructure. Keep tokens, stream keys and channel records outside this public repository.
