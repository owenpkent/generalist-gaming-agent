"""Add our own games to the contest's runner: copy the files, and add their rows to its games.json.

run_local.sh and play_ours.sh call this every time, so the runner always has the current version. The contest's own
games and rows are left as they are.
"""
import json
import shutil
from pathlib import Path

OURS = Path(__file__).resolve().parent.parent / "games"
COMP = Path.home() / "gga" / "comp"

target = COMP / "assets" / "Ours" / "web_build"
target.mkdir(parents=True, exist_ok=True)
for f in [OURS / "kit.js", *OURS.glob("*.html")]:
    shutil.copyfile(f, target / f.name)

registry = json.loads((COMP / "games.json").read_text())
rows = json.loads((OURS / "games.json").read_text())
for name, row in rows.items():
    old = registry["games"].get(name)
    if old and not old["entry"].startswith("Ours/"):
        raise SystemExit(f"{name}: the contest already has a game with this id")
merged = {**registry, "games": {**registry["games"], **rows}}
if merged != registry:
    (COMP / "games.json").write_text(json.dumps(merged, indent=1) + "\n")
