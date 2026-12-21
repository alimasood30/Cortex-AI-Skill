# Cortex team

Run `py -3 team.py` on Windows or `python3 team.py` on Ubuntu from this folder. Restart Codex. The installer creates ten user profiles in the Codex agents directory and one manager skill in ~/.agents/skills/mike. It replaces previously generated files on rerun. Keep customizations in [team.json](team.json).

To rename someone, edit the first quoted value inside the role's brackets in team.json, save and run the installer again. Keep the role key unchanged. The manager shortcut stays `$mike`.

Try this in a fresh Codex chat with subagent support.

> $mike Use your team to review the checkout. Ask Nova for mobile usability and Max for test coverage. Return one prioritized list. Do not change files.

The manager skill runs at the top level so it can delegate within the runtime's depth limit. Agent types use stable IDs such as cortex-designer and cortex-qa. Roles run on demand with available permissions. There is no background service or automatic sidebar registration. The installer does not change ChatGPT settings.
