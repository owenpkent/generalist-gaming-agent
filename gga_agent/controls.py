"""Turn a game's controls text into keys to play with and keys to start with."""
import re
from dataclasses import dataclass, field

ARROWS = ["ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight"]
WASD = ["w", "a", "s", "d"]
NAMED = {"space": "Space", "spacebar": "Space", "enter": "Enter", "return": "Enter", "shift": "Shift",
         "escape": "Escape", "esc": "Escape", "tab": "Tab", "ctrl": "Control", "control": "Control"}
STARTING = re.compile(r"\b(start|begin|restart|again|continue|retry)\b", re.I)
FIRST = re.compile(r"\b(start|begin|continue)\b", re.I)         # the rest of STARTING only ever starts it again


@dataclass
class Controls:
    move: list = field(default_factory=list)       # one set of direction keys
    act: list = field(default_factory=list)        # other keys used in play
    start: list = field(default_factory=list)      # keys that start or restart the game
    again: list = field(default_factory=list)      # those of them named only for starting again: costly in a running game
    click_start: bool = False                      # the text says to click something to start
    pointer: bool = False                          # play uses the mouse


def keys_in(text):
    """Every key named in a piece of text, in order, without repeats."""
    found = []
    low = text.lower()
    if "wasd" in low:
        found += WASD
    if re.search(r"\barrows?\b", low):
        found += ARROWS
    found += [NAMED[w] for w in re.findall(r"[a-z]+", low) if w in NAMED]
    if re.search(r"\b(press|keys?|hold|tap|use)\b", low):
        found += [k.lower() for k in re.findall(r"(?<![\w'’])'?([A-Z])\b(?!')|'([A-Z])'", text)
                  for k in k if k and k not in "AI"]
    return list(dict.fromkeys(found))


def parse(text):
    c, first = Controls(), []
    for part in re.split(r"[.;:]\s", text or ""):
        keys = keys_in(part)
        if STARTING.search(part):
            named = keys or (["Space"] if "any key" in part.lower() else [])
            c.start += named
            first += named if FIRST.search(part) else []
            c.click_start |= bool(re.search(r"\bclick", part, re.I))
        else:
            if re.search(r"^\s*[Cc]lick\s+[A-Z]", part):       # "Click PLAY"
                c.click_start = True
            elif re.search(r"\b(mouse|click|pointer|drag|aim)\b", part, re.I):
                c.pointer = True
            c.act += keys
    move = ARROWS if "ArrowUp" in c.act else WASD if set(WASD) <= set(c.act) else []
    c.move = list(move)
    used = set(ARROWS) | (set(WASD) if set(WASD) <= set(c.act) else set())
    c.act = [k for k in dict.fromkeys(c.act) if k not in used]
    c.start = list(dict.fromkeys(c.start))
    c.again = [k for k in c.start if k not in first]
    return c
