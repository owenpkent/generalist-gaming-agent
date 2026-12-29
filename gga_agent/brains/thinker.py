"""Brain 3, first version: the skill library, and a small vision model that reads the score for it (D25, D28).

Every few seconds the model is shown the screen and asked for the score. It answers beside the play: no decision waits
for it. The score is the one sign of progress a player has. When the library's own pick earns nothing for a while, the
plain play underneath it gets a turn (the Experimenter, or random controls with a mouse). While that earns it keeps the
game, and every few slices the library gets one to show whether it now earns as much.
With no model, no score on the screen or no answer, this brain is the skill library, decision for decision.
"""
import base64
import io
import json
import os
import re
import threading
import urllib.request

from PIL import Image

from .experimenter import Experimenter
from .skills import Skills

# The wording measured in experiments/log.md (2026-12-27). Only the number is used: the model takes play for a menu.
QUESTION = ("You are looking at one screenshot of a browser game. Answer with two words and nothing else. First word: "
            "PLAYING if the game is being played right now, or WAITING if this is a title, menu, pause or game-over "
            "screen that waits to be started. Second word: the player's current score as a number, or NONE if no score "
            "is shown. Example: PLAYING 120")
HOST = os.environ.get("GGA_MODEL_HOST", "http://127.0.0.1:11434")      # where a model server answers, if one does
NAME = os.environ.get("GGA_MODEL", "qwen3.5:4b")
SIDE = 640                 # pictures are shrunk to this many pixels on the longer side
THINK_S = 2.0              # how often the model is asked
ANSWER_S = 20.0            # an answer later than this is given up (the first one also loads the model)
FAILS, RETRY_S = 3, 60.0   # after so many questions without an answer, none is asked until this long after the last

SLICE_S = 30.0             # one way of playing is judged over this much play
GAP_S = 1.0                # a longer gap between two decisions was the body starting the game: it counts as this much
READS_MIN = 3              # a slice with fewer numbers read than this is not judged
DRY_SLICES = 2             # the library's pick earned nothing for this many slices: free play gets one
PATIENCE_MOST = 16         # ... doubled each time free play earned nothing either, up to this
FREE_SLICES = 4            # free play that earns has the game for this many slices, then the library gets one
MATCH = 0.75               # ... and keeps the game if it earns this share of free play's average: its slice starts blind


def number_in(text):
    """The first whole number in an answer, or None."""
    found = re.search(r"\d+", text.replace(",", ""))
    return int(found.group()) if found else None


class Model:
    """Asks a model server about one picture at a time, in a thread of its own."""

    answer_s = ANSWER_S

    def __init__(self, host=HOST, name=NAME):
        self.host, self.name, self.lock = host, name, threading.Lock()
        self.out, self.done, self.game = False, [], 0       # a question is out; answers not yet taken; which game
        self.failed, self.quiet_until = 0, 0.0

    def new_game(self):
        with self.lock:
            self.game, self.done = self.game + 1, []        # an answer still out is for the old game
            self.failed, self.quiet_until = 0, 0.0          # and the clock starts again at 0

    def look(self, jpeg, at):
        """Ask about this picture unless a question is still out. Returns at once: True if it was asked."""
        with self.lock:
            if self.out or at < self.quiet_until:
                return False
            self.out, game = True, self.game
        threading.Thread(target=self.ask, args=(jpeg, at, game), daemon=True).start()
        return True

    def ask(self, jpeg, at, game):
        text = None
        try:
            text = self.read(jpeg)
        except Exception:                               # no server, a slow one, a broken answer: whatever it is, this
            pass                                        # thread must end by saying that no question is out any more
        with self.lock:
            self.out = False
            if game != self.game:                       # the game it was asked in is over: its time means nothing now
                return
            self.failed = 0 if text is not None else self.failed + 1
            if self.failed >= FAILS:
                self.failed, self.quiet_until = 0, at + RETRY_S
            if text is not None:
                self.done.append(text)

    def read(self, jpeg):
        """The model's words about one picture. Any failure is an exception."""
        return self.chat(jpeg, QUESTION, "The screenshot:", SIDE, {"options": {"temperature": 0, "num_predict": 12}})

    def chat(self, jpeg, question, about, side, more):
        """One question and its answer. With no picture (None) it is about the words alone."""
        ours = {"role": "user", "content": about}
        if jpeg is not None:
            im = Image.open(io.BytesIO(jpeg)).convert("RGB")
            im.thumbnail((side, side))
            buf = io.BytesIO()
            im.save(buf, "JPEG", quality=85)
            ours["images"] = [base64.b64encode(buf.getvalue()).decode()]
        body = {"model": self.name, "stream": False, "think": False, **more,
                "messages": [{"role": "system", "content": question}, ours]}
        req = urllib.request.Request(self.host + "/api/chat", json.dumps(body).encode(),
                                     {"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=self.answer_s) as r:
            return json.load(r)["message"]["content"]

    def answers(self):
        """The answers that came in since the last call."""
        with self.lock:
            out, self.done = self.done, []
        return out


class Progress:
    """Which way of playing gets the next slice, judged by the scores read off the screen."""

    def __init__(self):
        self.way, self.last = "skills", None
        self.time, self.gain, self.seen = 0.0, 0.0, 0   # this slice: seconds of play, score gained, numbers read
        self.dry, self.patience = 0, DRY_SLICES
        self.stint, self.stint_gain, self.to_beat = 0, 0.0, None    # free play's earning slices in a row; their sum;
        self.fresh()                                                # and what the library must earn after them

    def fresh(self):
        """Forget the numbers read so far. After a change of way, the new way is judged on what is read under it."""
        self.reads, self.level, self.rise = [], None, None

    def read(self, number):
        """A number the model read. The score we believe is the middle one of the last three: one misreading, or one
        look at another number on the screen, changes nothing. A rise counts once the score has stayed above where it
        rose from, so a number that comes and goes earns nothing. A fall is a new round and takes nothing back."""
        self.seen += 1
        self.reads = self.reads[-2:] + [number]
        if len(self.reads) < 3:
            return
        level = sorted(self.reads)[1]
        if self.rise:
            self.gain += self.rise[1] if level > self.rise[0] else 0
            self.rise = None
        if self.level is not None and level > self.level:
            self.rise = (self.level, level - self.level)
        self.level = level

    def choose(self, at):
        """The way to play now: "skills" or "free". Called at every decision of play."""
        if self.last is not None:
            self.time += min(at - self.last, GAP_S)
        self.last = at
        if self.time >= SLICE_S:
            was = self.way
            self.turn(self.seen >= READS_MIN, self.gain)
            self.time, self.gain, self.seen = 0.0, 0.0, 0
            if self.way != was:
                self.fresh()
        return self.way

    def turn(self, judged, gain):
        """A slice is over: stay, or change. A slice with too few numbers read is not judged."""
        if self.way == "skills":
            if self.to_beat is not None:                # free play earned before this slice: has the library caught up?
                self.way, self.to_beat, self.dry = "free" if judged and gain < self.to_beat else "skills", None, 0
            else:
                self.dry = self.dry + 1 if judged and gain <= 0 else 0
                if self.dry >= self.patience:
                    self.way, self.dry = "free", 0
            if self.way == "free":
                self.stint, self.stint_gain = 0, 0.0
        elif judged and gain > 0:                       # free play earns where the library's pick did not
            self.stint, self.stint_gain, self.patience = self.stint + 1, self.stint_gain + gain, DRY_SLICES
            if self.stint >= FREE_SLICES:
                self.way, self.to_beat = "skills", MATCH * self.stint_gain / self.stint
        else:
            if not self.stint:                          # it earned nothing, or nothing could be read: ask less often
                self.patience = min(self.patience * 2, PATIENCE_MOST)
            self.way = "skills"


class Thinker(Skills):
    def __init__(self, model=None):
        self.model = model or Model()

    def new_game(self, info, controls, rng):
        super().new_game(info, controls, rng)
        self.model.new_game()                           # nothing read in one game counts in the next
        self.progress, self.asked, self.was = Progress(), None, "skills"

    def act(self, obs, now, changed):
        read = None
        for text in self.model.answers():
            read = number_in(text)
            if read is not None:
                self.progress.read(read)
        if (self.asked is None or obs.elapsed_s - self.asked >= THINK_S) and self.model.look(obs.image, obs.elapsed_s):
            self.asked = obs.elapsed_s
        way = self.progress.choose(obs.elapsed_s)
        if way != self.was:                             # the other way played meanwhile: start from what is seen now
            self.was, self.calm_at = way, None
            if isinstance(self.base, Experimenter):
                self.base.now = None                    # its running trial is dropped, not scored as minutes survived
            if self.repeat.round is not None:
                self.repeat.until = 0.0                 # the rest of this round is not the best round's
        action = super().act(obs, now, changed) if way == "skills" else self.free(obs, now, changed)
        if read is not None:
            action.meta["read"] = read
        return action

    def free(self, obs, now, changed):
        """Plain play, noted for Repeat the way the library notes its own free rounds."""
        if self.repeat.round is None:
            self.repeat.begin(obs.elapsed_s)
            self.repeat.until = 0.0
        action = self.base.act(obs, now, changed)
        if not self.c.pointer and not self.waits:
            self.repeat.note(obs, now, action)
        self.busy = any(s.get("keys") or s.get("buttons") for s in action.params.get("steps", []))
        action.meta["skill"] = "free"
        return action
