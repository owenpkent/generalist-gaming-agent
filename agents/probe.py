"""Exercises the four sample games so the local score readers can be checked.

Not a competition agent: it looks at obs.info["game_id"], which the evaluation hides.
"""
import random

from gga.protocol import Action


class Agent:
    def __init__(self):
        self.last = float("inf")
        self.turn = 0

    def step(self, obs, tools):
        if obs.elapsed_s < self.last:
            self.turn, self.rng = 0, random.Random(0)
        self.last = obs.elapsed_s
        self.turn += 1
        w, h = obs.info["width"], obs.info["height"]
        return getattr(self, obs.info.get("game_id", ""), self.other)(w, h)

    def off_line(self, w, h):
        # Start (or start again) and stay put: the player begins on the line.
        return Action("press_key", {"key": "Space"}) if self.turn % 5 == 1 else Action("skip")

    def asteroid_capitalist(self, w, h):
        # Click through the menu now and then; otherwise fly and fire in changing directions.
        if self.turn % 50 == 1:
            return Action("click", {"x": w // 2, "y": h * 5 // 8})
        if self.turn % 5:
            return Action("skip")
        x, y = self.rng.randrange(w // 4, 3 * w // 4), self.rng.randrange(h // 4, 3 * h // 4)
        key = self.rng.choice(["w", "a", "s", "d"])
        return Action("sequence", {"steps": [
            {"keys": [key], "buttons": ["left"], "x": x, "y": y, "duration_ms": 1000}]})

    def blarglike(self, w, h):
        # Any key starts it; then walk the first floor's known route to the stairs, one step
        # every other turn (presses during a step are ignored). After that, wander.
        route = ["ArrowDown"] * 6 + ["ArrowLeft"] * 3 + ["ArrowDown"]
        if self.turn == 1:
            return Action("press_key", {"key": "Space"})
        if self.turn < 20 or self.turn % 2:
            return Action("skip")
        i = (self.turn - 20) // 2
        key = route[i] if i < len(route) else self.rng.choice(
            ["ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"])
        return Action("press_key", {"key": key})

    def cavebots(self, w, h):
        return Action("click", {"x": w // 2, "y": h * 3 // 8}) if self.turn == 1 else Action("skip")

    def other(self, w, h):
        return Action("skip")
