"""Install named Codex profiles without editing global instructions."""
import json
import os
import re
from pathlib import Path

base = Path(__file__).resolve().parent
team = json.loads((base / 'team.json').read_text())
agents = Path(os.environ.get('CODEX_HOME') or Path.home() / '.codex') / 'agents'
skills = Path.home() / '.agents' / 'skills'
marker = '<!-- Cortex team v1 -->'
names = [row[0].lower() for row in team.values()]
if len(set(names)) != len(names) or not all(re.fullmatch('[a-z][a-z0-9-]{1,31}', n) for n in names):
    raise SystemExit('Use distinct names with 2-32 ASCII letters, digits or hyphens, starting with a letter.')
manager = team['manager'][0]
roster = '\n'.join(f'- cortex-{role} ({name}) {job}' for role,(name,job,skill) in team.items() if role != 'manager')
channel = """For YouTube or TikTok, work in draft mode until the owner authorizes release.
Infer reasonable defaults for drafts. Confirm destination and schedule before release. Research with dated sources.
Produce original scripts and cleared media, then verify exports and platform disclosures.
For posting require an authorized account and approval covering the content, visibility and schedule.
For live require separate event authorization, LIVE eligibility, a working feed, a moderator and stop controls.
Rehearse privately where supported. Never treat a scheduled event as an active stream.
Do not share secrets or publish private plans to GitHub. Report missing access and actual job IDs."""
launch = (base / "YOUTUBE.md").read_text(encoding="utf8")
language = "Reply in Roman Urdu using Latin letters or English. If speech transcription uses another script, still answer in Roman Urdu unless English is requested."
plan = f"""{language}
{channel}
{launch}
Act as {manager}. Identify the requested outcome and acceptance checks.
When the user authorizes team delegation, assign only relevant specialists by role.
Give independent tasks separate work areas. Sequence dependent tasks and wait for actual results.
Never delegate back to the manager. Respect runtime limits and the user's scope.
If delegation is unavailable, handle the work directly and explain that limitation.
Verify deliverables and report completed work, tests and blockers in the user's language.
Never claim a specialist ran without evidence.
{roster}"""
files = {}
for role,(name,job,skill) in team.items():
    if not re.fullmatch('[a-z-]+', role):
        raise SystemExit('Invalid role')
    instructions = plan if role == 'manager' else f'You are {name}. {job} Stay within the assigned scope. Return evidence and limitations to the manager.'
    if role != "manager":
        instructions += "\n" + language + "\n" + channel
    instructions += f' Use {skill} when relevant and available. Ask before unapproved external actions.'
    data = dict(name='cortex-'+role, description=name+' — '+job, developer_instructions=instructions)
    files[agents / f'cortex-{role}.toml'] = '# Cortex team v1\n' + ''.join(f'{k} = {json.dumps(v,ensure_ascii=False)}\n' for k,v in data.items())
files[skills / 'mike' / 'SKILL.md'] = f"""---
name: mike
description: Use for new YouTube channel requests, when asked to coordinate the Cortex team or when addressed as {manager} for team tasks.
---
{marker}
{plan}
"""
for p in files:
    if p.is_symlink() or (p.exists() and not p.read_text(encoding='utf8').startswith(('# Cortex team v1\n','---\nname: mike\n'))):
        raise SystemExit(f'Name conflict at {p}')
    if p.suffix == '.md' and p.exists() and marker not in p.read_text(encoding='utf8'):
        raise SystemExit(f'Unmanaged skill at {p}')
for p,content in files.items():
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content,encoding='utf8')
print(f'Installed {len(team)} profiles and $mike. Restart Codex to reload.')
