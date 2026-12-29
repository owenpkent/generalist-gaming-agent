"""Turn a game's controls text into keys to play with and keys to start with."""
import json
import re
from dataclasses import dataclass, field, replace

ARROWS = ["ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight"]
WASD = ["w", "a", "s", "d"]
NAMED = {"space": "Space", "spacebar": "Space", "enter": "Enter", "return": "Enter", "shift": "Shift",
         "escape": "Escape", "esc": "Escape", "tab": "Tab", "ctrl": "Control", "control": "Control"}
STARTING = re.compile(r"\b(start|begin|restart|again|continue|retry)\b", re.I)
FIRST = re.compile(r"\b(start|begin|continue)\b", re.I)         # the rest of STARTING only ever starts it again
RIGHT = re.compile(r"\bright[- ]?(click|(mouse[- ])?button)", re.I)    # not "the right arrow" or "left and right"
# "a point at each gate" is a score, not a pointer
HOVER = re.compile(r"\b(hover(s|ed|ing)?|(?<!\ba )(?<!\bone )(?<!\beach )point(ing)? at|(pointer|mouse|cursor) over)\b", re.I)
DRAG = re.compile(r"\bdrag(s|ged|ging)?\b", re.I)


@dataclass
class Controls:
    move: list = field(default_factory=list)       # one set of direction keys
    act: list = field(default_factory=list)        # other keys used in play
    start: list = field(default_factory=list)      # keys that start or restart the game
    again: list = field(default_factory=list)      # those of them named only for starting again: costly in a running game
    click_start: bool = False                      # the text says to click something to start
    pointer: bool = False                          # play uses the mouse, as brain 2 reads it: kept as it was (D36)
    buttons: list = field(default_factory=list)    # mouse buttons for play: none without the mouse, else left first.
                                                   # Also set by a hover, a drag or the right button alone
    hover: list = field(default_factory=list)      # keys to press while the pointer rests on something
    drag: bool = False                             # the text says to drag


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
    c, first, right, wider = Controls(), [], False, False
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
            rests = bool(HOVER.search(part))
            c.hover += keys if rests else []
            right |= bool(RIGHT.search(part))
            c.drag |= bool(DRAG.search(part))
            wider |= rests or bool(RIGHT.search(part) or DRAG.search(part))
    move = ARROWS if "ArrowUp" in c.act else WASD if set(WASD) <= set(c.act) else []
    c.move = list(move)
    used = set(ARROWS) | (set(WASD) if set(WASD) <= set(c.act) else set())
    c.act = [k for k in dict.fromkeys(c.act) if k not in used]
    c.start = list(dict.fromkeys(c.start))
    c.again = [k for k in c.start if k not in first]
    c.hover = list(dict.fromkeys(c.hover))
    c.buttons = ["left", *(["right"] if right else [])] if c.pointer or wider else []
    return c


# --- The same text as a model reads it, for brain 4 (D38). parse() above is brain 2's reading and does not change. ---
BRIEF = (
    "You are given the controls text of a browser game. Answer in JSON.\n"
    "Spell each key as one key: a single character such as w or 1, or Space, Enter, Shift, Tab, ArrowUp, ArrowDown, "
    "ArrowLeft, ArrowRight. Write \"WASD\" or \"arrow keys\" out as four keys.\n"
    "move: the keys that move or steer, only those the text names. If the text gives two sets of keys for the same "
    "thing (\"arrow keys or WASD\"), give one set, the arrow keys.\n"
    "act: every other keyboard key the player uses to play (shoot, jump, build, pick, and so on).\n"
    "avoid: every key that pauses, restarts, resets, quits, leaves to a menu or title, starts a new game or level, mutes "
    "or changes sound or the display. Such a key is never in move or act.\n"
    "mouse: \"play\" if the mouse is used to play (aim, click things, drag); \"focus\" if it is named only to give the "
    "game the keyboard or to start it; \"none\" if it is not named.")
BRIEF_FORM = {"type": "object", "required": ["move", "act", "avoid", "mouse"], "properties": {
    "move": {"type": "array", "items": {"type": "string"}}, "act": {"type": "array", "items": {"type": "string"}},
    "avoid": {"type": "array", "items": {"type": "string"}}, "mouse": {"enum": ["play", "focus", "none"]}}}
SPELLED = {**NAMED, **{a.lower(): a for a in ARROWS}, "up": "ArrowUp", "down": "ArrowDown", "left": "ArrowLeft",
           "right": "ArrowRight"}


def key_name(word):
    """One key as a model spelled it, as we spell it. None if it is no key we know."""
    if not isinstance(word, str):
        return None
    low = word.strip().lower()
    return SPELLED.get(low, low if len(low) == 1 and low.isascii() and low.isprintable() and not low.isspace() else None)


def learned(c, text, answer):
    """Brain 2's reading c of a controls text, with what a model read in the same text (its answer to BRIEF).

    Returns the wider reading, what the model says the mouse is for, and the keys it says to keep away from
    (with Escape, and with any that brain 2 plays with all the same).
    The rule (D38): nothing that brain 2 plays with is taken away, so a wrong answer can only add.
    - A key is added only if the model does not also say to avoid it, brain 2 did not read it as a key that only
      starts the game again, it is not Escape, and the text names it: a letter as a word of its own, a digit also
      inside a range ("1-4"), a named key by one of its names. A key that is not plain ASCII is no key.
    - Direction keys become the keys to move with only where brain 2 found none, and only as a whole set of four.
      They may be keys that brain 2 read as starting the game ("press any arrow key to begin"). They are then keys
      to move with and no longer other keys. Otherwise the direction keys that the model lists with the moving keys
      are a second set for the same thing and are left out, and so is WASD where the text names it as a set beside
      the arrows.
    - Any other key that brain 2 read as starting the game is not added.
    - The mouse is never added or taken away. What the model says it is for goes into the record of the run only.
    - Known limit, and it rests on the model alone: a key that the text names, that is not for play, and that the
      model lists as a key of play without also listing it to avoid, is played for the whole game. Where brain 2's
      reading did not see that key at all ("R: restart"), this is a key brain 2 does not press.
    An answer that is not in the form asked for changes nothing: (c, None, empty)."""
    try:
        said = json.loads(answer) if isinstance(answer, str) else answer
        mouse = said["mouse"]
        assert mouse in ("play", "focus", "none") and all(isinstance(said[f], list) for f in ("move", "act", "avoid"))
        move, act, avoid = ([key_name(k) for k in said[f]] for f in ("move", "act", "avoid"))
    except Exception:
        return c, None, set()
    low = (text or "").lower()

    def word(w):
        """Does w stand in the text by itself: not inside a longer word or number, nor as the s of "ship's"?"""
        return bool(re.search(rf"(?<![a-z0-9])(?<![a-z]['\u2019]){re.escape(w)}(?![a-z0-9])", low))

    def stands(k):
        if k in ARROWS:                                 # also by "left-click": a rule against that lost real keys
            return word("arrow") or word("arrows") or word(k[5:].lower())
        if len(k) > 1:
            return any(word(name) for name, key in NAMED.items() if key == k)
        if k.isalpha():
            return word(k) or (k in WASD and word("wasd"))
        if k.isdigit():
            return word(k) or any(a <= k <= b for a, b in re.findall(
                r"(?<![a-z0-9])(\d)\s*(?:-|\u2013|to|through)\s*(\d)(?![a-z0-9])", low))
        return bool(re.search(rf"(?<![^\s(]){re.escape(k)}", low))     # a sign: not the full stop or comma of a sentence

    avoid = {k for k in avoid if k} | {"Escape"}
    fine = [k for k in dict.fromkeys(move + act) if k and k not in avoid and k not in c.again and stands(k)]
    turn = [k for k in fine if k in move]
    new = list(c.move or (ARROWS if set(ARROWS) <= set(turn) else WASD if set(WASD) <= set(turn) else []))
    # A second set of direction keys for the same thing: what the model lists with the moving keys; WASD wherever
    # the text names it as a set beside the arrows ("WASD", "W/A/S/D", "W, A, S and D"); all four arrows beside WASD.
    # Single letters named one by one may be other keys ("Z or W fires; Q, A, D and S ...").
    as_set = word("wasd") or bool(re.search(r"(?<![a-z0-9])w\W{1,3}a\W{1,3}s\W{1,3}(?:(?:and|or)\s+)?d(?![a-z0-9])", low))
    twin = {k for k in turn if k in ARROWS + WASD} if new else set()
    twin |= set(WASD) if new == ARROWS and as_set else set(ARROWS) if new == WASD and set(ARROWS) <= set(fine) else set()
    rest = [k for k in fine if k not in c.act and k not in c.start and k not in twin]
    return replace(c, move=new, act=[k for k in c.act + rest if k not in new]), mouse, avoid
