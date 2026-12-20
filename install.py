"""Install the curated Cortex set with Python 3.9+."""
import argparse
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=Path, default=Path.home() / ".agents" / "skills")
    parser.add_argument("--update", action="store_true", help="Back up changed folders before replacing them")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    target = args.target.expanduser().resolve()
    if target == ROOT or ROOT in target.parents or target in ROOT.parents:
        parser.error("Choose a separate installation directory")
    backup = None
    for name in CORE:
        src, dst = ROOT / name, target / name
        if not (src / "SKILL.md").is_file() or not (src / "SKILL.md").read_text(encoding="utf8").startswith("---\nname: " + name + "\n"):
            parser.error(f"Missing or invalid skill: {name}")
        for folder in (src, dst):
            if folder.is_symlink() or any(p.is_symlink() for p in folder.rglob("*")):
                parser.error(f"Unexpected symlink in {folder}")
        if dst.exists():
            if equal(src, dst):
                print("Unchanged", name)
                continue
            if not args.update or not dst.is_dir():
                print("Skipped existing", dst)
                continue
        print("Update" if dst.exists() else "Install", dst)
        if args.dry_run:
            continue
        target.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
            stage = Path(tmp) / name
            shutil.copytree(src, stage)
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
