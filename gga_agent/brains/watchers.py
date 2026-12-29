"""Brain 4: the skill library, the rest of what a mouse can do, and a model that reads the brief for more keys.

First stage (D36), no model:
- Aim as before, with the right button now and then when the brief names it.
- Hover: rest the pointer on something drawn and press a key the brief names for that.
- Drag: from something drawn to something else drawn, or anywhere.
Second stage (D38): a model reads the controls text once a game, with no picture, for keys of play that brain 2's
reading did not find. Nothing brain 2 plays with is taken away on its word (controls.learned), and nothing else is done
on it: the mouse stays in hand, and no screen is shown to it. Both were built and reviewed, and are not in here.
With no model answering, a game is played exactly as in the first stage, and one whose brief names none of the first
stage's moves exactly as by brain 2.
"""
import os
import threading
import time
from dataclasses import replace

from gga.protocol import Action

from ..controls import BRIEF, BRIEF_FORM, learned
from ..sight import small
from .skills import Aim, Skills
from .thinker import HOST, Model

NAME = os.environ.get("GGA_STYLE_MODEL", "qwen3.5:27b")
BRIEF_WAITS = (0, 10, 30)  # the brief is asked about at most this often in a game, after waits of so many seconds:
                           # the first question of a run also loads the model. Never answered: the first stage's play
HOVER_S = 0.3              # after a hover: let its key press finish
DRAG_S = 4.0               # after a drag: wait for the button to come up, at most this long. Corner to corner of a
                           # big frame takes about 3 s


class Reader(Model):
    """Asks a model server what a game's controls text says, once a game. The answer is JSON text, as BRIEF_FORM says."""

    answer_s = 30.0                                     # the first answer also loads the model

    def __init__(self, host=HOST, name=NAME):
        super().__init__(host, name)
        self.nth, self.keys = 0, None

    def new_game(self, controls=""):
        super().new_game()
        with self.lock:
            self.nth, self.keys = self.nth + 1, None
            nth = self.nth
        if controls.strip():
            threading.Thread(target=self.study, args=(controls, nth), daemon=True).start()

    def study(self, controls, nth):
        """The model's reading of the controls text, kept for brief(). Given up when the next game has begun."""
        for wait in BRIEF_WAITS:
            time.sleep(wait)
            if nth != self.nth:
                return
            try:
                text = self.chat(None, BRIEF, f"Controls: {controls}", 0,
                                 {"format": BRIEF_FORM, "options": {"temperature": 0, "num_predict": 200}})
            except Exception:                           # no server, a slow one: asked again later, or not at all
                continue
            with self.lock:
                if nth == self.nth:
                    self.keys = text
            return

    def brief(self):
        """The reading of this game's controls text, once, when it has come in. Else None."""
        with self.lock:
            text, self.keys = self.keys, None
        return text


class Reach(Aim):
    """Aim, and the other mouse moves. Each decision draws one of the kinds the brief allows, evenly."""

    sent = None                                         # (kind, when) of a move of ours that may still be running

    def act(self, obs, grid):
        kinds = ["aim", *(["hover"] if self.c.hover else []), *(["drag"] if self.c.drag else [])]
        if kinds == ["aim"] and self.c.buttons in ([], ["left"]):
            return super().act(obs, grid)               # brain 2's play: no random number drawn before it
        kind = None if self.running(obs) else self.rng.choice(kinds)
        if kind != "aim":                               # Aim looks at every decision, to see what moves: keep that up
            self.moving(small(obs.image), obs.elapsed_s)
        if kind is None:
            return Action("skip")
        if kind == "hover":
            return self.hover(obs)
        if kind == "drag":
            return self.drag(obs)
        action = super().act(obs, grid)
        if action is not None and len(self.c.buttons) > 1:
            held = [s for s in action.params.get("steps", []) if s.get("buttons") == ["left"]]
            if held:
                button = self.rng.choice(self.c.buttons)
                for s in held:
                    s["buttons"] = [button]
                if button != "left":
                    action.meta["hand"] = button
        return action

    def running(self, obs):
        """A reply would cut our last hover or drag short."""
        if self.sent:
            kind, at = self.sent
            since = obs.elapsed_s - at
            if kind == "hover" and since < HOVER_S:
                return True
            if kind == "drag" and obs.program_left_s > 0 and since < DRAG_S:
                return True
        self.sent = None                                # over: a later program is not this move
        return False

    def spot(self, obs):
        """A point on something that stands out, picked as Aim picks one, or None."""
        action = self.something_still(small(obs.image))
        return (action.params["steps"][0]["x"], action.params["steps"][0]["y"]) if action else None

    def hover(self, obs):
        spot = self.spot(obs)
        if spot is None:
            return None
        key = self.rng.choice(self.c.hover)
        self.sent = ("hover", obs.elapsed_s)
        return Action("sequence", {"steps": [{"x": spot[0], "y": spot[1], "duration_ms": 100},
                                             {"keys": [key], "duration_ms": 100}, {"duration_ms": 0}]},
                      meta={"hand": "hover"})

    def drag(self, obs):
        start, end = self.spot(obs), self.spot(obs)
        if start is None or end is None or start == end:
            return None
        if self.rng.random() < 0.5:                     # anywhere: an empty place is often where things go
            end = (self.rng.randrange(self.w // 10, self.w * 9 // 10), self.rng.randrange(self.h // 10, self.h * 9 // 10))
        self.sent = ("drag", obs.elapsed_s)
        return Action("drag", {"x": start[0], "y": start[1], "x2": end[0], "y2": end[1], "hold_ms": 100},
                      meta={"hand": "drag"})


class Watchers(Skills):
    def __init__(self, reader=None):
        self.reader = reader or Reader()

    def new_game(self, info, controls, rng):
        self.info = info
        self.set_up(replace(controls, pointer=bool(controls.buttons)), rng)     # a mouse named only by a hover or a drag counts
        self.reader.new_game(info.get("controls") or "")
        self.let_go = False                             # the library has just begun afresh in the middle of play
        self.heard = None                               # what the model said, for the record of the run

    def set_up(self, controls, rng):
        Skills.new_game(self, self.info, controls, rng)
        self.aim = Reach(controls, rng, (self.info["width"], self.info["height"]))

    def act(self, obs, now, changed):
        text = self.reader.brief()
        if text:
            wider, mouse, avoid = learned(self.c, self.info.get("controls") or "", text)
            added = [k for k in wider.move + wider.act if k not in self.c.move + self.c.act]
            # for the record of the run: None is an answer that could not be read, from which nothing was taken
            self.heard = {"brief": None if mouse is None else {
                "move": wider.move, "act": wider.act, "mouse": mouse, "avoid": sorted(avoid), "added": added}}
            if (wider.move, wider.act) != (self.c.move, self.c.act):
                # Once a game, and mostly before the first decision. The library begins afresh: what it found out
                # so far is gone, and with keys and no mouse it first watches for up to 3 s (skills.WATCH_S).
                self.set_up(wider, self.rng)
                self.let_go = True
        action = super().act(obs, now, changed)
        if self.let_go:
            self.let_go = False
            held = any(p.get("keys") or p.get("buttons") for p in obs.program[-1:])
            if held and action.tool == "skip":          # the last state of the play before stays held under a skip,
                action = Action("sequence", {"steps": [{"duration_ms": 0}]}, meta=action.meta)      # for seconds: let go
        if self.heard:
            action.meta["heard"], self.heard = self.heard, None
        return action
