"""The body and brains on tiny made-up games. Needs the contest files: ~/gga/venv/bin/python tests/test_body.py"""
import io
import os
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "data" / "generalist-gaming-agent")]
from gga.protocol import Action                                  # noqa: E402
from gga_agent.body import Body                                  # noqa: E402
from gga_agent.brains import Brain                               # noqa: E402
from gga_agent.brains.experimenter import Experimenter           # noqa: E402
from gga_agent.brains.tryout import Tryout                       # noqa: E402

DT = 0.2


class Grid:
    """Turn-based: nothing moves unless a key does. A small room, so walls are hit all the time."""
    controls = "Press any key to begin; use the arrow keys to move. Press R to play again."

    def __init__(self):
        self.x, self.y, self.live, self.moves, self.over_at, self.r_while_live = 2, 2, False, 0, None, 0

    def tick(self, t, keys, clicks):
        for k in keys:
            if not self.live:
                if self.over_at is None or k in ("r", "R"):
                    self.__init__()
                    self.live = True
                continue
            self.r_while_live += k in ("r", "R")
            dx, dy = {"ArrowLeft": (-1, 0), "ArrowRight": (1, 0), "ArrowUp": (0, -1), "ArrowDown": (0, 1)}.get(k, (0, 0))
            self.x, self.y = min(4, max(0, self.x + dx)), min(4, max(0, self.y + dy))
            self.moves += 1

    def draw(self, t):
        im = np.full((250, 400), 40 if self.live else 160, np.uint8)
        im[self.y * 50:self.y * 50 + 50, self.x * 80:self.x * 80 + 80] = 240
        return im


class Menu:
    """Real-time with a moving background everywhere, also behind the menu. Only the Play button starts it."""
    controls = "Click Play to start. Use the arrow keys to fly and click to fire. When it ends the menu returns."

    def __init__(self):
        self.live, self.since, self.rounds, self.waits, self.ended_at = False, 0, 0, [], None

    def tick(self, t, keys, clicks):
        if self.live and t - self.since > 15:
            self.live, self.ended_at = False, t
        for x, y in clicks:
            if not self.live and abs(x - 200) < 20 and abs(y - 156) < 12:
                if self.ended_at is not None:
                    self.waits.append(t - self.ended_at)
                self.live, self.since, self.rounds = True, t, self.rounds + 1

    def draw(self, t):
        im = np.full((250, 400), 40, np.uint8)
        if not self.live:
            im[30:80, 80:320] = 150
            im[90:110, 80:320] = 150 if not self.rounds else 40            # after a round: a score, no story
            im[92:104, 180:220] = 150
            im[145:167, 170:230] = 220
        for i in range(6):
            x = int(t * 40 + i * 70) % 380
            im[20 + i * 38:40 + i * 38, x:x + 20] = 130
        return im


class Burrow:
    """Turn-based with 12 moves a round. The end changes nothing but one small line, and only N starts again."""
    controls = "Press any arrow key to begin. Use the arrow keys to walk, one step per press. When no moves are left press N to start a new game."

    def __init__(self):
        self.live, self.over_at, self.waits, self.rounds = False, None, [], 0

    def tick(self, t, keys, clicks):
        for k in keys:
            if not self.live and (k in ("n", "N") if self.over_at else k.startswith("Arrow")):
                self.waits += [t - self.over_at] if self.over_at else []
                self.live, self.left, self.x, self.y, self.rounds = True, 12, 9, 5, self.rounds + 1
            elif self.live and k.startswith("Arrow"):
                dx, dy = {"ArrowLeft": (-1, 0), "ArrowRight": (1, 0), "ArrowUp": (0, -1), "ArrowDown": (0, 1)}[k]
                self.x, self.y, self.left = min(19, max(0, self.x + dx)), min(9, max(0, self.y + dy)), self.left - 1
                if not self.left:
                    self.live, self.over_at = False, t

    def draw(self, t):
        im = np.full((250, 400), 200 if self.rounds else 90, np.uint8)
        if self.rounds:
            im[self.y * 25:self.y * 25 + 25, self.x * 20:self.x * 20 + 20] = 30
            im[235:240, 120:280] = 200 if self.live else 100
        return im


class Runner:
    """Everything scrolls; every round ends within 3 s, whatever we do, in a frozen scene. Only Enter starts it."""
    controls = "Press Enter to start. Press Space to jump. After a fall press Enter to run again."

    def __init__(self, blink=False):
        self.live, self.over_at, self.waits, self.rounds, self.x, self.blink = False, None, [], 0, 0, blink

    def tick(self, t, keys, clicks):
        if self.live and t - self.since > 2.5:
            self.live, self.over_at = False, t
        if self.live:
            self.x += 24
        elif "Enter" in keys:
            self.waits += [t - self.over_at] if self.over_at else []
            self.live, self.since, self.rounds, self.x = True, t, self.rounds + 1, 0

    def draw(self, t):
        im = np.full((250, 400), 200, np.uint8)
        if not self.rounds:
            im[60:100, 100:300] = 60
            return im
        for i in range(12):
            x = 90 * i + (i * 37) % 50 - self.x % 700 + 40 * (self.rounds % 3)
            if x > -60:
                im[100 + (i * 53) % 80:, max(0, x):max(0, x + 60)] = 60
        if self.blink and not self.live and t % 0.8 < 0.4:
            im[10:20, 180:220] = 60
        return im


class Tiles:
    """Mouse only and no clock: a click matters only on some squares, so most change nothing. It can end after a
    number of tiles; then only a small button in the middle starts it again."""
    controls = "Click PLAY. Click a tile to turn it over."

    def __init__(self, end=None):
        self.live, self.up, self.end, self.turned, self.rounds = False, set(), end, 0, 0

    def tick(self, t, keys, clicks):
        for x, y in clicks:
            if self.end and self.turned >= self.end:
                if abs(x - 200) < 12 and abs(y - 125) < 8:
                    self.turned, self.up, self.rounds = 0, set(), self.rounds + 1
            elif not self.live:
                self.live = abs(x - 200) < 40 and abs(y - 125) < 15
            elif (x // 25 + y // 25) % 4 == 0:
                self.up ^= {(x // 25, y // 25)}
                self.turned += 1

    def draw(self, t):
        im = np.full((250, 400), 40 if self.live else 160, np.uint8)
        if not self.live:
            im[110:140, 160:240] = 220
        for x, y in self.up:
            im[y * 25:y * 25 + 25, x * 25:x * 25 + 25] = 200
        return im


class SidePage:
    """The button in the middle opens a help page, not the game; Play is below it. Shapes drift behind both, or
    everything is still and only Escape leaves the page."""
    controls = "Click PLAY. Click the targets."

    def __init__(self, still=False):
        self.page, self.still = "menu", still

    def tick(self, t, keys, clicks):
        if self.still and self.page == "help" and "Escape" in keys:
            self.page = "menu"
        for x, y in clicks:
            if self.page == "help" and x > 280 and y > 180 and not self.still:
                self.page = "menu"
            elif self.page == "menu" and abs(x - 200) < 45:
                self.page = "help" if abs(y - 125) < 11 else "game" if abs(y - 156) < 11 else "menu"

    def draw(self, t):
        im = np.full((250, 400), 200, np.uint8)
        for i in range(8):
            x = int(t * 25 * (not self.still) + i * 50) % 390
            im[(i * 61) % 240:(i * 61) % 240 + 10, x:x + 10] = 170
        if self.page == "menu":
            im[20:90, 60:340] = 90
            im[114:136, 155:245] = im[145:167, 155:245] = 60
        elif self.page == "help":
            im[190:240, 290:390] = 60
        else:
            im[:] = 40
            im[50:100, int(t * 60) % 340:int(t * 60) % 340 + 60] = 240
        return im


def play(game, brain, seconds, body=None):
    body, t, last, program, meta = body or Body(brain), 0.0, None, [], []
    info = {"width": 400, "height": 250, "controls": game.controls}
    while t < seconds:
        buf = io.BytesIO()
        Image.fromarray(game.draw(t)).save(buf, "JPEG", quality=90)
        left = sum(s["duration_ms"] for s in program) / 1000
        obs = SimpleNamespace(elapsed_s=round(t, 2), image=buf.getvalue(), info=info, last_action=last,
                              program=program, program_left_s=left)
        a = body.step(obs, None)
        meta.append(a.meta)
        last = {"tool": a.tool}
        keys, clicks = [], []
        if a.tool == "sequence":
            program = [{"keys": [], "buttons": [], "duration_ms": 0, **s} for s in a.params["steps"]]
        elif a.tool == "press_key":
            program, keys = [], [a.params["key"]]
        elif a.tool == "click":
            program, clicks = [], [(a.params["x"], a.params["y"])]
        elif a.tool == "wait":
            program = []
        budget, rest = DT * 1000, []
        for s in program:                                       # play 200 ms of the running program
            if budget > 0:
                keys += s["keys"]
                clicks += [(s["x"], s["y"])] if s["buttons"] else []
            used = min(budget, s["duration_ms"])
            budget -= used
            if s["duration_ms"] > used:
                rest.append({**s, "duration_ms": s["duration_ms"] - used})
        program = rest
        t += DT
        game.tick(t, keys, clicks)
    return meta


class Idle(Brain):
    def act(self, obs, now, changed):
        return Action("skip")


failed = []


def check(ok, why):
    if not ok:
        failed.append(why)


check(not any("still" in (m.get("event") or "") for m in play(Grid(), Idle(), 30)),
      "a turn-based game waiting for its player was checked for life")

for brain in (Tryout, Experimenter):
    name, game = brain.__name__, Grid()
    meta = play(game, brain(), 120)
    opening = sum(m["state"] == "opening" for m in meta) / len(meta)
    tried = {m["trying"] for m in meta if m.get("trying")}
    print(f"grid {name}: {opening:.0%} of decisions in opening, R pressed {game.r_while_live} times mid-game")
    check(opening < 0.10, f"{name}: walking into walls was taken for a game over")
    check(game.r_while_live == 0, f"{name}: pressed R in a running game")
    check(brain is Tryout or len(tried) >= 8, f"{name}: kept repeating {sorted(tried)}")

    game = Menu()
    play(game, brain(), 120)
    print(f"menu {name}: {game.rounds} rounds, restarted after {[round(w, 1) for w in game.waits]} s")
    check(game.rounds >= 5 and max(game.waits[1:]) <= 3, f"{name}: slow to notice a game over with a moving background")
    check(game.waits[0] <= 9, f"{name}: the one look for another start button took too long")

    game = Burrow()
    meta = play(game, brain(), 120)
    print(f"burrow {name}: {game.rounds} rounds, restarted after {[round(w, 1) for w in game.waits]} s")
    check(game.rounds >= 4 and max(game.waits[1:]) <= 6, f"{name}: slow to restart a turn-based game")
    check(game.waits[0] <= 8, f"{name}: the restart key named in the brief was not tried early")

    for blink in (False, True):
        game = Runner(blink)
        play(game, brain(), 120)
        print(f"runner {name}{', blinking' * blink}: {game.rounds} rounds, first waits {[round(w, 1) for w in game.waits[:4]]} s")
        check(game.rounds >= 12 and max(game.waits) <= (12 if blink else 5), f"{name}: slow to restart after a short round")

    game = Tiles()
    meta = play(game, brain(), 120)
    opening = sum(m["state"] == "opening" for m in meta) / len(meta)
    print(f"tiles {name}: {opening:.0%} of decisions in opening, {len(game.up)} tiles up")
    check(game.live and opening < 0.12, f"{name}: a quiet mouse game was taken for a game over more than once")

    game = Tiles(end=6)
    play(game, brain(), 240)
    print(f"tiles that end {name}: {game.rounds} restarts")
    check(game.rounds >= 2, f"{name}: a finished mouse game was not started again")

    for still in (False, True):
        pages = []
        for seed in "0123":
            os.environ["GGA_AGENT_SEED"], game = seed, SidePage(still)
            play(game, brain(), 120)
            pages.append(game.page)
        del os.environ["GGA_AGENT_SEED"]
        print(f"side page {name}{', still' * still}: ended on {pages}")
        check(pages.count("game") >= 3, f"{name}: never got past the help page")

    body = Body(brain())                                        # one agent plays all games in a row
    alone = [m.get("event") for m in play(Burrow(), None, 40, Body(brain()))]
    play(Menu(), None, 40, body)
    after = [m.get("event") for m in play(Burrow(), None, 40, body)]
    check(alone == after, f"{name}: the game before changed how this one was played")
print("\n".join(failed) or "body ok")
sys.exit(bool(failed))
