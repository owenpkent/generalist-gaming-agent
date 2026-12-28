"""Add the practice pack's games to the contest's runner, if the pack is on this machine (D37).

The pack is other people's work and is not in this repo: `teddybrown414/gga-practice-pack` on Kaggle, unpacked into
data/gga-practice-pack. Its games are copied, its rows go into the runner's games.json as not published (the agent
gets only the brief, as for a hidden game), and its reader definitions are put where readers/ looks for them.
run_local.sh calls this every time. Without the pack it does nothing.
"""
import json
import shutil
from pathlib import Path

PACK = Path(__file__).resolve().parent.parent / "data" / "gga-practice-pack"
COMP = Path.home() / "gga" / "comp"

if not (PACK / "games.json").exists():
    raise SystemExit(0)
registry = json.loads((COMP / "games.json").read_text())
rows = {}
for name, row in json.loads((PACK / "games.json").read_text())["games"].items():
    old = registry["games"].get(name)
    if old and old.get("split") != "practice":
        raise SystemExit(f"{name}: the runner already has another game with this id")
    genre, slug = Path(row["entry"]).parts[:2]
    target = COMP / "assets" / genre / slug
    if not target.exists():                            # on the Linux disk: serving from /mnt during a game is slow
        shutil.copytree(PACK / "assets" / genre / slug, target)
    rows[name] = {**row, "split": "practice", "published": False}
merged = {**registry, "games": {**registry["games"], **rows}}
if merged != registry:
    (COMP / "games.json").write_text(json.dumps(merged, indent=1) + "\n")
shutil.copyfile(PACK / "gga_practice" / "readers.json", COMP / "gga" / "readers" / "pack.json")
