"""~/gga/venv_server/bin/python tests/test_notebook.py  (needs the contest's download, no game and no Kaggle account).

The contest's server needs packages that the game runner does not have, so they get an environment of their own, once:
    ~/gga/venv/bin/python -m venv ~/gga/venv_server
    ~/gga/venv_server/bin/python -m pip install grpcio grpcio-tools polars pandas pyarrow numpy pillow pydantic \
        opentelemetry-api opentelemetry-sdk

Runs the submission notebook's cells the way Kaggle would, in a folder of its own, and then asks the contest's own
server class for a move, once with the agent as it is and once with an agent that fails.
"""
import os
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
from make_notebook import WORK, notebook  # noqa: E402

DATA = REPO / "data" / "generalist-gaming-agent"      # the whole download: the runner's copy lacks the server

# After the last cell: what the contest's gateway does first, a ping and then a picture.
ASK = '''
from kaggle_evaluation.gga import gga_inference_server as served
import io, numpy as np
from PIL import Image
assert served.predict({"ping": True}) == {"ready": True}
moves = []
for i in range(200):
    picture = np.full((720, 1280, 3), 30, np.uint8)
    picture[300:340, 40 + 4 * i:80 + 4 * i] = 220
    buf = io.BytesIO(); Image.fromarray(picture).save(buf, "JPEG")
    reply = served.predict({"tools": [], "observation": {"image": buf.getvalue(), "elapsed_s": i * 0.2, "frame": 4 * i,
        "info": {"description": "", "controls": "Arrow keys to move", "width": 1280, "height": 720, "remaining_s": 9}}})
    assert "error" not in reply["meta"], reply
    moves.append(reply["tool"])
assert set(moves) != {"skip"}
print("served")
'''


def play(cells, rerun=False, after=ASK):
    """Run the cells in one fresh Python, with Kaggle's two folders moved into a temporary one."""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        work, data = root / "working", root / "input" / "competitions" / "the-contest"
        work.mkdir(), data.parent.mkdir(parents=True)
        data.symlink_to(DATA, target_is_directory=True)
        moved = lambda text: text.replace(WORK, str(work)).replace("/kaggle/input", str(root / "input"))
        code = []
        for cell in cells:
            text = "".join(cell["source"])
            if cell["cell_type"] != "code":
                continue
            if text.startswith("%%writefile "):
                name, _, body = moved(text).partition("\n")
                code.append(f"open({name.split()[1]!r}, 'w', encoding='utf-8').write({body + chr(10)!r})")
            else:
                code.append(moved(text))
        serve = code.pop()          # the server's own folder is a constant in its file, so it is moved the same way
        code.append("from kaggle_evaluation.gga import gga_inference_server as s\n"
                    f"s.DEFAULT_SUBMISSION_DIR = Path({str(work)!r})")
        if rerun:                   # the scored run blocks on the gateway: load the agent and stop there
            serve = serve.replace(".run()", "")
        code += [serve, after]
        env = {**os.environ, "HOME": tmp, "PYTHONDONTWRITEBYTECODE": "1"}
        env.pop("KAGGLE_IS_COMPETITION_RERUN", None)
        if rerun:
            env["KAGGLE_IS_COMPETITION_RERUN"] = "1"
        done = subprocess.run([sys.executable, "-c", "\n".join(textwrap.dedent(c) for c in code)], cwd=work, env=env,
                              capture_output=True, text=True, timeout=600)
        return done.returncode, done.stdout + done.stderr, sorted(p.name for p in work.iterdir())


def main():
    cells = notebook("skills")["cells"]

    code, said, left = play(cells)
    assert code == 0 and "check passed" in said and said.rstrip().endswith("served"), said
    assert "submission.parquet" in left, left           # without it Kaggle offers no Submit button

    code, said, left = play(cells, rerun=True)
    assert code == 0 and "check passed" not in said and "served" in said, said      # the scored run skips our own check

    # Planted: a file of ours is missing, and a brain that fails while playing. Both must stop the notebook.
    code, said, _ = play([c for c in cells if "gga_agent/sight.py\n" not in "".join(c["source"][:1])])
    assert code and "sight" in said, said
    broken = [{**c, "source": [s.replace("def step(self", "def step(self, *_):\n        raise ValueError('planted')\n\n    def old(self")
                               for s in c["source"]]} for c in cells]
    code, said, _ = play(broken)
    assert code and "planted" in said, said
    print("ok")


if __name__ == "__main__":
    main()
