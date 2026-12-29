"""Brain 4 on tiny made-up games, with made-up models in place of a real one. Needs the contest files: ~/gga/venv/bin/python tests/test_watchers.py"""
import base64
import io
import json
import random
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from types import SimpleNamespace

import numpy as np
from PIL import Image

from made_up import Grid, Menu, Tiles, play
from gga.protocol import check_action, valid_key                             # after made_up, which finds the contest files
from gga_agent.body import Body
from gga_agent.brains.skills import Skills
from gga_agent.controls import ARROWS, BRIEF, BRIEF_FORM, SPELLED, key_name, parse
from gga_agent.brains import watchers
from gga_agent.brains.watchers import Reader, Watchers


class Silent:
    """A model that is never there."""

    def new_game(self, controls=""):
        pass

    def brief(self):
        return None


class Says(Silent):
    """A made-up model: its reading of the brief comes in after so many decisions."""

    def __init__(self, brief, after=0):
        self.read, self.after, self.left, self.games = brief, after, None, 0

    def new_game(self, controls=""):
        self.left, self.games = self.after, self.games + 1

    def brief(self):
        if self.left is None:
            return None
        self.left -= 1
        if self.left >= 0:
            return None
        self.left = None
        return self.read if isinstance(self.read, str) else json.dumps(self.read)


def read(move=(), act=(), avoid=(), mouse="none"):
    return {"move": list(move), "act": list(act), "avoid": list(avoid), "mouse": mouse}


class Record(Body):
    """The body, keeping every decision and how long the program then still had to run."""

    def __init__(self, brain):
        super().__init__(brain)
        self.log = []

    def step(self, obs, tools):
        action = super().step(obs, tools)
        self.log.append((action, obs.program_left_s))
        return action


class Squares:
    """A still board with one thing to use, which moves elsewhere each time. A grey speck drifts, so it never stands still."""

    def __init__(self):
        self.live, self.score, self.keys, self.buttons, self.pressed_at = False, 0, set(), set(), None

    def tick(self, t, keys, clicks):
        self.live |= "Space" in keys

    def at(self):
        return 60 + 97 * self.score % 280, 50 + 71 * self.score % 150

    def on(self, point):
        return point is not None and abs(point[0] - self.at()[0]) < 22 and abs(point[1] - self.at()[1]) < 22

    def hand(self, keys, buttons, point):
        down, up, new = set(buttons) - self.buttons, self.buttons - set(buttons), set(keys) - self.keys
        self.keys, self.buttons = set(keys), set(buttons)
        if self.live and self.scores(down, up, new, point):
            self.score += 1

    def draw(self, t):
        im = np.full((250, 400, 3), 40 if self.live else 160, np.uint8)
        if self.live:
            x, y = self.at()
            im[y - 20:y + 20, x - 20:x + 20] = self.colour
            x = int(t * 30) % 390
            im[235:245, x:x + 10] = 110
        return im


class Right(Squares):
    controls = "Press Space to start. Right-click a red square to collect it."
    colour = (220, 60, 50)

    def scores(self, down, up, new, point):
        return "right" in down and self.on(point)


class Hover(Squares):
    controls = "Press Space to start. Hover a blue square and press Q or W to build on it."
    colour = (60, 90, 230)

    def scores(self, down, up, new, point):
        return bool(new & {"q", "w"}) and not self.buttons and self.on(point)


class Carry(Squares):
    controls = "Press Space to start. Drag the green square well away to clear it."
    colour = (60, 210, 90)
    held = None

    def scores(self, down, up, new, point):
        if "left" in down:
            self.held = point if self.on(point) else None
        if "left" not in up or self.held is None:
            return False
        far = abs(point[0] - self.held[0]) + abs(point[1] - self.held[1])
        self.held = None
        return far >= 60


failed, logs = [], []
AIMED = 50                 # of 300 decisions. Measured: 84 and 77 where Aim looks at every decision, 26 and 29 where
                           # it looks only at its own (a planted mistake)


def check(ok, why):
    if not ok:
        failed.append(why)


def run(game, brain, seconds, reader=None):
    body = Record(brain(reader or Silent()) if brain is Watchers else brain())
    play(game, body.brain, seconds, body=body)
    logs.append(body.log)
    return body.log


# 1. Nothing new named: the same play as brain 2, action for action.
for make in (Menu, Tiles, Grid):
    plain, new = ([(a.tool, a.params) for a, _ in run(make(), brain, 60)] for brain in (Skills, Watchers))
    differ = next((i for i, (a, b) in enumerate(zip(plain, new)) if a != b), None)
    print(f"{make.__name__}: {len(new)} decisions, first difference at {differ}")
    check(len(plain) >= 300 and plain == new, f"{make.__name__}: not the same play as brain 2 (decision {differ})")

# 2 to 4. What brain 2 cannot do.
for make, hand in ((Right, "right"), (Hover, "hover"), (Carry, "drag")):
    scores = {}
    for brain in (Skills, Watchers):
        game = make()
        log = run(game, brain, 60)
        scores[brain] = game.score
    made = sum(a.meta.get("hand") == hand for a, _ in log)
    print(f"{make.__name__}: Skills {scores[Skills]}, Watchers {scores[Watchers]} ({made} {hand} actions)")
    check(scores[Skills] == 0, f"{make.__name__}: brain 2 scored, so the game does not test the new move")
    check(scores[Watchers] >= 3, f"{make.__name__}: the new move did not score")
    # Aim still sees what moves, though only some decisions are its own: it holds a button on the drifting speck.
    aimed = sum(a.tool == "sequence" and a.params["steps"][0]["duration_ms"] == 400 for a, _ in log)
    print(f"{make.__name__}: {aimed} decisions aimed at the thing that moves")
    check(aimed >= AIMED, f"{make.__name__}: Aim lost sight of what moves ({aimed} decisions)")

# 6. A drag is not cut (the log is Carry's, played by Watchers).
drags, waited, cut, running = 0, 0, 0, False
for action, left in log:
    if running and left > 0:
        waited, cut = waited + 1, cut + (action.tool != "skip")
    else:
        running = False
    if action.tool == "drag":
        drags, running = drags + 1, True
print(f"drags {drags}, decisions while one ran {waited}, of those not skip {cut}")
check(drags and waited and not cut, "a running drag was cut")

# --- the second stage: what a model reads in the brief -----------------------------------------------------------
class Keys:
    """Named like a mouse game, played with keys: the click only gives it the keyboard. Points for the firing key."""
    controls = "Click the game to focus it. Arrow keys move; Z or W fires."

    def __init__(self, controls=None, fire=("z", "w")):
        self.live, self.score, self.fire, self.controls = False, 0, fire, controls or self.controls

    def tick(self, t, keys, clicks):
        self.score += sum(k in self.fire for k in keys) if self.live else 0
        self.live |= bool(clicks) or "Space" in keys

    def draw(self, t):
        im = np.full((250, 400), 40 if self.live else 160, np.uint8)
        x = int(t * 60) % 340 if self.live else 100                # a menu stands still, a game that runs does not
        im[50:100, x:x + 60] = 240
        return im


# 7. The model's reading of the brief: the firing keys are found, and the mouse stays in hand. With no model the game
# is played as by brain 2. What the model read is in the record of the run, once.
FOCUS = read(ARROWS, ["z", "w"], [], "focus")
scores = {}
for name, brain, reader in (("Skills", Skills, None), ("Watchers, no model", Watchers, None), ("Watchers, a model", Watchers, Says(FOCUS))):
    game = Keys()
    log = run(game, brain, 60, reader)
    scores[name] = game.score
print(f"Keys: {scores}")
check(scores["Skills"] == 0 and scores["Watchers, no model"] == 0, "Keys: scored with no model, so the game does not test the reading")
check(scores["Watchers, a model"] >= 10, "Keys: the firing keys that the model read were not used")
heard = [a.meta["heard"] for a, _ in log if "heard" in a.meta]
check(len(heard) == 1 and heard[0]["brief"]["act"] == ["z", "w"] and heard[0]["brief"]["mouse"] == "focus",
      "the model's reading of the brief is not in the record, once")
check(heard[0]["brief"]["added"] == ["z", "w"], f"the record names other added keys than Z and W: {heard[0]['brief']['added']}")
mouse = sum(any("x" in s for s in a.params.get("steps", [])) for a, _ in log[150:])
check(mouse >= 100, f"the mouse was put down on the model's word ({mouse} of 150 decisions with it)")

# 8. The reading comes in during play, in a game of keys alone: the library begins afresh, and the new key is played.
game = Keys("Press Space to start. Use the arrow keys to move.", fire=("x",))
game.controls += " X fires."
plain = parse(game.controls)
log = run(game, Watchers, 60, Says(read(ARROWS, ["x"]), after=100))
at = next(i for i, (a, _) in enumerate(log) if "heard" in a.meta)
print(f"Keys, the reading comes late: decision {at}, score {game.score}")
check(plain.act == [] and not plain.pointer and plain.move == ARROWS and at >= 100, "the made-up brief does not test a late reading")
check(game.score >= 5, "the key that came late was not played")

# 9. Brain 4 loses no key and no mouse that brain 2 plays with, whatever the model reads in the brief: here it says
# to avoid every key and that the mouse is not for play. And a key that the contest would refuse is not taken.
def picture():
    buf = io.BytesIO()
    Image.fromarray(np.full((250, 400), 90, np.uint8)).save(buf, "JPEG")
    return buf.getvalue()


def decide(brain, t, moved=False):
    grid = np.zeros((25, 40))
    obs = SimpleNamespace(elapsed_s=t, image=picture(), info=info, last_action=None, program=[], program_left_s=0.0)
    return brain.act(obs, grid, np.full(grid.shape, moved))


for text in ("Arrow keys move, Space jumps. Press Space to restart after a crash.", "Press Z to shoot and P to pause.",
             "Use W, A, S and D to move and P to pause.", "WASD to move, Space=fire, P=pause.",
             "The game never pauses: press Space to shoot.", "Arrow keys move, Space fires and Esc pauses.",
             "Press Space to flap. After a crash press Space to start a new game.", "Click the targets. Press R to reload."):
    c = parse(text)
    brain = Watchers(Says(read([], [], c.move + c.act + ["q"], "none")))
    info = {"width": 400, "height": 250, "controls": text}
    brain.new_game(info, c, random.Random(0))
    for i in range(30):
        decide(brain, round(0.2 * i, 1))
    check(set(c.move + c.act) <= set(brain.c.move + brain.c.act) and (brain.c.pointer or not c.pointer)
          and brain.c.buttons == c.buttons, f"brain 4 lost a key or the mouse that brain 2 plays with: {text}")
info = {"width": 400, "height": 250, "controls": "Use the arrow keys to move. Fire with F12 or with the key marked ~."}
brain = Watchers(Says(read(ARROWS, ["F12", "~", "\u2190", "g g"])))
brain.new_game(info, parse(info["controls"]), random.Random(0))
decide(brain, 0.0)
check(brain.c.act == ["~"], f"keys that are none were taken on the model's word: {brain.c.act}")
refused = [w for w in [chr(i) for i in range(32, 127)] + list(SPELLED) + ["\u2190", "\u00e9", "\u4e2d"]
           if key_name(w) and not valid_key(key_name(w))]
check(not refused, f"controls.key_name gives keys that the contest refuses: {refused}")      # controls.py cannot ask it

# 9b. The library begins afresh in the middle of play and would first watch. Whatever the play before still holds
# is then let go at once, and only then: a release where nothing is held would look to the body like a move.
# A reading that adds nothing leaves the library as it is.
for held, want in (([{"keys": ["ArrowLeft"], "buttons": [], "duration_ms": 400}], "sequence"),
                   ([{"keys": [], "buttons": ["left"], "duration_ms": 400}], "sequence"),
                   ([{"keys": [], "buttons": [], "duration_ms": 0}], "skip"), ([], "skip")):
    info = {"width": 400, "height": 250, "controls": "Use the arrow keys to move. X fires."}
    brain = Watchers(Says(read(ARROWS, ["x"]), after=2))
    brain.new_game(info, parse(info["controls"]), random.Random(0))
    lib = brain.repeat
    decide(brain, 0.0, moved=True), decide(brain, 0.2, moved=True)
    obs = SimpleNamespace(elapsed_s=0.4, image=picture(), info=info, last_action=None, program=held, program_left_s=0.0)
    action = brain.act(obs, np.zeros((25, 40)), np.ones((25, 40), bool))
    check("heard" in action.meta and brain.repeat is not lib and brain.c.act == ["x"], "the late reading was not taken")
    check(action.tool == want and (want == "skip" or action.params["steps"] == [{"duration_ms": 0}]),
          f"with {held} held, the library beginning afresh sent {action.tool} {action.params}")
brain = Watchers(Says(read(ARROWS, []), after=2))
brain.new_game(info, parse(info["controls"]), random.Random(0))
lib = brain.repeat
tools = [decide(brain, round(0.2 * i, 1), moved=True) for i in range(5)]
check(brain.repeat is lib and any("heard" in a.meta for a in tools), "a reading that adds nothing made the library begin afresh")
check([a.meta["heard"]["brief"]["added"] for a in tools if "heard" in a.meta] == [[]], "a reading that adds nothing is recorded as adding keys")

# 10. Readings that are not in the form asked for change nothing and raise nothing. Nor does a game with no brief.
for name, bad in (("no JSON", "the arrow keys"), ("a list", [1, 2]), ("no mouse", {"move": [], "act": ["z"], "avoid": []}),
                  ("keys that are no list", {"move": "wasd", "act": "z", "avoid": [], "mouse": "none"})):
    game = Keys()
    reader = Says(bad)
    log = run(game, Watchers, 20, reader)
    print(f"the model's reading is {name}: score {game.score}")
    check(game.score == 0, f"the model's reading is {name}: handled wrongly")
    check([a.meta["heard"] for a, _ in log if "heard" in a.meta] == [{"brief": None}],
          f"the model's reading is {name}: the record does not say that it could not be read")
for controls in (None, ""):
    brain = Watchers(Reader(host="http://127.0.0.1:9", name="made-up"))
    info = {"width": 400, "height": 250, "controls": controls}
    brain.new_game(info, parse(controls or ""), random.Random(0))
    decide(brain, 0.0)
    check(threading.active_count() == 1, f"a game whose brief is {controls!r} was asked about")

# 11. The real Reader against a made-up server: what it sends, that it asks again when the first question fails, and
# that a reading for a game that is over does not reach the next game.
class Server(BaseHTTPRequestHandler):
    hold, seen, fail = threading.Event(), [], [1]                   # fail: so many questions get no answer

    def do_POST(self):
        asked = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        Server.seen.append(asked)
        Server.hold.wait(5)
        if "Take care" in asked["messages"][1]["content"]:          # the answer for the game before comes back last
            time.sleep(0.1)
        if "No answer" in asked["messages"][1]["content"]:          # a game whose question always fails
            self.send_response(500)
            self.end_headers()
            return
        if Server.fail[0]:
            Server.fail[0] -= 1
            self.send_response(500)
            self.end_headers()
            return
        self.send_response(200)
        self.end_headers()
        key = "z" if "Z fires" in asked["messages"][1]["content"] else "x"
        self.wfile.write(json.dumps({"message": {"content": json.dumps(read(ARROWS, [key], ["p"], "focus"))}}).encode())

    def log_message(self, *a):
        pass


def came(reader):
    for _ in range(300):
        if reader.keys:
            return True
        time.sleep(0.01)
    return False


check(watchers.BRIEF_WAITS[0] == 0 and len(watchers.BRIEF_WAITS) >= 3 and sum(watchers.BRIEF_WAITS) >= 30,
      "the brief is not asked about at once, or not again long enough for a model that is still loading")
watchers.BRIEF_WAITS = (0, 0.05, 0.05)
info = {"width": 400, "height": 250, "controls": "Click the game to focus it. Arrow keys move; Z fires; P pauses."}
server = ThreadingHTTPServer(("127.0.0.1", 0), Server)
threading.Thread(target=server.serve_forever, daemon=True).start()
reader = Reader(host=f"http://127.0.0.1:{server.server_port}", name="made-up")
brain = Watchers(reader)
Server.hold.set()
brain.new_game(info, parse(info["controls"]), random.Random(0))
check(came(reader), "the reader got no answer from the made-up server")
sent = Server.seen[-1]
check(len(Server.seen) == 2 and sent["model"] == "made-up" and sent["format"] == BRIEF_FORM and sent["think"] is False
      and sent["options"] == {"temperature": 0, "num_predict": 200} and sent["stream"] is False
      and sent["messages"][0]["content"] == BRIEF and sent["messages"][1] == {"role": "user", "content": "Controls: " + info["controls"]},
      f"the reader did not ask about the controls text again after a failure, with no picture ({len(Server.seen)} questions)")
told = ["heard" in decide(brain, 0.0).meta]
check(brain.c.act == ["z"] and brain.c.pointer and brain.c.buttons == ["left"], f"the real reader's answer was not used: {brain.c}")
for i in range(1, 30):
    told.append("heard" in decide(brain, round(0.2 * i, 1), moved=True).meta)
check(len(Server.seen) == 2 and told == [True] + [False] * 29, "the brief was asked about, or its reading taken, more than once")
Server.hold.clear()                                                 # a slow answer, and the next game begins meanwhile
other = {**info, "controls": "Click the game to focus it. Arrow keys move; Z fires; P pauses. Take care."}
brain.new_game(other, parse(other["controls"]), random.Random(0))
for _ in range(300):                                                # the question has reached the server
    if len(Server.seen) == 3:
        break
    time.sleep(0.01)
info = {**info, "controls": "Click the game to focus it. Arrow keys move; X fires; P pauses."}
brain.new_game(info, parse(info["controls"]), random.Random(0))
Server.hold.set()
check(came(reader), "the reader got no answer for the next game")
time.sleep(0.2)                                                     # the answer for the game before has come back too
decide(brain, 0.0)
check(len(Server.seen) == 4 and brain.c.act == ["x"], f"a reading for the game before reached the next game: {brain.c.act}")
gone = {**info, "controls": "No answer. Arrow keys move."}          # a game that is over stops asking, though it got no answer
brain.new_game(gone, parse(gone["controls"]), random.Random(0))
for _ in range(300):
    if len(Server.seen) == 5:
        break
    time.sleep(0.01)
brain.new_game(info, parse(info["controls"]), random.Random(0))
check(came(reader), "the reader got no answer for the game after one that failed")
time.sleep(0.3)
check(len(Server.seen) == 6, f"a game that was over went on asking about its brief ({len(Server.seen)} questions)")
Server.hold.clear()                                                 # that reading was never taken: it is not the next game's
brain.new_game(info, parse(info["controls"]), random.Random(0))
check(reader.brief() is None, "a reading that was not taken reached the next game")
Server.hold.set()
server.shutdown()
server.server_close()
print(f"the real reader: {len(Server.seen)} questions sent")

# 11b. No server at all: the game is played as with no model, and nothing is raised.
reader = Reader(host="http://127.0.0.1:9", name="made-up")
brain = Watchers(reader)
plain = Watchers(Silent())
for b in (brain, plain):
    b.new_game(info, parse(info["controls"]), random.Random(0))
same = all((lambda x, y: (x.tool, x.params) == (y.tool, y.params))(decide(brain, round(0.2 * i, 1), moved=True),
                                                                  decide(plain, round(0.2 * i, 1), moved=True)) for i in range(100))
print(f"no server: the same play as with no model: {same}")
check(same and brain.c.act == [], "with no server the play was not that of the first stage")

# 11c. A second game begins with brain 2's reading, until the model's comes in.
reader = Says(FOCUS)
brain = Watchers(reader)
info = {"width": 400, "height": 250, "controls": Keys.controls}
brain.new_game(info, parse(Keys.controls), random.Random(0))
decide(brain, 0.0)
was = list(brain.c.act)
reader.read = "nothing"
info = {"width": 400, "height": 250, "controls": "Click the targets."}
brain.new_game(info, parse(info["controls"]), random.Random(1))
decide(brain, 0.0)
check(was == ["z", "w"] and brain.c.act == [] and brain.c.move == [] and not brain.let_go and reader.games == 2,
      "the next game began with the last game's reading")

# 5. Everything either brain sent is legal.
sent = 0
for log in logs:
    for action, _ in log:
        try:
            check_action(action.tool, action.params, 400, 250)
        except ValueError as e:
            check(False, f"illegal action: {e}")
        for step in action.params.get("steps", []):                 # check_action lets any one character by
            check(all(valid_key(k) for k in step.get("keys", [])), f"a key that is none: {step.get('keys')}")
        sent += 1
print(f"{sent} actions checked")
print("\n".join(dict.fromkeys(failed)) or "watchers ok")
sys.exit(bool(failed))
