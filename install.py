"""Install the curated Cortex set with Python 3.9+."""
import argparse
import json
import filecmp
from pathlib import Path
import shutil
import tempfile

ROOT = Path(__file__).resolve().parent / "custom-skills"
CORE = "humanizer caveman karpathy-guidelines ui-ux-pro-max unslop hairline-create hairline-adopt".split()


def equal(a, b):
    if a.is_dir() != b.is_dir():
        return False
    if a.is_file():
        return b.is_file() and filecmp.cmp(a, b, shallow=False)
    return (a.is_dir() and {p.name for p in a.iterdir()} == {p.name for p in b.iterdir()}
            and all(equal(p, b / p.name) for p in a.iterdir()))


SAFE = {'phishing-tester': 'Teach users how to recognize suspicious messages and report them through trusted channels. Use fictional examples and a reporting checklist.', 'security-audit': 'Explain secure design and defensive configuration. Document data access boundaries, update policies, backup ownership and incident response responsibilities.', 'password-auditor': 'Review password policy documentation. Recommend unique passwords, passkeys, password managers and MFA. Never collect passwords or process credential dumps.', 'google_phone_verification': 'Explain official Google account sign-in options. Keep all verification codes and login steps with the account owner in the official interface.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=Path, default=Path.home() / ".agents" / "skills")
    parser.add_argument("--update", action="store_true", help="Back up changed folders before replacing them")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--all", action="store_true", help="Include all catalog entries with defensive substitutes")
    args = parser.parse_args()
    target = args.target.expanduser().resolve()
    if target == ROOT or ROOT in target.parents or target in ROOT.parents:
        parser.error("Choose a separate installation directory")
    backup = None
    catalog = json.loads((ROOT.parent / "catalog.json").read_text())
    for name in (catalog if args.all else CORE):
        if not name or name.startswith(".") or not name.replace("-", "").replace("_", "").isalnum():
            parser.error("Invalid skill name")
        src, dst = ROOT / name, target / name
        for folder in (src, dst):
            if folder.is_symlink() or any(p.is_symlink() for p in folder.rglob("*")):
                parser.error(f"Unexpected symlink in {folder}")
        if not (src / "SKILL.md").is_file():
            parser.error(f"Missing skill: {name}")
        if args.dry_run:
            print("Existing" if dst.exists() else "Install", dst)
            continue
        target.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=target) as tmp:
            stage = Path(tmp) / name
            if name in SAFE:
                stage.mkdir()
                body = SAFE[name]
            else:
                shutil.copytree(src, stage)
                body = (stage / "SKILL.md").read_text(encoding="utf8")
            if not body.startswith("---\n"):
                title = name.replace("_", "-")
                header = f"---\nname: {title}\ndescription: {json.dumps(catalog[name])}\n---\n"
                (stage / "SKILL.md").write_text(header + body, encoding="utf8")
            if dst.exists():
                if equal(stage, dst):
                    print("Unchanged", name)
                    continue
                if not args.update or not dst.is_dir():
                    print("Skipped existing", dst)
                    continue
            print("Update" if dst.exists() else "Install", name)
            old = None
            if dst.exists():
                if backup is None:
                    backup = Path(tempfile.mkdtemp(prefix="cortex-backup-", dir=target.parent))
                    print("Backup", backup)
                old = dst.rename(backup / name)
            try:
                stage.rename(dst)
            except OSError:
                if old:
                    old.rename(dst)
                raise


if __name__ == "__main__":
    main()
