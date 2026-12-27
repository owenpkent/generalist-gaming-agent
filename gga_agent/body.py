"""The body every brain shares: start the game, notice when it is stuck, start it again.

The body never looks at which game it is playing. It uses the pixels, the controls text and the clock.
"""
import io
import os
import random

import numpy as np
from gga.protocol import Action
from PIL import Image

from .controls import parse

GRID = (40, 25)             # the screen as 40 x 25 cells
CELL_CHANGED = 6.0          # grey levels, average over a cell
OPEN_WAIT_S = 0.8           # how long to watch the screen after trying a way to start
STUCK_S = 4.0               # only the same few cells flickering for this long: not running
STILL_S = 1.6               # nothing moving for this long while pressing something: try the other keys
ALIKE = 0.65                # this much closer to a start screen than play usually is: back at the start
ALIKE_S = 0.8               # for this long
FRONT_MIN = 0.15            # only trust start screens that differ from play in this share of cells
START_CHANGED = 0.04        # a start changes this share of the screen, or twice what moves by itself
VARIED = 0.15               # play that never changed this share of the screen may have been a side page
MOUSE_TRIES = 20            # with no keys to check with: this many clicks without any change before calling it over
AGAIN_WAIT_S = 6.0          # a screen stands still this long before a key that only restarts is pressed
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
        self.past = [(t, g) for t, g in self.past if obs.elapsed_s - t < OPEN_WAIT_S + 0.3] + [(obs.elapsed_s, now)]
        action = self.opening(obs, now) if self.state == "opening" else self.playing(obs, now, changed)
        if self.state == "playing":                   # what we press, noted here: a short tap is over by the next look
            self.trying |= action.tool != "skip"      # a program that holds nothing is still an attempt to play
            for s in action.params.get("steps", []):
                self.pressed += bool(s.get("keys") or s.get("buttons"))
                self.tapped |= set(s.get("keys", []))
        action.meta = {**action.meta, "state": self.state, **({"event": self.event} if self.event else {})}
        self.event = None
        return action

    def new_game(self, obs):
        self.rng = random.Random(int(os.environ.get("GGA_AGENT_SEED", "0")))
        self.w, self.h = obs.info["width"], obs.info["height"]
        self.controls = parse(obs.info.get("controls", ""))
        self.before, self.event, self.openings = cells(obs.image), None, 0
        self.worked, self.tried_ways = None, set()    # the start that worked last; every way tried in this game
        self.led = {}                                 # way to start -> how much the screen varied afterwards
        self.varied = 0.0
        self.past = []                                # the last second of screens
        self.fronts = []                              # start screens that led to play
        self.patience = self.calm = 1                 # how much slower to call a game stopped, or still
        self.front = None
        self.again = {("key", k) for k in self.controls.again}
        self.ends_still = False                       # has a still screen in this game needed a key that only restarts
        self.brain.new_game(obs.info, self.controls, self.rng)
        self.start_opening(obs, f"new game, agent seed {os.environ.get('GGA_AGENT_SEED', '0')}")

    # --- starting -----------------------------------------------------------------------------
    def start_opening(self, obs, why, front=None):
        c = self.controls
        keys = [("key", k) for k in c.start or ["Space", "Enter"]]
        clicks = [("click", p) for p in CLICKS]
        ways = usual = clicks + keys if c.click_start else keys + clicks
        if self.worked:                               # what worked last, the keys the brief names, a way back, the rest
            self.led[self.worked] = self.varied
            named = keys if c.start else []
            ways = [self.worked, *named, *BACK, *sorted(ways, key=lambda w: self.led.get(w, 1), reverse=True)]
        self.ways = list(dict.fromkeys(ways))
        self.suspect, self.least = front, START_CHANGED
        if front:                                     # only a guess: try what worked on this screen, twice
            self.ways = [front["way"]] * 2
            if self.varied < VARIED:                  # it may have opened a side page: first try what we have not
                self.ways = [w for w in usual if w not in self.tried_ways] + [max(self.led, key=self.led.get)]
        self.openings += 1
        self.state, self.event = "opening", f"opening {self.openings}: {why}"
        self.tried, self.tried_at, self.reference, self.churn = None, obs.elapsed_s, None, 0.0
        self.hold_until = 0.0                         # before this, no key that only restarts

    def opening(self, obs, now):
        """Try one way to start at a time; a large, lasting change of screen means it worked."""
        if self.tried and obs.elapsed_s - self.tried_at < OPEN_WAIT_S - 0.01:      # always the same wait: Repeat needs it
            return Action("skip")
        older = next((g for t, g in self.past if obs.elapsed_s - t >= OPEN_WAIT_S - 0.01), None)
        if older is None:
            return Action("skip")                               # a new game: watch how much the menu moves by itself
        if self.tried and (np.abs(now - self.reference) > CELL_CHANGED).mean() > max(self.least, 2 * self.churn):
            # After a still scene with a restart key held back, a change is the scene going on, not a side page left.
            if self.tried in BACK and self.worked and self.tried != self.worked and self.ways and not self.hold_until:
                self.worked = self.tried = None                 # back out of a side page: now find the real start
                self.reference = None
                return Action("skip")
            if self.suspect:
                self.brain.ended(self.ended_at)
            if self.hold_until and self.tried in self.again:
                self.ends_still = True                          # this game does end in a still screen: no more holding
            self.worked, self.patience, self.calm = self.tried, 1, 1
            self.front = {"screen": self.reference, "apart": [], "way": self.tried}
            self.fronts = self.fronts[-5:] + [self.front]
            return self.start_playing(obs, now, f"started by {self.tried}")
        if not self.ways and self.suspect:
            self.fronts = [f for f in self.fronts if f is not self.suspect]
            return self.start_playing(obs, now, "false alarm: still playing")
        if not self.ways:
            self.worked, self.front = None, None
            self.patience = min(self.patience * 2, 16)          # it was probably running all along
            return self.start_playing(obs, now, "nothing seemed to start it: playing anyway")
        early = obs.elapsed_s < self.hold_until                 # the scene may yet go on by itself: nothing that only restarts
        i = next((i for i, w in enumerate(self.ways) if not (early and w in self.again)), None)
        if i is None:
            return Action("skip")
        self.churn = min(0.05, float((np.abs(now - older) > CELL_CHANGED).mean()))
        self.tried, self.tried_at, self.reference = self.ways.pop(i), obs.elapsed_s, now
        self.tried_ways.add(self.tried)
        kind, what = self.tried
        if kind == "key":
            return Action("press_key", {"key": what})
        return Action("click", {"x": int(self.w * what[0]), "y": int(self.h * what[1])})

    def start_playing(self, obs, now, why):
        self.state, self.event = "playing", why
        self.at, self.quiet, self.probe_until, self.alike_since = obs.elapsed_s, 0.0, None, None
        self.recent, self.first, self.varied, self.unlike = [], now, 0.0, []
        self.pressed, self.tapped = 0, set()          # since the screen last changed: how many inputs, which keys
        self.trying = False                           # ... and whether the brain sent anything but skip
        return self.brain.act(obs, now, np.zeros_like(now, bool))

    # --- playing ------------------------------------------------------------------------------
    def playing(self, obs, now, changed):
        """Hand over to the brain, unless nothing new has moved for a while."""
        front = self.at_front(obs, now)
        if self.alike_since is None:                  # counted a second late: the menu coming back is not part of it
            self.unlike.append((obs.elapsed_s, float((np.abs(now - self.first) > CELL_CHANGED).mean())))
            while obs.elapsed_s - self.unlike[0][0] >= 1.0:
                self.varied = max(self.varied, self.unlike.pop(0)[1])
        if front:
            self.ended_at = self.alike_since
            self.start_opening(obs, "back at a start screen", front)
            return self.opening(obs, now)
        # A still screen means nothing while the brain only skips: a turn-based game is just waiting. Once the brain
        # sends anything else, even a program that holds nothing, the stillness counts.
        if changed.any():
            self.quiet, self.pressed, self.tapped, self.trying = 0.0, 0, set(), False
        elif self.trying:
            self.quiet += obs.elapsed_s - self.at
        self.at = obs.elapsed_s
        if self.probe_until:
            if (changed & ~self.flicker).any():                 # a key did something: a quiet game, not a dead one
                self.calm, self.probe_until, self.recent = min(self.calm * 2, 8), None, []
            elif obs.elapsed_s < self.probe_until:
                return Action("skip")
            else:
                return self.stopped(obs, now, "no key does anything")
        elif self.quiet >= STILL_S * max(self.patience, self.calm) and (self.keys() or self.pressed >= MOUSE_TRIES * self.patience):
            return self.probe(obs, np.zeros_like(changed))
        self.recent = [(t, m) for t, m in self.recent if obs.elapsed_s - t < 2 * STUCK_S]
        older = [m for t, m in self.recent if obs.elapsed_s - t >= STUCK_S]
        newer = [m for t, m in self.recent if obs.elapsed_s - t < STUCK_S] + [changed]
        self.recent.append((obs.elapsed_s, changed))
        if self.patience == 1 and older and self.recent[0][0] <= obs.elapsed_s - 2 * STUCK_S + 0.5:
            before, lately = np.any(older, axis=0), np.any(newer, axis=0)
            # Only the same few cells flickering (a blinking prompt, confetti). Quite still is handled above.
            if lately.any() and not (lately & ~before).any() and lately.sum() <= 12:
                return self.probe(obs, before | lately)
        return self.brain.act(obs, now, changed)

    def keys(self):
        return (self.controls.move + self.controls.act)[:8]

    def probe(self, obs, flicker):
        """Nothing new moves: a wall, a quiet moment or a game over? Tap every listed key once, except those the
        brain has pressed since the last change. In a running game one of them changes something besides the
        cells that were flickering anyway."""
        steps, self.flicker = [], flicker
        for k in self.keys():
            if k not in self.tapped:
                steps += [{"keys": [k], "duration_ms": 100}, {"duration_ms": 100}]
        self.probe_until = obs.elapsed_s + 0.2 * (len(steps) // 2) + 0.4
        self.event = "still: trying every key"
        return Action("sequence", {"steps": steps}) if steps else Action("skip")

    def at_front(self, obs, now):
        """The start screen that this screen resembles much more than play usually does, or None."""
        alike = None
        for f in self.fronts:
            apart = float((np.abs(now - f["screen"]) > CELL_CHANGED).mean())
            if f is self.front and len(f["apart"]) < 10:        # learn how different play looks: its first 2 s
                f["apart"].append(apart)
            elif len(f["apart"]) >= 10:
                usual = float(np.median(f["apart"]))
                if usual >= FRONT_MIN and apart < ALIKE * usual:
                    alike = f
        if alike is None:
            self.alike_since = None
            return None
        if self.alike_since is None:
            self.alike_since = obs.elapsed_s
        return alike if obs.elapsed_s - self.alike_since >= ALIKE_S else None

    def stopped(self, obs, now, why):
        self.brain.ended(obs.elapsed_s - STILL_S)
        self.start_opening(obs, why)
        if not self.flicker.any():                    # it stood quite still, so any change at all is an answer
            self.least = 0.0
            if self.again and not self.ends_still:    # a game over, or a scene between levels? Time tells them apart
                self.hold_until = obs.elapsed_s - self.quiet + AGAIN_WAIT_S
        return self.opening(obs, now)
