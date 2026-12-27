"""The body and brains on tiny made-up games. Needs the contest files: ~/gga/venv/bin/python tests/test_body.py"""
import os
import sys

from made_up import Burrow, Grid, Menu, Runner, SidePage, Tiles, play
from gga.protocol import Action                                  # after made_up, which finds the contest files
from gga_agent.body import Body
from gga_agent.brains import Brain
from gga_agent.brains.experimenter import Experimenter
from gga_agent.brains.skills import Skills
from gga_agent.brains.tryout import Tryout


class Idle(Brain):
    def act(self, obs, now, changed):
        return Action("skip")


failed = []


def check(ok, why):
    if not ok:
        failed.append(why)


check(not any("still" in (m.get("event") or "") for m in play(Grid(), Idle(), 30)),
      "a turn-based game waiting for its player was checked for life")

for brain in (Tryout, Experimenter, Skills):
    name, game = brain.__name__, Grid()
    meta = play(game, brain(), 120)
    opening = sum(m["state"] == "opening" for m in meta) / len(meta)
    tried = {m["trying"] for m in meta if m.get("trying")}
    print(f"grid {name}: {opening:.0%} of decisions in opening, R pressed {game.r_while_live} times mid-game")
    check(opening < 0.10, f"{name}: walking into walls was taken for a game over")
    check(game.r_while_live == 0, f"{name}: pressed R in a running game")
    check(brain is not Experimenter or len(tried) >= 8, f"{name}: kept repeating {sorted(tried)}")

    game = Menu()
    play(game, brain(), 120)
    print(f"menu {name}: {game.rounds} rounds, restarted after {[round(w, 1) for w in game.waits]} s")
    check(game.rounds >= 5 and sorted(game.waits)[-2] <= 3, f"{name}: slow to notice a game over with a moving background")
    check(max(game.waits) <= 9, f"{name}: the one look for another start button took too long")

    game = Burrow()
    meta = play(game, brain(), 120)
    print(f"burrow {name}: {game.rounds} rounds, restarted after {[round(w, 1) for w in game.waits]} s")
    check(game.rounds >= 4 and max(game.waits[1:]) <= 6, f"{name}: slow to restart a turn-based game")
    check(game.waits[0] <= 8, f"{name}: the restart key named in the brief was not tried early")

    for blink in (False, True):
        game = Runner(blink)
        play(game, brain(), 120)
        print(f"runner {name}{', blinking' * blink}: {game.rounds} rounds, first waits {[round(w, 1) for w in game.waits[:4]]} s")
        check(game.rounds >= 12 and max(game.waits) <= (12 if blink else 5), f"{name}: slow to restart after a short round")

    game = Tiles()
    meta = play(game, brain(), 120)
    opening = sum(m["state"] == "opening" for m in meta) / len(meta)
    print(f"tiles {name}: {opening:.0%} of decisions in opening, {len(game.up)} tiles up")
    check(game.live and opening < 0.12, f"{name}: a quiet mouse game was taken for a game over more than once")

    game = Tiles(end=6)
    play(game, brain(), 240)
    print(f"tiles that end {name}: {game.rounds} restarts")
    check(game.rounds >= 2, f"{name}: a finished mouse game was not started again")

    for still in (False, True):
        pages = []
        for seed in "0123":
            os.environ["GGA_AGENT_SEED"], game = seed, SidePage(still)
            play(game, brain(), 120)
            pages.append(game.page)
        del os.environ["GGA_AGENT_SEED"]
        print(f"side page {name}{', still' * still}: ended on {pages}")
        check(pages.count("game") >= 3, f"{name}: never got past the help page")

    body = Body(brain())                                        # one agent plays all games in a row
    alone = [m.get("event") for m in play(Burrow(), None, 40, Body(brain()))]
    play(Menu(), None, 40, body)
    after = [m.get("event") for m in play(Burrow(), None, 40, body)]
    check(alone == after, f"{name}: the game before changed how this one was played")
print("\n".join(failed) or "body ok")
sys.exit(bool(failed))
