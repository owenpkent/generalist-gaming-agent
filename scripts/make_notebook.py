"""make_notebook.py [AGENT] [--out FILE]: write one Kaggle notebook that holds our agent and starts it. Submits nothing.

    python scripts/make_notebook.py skills        -> runs/notebook/skills.ipynb

The notebook carries every file of ours it needs, so no dataset of ours has to be attached: only the contest's own data.
What it plays is agents/AGENT.py with gga_agent/ beside it, unchanged. It is made for the brains without a model: brain 3
in it would find no model server, and would then play as the skill library does.
"""
import argparse
import json
import subprocess
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
WORK = "/kaggle/working"             # where the contest's server looks for agent.py

FIND = '''\
import os, sys
from pathlib import Path

# The contest's data, wherever it is mounted: the folder that holds gga/protocol.py. Only its first levels are searched.
found = [p for depth in range(1, 5) for p in Path("/kaggle/input").glob("/".join(["*"] * depth) + "/gga/protocol.py")]
assert found, "attach the contest's data to this notebook"
HARNESS = str(found[0].parents[1])
sys.path.insert(0, HARNESS)
os.makedirs("{work}/gga_agent/brains", exist_ok=True)
print(sys.version, HARNESS)'''

CHECK = '''\
# Play made-up pictures before the version is saved: an error inside step() would otherwise only show as a bad score,
# because the contest's server turns it into "skip". Left out of the scored run.
if not os.getenv("KAGGLE_IS_COMPETITION_RERUN"):
    import importlib.util, io, time
    import numpy as np
    from PIL import Image
    from gga import protocol

    sys.path.insert(1, "{work}")          # as the contest's server does, for the folder beside agent.py
    spec = importlib.util.spec_from_file_location("agent_check", "{work}/agent.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    agent, W, H, slowest = module.Agent(), 1280, 720, 0.0
    for controls in ("Arrow keys to move, Space to jump, R to restart", "Click to shoot"):      # two games in a row
        tools = set()
        for i in range(300):
            picture = np.full((H, W, 3), 30, np.uint8)
            picture[300:340, 40 + 4 * i % 1100:80 + 4 * i % 1100] = 220
            buf = io.BytesIO()
            Image.fromarray(picture).save(buf, "JPEG")
            obs = protocol.Observation(image=buf.getvalue(), elapsed_s=i * 0.2, frame=i * 4, frames=[(i * 0.2, buf.getvalue())],
                                       info={"description": "A made-up game.", "controls": controls, "width": W,
                                             "height": H, "fps": 20, "grid_frames": 4, "remaining_s": 60 - i * 0.2})
            start = time.time()
            action = agent.step(obs, protocol.tools(W, H))
            slowest = max(slowest, time.time() - start)
            protocol.check_action(action.tool, action.params, W, H)
            tools.add(action.tool)
        assert tools != {"skip"}, f"the agent never pressed anything: {controls}"
        print(controls, "->", sorted(tools))
    print(f"check passed, slowest answer {slowest:.2f} s")'''

SERVE = '''\
from kaggle_evaluation.gga.gga_inference_server import GGAInferenceServer

GGAInferenceServer().run()          # in the scored run: plays until the contest's gateway is done'''


def cells(agent):
    """[(kind, text)] in order."""
    commit = subprocess.run(["git", "describe", "--always", "--dirty"], cwd=REPO, capture_output=True, text=True).stdout.strip()
    files = [(REPO / "agents" / f"{agent}.py", "agent.py")]
    files += [(p, p.relative_to(REPO).as_posix()) for p in sorted((REPO / "gga_agent").rglob("*.py"))]
    out = [("markdown", f"# Generalist Gaming Agent: `{agent}`\n\nMade by `scripts/make_notebook.py` from commit "
                        f"`{commit}`. MIT licence. Edit the repository, not this notebook.")]
    out.append(("code", FIND.replace("{work}", WORK)))
    for path, name in files:
        text = path.read_text(encoding="utf-8")
        out.append(("code", f"%%writefile {WORK}/{name}\n{text.rstrip()}"))
    out.append(("code", CHECK.replace("{work}", WORK)))
    out.append(("code", SERVE))
    return out


def notebook(agent):
    made = []
    for i, (kind, text) in enumerate(cells(agent)):
        cell = {"id": f"cell-{i}", "cell_type": kind, "metadata": {}, "source": text.splitlines(keepends=True)}
        if kind == "code":
            cell |= {"execution_count": None, "outputs": []}
        made.append(cell)
    return {"cells": made, "nbformat": 4, "nbformat_minor": 5,
            "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                         "language_info": {"name": "python"}}}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("agent", nargs="?", default="skills")
    ap.add_argument("--out", type=Path)
    args = ap.parse_args()
    out = args.out or REPO / "runs" / "notebook" / f"{args.agent}.ipynb"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(notebook(args.agent), indent=1) + "\n", encoding="utf-8", newline="\n")
    print(out)
