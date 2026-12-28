"""brief_test.py [--model NAME] [--host URL]: can a local model read a game's controls text for the keys? (D38)

    python3 scripts/brief_test.py
    python3 scripts/brief_test.py --games ~/gga/comp/games.json     the real briefs, printed beside brain 2's reading

Text only, no picture. Each made-up controls text below is sent with one question: which keys are for play, which must
be kept away from in a running game, and whether the mouse is used in play. The answers are marked against what a
person reads there. The wordings are the ones on which our word-list reading (gga_agent/controls.py, tried 2026-12-28)
was shown to go wrong by four reviews, with plain ones beside them. Needs the model server: scripts/model_server.sh start.
"""
import argparse
import json
import sys
import time
import urllib.request
from pathlib import Path

QUESTION = (
    "You are given the controls text of a browser game. Answer in JSON.\n"
    "play: every keyboard key the player uses to play (move, shoot, jump, build, pick, and so on), each spelled as one "
    "key: a single character such as w or 1, or Space, Enter, Shift, Tab, ArrowUp, ArrowDown, ArrowLeft, ArrowRight. "
    "Write \"WASD\" or \"arrow keys\" out as four keys.\n"
    "avoid: every key that pauses, restarts, resets, quits, leaves to a menu or title, starts a new game or level, mutes "
    "or changes sound or the display. Such a key is never in play.\n"
    "mouse: \"play\" if the mouse is used to play (aim, click things, drag); \"focus\" if it is named only to give the "
    "game the keyboard or to start it; \"none\" if it is not named.")
ANSWER = {"type": "object", "required": ["play", "avoid", "mouse"], "properties": {
    "play": {"type": "array", "items": {"type": "string"}}, "avoid": {"type": "array", "items": {"type": "string"}},
    "mouse": {"enum": ["play", "focus", "none"]}}}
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


def norm(key):
    key = str(key).strip()
    low = key.lower()
    named = {"space": "Space", "spacebar": "Space", "enter": "Enter", "return": "Enter", "esc": "Escape",
             "escape": "Escape", "shift": "Shift", "tab": "Tab", "up": "ArrowUp", "down": "ArrowDown",
             "left": "ArrowLeft", "right": "ArrowRight", **{a.lower(): a for a in ARROWS}}
    return named.get(low, low if len(key) == 1 else key)


def ask(host, model, text):
    body = {"model": model, "stream": False, "think": False, "format": ANSWER,
            "options": {"temperature": 0, "num_predict": 200},
            "messages": [{"role": "system", "content": QUESTION}, {"role": "user", "content": f"Controls: {text}"}]}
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
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
        from gga_agent.controls import parse
        for name, game in json.loads(args.games.expanduser().read_text())["games"].items():
            said, c = ask(args.host, args.model, game["controls"]), parse(game["controls"])
            print(f"{name}: {game['controls'][:150]}\n    model: play {[norm(k) for k in said['play']]} avoid "
                  f"{[norm(k) for k in said['avoid']]} mouse {said['mouse']}\n    brain 2: move {c.move} act {c.act} "
                  f"start {c.start} mouse {'play' if c.pointer else 'none'}", flush=True)
        sys.exit()
    lost = gained = mouse_wrong = whole = 0
    took = []
    for text, need, never, mouse in CASES:
        start = time.time()
        said = ask(args.host, args.model, text)
        took.append(time.time() - start)
        play = {norm(k) for k in said["play"]}
        missing, wrong = [k for k in need if k not in play], [k for k in never if k in play]
        lost, gained, mouse_wrong = lost + bool(missing), gained + bool(wrong), mouse_wrong + (said["mouse"] != mouse)
        ok = not missing and not wrong and said["mouse"] == mouse
        whole += ok
        if not ok:
            print(f"{text[:90]!r}\n    play {sorted(play)} avoid {said['avoid']} mouse {said['mouse']}"
                  f"{'  MISSING ' + str(missing) if missing else ''}{'  WRONGLY PLAYED ' + str(wrong) if wrong else ''}"
                  f"{'  MOUSE should be ' + mouse if said['mouse'] != mouse else ''}", flush=True)
    print(f"{len(CASES)} texts: {whole} read wholly right; a key of play missing in {lost}, a key that is not for play "
          f"played in {gained}, the mouse wrong in {mouse_wrong}. {sum(took) / len(took):.1f} s an answer, "
          f"longest {max(took):.1f} s")
