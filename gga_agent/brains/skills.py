"""Brain 2: a few general skills, picked by how the game behaves (D20).

- Explore, when nothing happens until a key is pressed: find the piece that follows the arrow keys, remember which
  moves were blocked, and go where it has not been.
- Aim, when the mouse is used and things move by themselves: point at something that moves, a little ahead of it.
- Repeat, when rounds are short: play the best round so far again, and try something new near its end. Dropped for a
  game where the same moves do not lead to the same screens.
- Otherwise the Experimenter plays (keys only), or random controls (mouse).
"""
from collections import deque

import numpy as np
from gga.protocol import Action

from ..body import CELL_CHANGED
from ..sight import apart, around, blobs, moved_along, shifted, small
from . import Brain
from .experimenter import Experimenter
from .tryout import Tryout

CALM_S = 1.0               # nothing moved for this long without a key: the game waits for us
WATCH_S = 3.0              # do nothing at first for at most this long, to see that; later pauses count too
TICK_S = 0.2               # one decision
DIFFERENT = 12.0           # colour levels: this spot has changed

SETTLE_S = 0.4             # after a key: the soonest its effect can be seen
NOTHING_S = 1.0            # no effect after this long: the way is blocked. Shorter once we know how fast the game answers
ANSWERS = 5                # answers seen before that
SETTLE_MAX_S = 1.4         # and how long to wait for the screen to come to rest
RESTLESS, TURNS_MIN = 0.35, 6   # no rest after this share of the keys (of at least so many): it does not wait after all
FOLLOWS = 15.0             # gain that counts as "it moved with the key"
OBEYED, IDLE, STRANGE = 1.0, -0.25, -1.0   # a guess moved with the key, did not move, or did something else
SURE, SCORE_MAX = 3.0, 8.0 # with this score, the best guess is taken for our piece; and the most it can have
AHEAD = 2.0                # another guess takes over when it scores this much better
AWAY_S = 0.7               # the body took over for this long: our piece may have moved, look for it again
LOOKS_LIKE = 15.0          # colour levels: how well a spot must match our piece
SAME_PLACE = 2.5           # places closer than this are the same place
NEW_BOARD = 0.30           # this much of the screen changed at once: a new level
OTHER_KEY = 0.05           # how often to try a key that is not a direction

AIM_S = 0.8                # how long to stay on one target
AHEAD_S = 0.3              # from seeing to hitting
ELSEWHERE = 0.2            # share of targets that stand still: buttons, pieces
SAME_PAGE = 0.10           # while less than this share of the screen ever changed, it may be a page with a button
ELSEWHERE_THEN = 0.5       # and this is the share of targets that stand still
STANDS_OUT = 20.0          # colour levels from its surroundings: something is drawn here
BIGGEST = 0.05             # larger moving things than this share of the screen are scenery

CUTS = (0.6, 1.0, 1.6, 2.6, 4.0)   # how long before the end of the best round to try something new
STRAYED = 0.10             # this share of the screen differs from the best round: it is not repeating
SEEDS = 12                 # rounds played freely (at most) before building on the best one
REPEATS_MIN = 3            # judge repeating after this many tries
DIRS = {"ArrowUp": (0, -1), "ArrowDown": (0, 1), "ArrowLeft": (-1, 0), "ArrowRight": (1, 0),
        "w": (0, -1), "s": (0, 1), "a": (-1, 0), "d": (1, 0)}


def tap(key):
    return Action("sequence", {"steps": [{"keys": [key], "duration_ms": 100}, {"duration_ms": 0}]})


class Explore:
    """Turn-based games. Places are found by eye, and what each key did from each place is remembered."""

    def __init__(self, controls, rng):
        self.c, self.rng = controls, rng
        self.key, self.before, self.at, self.called = None, None, 0.0, None
        self.stuck, self.turns, self.restless = None, 0, 0
        self.heard, self.delays = False, []             # did the last key do something yet; how long that took lately
        self.grid = None                                # the coarse screen before the last key: ignores small flapping
        self.new_board()

    def new_board(self):
        self.guesses, self.ours, self.face = [], None, None      # each guess: a piece that may be ours
        self.forget()

    def forget(self):
        self.place, self.places, self.next, self.used = None, [], {}, {}

    def known(self, spot):
        """The number of the place at this spot, added if it is new."""
        for i, p in enumerate(self.places):
            if abs(p[0] - spot[0]) < SAME_PLACE and abs(p[1] - spot[1]) < SAME_PLACE:
                return i
        self.places.append(spot)
        return len(self.places) - 1

    def act(self, obs, grid, moving):
        """grid is the coarse screen the body keeps, moving whether it changed since the last decision."""
        now, rest = small(obs.image), not moving
        if self.called is not None and obs.elapsed_s - self.called > AWAY_S:
            self.key = None                             # the body pressed keys meanwhile
            if self.ours:
                self.refind(now)
        self.called = obs.elapsed_s
        if self.key:
            waited = round(obs.elapsed_s - self.at, 2)
            answered = bool((np.abs(grid - self.grid) > CELL_CHANGED).any())
            if answered and not self.heard:
                self.heard = True
                self.delays = self.delays[-19:] + [waited]
            patience = min(NOTHING_S, max(self.delays) + TICK_S) if len(self.delays) >= ANSWERS else NOTHING_S
            if waited < SETTLE_S or (not rest and waited < SETTLE_MAX_S) or (not answered and waited < patience):
                return Action("skip")
            self.turns, self.restless = self.turns + 1, self.restless + (not rest)
            self.learn(self.before, now, self.key, answered)
            self.stuck = None if answered else self.key
        self.key, self.before, self.grid, self.at, self.heard = self.choose(), now, grid, obs.elapsed_s, False
        return tap(self.key)

    # --- what the last key did ------------------------------------------------------------------
    def learn(self, before, now, key, answered):
        """Move every guess along, count how often each obeyed, and note where the best one went."""
        changed = apart(before, now) > DIFFERENT
        if changed.mean() > NEW_BOARD:
            return self.new_board()
        if key not in DIRS:
            return
        d = DIRS[key]
        gain, far = moved_along(before, now, d, before.shape[1] // 2) if changed.any() else (None, None)
        for g in self.guesses:
            g["was"], after = g["at"], self.follow(g["at"], changed, gain, far, d)
            if answered:                                # nothing moved at all: a wall, and no news about who is who
                g["score"] = min(SCORE_MAX, g["score"] + (STRANGE if after is None else OBEYED if after != g["at"] else IDLE))
            g["at"] = after or g["at"]
        self.guesses = [g for i, g in enumerate(self.guesses) if g["score"] > -2
                        and not any(self.same(g["at"], o["at"]) for o in self.guesses[:i])]
        self.guesses += self.more(gain, far, d) if gain is not None else []
        self.guesses = sorted(self.guesses, key=lambda g: -g["score"])[:8]
        best = self.guesses[0] if self.guesses else None
        if self.ours not in self.guesses:
            self.ours = None
        if best and best["score"] >= SURE and (self.ours is None or best["score"] > self.ours["score"] + AHEAD):
            self.ours = best
            self.forget()
        if self.ours is None:
            self.forget()
            return
        here, self.place = self.known(self.ours["was"]), self.known(self.ours["at"])
        self.next[here, key] = self.place
        self.used[here, key] = self.used.get((here, key), 0) + 1
        x, y = (round(i) for i in self.ours["at"])
        self.face = now[max(0, y - 2):y + 3, max(0, x - 2):x + 3].copy()

    def refind(self, now):
        """Our piece may be somewhere else now: find the spot that looks most like it."""
        off = np.zeros(now.shape[:2], np.float32)
        for y in range(self.face.shape[0]):
            for x in range(self.face.shape[1]):
                off += np.minimum(np.abs(shifted(now, x - 2, y - 2) - self.face[y, x]).max(axis=2), 255)
        y, x = np.unravel_index(off.argmin(), off.shape)
        if off[y, x] / self.face[..., 0].size > LOOKS_LIKE:
            return self.new_board()
        self.ours["at"] = self.ours["was"] = (float(x), float(y))
        self.place = self.known(self.ours["at"])

    @staticmethod
    def same(a, b):
        return abs(a[0] - b[0]) < SAME_PLACE and abs(a[1] - b[1]) < SAME_PLACE

    def follow(self, spot, changed, gain, far, d):
        """Where the piece at this spot is now: moved along d, still there, or None when neither fits."""
        x, y = round(spot[0]), round(spot[1])
        box = slice(max(0, y - 2), y + 3), slice(max(0, x - 2), x + 3)
        if not changed[box].any():
            return spot
        best = np.unravel_index(gain[box].argmax(), gain[box].shape)
        if gain[box][best] < FOLLOWS:
            return None
        return self.centre((spot[0] + d[0] * far[box][best], spot[1] + d[1] * far[box][best]), changed, far[box][best])

    @staticmethod
    def centre(spot, changed, s):
        """The middle of what is new around a spot, so that small errors do not add up."""
        x, y, r = round(spot[0]), round(spot[1]), int(min(4, max(1, s // 2)))
        top, left = max(0, y - r), max(0, x - r)
        ys, xs = np.nonzero(changed[top:y + r + 1, left:x + r + 1])
        return (float(xs.mean() + left), float(ys.mean() + top)) if len(xs) else (float(spot[0]), float(spot[1]))

    def more(self, gain, far, d):
        """New guesses: whatever else moved along d just now."""
        gain, found = gain.copy(), []
        for _ in range(4):
            y, x = np.unravel_index(gain.argmax(), gain.shape)
            if gain[y, x] < FOLLOWS:
                break
            to = (float(x + d[0] * far[y, x]), float(y + d[1] * far[y, x]))
            if not any(abs(g["at"][0] - to[0]) < 4 and abs(g["at"][1] - to[1]) < 4 for g in self.guesses + found):
                found.append({"at": to, "was": to, "score": 1.0})
            gain[max(0, y - 4):y + 5, max(0, x - 4):x + 5] = -999
        return found

    # --- where to go ----------------------------------------------------------------------------
    def choose(self):
        keys = self.c.move or self.c.act
        if self.c.move and self.c.act and self.rng.random() < OTHER_KEY:
            return self.rng.choice(self.c.act)
        if self.place is None:                          # not the key that just did nothing
            return self.rng.choice([k for k in keys if k != self.stuck] or keys)
        new = self.untried(self.place)
        new = [k for k in new if k != self.stuck] or new
        if new:
            return self.key if self.key in new else self.rng.choice(new)       # straight on, if that is new
        first, todo, seen = {}, deque([self.place]), {self.place}
        while todo:                                     # the shortest way to a place with something left to try
            here = todo.popleft()
            for k in self.rng.sample(keys, len(keys)):
                there = self.next.get((here, k))
                if there is None or there in seen:
                    continue
                seen.add(there)
                first[there] = first.get(here, k)
                if self.untried(there):
                    return first[there]
                todo.append(there)
        open_ = [k for k in self.c.move if self.next.get((self.place, k)) != self.place] or keys
        least = min(self.used.get((self.place, k), 0) for k in open_)       # all seen: the way taken least often
        return self.rng.choice([k for k in open_ if self.used.get((self.place, k), 0) == least])

    def untried(self, place):
        return [k for k in self.c.move if (place, k) not in self.next]


class Aim:
    """Mouse games that move by themselves. Everything else is left as random as in Tryout."""

    def __init__(self, controls, rng, size):
        self.c, self.rng, (self.w, self.h) = controls, rng, size
        self.old, self.target = [], None
        self.first, self.varied = None, 0.0

    def moving(self, now, at):
        """Things that are here now and were not here at either of two earlier looks: (x, y, size, vx, vy)."""
        self.old = [(t, p) for t, p in self.old if at - t < 0.7][-3:] + [(at, now)]
        if len(self.old) < 3:
            return []
        (_, a), (t, b), _ = self.old[-3:]
        new_a, new_b, step = apart(now, a) > DIFFERENT, apart(now, b) > DIFFERENT, apart(b, a) > DIFFERENT
        if new_b.mean() > 0.4:                          # the whole view moves: nothing stands out
            return []
        here = [m for m in blobs(new_a & new_b) if m[2] < BIGGEST * new_a.size][:30]
        was = blobs(new_b & step)[:30]
        out = []
        for x, y, n in here:
            near = min(was, key=lambda m: (m[0] - x) ** 2 + (m[1] - y) ** 2 + abs(m[2] - n), default=None)
            v = ((x - near[0]) / (at - t), (y - near[1]) / (at - t)) if near else (0, 0)
            out.append((x, y, n, *(v if abs(v[0]) + abs(v[1]) < 60 else (0, 0))))
        return out

    def something_still(self, now):
        """One click on something that stands out from its surroundings, any part of the screen equally likely."""
        grey = now.mean(axis=2)
        ys, xs = np.nonzero(np.abs(grey - around(grey, 6)) > STANDS_OUT)
        if not len(xs):
            return None
        parts = {}
        for x, y in zip(xs.tolist(), ys.tolist()):
            parts.setdefault((x // 10, y // 10), []).append((x, y))
        x, y = self.rng.choice(parts[self.rng.choice(list(parts))])
        return Action("sequence", {"steps": [{"x": int((x + 0.5) * self.w / now.shape[1]), "y": int((y + 0.5) * self.h / now.shape[0]),
                                              "buttons": ["left"], "duration_ms": 100}, {"duration_ms": 0}]})

    def act(self, obs, grid):
        now = small(obs.image)
        self.first = grid if self.first is None else self.first
        self.varied = max(self.varied, float((np.abs(grid - self.first) > CELL_CHANGED).mean()))
        things = self.moving(now, obs.elapsed_s)
        if not things:
            self.target = None
            return self.something_still(now) if self.rng.random() < 0.5 else None
        if self.target and obs.elapsed_s - self.since < AIM_S:
            x, y = (self.target[i] + self.target[3 + i] * TICK_S for i in (0, 1))
            m = min(things, key=lambda m: (m[0] - x) ** 2 + (m[1] - y) ** 2)
            self.target = m if (m[0] - x) ** 2 + (m[1] - y) ** 2 < 64 else None
        else:
            self.target = None
        if not self.target and self.rng.random() < (ELSEWHERE if self.varied > SAME_PAGE else ELSEWHERE_THEN):
            return self.something_still(now)
        if not self.target:                             # colourful things matter more often than grey ones
            colour = around(now.max(axis=2) - now.min(axis=2), 1)
            weights = [5 + float(colour[round(m[1]), round(m[0])]) for m in things]
            self.target, self.since = self.rng.choices(things, weights)[0], obs.elapsed_s
            self.keys = self.rng.sample(self.c.move, k=min(1, len(self.c.move)))
            if self.c.act and self.rng.random() < 0.4:
                self.keys.append(self.rng.choice(self.c.act))
        x, y, _, vx, vy = self.target
        px = min(max(x + vx * AHEAD_S, 0), now.shape[1] - 1) * self.w / now.shape[1]
        py = min(max(y + vy * AHEAD_S, 0), now.shape[0] - 1) * self.h / now.shape[0]
        return Action("sequence", {"steps": [{"keys": self.keys, "x": int(px), "y": int(py), "buttons": ["left"],
                                              "duration_ms": 400}]})


class Repeat:
    """Short rounds. Remembers every round as (time, action, screen) and builds on the longest."""

    def __init__(self, rng, seeds):
        self.rng, self.seeds, self.rounds = rng, seeds, 0
        self.best, self.best_s = [], 0.0
        self.tries, self.strayed, self.fails = 0, 0, 0
        self.round = None

    def ready(self):
        """Enough free rounds to have a good one to build on, and repeating works in this game."""
        return self.rounds >= self.seeds and (self.tries < REPEATS_MIN or self.strayed <= self.tries / 2)

    def begin(self, at):
        self.start, self.round, self.off = at, [], 0
        self.until = 0.0
        if self.ready():
            cuts = CUTS[:2 + self.fails // 2]           # stuck at the same end: go back further
            self.until = max(0.0, self.best_s - self.rng.choice(cuts))
            self.tries += 1

    def act(self, obs, now):
        """The best round's action for this moment, or None when it is time to try something new."""
        t = obs.elapsed_s - self.start
        if t >= self.until:
            return None
        i = round(t / TICK_S)
        if i >= len(self.best) or self.best[i] is None:
            self.until = 0.0
            return None
        action, screen = self.best[i]
        self.off = self.off + 1 if (np.abs(now - screen) > 6).mean() > STRAYED else 0
        if self.off >= 2:
            self.strayed, self.until = self.strayed + 1, 0.0
            return None
        return Action(action.tool, action.params)

    def note(self, obs, now, action):
        i = round((obs.elapsed_s - self.start) / TICK_S)
        self.round += [None] * (i - len(self.round))
        self.round.append((action, now))

    def ended(self, at):
        if self.round is None:
            return
        lasted, self.rounds = at - self.start, self.rounds + 1
        if lasted > self.best_s + 0.3:
            self.best, self.best_s, self.fails = self.round, lasted, 0
        else:
            self.fails += 1
        self.round = None


class Skills(Brain):
    def new_game(self, info, controls, rng):
        self.c, self.rng = controls, rng
        self.base = Tryout() if controls.pointer else Experimenter()
        self.base.new_game(info, controls, rng)
        self.explore, self.aim = Explore(controls, rng), Aim(controls, rng, (info["width"], info["height"]))
        self.repeat = Repeat(rng, min(SEEDS, 2 * len(controls.move + controls.act) + 2))   # each simple pattern once
        self.waits = self.runs = self.busy = False      # does the game wait for us; surely not; did we just press
        self.since = self.calm_at = None
        self.wild = None

    def act(self, obs, now, changed):
        if self.repeat.round is None:
            self.repeat.begin(obs.elapsed_s)
        self.since = obs.elapsed_s if self.since is None else self.since
        if changed.any() or self.calm_at is None or self.busy or (
                obs.program_left_s > 0 and any(p["keys"] or p["buttons"] for p in obs.program[-1:])):
            self.calm_at = obs.elapsed_s                # calm: nothing moves and no key was pressed
        self.busy = False
        if not self.waits and not self.runs and self.c.move and not self.c.pointer:
            self.waits = obs.elapsed_s - self.calm_at >= CALM_S - 0.01      # also found out later, in a pause
            if not self.waits and obs.elapsed_s - self.since < WATCH_S:
                self.repeat.note(obs, now, Action("skip"))
                return Action("skip", meta={"skill": "watch"})
        if self.waits:
            action, skill = self.explore.act(obs, now, bool(changed.any())), "explore"
            if self.explore.turns >= TURNS_MIN and self.explore.restless > RESTLESS * self.explore.turns:
                self.waits, self.runs = False, True
        elif self.c.pointer:
            action, skill = self.aim.act(obs, now), "aim"
            if action is None:
                action, skill = self.base.act(obs, now, changed), "random"
        else:
            action, skill = self.repeat.act(obs, now), "repeat"
            if action is None:
                action, skill = self.vary(obs, now, changed)
            self.repeat.note(obs, now, action)
        self.busy = any(s.get("keys") or s.get("buttons") for s in action.params.get("steps", []))
        action.meta["skill"] = skill
        return action

    def vary(self, obs, now, changed):
        """New play after a repeated start: one simple thing at a time, held or tapped. Else the Experimenter."""
        if not self.repeat.ready():
            return self.base.act(obs, now, changed), "experiment"
        if self.wild is None or obs.elapsed_s >= self.wild[1]:
            keys = self.rng.choice([[], *[[k] for k in self.c.move + self.c.act]])
            self.wild = (keys, obs.elapsed_s + self.rng.choice([0.2, 0.4, 0.8, 1.6]))
        return Action("sequence", {"steps": [{"keys": self.wild[0], "duration_ms": 200}, {"duration_ms": 0}]}), "vary"

    def ended(self, at):
        self.explore.key = self.explore.called = None
        self.explore.new_board()
        self.calm_at = None
        if self.repeat.round is not None:
            self.repeat.ended(at)
        self.base.ended(at)
        self.wild = None
