"""Scripted players for our own games: they see the game's inner state, but act through the same tools and at the
same 200 ms decision points as the agent. Used for reference scores, and with --record for labelled examples.

    scripts/play_ours.sh GAME MINUTES [--record DIR [--rest N]]      (sets up the runner, then starts this file)

GGA_SEED_SALT picks the seed, as it does for run_local.sh. With --rest N the player does nothing for N decisions
after each thing it does, so a recording also shows the game standing still, or with a large N a game nobody is
playing. No reference score should come from such a run.
"""
import json
import os
import sys
import zlib
from pathlib import Path

sys.path.insert(0, str(Path.home() / "gga" / "comp"))
from gga.game import Game                                   # noqa: E402

LEAD = 0.25             # seconds from reading the state to our input reaching the game


def seq(*steps):
    return "sequence", {"steps": [{"duration_ms": int(ms), **s} for ms, s in steps]}


def tap(key):
    return "press_key", {"key": key}


def click(x, y, button="left"):
    return seq((100, {"x": int(x), "y": int(y), "buttons": [button]}), (0, {"x": int(x), "y": int(y)}))


def begin(s):
    """Start or restart, as the game's own menu asks."""
    if s["state"] == "menu":
        m = s["menu"]
        return tap(m["key"]) if "key" in m else tap(m["keys"][0]) if "keys" in m else \
            click(m["button"]["x"], m["button"]["y"]) if "button" in m else click(20, 20)
    e = s["end"]
    if "back" in e or s["over_for"] < 0.6:
        return "skip", {}
    return tap(e["key"]) if "key" in e else click(e["button"]["x"], e["button"]["y"])


def rooftop_run(s):
    here = next(r for r in s["roofs"] if r["x"] + r["w"] > s["x"] - s["size"] / 2)
    after = s["roofs"][s["roofs"].index(here) + 1]
    edge = (here["x"] + here["w"] - s["x"]) / s["speed"]
    if not s["ground"] or edge > 0.7:
        return None

    def lands(hold):                                        # where a jump from the edge comes down
        y, vy, boost, t = here["y"], -520.0, 0.2, 0.0
        while t < 2:
            vy += (0.3 if t < hold and boost > 0 and vy < 0 else 1) * 1500 * 0.05
            boost -= 0.05
            before, y, t = y, y + vy * 0.05, t + 0.05
            if vy > 0 and before <= after["y"] <= y:
                return s["x"] + s["speed"] * (edge + t)
        return -1
    middle = after["x"] + min(after["w"] / 2, 120)
    hold = min((0.1, 0.15, 0.2, 0.25), key=lambda h: abs(lands(h) - middle))
    return seq((max(0, edge - 0.05 - LEAD) * 1000, {}), (hold * 1000, {"keys": ["Space"]}), (0, {}))


def gem_swap(s):
    if s["wait"] > 0 or not s["moves"]:
        return None
    a, b = s["moves"][0]["a"], s["moves"][0]["b"]
    return seq((50, {"x": int(a["x"]), "y": int(a["y"]), "buttons": ["left"]}), (50, {}),
               (50, {"x": int(b["x"]), "y": int(b["y"]), "buttons": ["left"]}), (0, {}))


def ice_burrow(s):
    return tap(s["plan"][0]) if s["plan"] else None


def cargo_sort(s):
    for c in s["crates"]:
        x = c["x"] - s["speed"] * LEAD
        if not 10 <= x <= 780:
            continue
        if c["cracked"]:
            return click(x, s["belt"], "right")
        bay = next(b for b in s["bays"] if b["mark"] == c["mark"])
        held = {"x": int(bay["x"]), "y": int(bay["y"]), "buttons": ["left"]}
        return seq((100, {"x": int(x), "y": s["belt"], "buttons": ["left"]}), (100, held),
                   (0, {"x": int(bay["x"]), "y": int(bay["y"])}))
    return None


def play(game_id, minutes, record=None, rest=0):
    salt = os.environ.get("GGA_SEED_SALT")                      # as gga.runner does: the same salt, the same game
    if salt:
        os.environ["GGA_SEED"] = str(zlib.crc32(f"{salt}:{game_id}".encode()) & 0xFFFFFFFF)
    player, game, log = globals()[game_id], Game(game_id), []
    try:
        game.initialize({"minutes": minutes})
        busy = rested = 0
        while not game.is_terminal():
            obs = game.get_observation()
            if obs.info.get("remaining_s") == 0.0:
                break
            s = game._run(game._browser.page.evaluate("() => globalThis.__ours.state()"))
            action = None
            if obs.program_left_s <= 0.05 and busy <= 0:
                if s["state"] != "playing":
                    action = begin(s)
                elif rested >= rest:
                    action = player(s)
            rested = 0 if action and s["state"] == "playing" else rested + 1
            busy = 1 if action and action[0] != "skip" else busy - 1          # let the last input arrive first
            tool, params = action or ("skip", {})
            result = game.handle_tool(tool, params)
            if not result.get("ok") and result.get("error") != "episode is stopped":
                print("refused:", tool, params, result.get("error"), file=sys.stderr)
            if record:
                (record / f"{len(log):05}.jpg").write_bytes(obs.image)
                log.append({"t": obs.elapsed_s, "tool": tool, "params": params, "state": s})
        return {"game": game_id, "raw": game.best_value, "score": game.get_score(), "runs": s["runs"],
                "speed": (game.render_stats or {}).get("speed")}
    finally:
        game.stop()
        if record:
            (record / "steps.jsonl").write_text("".join(json.dumps(r) + "\n" for r in log))


if __name__ == "__main__":
    folder = Path(sys.argv[4]) if sys.argv[3:4] == ["--record"] else None
    if folder:
        folder.mkdir(parents=True)
    print(json.dumps(play(sys.argv[1], float(sys.argv[2]), folder, rest=int(sys.argv[6]) if sys.argv[5:6] == ["--rest"] else 0)))
