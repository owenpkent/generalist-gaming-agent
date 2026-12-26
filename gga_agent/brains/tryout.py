"""The floor: try the controls the game lists, at random. No learning and no model."""
from gga.protocol import Action

from . import Brain


class Tryout(Brain):
    def new_game(self, info, controls, rng):
        self.c, self.rng = controls, rng
        self.w, self.h = info["width"], info["height"]

    def act(self, obs, now, changed):
        if obs.program_left_s > 0.05:                     # let the last move finish
            return Action("skip")
        step = {"duration_ms": self.rng.choice([200, 400, 800])}
        keys = self.rng.sample(self.c.move, k=min(1, len(self.c.move)))
        if self.c.act and self.rng.random() < 0.4:
            keys.append(self.rng.choice(self.c.act))
        if self.c.pointer:
            step |= {"x": self.rng.randrange(self.w // 10, self.w * 9 // 10),
                     "y": self.rng.randrange(self.h // 10, self.h * 9 // 10), "buttons": ["left"]}
        return Action("sequence", {"steps": [{"keys": keys, **step}, {"duration_ms": 0}]})
