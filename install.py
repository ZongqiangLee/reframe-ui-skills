"""Install either or both skills locally without downloads or overwrites."""
import argparse
import shutil
from pathlib import Path

names = ("motion-controls", "ui-refinement")
root = Path(__file__).resolve().parent / "skills"
parser = argparse.ArgumentParser()
parser.add_argument("--only", choices=names)
parser.add_argument("--dest", type=Path, default=Path.home() / ".agents" / "skills")
args = parser.parse_args()
target = args.dest.expanduser().resolve()
if target == root or root in target.parents:
    parser.error("Choose a destination outside the source skills directory")
selected = [args.only] if args.only else names
for name in selected:
    src = root / name
    if not (src / "SKILL.md").is_file() or src.is_symlink() or any(p.is_symlink() for p in src.rglob("*")):
        parser.error("Invalid source: " + name)
    if (target / name).exists() or (target / name).is_symlink():
        parser.error("Destination exists, back it up and move it first: " + str(target / name))
target.mkdir(parents=True, exist_ok=True)
for name in selected:
    shutil.copytree(root / name, target / name)
    print("Installed", target / name)
