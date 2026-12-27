"""The skills on tiny made-up games. Needs the contest files: ~/gga/venv/bin/python tests/test_skills.py"""
import os
import random
import sys

import numpy as np

from made_up import play
from gga_agent.brains.experimenter import Experimenter          # after made_up, which finds the contest files
from gga_agent.brains.skills import Skills
from gga_agent.brains.tryout import Tryout


class Maze:
    """Turn-based rooms, faded in for the first 4 s. Two other creatures take a step per key press, and flap all the time."""
    controls = "Press any key to begin; use the arrow keys for one step per press."

    def __init__(self):
        r = random.Random(5)
        self.rock = {(x, y) for x in range(16) for y in range(10) if r.random() < 0.25} - {(8, 5)}
        self.at, self.live, self.seen, self.turns, self.r = (8, 5), False, set(), 0, r
        self.others, self.after_100 = [(2, 2), (13, 7)], 0

    def tick(self, t, keys, clicks):
        for k in keys:
            if not self.live:
                self.live, self.since = True, t
                continue
            d = {"ArrowLeft": (-1, 0), "ArrowRight": (1, 0), "ArrowUp": (0, -1), "ArrowDown": (0, 1)}.get(k)
            if d and t - self.since > 4:
                self.turns += 1
                step = lambda p, d: (min(15, max(0, p[0] + d[0])), min(9, max(0, p[1] + d[1])))
                to = step(self.at, d)
                self.at = self.at if to in self.rock else to
                self.others = [step(p, self.r.choice([(0, 1), (1, 0), (0, -1), (-1, 0)])) for p in self.others]
                self.seen.add(self.at)
                self.after_100 = len(self.seen) if self.turns <= 100 else self.after_100

    def draw(self, t):
        im = np.full((250, 400, 3), 30 if self.live else 150, np.uint8)
        if self.live:
            for x, y in self.rock:
                im[y * 25:y * 25 + 25, x * 25:x * 25 + 25] = 90
            for i, (x, y) in enumerate(self.others):
                im[y * 25 + 5:y * 25 + 20, x * 25 + 4 + self.turns % 2 * 3:x * 25 + 18] = (200, 40, 60)
                im[y * 25 + 5:y * 25 + 8, x * 25 + 8:x * 25 + 16] = (200, 40, 60) if t % 0.8 < 0.4 else (150, 30, 45)
            im[self.at[1] * 25 + 3:self.at[1] * 25 + 22, self.at[0] * 25 + 3:self.at[0] * 25 + 22] = (230, 220, 80)
            if t - self.since < 4:
                im[random.Random(1).choices([True, False], [4 - t + self.since, t - self.since], k=250)] = 0
        return im


class Ice:
    """Turn-based and quite still: a step slides until a rock. Many keys do nothing, and the body then tries every key."""
    controls = "Press any arrow key to begin. Use the arrow keys to slide, one move per press."

    def __init__(self):
        r = random.Random(4)
        self.rock = {(x, y) for x in range(13) for y in range(8) if r.random() < 0.2} - {(6, 4)}
        self.at, self.live, self.seen, self.turns, self.last, self.same, self.worst = (6, 4), False, set(), 0, None, 0, 0

    def tick(self, t, keys, clicks):
        for k in keys:
            d = {"ArrowLeft": (-1, 0), "ArrowRight": (1, 0), "ArrowUp": (0, -1), "ArrowDown": (0, 1)}.get(k)
            if not self.live or not d:
                self.live = True
                continue
            was, self.turns = self.at, self.turns + 1
            while True:
                to = (self.at[0] + d[0], self.at[1] + d[1])
                if to in self.rock or not (0 <= to[0] < 13 and 0 <= to[1] < 8):
                    break
                self.at = to
            self.seen.add(self.at)
            self.same = self.same + 1 if self.at == was and k == self.last else 0
            self.last, self.worst = k, max(self.worst, self.same)

    def draw(self, t):
        im = np.full((250, 400, 3), (30, 50, 30) if self.live else (90, 90, 90), np.uint8)
        if self.live:
            for x, y in self.rock:
                im[y * 25 + 25:y * 25 + 49, x * 25 + 38:x * 25 + 62] = (80, 160, 110)
            x, y = self.at
            im[y * 25 + 30:y * 25 + 45, x * 25 + 43:x * 25 + 58] = (200, 70, 230)
        return im


class Page:
    """A help page with coloured shapes drifting across the top. Only the still button at the bottom leaves it."""
    controls = "Press Space to start. Use the mouse to aim and click to fire."

    def __init__(self):
        self.live, self.left_at = False, None

    def tick(self, t, keys, clicks):
        self.live |= "Space" in keys
        for x, y in clicks[:1]:
            if self.live and abs(x - 200) < 45 and abs(y - 217) < 11 and not self.left_at:
                self.left_at = t

    def draw(self, t):
        im = np.full((250, 400, 3), 40 if self.live else 160, np.uint8)
        if self.live and not self.left_at:
            for i in range(6):
                x = int(60 * i + t * 40) % 385
                im[20 + 20 * i:34 + 20 * i, x:x + 14] = (50, 140, 90)
            im[206:228, 155:245] = (80, 140, 160)
        return im


class Targets:
    """Real-time: coloured things fly past, grey rocks drift. Only hits on coloured things count."""
    controls = "Press Space to start. Use the arrow keys to fly and the mouse to aim; hold the left button to fire."

    def __init__(self):
        self.live, self.hits, self.t = False, 0, 0.0

    def things(self):
        return [((40 + 70 * i + self.t * 60) % 400, 30 + 60 * i) for i in range(4)]

    def tick(self, t, keys, clicks):
        self.live |= "Space" in keys
        self.t = t
        for x, y in clicks[:1]:
            self.hits += any(abs(x - a) < 14 and abs(y - b) < 14 for a, b in self.things())

    def draw(self, t):
        im = np.full((250, 400, 3), 40 if self.live else 160, np.uint8)
        if self.live:
            for i in range(3):
                x, y = int(50 + 120 * i + t * 15) % 380, 60 + 60 * i
                im[y:y + 20, x:x + 20] = 120
            for a, b in self.things():
                im[max(0, int(b) - 8):int(b) + 8, max(0, int(a) - 8):int(a) + 8] = (220, 60, 50)
        return im


class Course:
    """A road that bends: press the right key at each bend or the round ends. The same every round, or not."""
    controls = "Press Space to start, and again after dying; use the arrow keys to steer."

    def __init__(self, same=True):
        self.live, self.same, self.rounds, self.longest, self.r = False, same, 0, 0.0, random.Random(3)
        self.bends = []

    def tick(self, t, keys, clicks):
        if not self.live:
            if "Space" in keys:
                self.live, self.since, self.rounds = True, t, self.rounds + 1
                r = random.Random(1) if self.same else self.r
                self.bends = [(2.0 + 0.8 * i, r.choice(["ArrowLeft", "ArrowRight"])) for i in range(200)]
                self.x = 200
            return
        age = round(t - self.since, 2)
        for at, key in self.bends:
            if at <= age < at + 0.8:
                self.x += 10 if key == "ArrowRight" else -10
        self.x += 14 * ("ArrowRight" in keys) * -1 + 14 * ("ArrowLeft" in keys)
        self.longest = max(self.longest, age)
        if abs(self.x - 200) > 45:
            self.live = False

    def draw(self, t):
        im = np.full((250, 400, 3), 200 if not self.live else 60, np.uint8)
        if self.live:
            age = round(t - self.since, 2)
            for at, key in self.bends[:60]:
                y = int(200 - (at - age) * 60)
                if -20 < y < 230:
                    im[max(0, y):y + 20, 60 if key == "ArrowLeft" else 240:160 if key == "ArrowLeft" else 340] = (40, 200, 90)
            im[200:220, max(0, int(self.x) - 8):max(1, int(self.x) + 8)] = (240, 240, 80)
        else:
            im[60:100, 100:300] = 90
        return im


failed = []


def check(ok, why):
    if not ok:
        failed.append(why)


def used(meta):
    names = [m["skill"] for m in meta if "skill" in m]
    return {n: round(names.count(n) / len(names), 2) for n in sorted(set(names))}


rooms, share = {}, {}
for brain in (Tryout, Skills):
    game = Maze()
    share[brain] = used(play(game, brain(), 120)) if brain is Skills else play(game, brain(), 120) and None
    rooms[brain] = game.after_100
    print(f"maze {brain.__name__}: {game.after_100} rooms in 100 turns, {len(game.seen)} in {game.turns}", share[brain] or "")
check(share[Skills].get("explore", 0) > 0.8, "a turn-based game was not explored")
check(rooms[Skills] >= 1.3 * rooms[Tryout], "exploring did not reach clearly more rooms than random moves")

game = Maze()
play(game, Skills(), 180, late=2)
print(f"maze that answers late, Skills: {game.after_100} rooms in 100 turns, {len(game.seen)} in {game.turns}")
check(game.after_100 >= 1.3 * rooms[Tryout], "a slow game confused the exploring")

game = Ice()
meta = play(game, Skills(), 120)
print(f"ice Skills: {len(game.seen)} stops in {game.turns} moves, the same useless key {game.worst} times more in a row", used(meta))
check(game.worst <= 3, "kept pressing a key that did nothing")
check(len(game.seen) >= 12, "did not get around on the ice")

pages = []
for seed in "0123":
    os.environ["GGA_AGENT_SEED"], game = seed, Page()
    play(game, Skills(), 60)
    pages.append(game.left_at)
del os.environ["GGA_AGENT_SEED"]
print(f"page Skills: left the help page after {pages} s")
check(None not in pages, "aimed at decoration for ever and never left a help page")

hits = {}
for brain in (Tryout, Skills):
    game = Targets()
    meta = play(game, brain(), 60)
    hits[brain] = game.hits
    print(f"targets {brain.__name__}: {game.hits} hits", used(meta) if brain is Skills else "")
check(hits[Skills] >= 4 * max(1, hits[Tryout]), "aiming did not hit clearly more than random clicks")

for same in (True, False):
    longest = {}
    for brain in (Experimenter, Skills):
        game = Course(same)
        meta = play(game, brain(), 240)
        longest[brain] = game.longest
        print(f"course{'' if same else ', new each time'} {brain.__name__}: longest {game.longest:.1f} s, {game.rounds} rounds",
              used(meta) if brain is Skills else "")
    if same:
        check(longest[Skills] >= 1.3 * longest[Experimenter], "repeating the best round did not last longer")
    else:
        check(used(meta).get("repeat", 0) < 0.10, "kept repeating a game that is different every round")
print("\n".join(failed) or "skills ok")
sys.exit(bool(failed))
