"""python3 tests/test_compare_games.py  (inside WSL: it needs bash and curl; no game and no model needed, a few seconds).

scripts/compare_games.sh from end to end, with a made-up player in place of compare.sh and a made-up model server:
the fresh texts are marked once, every pair is played, exactly the pairs that do not count are played again, the table
is printed, a second start plays nothing twice, and a model that does not answer stops everything before a game.
What it writes into runs/ is named dry_<number> and removed at the end.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
RUNS = REPO / "runs"
ARROWS = ["ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight"]

PLAYER = r'''
import json, os, sys
from pathlib import Path
name, minutes, seed, game, a, b = sys.argv[1:7]
assert os.environ.get("SOLO") == "1", "two games would be played at once"
for agent in (a, b):
    top = Path(os.environ["STUB_RUNS"]) / f"{name}_s{seed}_{game}_{agent}"
    if top.exists():                                    # as run_local.sh does: a run that is there is not played again
        print("refusing", top.name)
        continue
    folder = top / game / game
    folder.mkdir(parents=True)
    first = not name.endswith("_again")
    status = "error" if first and agent == b and (seed, game) == ("33", "gamma") else "ok"
    heard = not (first and agent == b and (seed, game) == ("32", "beta"))
    brief = {"added": ["z"] if game == "alpha" else []}
    steps = [{"tool": "click", "params": {}, "meta": {"skill": "aim"} | ({"heard": {"brief": brief}} if agent == b and heard and i == 1 else {})}
             for i in range(4)]
    (folder / "steps.jsonl").write_text("".join(json.dumps(s) + "\n" for s in steps))
    (folder / "episode.json").write_text(json.dumps({"status": status, "raw_best": 3 if agent == b else 0, "score": 0.1,
                                                     "minutes": float(minutes), "render_stats": {"speed": 1.0}}))
    with open(os.environ["STUB_LOG"], "a") as log:
        log.write(f"{name} {seed} {game} {agent}\n")
'''


class Model(BaseHTTPRequestHandler):
    asked = []

    def do_POST(self):
        said = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        Model.asked.append(said["messages"][-1]["content"])
        self.send_response(404 if said["model"] == "missing" else 200)
        self.end_headers()
        if said["model"] == "missing":                  # as the server says of a model it does not have
            self.wfile.write(json.dumps({"error": "model 'missing' not found"}).encode())
            return
        reading = {"move": ARROWS, "act": ["z"], "avoid": [], "mouse": "none"}
        self.wfile.write(json.dumps({"message": {"content": json.dumps(reading)}}).encode())

    def log_message(self, *a):
        pass


def main():
    server = HTTPServer(("127.0.0.1", 0), Model)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    host = f"http://127.0.0.1:{server.server_address[1]}"
    name = f"dry_{os.getpid()}"
    RUNS.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "player.py").write_text(PLAYER)
        (tmp / "player.sh").write_text(f'exec python3 "{tmp}/player.py" "$@"\n')
        log = tmp / "played.txt"
        log.write_text("")
        env = os.environ | {"GGA_PLAY": str(tmp / "player.sh"), "STUB_RUNS": str(RUNS), "STUB_LOG": str(log)}

        def start(run, host=host, seen="alpha", games="alpha beta gamma delta", model="made-up"):
            words = ["bash", str(REPO / "scripts" / "compare_games.sh"), run, "1", "31 32 33", games, "skills", "watchers"]
            return subprocess.run(words + [seen] * bool(seen), env=env | {"GGA_MODEL_HOST": host, "GGA_STYLE_MODEL": model},
                                  capture_output=True, text=True)

        played = lambda: log.read_text().splitlines()
        try:
            done = start(name)
            out = done.stdout.splitlines()
            assert done.returncode == 0 and out[-1].endswith("done"), (done.stdout[-600:], done.stderr[-600:])
            first = [row for row in played() if row.startswith(name + " ")]
            again = [row for row in played() if row.startswith(name + "_again ")]
            assert len(first) == 24 and len(set(first)) == 24, first      # four games, three seeds, two brains: once each
            assert sorted(again) == sorted(f"{name}_again {seed} {game} {agent}" for seed, game in (("32", "beta"), ("33", "gamma"))
                                           for agent in ("skills", "watchers")), again
            assert any(row.endswith("pairs to play again: 2") for row in out), out
            briefs = (RUNS / f"{name}_briefs.txt").read_text().splitlines()
            met = briefs[-1].startswith("the bar: met")
            assert met or briefs[-1].startswith("the bar: not met"), briefs[-1]
            assert sum(text.startswith("Controls: ") for text in Model.asked) == 40, len(Model.asked)
            assert sum(text == "Say ok." for text in Model.asked) == 14               # before each pair: 12, and 2 again
            table = (RUNS / f"{name}_table.txt").read_text().splitlines()
            assert table == out[-len(table) - 1:-1], "the table that is kept is not the one that was printed"
            assert table[-1] == "the rule's line: 1" and "higher in 4 games, lower in 0, of 4 counted" in table[-3], table[-4:]
            assert table[-2].endswith("(alpha): higher there does not count for line 1"), table[-2]
            assert sum("played again" in row for row in table) == 2 and not any("DOES NOT COUNT" in row for row in table), table

            asked, before = len(Model.asked), played()                    # the same command once more: nothing is played twice
            done = start(name)
            assert done.returncode == 0 and played() == before, done.stdout[-600:]
            assert sum(text.startswith("Controls: ") for text in Model.asked[asked:]) == 0, "the fresh texts were marked twice"
            assert (RUNS / f"{name}_table.txt").read_text().splitlines() == table

            done = start(name + "b", host="http://127.0.0.1:9", seen="")              # no model: stopped before any game
            assert done.returncode == 1 and "the model does not answer" in done.stdout and played() == before, done.stdout
            done = start(name + "c", host="http://127.0.0.1:9")                       # no model for the fresh texts either
            assert done.returncode == 1 and "could not be marked" in done.stdout and played() == before, done.stdout
            assert not (RUNS / f"{name}c_briefs.txt").exists()
            (RUNS / f"{name}d_briefs.txt").write_text("half a result\n")              # a kept answer that says nothing
            done = start(name + "d")
            assert done.returncode == 1 and "does not end with the bar" in done.stdout and played() == before, done.stdout
            done = start(name + "h", seen="", model="missing")                        # a server without the model
            assert done.returncode == 1 and "the model does not answer" in done.stdout and played() == before, done.stdout
            for run, last in ((name + "f", "the bar: met (made up)"), (name + "g", "the bar: not met (made up)")):
                (RUNS / f"{run}_briefs.txt").write_text(f"40 texts.\n{last}\n")        # a kept answer is not asked for again,
                done = start(run, games="alpha beta gamma")                             # and the table is the same either way
                table = (RUNS / f"{run}_table.txt").read_text().splitlines()
                assert done.returncode == 0 and f"fresh texts, {last}" in done.stdout, done.stdout[-400:]
                assert table[-2].endswith("(alpha): higher there does not count for line 1"), table[-3:]
            before = played()
            game = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)", "gga.runner"])   # a game still running
            try:
                done = start(name + "i", seen="")
                assert done.returncode == 1 and "a game is still running" in done.stdout and played() == before, done.stdout
            finally:
                game.kill()
                game.wait()
            done = start(name + "e", seen="", games="alpha beta")                     # no seventh word: no fresh texts
            assert done.returncode == 0 and not (RUNS / f"{name}e_briefs.txt").exists(), done.stdout[-600:]
            assert done.stdout.splitlines()[-2] == "the rule's line: none, too few games counted", done.stdout[-300:]
        finally:
            for path in RUNS.glob(name + "*"):
                shutil.rmtree(path) if path.is_dir() else path.unlink()
    server.shutdown()
    print("ok")


if __name__ == "__main__":
    sys.exit(main())
