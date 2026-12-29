"""python3 tests/test_controls.py  (no game needed). Wording is made up, in the style of the real briefs."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from gga_agent.controls import ARROWS, WASD, key_name, learned, parse  # noqa: E402

c = parse("Press Space to start, and again after dying; use the arrow keys to steer.")
assert (c.start, c.move, c.act, c.pointer, c.click_start) == (["Space"], ARROWS, [], False, False), c
c = parse("Click Play to start. Use WASD to run, move the mouse to aim, and hold the left button to fire. Press R to reload.")
assert (c.start, c.move, c.act, c.pointer, c.click_start) == ([], WASD, ["r"], True, True), c
c = parse("Press any key to begin; press Q, W or E to build. When it ends press 'R' to restart.")
assert (c.start, c.move, c.act) == (["Space", "r"], [], ["q", "w", "e"]), c
c = parse("Click PLAY. Left-click a block to dig it; hover a spot and press Q or R to build. Arrow keys scroll.")
assert (c.start, c.move, c.act, c.pointer, c.click_start) == ([], ARROWS, ["q", "r"], True, True), c
assert parse("").move == []
# Keys named only for starting again are costly in a running game; a key that also starts it is not one of them.
for text, again in (("Press Space to start, and again after dying; use the arrow keys to steer.", []),
                    ("Press any key to begin; press Q, W or E to build. When it ends press 'R' to restart.", ["r"]),
                    ("Press R to retry. Press Enter to start.", ["r"]),
                    ("Press Enter to start. Press Space to jump. After a fall press Enter to run again.", []),
                    ("When no moves are left press N to start a new game.", []),
                    ("Click Play to start. Press R to reload.", [])):
    assert parse(text).again == again, (text, parse(text).again)
# The rest of the mouse, only when the text names it.
for text, mouse in (("Click PLAY. Left-click a block next to open ground to dig it; right-click to move the Core; "
                     "hover a building spot or a factory and press Q, W, E or R to build. Arrow keys scroll.",
                     (True, ["left", "right"], ["q", "w", "e", "r"], False)),
                    ("Click Play to start. Use WASD to run, move the mouse to aim, and hold the left button to fire. "
                     "Press R to reload.", (True, ["left"], [], False)),
                    ("Press Space to start, and again after dying; use the arrow keys to steer.", (False, [], [], False)),
                    ("Use the left and right arrow keys to steer.", (False, [], [], False)),
                    ("Move the mouse left and right to steer. Click to fire.", (True, ["left"], [], False)),
                    ("Drag a piece onto the board to place it.", (True, ["left"], [], True)),
                    ("Hold the right mouse button to block.", (True, ["left", "right"], [], False)),
                    # Named by a hover, a drag or the right button alone: pointer stays as brain 2 always read it.
                    ("Keep the cursor over a tower and press U to upgrade it.", (False, ["left"], ["u"], False)),
                    ("Hover a spot and press Q to build.", (False, ["left"], ["q"], False)),
                    ("Keep dragging to draw a wall.", (False, ["left"], [], True)),
                    ("Hold the right button to block.", (False, ["left", "right"], [], False)),
                    ("You score a point at each gate. Use the arrow keys to steer.", (False, [], [], False))):
    c = parse(text)
    assert (c.pointer, c.buttons, c.hover, c.drag) == mouse, (text, c)

# What a model read in the same text (D38), put beside brain 2's reading: (text, the model's move, act, avoid, mouse,
# then the keys to move with and the other keys of play afterwards).
for text, move, act, avoid, mouse, moves, acts in (
        # keys that brain 2's reading does not find
        ("Click the game to focus it. Arrow keys move; Z or W fires; Q, A, D and S trigger the other actions.",
         ARROWS, ["Z", "w", "q", "a", "d", "s"], [], "focus", ARROWS, ["z", "w", "q", "a", "d", "s"]),
        # a second set for the same thing is not a set of other keys, however the model lists it
        ("WASD or arrow keys move, the mouse aims, Space dashes.", ARROWS + WASD, ["space"], [], "play", ARROWS, ["Space"]),
        ("WASD or arrow keys move, the mouse aims, Space dashes.", ["up", "down", "left", "right"], ["Space"], [], "play", ARROWS, ["Space"]),
        # where brain 2 found no keys to move with, a whole set of four is taken, even if it read them as starting keys
        ("Press Enter to start (arrow keys or the mouse pick menu rows). Up/Down throttle and brake, Left/Right steer, R retries, Esc pauses.",
         ARROWS, ["Enter"], ["r", "Esc"], "play", ARROWS, ["Escape"]),
        # ... and half a set is two other keys
        ("Left and Right steer the cart.", ["ArrowLeft", "ArrowRight"], [], [], "none", [], ["ArrowLeft", "ArrowRight"]),
        # a key the model both plays and avoids, a key that brain 2 read as starting again, Escape: not added
        ("Arrow keys move. Press R to restart. Q quits.", ARROWS, ["r", "q", "Escape"], ["q"], "none", ARROWS, []),
        # a letter that does not stand in the text, and what is no key: not added. A digit or a named key may be
        ("Use the arrow keys to move and the keys 1-4 to pick a tool.", ARROWS, ["1", "2", "3", "4", "5", "g", "Fire", 7, None, "Shift", "="],
         [], "none", ARROWS, ["1", "2", "3", "4"]),
        ("Click the targets.", [], ["Enter", "Space", "7"], [], "focus", [], []),
        ("Hold Shift to run, tap the spacebar to jump, = speeds things up.", [], ["Shift", "Space", "="], [], "none", [], ["Shift", "Space", "="]),
        # keys to move with are not other keys as well, and a second set named as a set is left out wherever it is listed
        ("Press W, A, S or D to move. Press Space to jump.", WASD, ["Space"], [], "none", WASD, ["Space"]),
        ("WASD or arrow keys move, the mouse aims, Space dashes.", ARROWS, WASD + ["Space"], [], "play", ARROWS, ["Space"]),
        ("Arrow keys move; Z or W fires; Q, A, D and S trigger the other actions.", ARROWS + WASD, ["z", "q"], [], "none", ARROWS, ["z", "q"]),
        # a key's name inside a longer word or a number does not name it, nor does the full stop of a sentence
        ("Fly the spaceship to the center of the table. 100 points each. The ship's hull is weak. Go left.",
         [], ["Space", "Enter", "Tab", "1", "0", "s", ".", "ArrowUp"], [], "none", [], []),
        ("Keys 1 to 4 pick a tool, 6 through 8 a colour. Press 'G' to grab. The arrows turn the page.", ARROWS,
         ["1", "2", "3", "4", "5", "6", "7", "8", "9", "g"], [], "none", ARROWS, ["g", "1", "2", "3", "4", "6", "7", "8"]),
        ("Arrows or W/A/S/D to move, Space to jump.", ARROWS, WASD + ["Space"], [], "none", ARROWS, ["Space"]),
        ("Use the arrow keys to move. W, A, S and D also work.", ARROWS, WASD, [], "none", ARROWS, []),
        ("WASD or Up/Down/Left/Right to move.", WASD, ARROWS, [], "none", WASD, []),
        ("WASD to move. Left and Right turn the gun.", WASD, ["ArrowLeft", "ArrowRight"], [], "none", WASD, ["ArrowLeft", "ArrowRight"]),
        ("WASD moves.", WASD, ["q"], [], "none", WASD, []),
        # half a set of letters is two other keys, not WASD; direction keys listed as other keys do not become the keys to move with
        ("A and D steer.", ["a", "d"], [], [], "none", [], ["a", "d"]),
        ("Up, Down, Left and Right fire.", [], ARROWS, [], "none", [], ARROWS),
        # "arrow" and "arrows" both name the arrow keys, here where brain 2 read them as starting keys only
        ("Press any arrow to begin. Then slide the tiles.", ARROWS, [], [], "none", ARROWS, []),
        ("Tap the arrows to begin, then slide the tiles.", ARROWS, [], [], "none", ARROWS, []),
        # direction words name the arrow keys, also before "buttons"
        ("Use the Up, Down, Left and Right buttons to move.", ARROWS, [], [], "none", ARROWS, []),
        ("Up/Down/Left/Right buttons move, Space jumps.", ARROWS, ["Space"], [], "none", ARROWS, ["Space"]),
        # a range has edges; an en dash makes a range; a comma after a quote is no key
        ("Waves 21-4 and 1-45 are hard. Tools: 6\u20138. Hit 'Z', 'X' to fire. The pilot\u2019s seat.", [],
         ["2", "3", "7", ",", "s"], [], "none", [], ["7"]),
        # a key that the model lists with the moving keys, and that is no direction key, is one more key
        ("Arrow keys move; Q and E strafe.", ARROWS + ["q", "e"], [], [], "none", ARROWS, ["q", "e"]),
        # keys that brain 2 read as only starting the game again are not taken as the keys to move with
        ("Steer with the mouse. When it ends, tap any arrow to retry.", ARROWS, [], [], "play", [], []),
        # what is not a plain ASCII character is no key, though the contest's own check of an action lets it by
        ("\u2190 \u2192 to steer, \u2191 to jump.", ["\u2190", "\u2192"], ["\u2191", "\u00e9"], [], "none", [], []),
        # arrow keys that the text does not name are not taken on the model's word
        ("Press Z to fire and X to jump.", ARROWS, ["z", "x"], [], "none", [], ["z", "x"]),
        # whatever the model says to avoid, nothing that brain 2 plays with is taken away
        ("Arrow keys move, Space jumps. Press Space to restart after a crash.", [], [], ARROWS + ["Space"], "none", ARROWS, ["Space"]),
        ("Press Z to shoot and P to pause.", [], [], ["z", "p"], "none", [], ["z", "p"])):
    c = parse(text)
    new, said, kept_from = learned(c, text, {"move": move, "act": act, "avoid": avoid, "mouse": mouse})
    assert (new.move, new.act, said) == (moves, acts, mouse), (text, new)
    assert set(c.move + c.act) <= set(new.move + new.act), (text, new)
    assert "Escape" in kept_from and not kept_from & (set(new.move + new.act) - set(c.move + c.act)), (text, kept_from)
    assert (new.start, new.again, new.pointer, new.buttons, new.hover, new.drag, new.click_start) == (
        c.start, c.again, c.pointer, c.buttons, c.hover, c.drag, c.click_start), (text, new)       # the rest is brain 2's
    assert learned(c, text, __import__("json").dumps({"move": move, "act": act, "avoid": avoid, "mouse": mouse}))[0] == new
c = parse("Arrow keys move. Press R to restart.")
for bad in ("PLAYING", "[1, 2]", {"move": [], "act": []}, {"move": "w", "act": [], "avoid": [], "mouse": "play"},
            {"move": [], "act": [], "avoid": [], "mouse": "maybe"}, {"move": [], "act": [], "avoid": [], "mouse": ["play"]}, None, 7):
    assert learned(c, "Arrow keys move. Press R to restart.", bad) == (c, None, set()), bad
assert [key_name(k) for k in ("W", " space ", "ESC", "ArrowLeft", "left", "Any Key", "", 3, "10", "\x07", "\u00e9")] == [
    "w", "Space", "Escape", "ArrowLeft", "ArrowLeft", None, None, None, None, None, None]
print("controls ok")
