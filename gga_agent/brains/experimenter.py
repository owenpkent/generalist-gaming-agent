"""Brain 1: run small experiments with the controls, then do more of what worked.

Each experiment plays one simple pattern (rest, hold a key, tap a key, mix everything) for a few seconds.
It cannot read the score, so it judges a pattern by two things it can see: did the game keep going, and
did the screen keep showing something new. Mixing all the controls is the default. A simpler pattern takes
over only when it did clearly better, because "looks the same" is not a reason to do less.
"""

from gga.protocol import Action

from . import Brain

TRIAL_S = 6.0          # length of one experiment
RESTART_S = 3.0        # what losing costs: about the time to get going again
BLAME_S = 1.5          # an end this soon after a switch is the previous pattern's fault
RECHECK = 0.15         # share of later experiments that go back to a random pattern
CLEARLY = 0.10         # how much better a simpler pattern must do to replace the mix


class Experimenter(Brain):
    def new_game(self, info, controls, rng):
        self.c, self.rng = controls, rng
        self.w, self.h = info["width"], info["height"]
        keys = controls.move + controls.act
        self.patterns = [("mix", None), ("rest", None)] + [("hold", k) for k in keys] + [("tap", k) for k in keys]
        if controls.pointer:
            self.patterns.insert(1, ("click", None))
        self.results = {p: [] for p in self.patterns}
        self.seen, self.now, self.last = set(), None, None

    # --- choosing an experiment -----------------------------------------------------------------
    def value(self, p):
        return sum(self.results[p]) / len(self.results[p])

    def choose(self):
        untried = [p for p in self.patterns if not self.results[p]]
        if untried:
            return untried[0]
        if self.rng.random() < RECHECK:
            return self.rng.choice(self.patterns)
        best, mix = max(self.patterns, key=self.value), self.patterns[0]
        return best if self.value(best) > self.value(mix) + CLEARLY else mix

    def begin(self, obs):
        self.now, self.since, self.steps, self.new = self.choose(), obs.elapsed_s, 0, 0
        self.still_since = obs.elapsed_s

    def finish(self, at, lost):
        """Score the running experiment: seconds survived, weighted by how much was new."""
        lasted = max(at - self.since, 0.2)
        fresh = self.new / max(self.steps, 1)
        self.results[self.now].append(lasted / (lasted + RESTART_S * lost) * (0.3 + 0.7 * fresh))
        self.last, self.last_lasted, self.now = self.now, lasted, None

    def ended(self, at):
        if self.now is None:
            return
        if self.last and at - self.since < BLAME_S and self.results[self.last]:
            old = self.results[self.last][-1]                 # the switch came too late to be at fault
            self.results[self.last][-1] = old * self.last_lasted / (self.last_lasted + RESTART_S)
            self.now = None
        else:
            self.finish(at, lost=1)
        self.last = None                                      # what comes next starts fresh: blame nobody twice

    # --- playing it -----------------------------------------------------------------------------
    def act(self, obs, now, changed):
        if self.now is None:
            self.begin(obs)
        state = (now[::2, ::2] // 24).astype("uint8").tobytes()
        self.steps, self.new = self.steps + 1, self.new + (state not in self.seen)
        self.seen.add(state)
        if changed.any():
            self.still_since = obs.elapsed_s
        idle = obs.elapsed_s - self.still_since > 1.0         # nothing happens: a wall, or a game waiting for us
        if obs.elapsed_s - self.since >= TRIAL_S or idle:
            self.finish(obs.elapsed_s, lost=0)
            self.begin(obs)
        action = self.play(obs)
        action.meta["trying"] = " ".join(filter(None, self.now))
        return action

    def play(self, obs):
        kind, key = self.now
        if kind == "rest":
            return Action("wait", {"duration_ms": 200, "release_inputs": True})
        if kind == "hold":
            return Action("sequence", {"steps": [{"keys": [key], "duration_ms": 400}]})
        if obs.program_left_s > 0.05:
            return Action("skip")
        if kind == "tap":
            return Action("sequence", {"steps": [{"keys": [key], "duration_ms": 100}, {"duration_ms": 300}]})
        step = {"keys": [], "duration_ms": self.rng.choice([200, 400, 800])}
        if kind == "mix":
            step["keys"] = self.rng.sample(self.c.move, k=min(1, len(self.c.move)))
            if self.c.act and self.rng.random() < 0.4:
                step["keys"].append(self.rng.choice(self.c.act))
        if self.c.pointer:
            step |= {"x": self.rng.randrange(self.w // 10, self.w * 9 // 10),
                     "y": self.rng.randrange(self.h // 10, self.h * 9 // 10), "buttons": ["left"]}
        return Action("sequence", {"steps": [step, {"duration_ms": 0}]})
