"""python3 tests/test_controls.py  (no game needed). Wording is made up, in the style of the real briefs."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from gga_agent.controls import ARROWS, WASD, parse  # noqa: E402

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
print("controls ok")
