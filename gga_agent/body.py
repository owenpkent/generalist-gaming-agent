"""The body every brain shares: start the game, notice when it is stuck, start it again.

The body never looks at which game it is playing. It uses the pixels, the controls text and the clock.
"""
import io
import random

import numpy as np
from gga.protocol import Action
from PIL import Image

from .controls import parse

GRID = (40, 25)             # the screen as 40 x 25 cells
CELL_CHANGED = 6.0          # grey levels, average over a cell
OPEN_WAIT_S = 0.8           # how long to watch the screen after trying a way to start
STUCK_S = 4.0               # only the same few cells flickering for this long: not running
STILL_S = 1.6               # nothing moving at all for this long: not running
LIVELY = 0.5                # a start worked if the screen moved in at least half of the steps after it
RESTARTED = ("reload", "relaunch")
# Where start buttons tend to be. A menu's first button is usually the one that plays, so go downwards.
CLICKS = ((.5, .375), (.5, .5), (.5, .625), (.5, .75), (.5, .87), (.5, .25))
BACK = (("key", "Escape"), ("click", (.5, .87)))      # ways out of a side menu


def cells(jpeg):
    """The frame as a small grey grid."""
    im = Image.open(io.BytesIO(jpeg))
    im.draft("L", (GRID[0] * 4, GRID[1] * 4))
    return np.asarray(im.convert("L").resize(GRID, Image.BOX), dtype=np.float32)


class Body:
    def __init__(self, brain):
        self.brain, self.last_elapsed = brain, float("inf")
        self.steps = self.moved = 0

    # --- one decision -------------------------------------------------------------------------
    def step(self, obs, tools):
        if obs.elapsed_s < self.last_elapsed or (obs.elapsed_s == self.last_elapsed and not obs.last_action):
            self.new_game(obs)
        elif any(d.get("code") in RESTARTED for d in (obs.last_action or {}).get("dropped", [])):
            self.start_opening(obs, "reloaded")
        self.last_elapsed = obs.elapsed_s
        now = cells(obs.image)
        changed = np.abs(now - self.before) > CELL_CHANGED
        self.before = now
        action = self.opening(obs, now) if self.state == "opening" else self.playing(obs, now, changed)
        action.meta = {**action.meta, "state": self.state, **({"event": self.event} if self.event else {})}
        self.event = None
        return action

    def new_game(self, obs):
        self.rng = random.Random(0)
        self.w, self.h = obs.info["width"], obs.info["height"]
        self.controls = parse(obs.info.get("controls", ""))
        self.before, self.event, self.openings = cells(obs.image), None, 0
        self.worked, self.lively = None, {}           # way to start -> share of later steps with movement
        self.brain.new_game(obs.info, self.controls, self.rng)
        self.start_opening(obs, "new game")

    # --- starting -----------------------------------------------------------------------------
    def start_opening(self, obs, why):
        c = self.controls
        keys = [("key", k) for k in c.start or ["Space", "Enter"]]
        clicks = [("click", p) for p in CLICKS]
        ways = clicks + keys if c.click_start else keys + clicks
        if self.worked and self.steps:
            self.lively[self.worked] = self.moved / self.steps
        good = sorted((w for w in self.lively if self.lively[w] >= LIVELY), key=self.lively.get, reverse=True)
        # What led to action goes first, what led nowhere goes last (after trying to back out of it).
        new = [w for w in ways if w not in self.lively]
        out = [w for w in BACK if w != self.worked] if self.worked and self.worked not in good else []
        self.ways = list(dict.fromkeys(good + out + new + ways))
        self.steps = self.moved = 0
        self.openings += 1
        self.state, self.event = "opening", f"opening {self.openings}: {why}"
        self.tried, self.tried_at, self.reference = None, obs.elapsed_s, None

    def opening(self, obs, now):
        """Try one way to start at a time; a large, lasting change of screen means it worked."""
        if self.tried and obs.elapsed_s - self.tried_at < OPEN_WAIT_S:
            return Action("skip")
        if self.tried and (np.abs(now - self.reference) > CELL_CHANGED).mean() > 0.04:
            self.worked = self.tried
            return self.start_playing(obs, f"started by {self.tried}")
        if not self.ways:
            self.worked = None
            return self.start_playing(obs, "nothing seemed to start it: playing anyway")
        self.tried, self.tried_at, self.reference = self.ways.pop(0), obs.elapsed_s, now
        kind, what = self.tried
        if kind == "key":
            return Action("press_key", {"key": what})
        return Action("click", {"x": int(self.w * what[0]), "y": int(self.h * what[1])})

    def start_playing(self, obs, why):
        self.state, self.event = "playing", why
        self.news_at = obs.elapsed_s
        self.recent, self.steps, self.moved = [], 0, 0
        return self.brain.act(obs)

    # --- playing ------------------------------------------------------------------------------
    def playing(self, obs, now, changed):
        """Hand over to the brain, unless nothing new has moved for a while."""
        self.steps, self.moved = self.steps + 1, self.moved + bool(changed.any())
        if changed.any():
            self.news_at = obs.elapsed_s
        if obs.elapsed_s - self.news_at >= STILL_S:
            self.start_opening(obs, "still")
            return self.opening(obs, now)
        self.recent = [(t, m) for t, m in self.recent if obs.elapsed_s - t < 2 * STUCK_S]
        older = [m for t, m in self.recent if obs.elapsed_s - t >= STUCK_S]
        newer = [m for t, m in self.recent if obs.elapsed_s - t < STUCK_S] + [changed]
        self.recent.append((obs.elapsed_s, changed))
        if older and self.recent[0][0] <= obs.elapsed_s - 2 * STUCK_S + 0.5:
            before, lately = np.any(older, axis=0), np.any(newer, axis=0)
            # Still, or only the same few cells flickering (a blinking prompt, confetti).
            if not (lately & ~before).any() and lately.sum() <= 12:
                self.start_opening(obs, "stuck")
                return self.opening(obs, now)
        return self.brain.act(obs)
