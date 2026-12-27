"""The body and brains on tiny made-up games. Needs the contest files: ~/gga/venv/bin/python tests/test_body.py"""
import os
import sys

from made_up import Burrow, Fall, Grid, Menu, Pause, Runner, SidePage, Tiles, play
from gga.protocol import Action                                  # after made_up, which finds the contest files
from gga_agent.body import Body
from gga_agent.brains import Brain
from gga_agent.brains.experimenter import Experimenter
from gga_agent.brains.skills import Skills
from gga_agent.brains.tryout import Tryout


class Idle(Brain):
    def act(self, obs, now, changed):
        return Action("skip")


class Waiter(Brain):
    """Sends programs that hold nothing: it is trying to play, but presses no key."""

    def act(self, obs, now, changed):
        return Action("wait", {"duration_ms": 200, "release_inputs": True})


SAFE_S, LONG_S = 5.6, 10.0    # a still scene every brain must sit through, and one that is too long for some
failed = []


def check(ok, why):
    if not ok:
        failed.append(why)


check(not any("still" in (m.get("event") or "") for m in play(Grid(), Idle(), 30)),
      "a turn-based game waiting for its player was checked for life")

game = Grid()
stills = sum("still" in (m.get("event") or "") for m in play(game, Waiter(), 60))
print(f"grid Waiter: checked for life {stills} times in 60 s, {game.moves} moves made by the body")
check(1 <= stills <= 6 and game.moves <= 24 and game.r_while_live == 0,
      "a brain holding nothing in a turn-based game was checked for life too often, or never")


def still_scene(name, brain):
    """A scene that stands still in a running game, where no key answers. Up to AGAIN_WAIT_S it must cost nothing
    (D27). A longer one gets the game restarted under a brain that is trying to play, but never under one that
    only skips (D23)."""
    lost = {}
    for still in (SAFE_S, LONG_S):
        games = []
        for seed in "0123":
            os.environ["GGA_AGENT_SEED"] = seed
            games.append(Pause(still))
            play(games[-1], brain(), 90)
        del os.environ["GGA_AGENT_SEED"]
        lost[still] = [g.restarts for g in games]
        check(all(g.cards >= 4 for g in games) or sum(lost[still]), f"{name}: the still scenes never came up")
        check(all(g.restarts <= g.cards + 1 for g in games), f"{name}: restarted more often than the scene stood still")
    print(f"still scene {name}: restarted a running game {lost[SAFE_S]} times at {SAFE_S} s, {lost[LONG_S]} at {LONG_S} s")
    check(not sum(lost[SAFE_S]), f"{name}: a scene standing still for {SAFE_S} s got the running game restarted")
    return lost[LONG_S]


check(not sum(still_scene("Idle", Idle)), "a brain that only skips had its game restarted during a long still scene")
still_scene("Waiter", Waiter)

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

    worst = []                                                  # brains differ in how often they press nothing
    for seed in "0123":
        os.environ["GGA_AGENT_SEED"], game = seed, Runner()
        play(game, brain(), 120)
        worst.append(round(max(game.waits), 1))
    del os.environ["GGA_AGENT_SEED"]
    print(f"runner {name}, seeds 0 to 3: longest wait {worst} s")
    check(max(worst) <= 4, f"{name}: a frozen scene went unnoticed while the brain pressed nothing")

    still_scene(name, brain)

    first, later = [], []                                       # the price of that: a game over that needs the held key
    for seed in "0123":
        os.environ["GGA_AGENT_SEED"], game = seed, Fall()
        play(game, brain(), 120)
        first, later = first + [round(game.waits[0], 1)], later + [round(max(game.waits[1:]), 1)]
    del os.environ["GGA_AGENT_SEED"]
    print(f"fall {name}, seeds 0 to 3: first wait {first} s, longest later {later} s")
    check(max(first) <= 8, f"{name}: a key that only restarts was held back too long at a real game over")
    check(max(later) <= 4, f"{name}: went on holding back a restart key the game had shown it needs")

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
    told = lambda meta: [(m.get("event"), m.get("trying"), m.get("skill")) for m in meta]  # noqa: E731  what the brain chose, too
    alone = told(play(Burrow(), None, 40, Body(brain())))
    play(Menu(), None, 40, body)
    after = told(play(Burrow(), None, 40, body))
    check(alone == after, f"{name}: the game before changed how this one was played")
print("\n".join(failed) or "body ok")
sys.exit(bool(failed))
