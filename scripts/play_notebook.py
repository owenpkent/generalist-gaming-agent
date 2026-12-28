"""play_notebook.py [AGENT] [GAMES] [MINUTES]: the contest's own gateway plays real games into our submission notebook.

    unshare --map-current-user --keep-caps -n bash -c \\
        "ip link set lo up; exec ~/gga/venv_server/bin/python scripts/play_notebook.py skills off_line 0.5"

The notebook's cells run in IPython as in the scored run, and the gateway reaches them over its real connection, all on
this machine: nothing goes to Kaggle. `unshare` gives it a network of its own, since the gateway always uses the same
port. The environment is the one in tests/test_notebook.py, plus playwright in the version ~/gga/venv has.
"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(REPO / "scripts"), str(REPO / "tests")]
from make_notebook import WORK, notebook  # noqa: E402
from test_notebook import DATA, RUN  # noqa: E402

GATE = (f"import sys; sys.path.insert(0, {str(DATA)!r})\n"
        "from kaggle_evaluation.gga_gateway import GGAGateway\nGGAGateway().run()")
GGA = Path.home() / "gga"


def main(agent="skills", games="off_line", minutes="0.5"):
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        work, out, data = root / "working", root / "gateway", root / "input" / "competitions" / "the-contest"
        work.mkdir(), out.mkdir(), data.parent.mkdir(parents=True)
        data.symlink_to(DATA, target_is_directory=True)
        code = ["".join(c["source"]).replace(WORK, str(work)).replace("/kaggle/input", str(root / "input"))
                for c in notebook(agent)["cells"] if c["cell_type"] == "code"]
        code.insert(-1, "from kaggle_evaluation.gga import gga_inference_server as s\n"
                        f"s.DEFAULT_SUBMISSION_DIR = Path({str(work)!r})")
        (root / "cells.json").write_text(json.dumps(code))
        base = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
        with open(root / "server.log", "w") as log:
            server = subprocess.Popen([sys.executable, "-c", RUN, str(root / "cells.json")], cwd=work, stdout=log,
                                      stderr=log, env={**base, "KAGGLE_IS_COMPETITION_RERUN": "1"})
        try:
            gate = subprocess.run([sys.executable, "-c", GATE], cwd=out, capture_output=True, text=True, timeout=1800, env={
                **base, "GGA_HEADLESS": "1", "GGA_ROOT": str(GGA / "comp"), "GGA_GAMES": games, "GGA_MINUTES": minutes,
                "LP_NUM_THREADS": "8", "PLAYWRIGHT_BROWSERS_PATH": str(GGA / "comp/kit/browsers"),
                "LD_LIBRARY_PATH": str(GGA / "syslibs/usr/lib/x86_64-linux-gnu")})
        finally:
            server.terminate()
            server.wait(20)
        said, found = (root / "server.log").read_text(), out / "gga_run_details.json"
        if not found.exists():
            sys.exit(f"no result\n{gate.stdout[-3000:]}{gate.stderr[-3000:]}\nthe notebook said:\n{said[-3000:]}")
        ok = "Agent error" not in said
        for r in json.loads(found.read_text())["per_game_results"]:
            replies = r["cadence_stats"]
            print(f"{agent} {r['game_id']}: {r['status']}, score {r['score']:.4f}, {replies['replies']} replies, "
                  f"{replies['refused']} refused, {replies['dropped']} dropped, {replies['skipped']} of them skip")
            ok = ok and r["status"] == "ok" and not replies["refused"] and replies["skipped"] < replies["replies"]
        if not ok:
            sys.exit(f"not a clean run. The notebook said:\n{said[-3000:]}")


if __name__ == "__main__":
    main(*sys.argv[1:])
