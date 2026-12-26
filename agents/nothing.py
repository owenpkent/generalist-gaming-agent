"""Does nothing, ever. Its score is each game's zero (experiment E0, step 2)."""
from gga.protocol import Action


class Agent:
    def step(self, obs, tools):
        return Action("skip")
