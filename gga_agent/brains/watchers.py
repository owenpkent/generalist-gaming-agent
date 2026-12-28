"""Brain 4, first stage: the skill library, and the rest of what a mouse can do when the brief names it. No model yet.

- Aim as before, with the right button now and then when the brief names it.
- Hover: rest the pointer on something drawn and press a key the brief names for that.
- Drag: from something drawn to something else drawn, or anywhere.
A game whose brief names none of these is played exactly as by brain 2.
"""
from dataclasses import replace

from gga.protocol import Action

from ..sight import small
from .skills import Aim, Skills

HOVER_S = 0.3              # after a hover: let its key press finish
DRAG_S = 4.0               # after a drag: wait for the button to come up, at most this long. Corner to corner of a
                           # 1600 pixel screen takes 3.8 s at the harness's 20 pixels a frame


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
    def new_game(self, info, controls, rng):
        controls = replace(controls, pointer=bool(controls.buttons))     # a mouse named only by a hover or a drag counts
        super().new_game(info, controls, rng)
        self.aim = Reach(controls, rng, (info["width"], info["height"]))
