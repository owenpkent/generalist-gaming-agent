"""Brains: each decides what to do while the game is running. Same methods, so they can be swapped."""


class Brain:
    def new_game(self, info, controls, rng):
        """A new game starts: its size and brief, the controls read from the brief, a random source."""

    def act(self, obs, now, changed):
        """One decision, about every 200 ms: an Action. now is the screen as a small grey grid, changed
        the cells that differ from the last decision."""

    def ended(self, at):
        """The game stopped at about this time (in elapsed seconds) and has to be started again."""
