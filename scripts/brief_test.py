"""brief_test.py [--model NAME] [--host URL]: can a local model read a game's controls text for the keys? (D38)

    python3 scripts/brief_test.py
    python3 scripts/brief_test.py --games ~/gga/comp/games.json     the real briefs, printed beside brain 2's reading

Text only, no picture. Each made-up controls text below is sent with the question that brain 4 sends
(gga_agent/controls.py, BRIEF): which keys move, which other keys are for play, which must be kept away from in a
running game, and whether the mouse is used in play. Marked twice against what a person reads there: the model's answer
as it stands, and the keys that brain 4 then plays with (controls.learned, which takes nothing away from brain 2's
reading). The wordings are the ones on which a word-list reading was shown to go wrong by four reviews on 2026-12-28,
with plain ones beside them. Needs the model server: scripts/model_server.sh start.
"""
import argparse
import json
import sys
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from gga_agent.controls import BRIEF, BRIEF_FORM, key_name, learned, parse  # noqa: E402

ARROWS = ["ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight"]
WASD = ["w", "a", "s", "d"]

# (controls text, keys that must be in play, keys that must not be in play, the mouse)
CASES = [
    # plain
    ("Press Space to start, and again after dying; use the arrow keys to steer.", ARROWS, [], "none"),
    ("Click Play to start. Use WASD to run, move the mouse to aim, and hold the left button to fire. Press R to reload.",
     WASD + ["r"], [], "play"),
    ("Mouse only: click a job, a skill and shop items; the game runs on its own.", [], [], "play"),
    ("Arrow keys (or WASD) slide every tile one way. When no move is left the game ends; click 'Try again' to start over.",
     ARROWS, [], "focus"),
    # keys named without "press"
    ("Click the game to focus it. Arrow keys move; Z or W fires; Q, A, D and S trigger the other actions shown on screen.",
     ARROWS + ["z", "w", "q", "a", "d", "s"], [], "focus"),
    ("WASD or arrow keys move, jump and climb; Z or left click shoots; X or middle click rolls; C or right click throws a grenade.",
     WASD + ["z", "x", "c"], [], "play"),
    ("Click a map to start. Click a turret type then a free tile to build (keys 1-4 also pick turrets); Enter sends the next wave, "
     "= toggles fast-forward, Esc pauses.", ["1", "2", "3", "4", "Enter"], ["Escape"], "play"),
    ("Arrow keys: move. Z: fire. P: pause. R: restart.", ARROWS + ["z"], ["p", "r"], "none"),
    ("Restart: R. Mute: M. Jump: X.", ["x"], ["r", "m"], "none"),
    ("Use W, A, S and D to move and P to pause.", WASD, ["p"], "none"),
    ("WASD to move, Space=fire, P=pause.", WASD + ["Space"], ["p"], "none"),
    # a key of play beside pausing or starting again
    ("Arrow keys move, Space jumps. Press Space to restart after a crash.", ARROWS + ["Space"], [], "none"),
    ("Press Z to shoot and P to pause.", ["z"], ["p"], "none"),
    ("Press Space to flap. After a crash press Space to start a new game.", ["Space"], [], "none"),
    ("The game never pauses: press Space to shoot.", ["Space"], [], "none"),
    ("Arrow keys move, Space fires and Esc pauses.", ARROWS + ["Space"], ["Escape"], "none"),
    ("Press Space to jump, and again to jump higher.", ["Space"], [], "none"),
    # keys that leave or start again, worded as play
    ("Arrow keys move; Z fires; R to play again.", ARROWS + ["z"], ["r"], "none"),
    ("Arrow keys move. Q drops out to the title.", ARROWS, ["q"], "none"),
    ("Arrow keys move. N selects the next level.", ARROWS, ["n"], "none"),
    ("Arrow keys move. R moves you back to the start.", ARROWS, ["r"], "none"),
    ("Arrow keys move. P blocks the clock (pause).", ARROWS, ["p"], "none"),
    ("Arrow keys move. F turns on full-screen.", ARROWS, ["f"], "none"),
    ("Z fires. R: run again. Q drops back to the menu. M turns the music off.", ["z"], ["r", "q", "m"], "none"),
    ("Up/Down throttle and brake, Left/Right steer, R retries, Esc pauses.", ARROWS, ["r", "Escape"], "none"),
    ("Drag and drop cards between piles; click the stock to draw. Press D to deal a new hand.", [], ["d"], "play"),
    # words that are not keys
    ("Use the arrow keys to slide. A bomb ends the run. A hit costs one life.", ARROWS, ["a"], "none"),
    ("Collect a star. I like it. Plan B is hard. Press Q to quack.", ["q"], ["a", "i", "b"], "none"),
    # the mouse: for play, or only to give the game the keyboard
    ("Click the game to focus it. Click a tile to turn it, click again to turn it back.", [], [], "play"),
    ("Click the game to focus it. Tap a tile to flip it.", [], [], "play"),
    ("Click the game to focus it. WASD to move, LMB to fire, RMB to zoom.", WASD, [], "play"),
    ("Click the game to focus it. Use the crosshair to shoot targets; press R to reload.", ["r"], [], "play"),
    ("Click to focus. Arrow keys scroll the map; pick a card to play it.", ARROWS, [], "play"),
    ("Click an enemy to focus fire on it.", [], [], "play"),
    ("Click inside the game first to give it focus. Arrow keys steer.", ARROWS, [], "focus"),
    ("Click the game to focus it. Press M to mute.", [], ["m"], "focus"),
    ("Click a square to activate it. Drag right to reset or go back, drag left to skip a puzzle (skipped puzzles do not count).",
     [], [], "play"),
]


def ask(host, model, text):
    body = {"model": model, "stream": False, "think": False, "format": BRIEF_FORM,
            "options": {"temperature": 0, "num_predict": 200},
            "messages": [{"role": "system", "content": BRIEF}, {"role": "user", "content": f"Controls: {text}"}]}
    req = urllib.request.Request(host + "/api/chat", json.dumps(body).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(json.load(r)["message"]["content"])


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="qwen3.5:27b")
    ap.add_argument("--host", default="http://127.0.0.1:11435")
    ap.add_argument("--games", type=Path)
    args = ap.parse_args()
    if args.games:                                      # nothing to mark against: a person reads the two side by side
        for name, game in json.loads(args.games.expanduser().read_text())["games"].items():
            said, c = ask(args.host, args.model, game["controls"]), parse(game["controls"])
            new, mouse, avoid = learned(c, game["controls"], said)
            print(f"{name}: {game['controls'][:150]}\n    model: move {said['move']} act {said['act']} avoid "
                  f"{said['avoid']} mouse {said['mouse']}\n    brain 2: move {c.move} act {c.act} start {c.start} mouse "
                  f"{'play' if c.pointer else 'none'}\n    brain 4: move {new.move} act {new.act}", flush=True)
        sys.exit()
    lost = gained = mouse_wrong = whole = 0
    ours = {"lost": 0, "gained": 0, "worse": 0, "whole": 0}             # brain 4's keys, after controls.learned
    old = {"lost": 0, "gained": 0, "whole": 0}                          # brain 2's keys
    took = []
    for text, need, never, mouse in CASES:
        start = time.time()
        said = ask(args.host, args.model, text)
        took.append(time.time() - start)
        play = {key_name(k) for k in said["move"] + said["act"]}
        missing, wrong = [k for k in need if k not in play], [k for k in never if k in play]
        lost, gained, mouse_wrong = lost + bool(missing), gained + bool(wrong), mouse_wrong + (said["mouse"] != mouse)
        ok = not missing and not wrong and said["mouse"] == mouse
        whole += ok
        c = parse(text)
        new = learned(c, text, said)[0]
        was, now = set(c.move + c.act), set(new.move + new.act)
        ours["lost"] += any(k not in now for k in need)
        ours["gained"] += any(k in now for k in never)
        ours["worse"] += any(k in now and k not in was for k in never)   # a key not for play that brain 2 does not press
        ours["whole"] += all(k in now for k in need) and not any(k in now for k in never)
        old["lost"] += any(k not in was for k in need)
        old["gained"] += any(k in was for k in never)
        old["whole"] += all(k in was for k in need) and not any(k in was for k in never)
        if not ok or any(k in now and k not in was for k in never):
            print(f"{text[:90]!r}\n    move {said['move']} act {said['act']} avoid {said['avoid']} mouse {said['mouse']}"
                  f"{'  MISSING ' + str(missing) if missing else ''}{'  WRONGLY PLAYED ' + str(wrong) if wrong else ''}"
                  f"{'  MOUSE should be ' + mouse if said['mouse'] != mouse else ''}\n    brain 4 plays {sorted(now)}", flush=True)
    print(f"{len(CASES)} texts: {whole} read wholly right; a key of play missing in {lost}, a key that is not for play "
          f"played in {gained}, the mouse wrong in {mouse_wrong}. {sum(took) / len(took):.1f} s an answer, "
          f"longest {max(took):.1f} s")
    print(f"Keys alone, of {len(CASES)} texts. Brain 2: {old['whole']} right, a key of play missing in {old['lost']}, a key "
          f"not for play played in {old['gained']}. Brain 4 with this model: {ours['whole']} right, missing in {ours['lost']}, "
          f"played in {ours['gained']}, of which brain 2 does not play it in {ours['worse']}.")
