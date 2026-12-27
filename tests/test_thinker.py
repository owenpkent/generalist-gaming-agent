"""Brain 3 on tiny made-up games, with made-up models in place of a real one. Needs the contest files:
~/gga/venv/bin/python tests/test_thinker.py"""
import json
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import io
import random
from types import SimpleNamespace

import numpy as np
from PIL import Image

from made_up import Grid, Menu, Runner, play
from gga_agent.controls import parse
from gga_agent.brains import thinker                                # after made_up, which finds the contest files
from gga_agent.brains.skills import Skills
from gga_agent.brains.thinker import (DRY_SLICES, FREE_SLICES, READS_MIN, SLICE_S, THINK_S, Model, Progress, Thinker,
                                      number_in)

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from read_test import RULES                                         # noqa: E402

assert thinker.QUESTION == RULES, "the model must be asked in the wording that was measured"
assert [number_in(t) for t in ("PLAYING 120", "WAITING NONE", "Playing, $1,050.", "", "7/50")] == [120, None, 1050, None, 7]


# --- which way of playing gets the time -----------------------------------------------------------
def ways(seconds, score, every=THINK_S, gap_at=None):
    """Play so long. score(t, way) is what the model reads every so often, or None. Returns the way at each decision."""
    p, out, t, asked = Progress(), [], 0.0, 0.0
    while t < seconds:
        if t - asked >= every:
            asked, number = t, score(t, p.way)
            if number is not None:
                p.read(number)
        out.append(p.choose(t))
        t = round(t + (gap_at[1] if gap_at and abs(t - gap_at[0]) < 0.01 else 0.2), 2)
    return out


def free_share(out):
    return out.count("free") / len(out)


assert free_share(ways(600, lambda t, way: None)) == 0, "with nothing read, the library's own pick plays"
assert free_share(ways(600, lambda t, way: int(t))) == 0, "a pick that earns is never dropped"
assert free_share(ways(600, lambda t, way: int(t) % 7)) == 0, "short rounds whose score climbs and falls back are earning"
# One number read too few in every slice: nothing is judged.
assert free_share(ways(600, lambda t, way: 5, every=SLICE_S / (READS_MIN - 1) + 0.2)) == 0

earned = {"free": 0}
def only_free(t, way):                                              # the score climbs only under free play
    earned["free"] += way == "free"
    return earned["free"]
out = ways(600, only_free)
first = out.index("free") * 0.2
assert abs(first - DRY_SLICES * SLICE_S) < 1, f"free play should get its turn after {DRY_SLICES} dry slices, not at {first} s"
after = out[out.index("free"):]
turns = "".join("s" if w == "skills" else "f" for w in after).split("f")
assert after.count("free") / len(after) >= 0.75, "free play that earns, where the library earns nothing, keeps most of the game"
assert max(map(len, turns)) <= SLICE_S / 0.2 + 1 and after.count("skills"), "... and the library gets one slice at a time to show what it earns"

total = {"n": 0}
def library_catches_up(t, way):                                     # free play trickles; from 60 s on the library earns more
    total["n"] += 1 if way == "free" else 5 if t >= 60 else 0
    return total["n"]
out = ways(600, library_catches_up)
assert out[int(100 / 0.2)] == "free", "the library earned nothing at first, so free play should have had the game"
assert "free" not in out[int((60 + (FREE_SLICES + 1) * SLICE_S + 5) / 0.2):], "a trickle under free play kept the game from a library that earns more"

assert free_share(ways(600, lambda t, way: None if way == "free" else 5)) <= 0.16, "free play under which nothing can be read must come back later each time"
assert 0 < free_share(ways(600, lambda t, way: 50 if int(t / 2) % 2 else 0)) <= 0.16, "a number that comes and goes is not earning"

# A point scored just before the library loses the game must not be counted for free play.
out = ways(200, lambda t, way: 5 if t < 58 else 6)
assert out[int(75 / 0.2)] == "free" and out[int(95 / 0.2)] == "skills", "free play was credited with a rise from before its turn"

out = ways(600, lambda t, way: 5)                                   # the same number for ever: neither way earns
assert 0 < free_share(out) <= 0.16, f"a score that never moves may cost 15% of a game at most, not {free_share(out):.0%}"
gaps = [i for i in range(1, len(out)) if out[i] == "free" and out[i - 1] == "skills"]
assert len(gaps) == 3 and gaps[2] - gaps[1] > gaps[1] - gaps[0], "each fruitless turn of free play makes the next come later"

stage = {"left": 3}
def free_dries_up(t, way):                                          # free play earns for three slices, then no more
    if way == "free" and t < 60 + 3 * SLICE_S:
        stage["left"] += 1
    return stage["left"]
out = ways(400, free_dries_up)
assert out[int(100 / 0.2)] == "free" and out[int((60 + 4 * SLICE_S + 5) / 0.2)] == "skills", "free play that stops earning gives the game back"

p = Progress()
for n in (5, 5, 500, 5, 5):
    p.read(n)
assert p.gain == 0, "one misreading must not count as a gain"
p = Progress()
for n in (0, 50, 0, 50, 0, 50, 0, 50):
    p.read(n)
assert p.gain == 0, "a number that comes and goes must not count as a gain"
p = Progress()
for n in (10, 20, 30, 40, 0, 5, 10):
    p.read(n)
assert p.gain == 10 and p.level == 5, f"rises count, and the fall at a new round takes nothing back: {p.gain}"
p = Progress()
for n in (30, 30, 30, 0, 60, 0, 60, 60):
    p.read(n)
assert p.gain == 60, f"a new round's points count in full, also when it passes the old round's score at once: {p.gain}"

# Ten minutes of a menu between two decisions is not play: the slice does not end there.
out = ways(650, lambda t, way: 5, gap_at=(10.0, 600.0))
assert free_share(out) == 0 and len(out) > 150


# --- the brain on made-up games -------------------------------------------------------------------
class Silent:
    """No model: nothing is ever answered."""
    def new_game(self): pass
    def look(self, jpeg, at): return False
    def answers(self): return []


class Says:
    """A model that answers at once."""
    def __init__(self, say):
        self.say, self.done, self.games = say, [], 0
    def new_game(self):
        self.done, self.games = [], self.games + 1
    def look(self, jpeg, at):
        self.done.append(self.say(at))
        return True
    def answers(self):
        out, self.done = self.done, []
        return out


def traced(brain):
    """The brain, with every decision it makes written down."""
    brain.trace, act = [], brain.act
    def noting(obs, now, changed):
        a = act(obs, now, changed)
        brain.trace.append((round(obs.elapsed_s, 2), a.tool, json.dumps(a.params, sort_keys=True)))
        return a
    brain.act = noting
    return brain


for make in (Grid, Menu, Runner):
    library, ours = traced(Skills()), traced(Thinker(Silent()))
    play(make(), library, 150)
    play(make(), ours, 150)
    assert ours.trace == library.trace and len(ours.trace) > 300, f"{make.__name__}: with no model, brain 3 must play as the skill library does"

for make in (Grid, Menu, Runner):
    library, ours = traced(Skills()), traced(Thinker(Says(lambda at: f"PLAYING {int(at)}")))
    play(make(), library, 150)
    play(make(), ours, 150)
    assert ours.trace == library.trace, f"{make.__name__}: while the score climbs, brain 3 must play as the skill library does"

for make in (Grid, Menu, Runner):                                   # turn-based, mouse, and short rounds with keys
    meta = play(make(), Thinker(Says(lambda at: "WAITING 7")), 300)
    names = [m["skill"] for m in meta if "skill" in m]
    free = names.count("free") / len(names)
    print(f"{make.__name__}: a score that never moves gives free play {free:.0%} of 300 s of decisions")
    assert 0 < free <= 0.25, f"{make.__name__}: free play had {free:.0%}"

# One agent plays game after game: what was read in one game must not count in the next. In the first game free play
# earns nothing, so its next turn would come later; the second game must give it a turn as early as a first game does.
model = Says(lambda at: "WAITING 7")
first, fresh = traced(Thinker(model)), traced(Thinker(Says(lambda at: "WAITING 7")))
play(Runner(), first, 200)
first.trace = []
play(Grid(), first, 100)
play(Grid(), fresh, 100)
assert model.games == 2 and first.trace == fresh.trace, "the second game was played differently after another game"
assert first.progress.patience == 2 * DRY_SLICES, "the second game should have had exactly one turn of free play"


class Stutter:
    """Real time with arrow keys, but the picture moves only every 0.6 s: many looks see no change."""
    controls = "Press Enter to start. Use the arrow keys to steer."

    def __init__(self):
        self.live = False

    def tick(self, t, keys, clicks):
        self.live = self.live or "Enter" in keys

    def draw(self, t):
        im = np.full((250, 400), 200, np.uint8)
        if self.live:
            x = int(t / 0.6) * 37 % 340
            im[100:150, x:x + 60] = 60
        else:
            im[60:100, 100:300] = 60
        return im


# When the library takes the game back from free play, an unchanged look must not be read as "this game waits for
# us": that was true of the screen half a minute ago, if ever.
for brain in (Skills(), Thinker(Says(lambda at: "WAITING 7"))):
    names = [m["skill"] for m in play(Stutter(), brain, 300) if "skill" in m]
    assert "explore" not in names, f"{type(brain).__name__}: a real-time game was taken for a turn-based one"
assert "free" in names

# The same by hand, for the case the game above does not reach: free play's last move was a wait, and the look after
# it shows no change. The library last saw the screen 40 s ago.
info = {"width": 400, "height": 250, "controls": Stutter.controls}
shot = io.BytesIO()
Image.fromarray(Stutter().draw(0.0)).save(shot, "JPEG")
look = lambda at: SimpleNamespace(elapsed_s=at, image=shot.getvalue(), info=info, last_action=None, program=[],
                                  program_left_s=0.0)
grid, still = np.zeros((25, 40), np.float32), np.zeros((25, 40), bool)
brain = Thinker(Silent())
brain.new_game(info, parse(Stutter.controls), random.Random(0))
brain.act(look(0.0), grid, ~still)
noted = len(brain.repeat.round)
brain.repeat.until = 9.0                                            # as if the best round were being played again
brain.progress.way = "free"
brain.act(look(40.0), grid, still)
assert brain.repeat.until == 0.0, "the best round must not be taken up again after another way played"
assert len(brain.repeat.round) > noted, "free play with keys is noted for Repeat, as the library's own free rounds are"
brain.progress.way, brain.busy = "skills", False
brain.act(look(40.2), grid, still)
assert not brain.waits, "back from free play, an unchanged look was read as a game that waits for us"
assert brain.base.since == 40.2, "the Experimenter's trial from before the change went on, and would be scored as one"


# --- the real Model class, against a made-up server ------------------------------------------------
class Server(BaseHTTPRequestHandler):
    hold, seen, reply = threading.Event(), [], '{"message": {"content": "PLAYING 42"}}'

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        Server.seen.append(body)
        Server.hold.wait(5)
        self.send_response(200)
        if Server.reply == "cut off":                               # promises more than it sends
            self.send_header("Content-Length", "500")
        self.end_headers()
        self.wfile.write(Server.reply.encode())

    def log_message(self, *a):
        pass


def settled(m):
    for _ in range(500):
        if not m.out:
            return True
        time.sleep(0.01)
    return False


buf = io.BytesIO()
Image.new("RGB", (1600, 1000), (30, 60, 90)).save(buf, "JPEG")
picture = buf.getvalue()

server = ThreadingHTTPServer(("127.0.0.1", 0), Server)
threading.Thread(target=server.serve_forever, daemon=True).start()
m = Model(host=f"http://127.0.0.1:{server.server_port}", name="made-up")
Server.hold.set()
m.new_game()
assert m.look(picture, 0.0) and settled(m) and m.answers() == ["PLAYING 42"] and m.answers() == []
sent = Server.seen[-1]
assert sent["model"] == "made-up" and sent["messages"][0]["content"] == RULES and sent["think"] is False
import base64                                                       # noqa: E402
assert max(Image.open(io.BytesIO(base64.b64decode(sent["messages"][1]["images"][0]))).size) == thinker.SIDE

Server.hold.clear()                                                 # an answer that is slow to come
began = time.perf_counter()
assert m.look(picture, 2.0) and time.perf_counter() - began < 0.1, "asking must not wait for the answer"
assert not m.look(picture, 2.2), "one question at a time"
m.new_game()                                                        # the game ends while the answer is still out
Server.hold.set()
assert settled(m) and m.answers() == [], "an answer about the last game must not reach this one"

Server.reply = "cut off"                                            # an answer that breaks off must not leave a question out for ever
assert m.look(picture, 4.0) and settled(m), "after a broken answer, no further question could be asked"
assert m.answers() == [] and m.failed == 1

Server.hold.clear()                                                 # a question fails after its game is over
assert m.look(picture, 6.0)
m.new_game()
Server.hold.set()
assert settled(m) and m.failed == 0 and m.look(picture, 0.0) and settled(m), "a failure in the last game counted against this one"
m.new_game()

Server.reply = "not what a model server says"
for i in range(thinker.FAILS):
    assert m.look(picture, 10.0 + i) and settled(m)
assert m.answers() == [] and not m.look(picture, 20.0), "after a few failures, asking stops for a while"
assert m.look(picture, 10.0 + thinker.FAILS + thinker.RETRY_S) and settled(m), "... and starts again later"
server.shutdown()
gone = Model(host=f"http://127.0.0.1:{server.server_port}", name="made-up")
server.server_close()
assert gone.look(picture, 0.0) and settled(gone) and gone.answers() == [] and gone.failed == 1, "no server: no answer, no crash"

print("thinker ok")
