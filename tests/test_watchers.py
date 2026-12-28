"""Brain 4's first stage on tiny made-up games. Needs the contest files: ~/gga/venv/bin/python tests/test_watchers.py"""
import sys

import numpy as np

from made_up import Grid, Menu, Tiles, play
from gga.protocol import check_action                             # after made_up, which finds the contest files
from gga_agent.body import Body
from gga_agent.brains.skills import Skills
from gga_agent.brains.watchers import Watchers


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


def run(game, brain, seconds):
    body = Record(brain())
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

# 5. Everything either brain sent is legal.
sent = 0
for log in logs:
    for action, _ in log:
        try:
            check_action(action.tool, action.params, 400, 250)
        except ValueError as e:
            check(False, f"illegal action: {e}")
        sent += 1
print(f"{sent} actions checked")
print("\n".join(dict.fromkeys(failed)) or "watchers ok")
sys.exit(bool(failed))
