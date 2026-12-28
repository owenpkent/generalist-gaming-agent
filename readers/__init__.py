"""Our own score readers for the public sample games (local runs only).

The organisers withhold theirs, so without these gga.runner reports score=None.
scripts/run_local.sh copies this package over gga/readers in the WSL runner. Each
reader appends JavaScript to the game's own file at serve time; nothing on disk is
changed, and a game file with a different sha256 is refused.

These are estimates of the official score, not copies of it:
- off_line: the number the game shows, floor(score / 10). That games.json's reference
  (781) is in the same unit is an assumption.
- asteroid_capitalist: the dollars the game shows.
- blarglike: the game's own floor x nutrients value, which it updates once per move.
- our own games: the score the game shows, through kit.js.
- cavebots: no reader. It is compiled WebAssembly, so its local score stays None.
- the practice pack's games (D37): the pack's own readers, taken as they are.
"""
import hashlib
import json
from pathlib import Path

from ..spec import ASSETS
from ..state import Hook, Reader, reader_js

OFF_LINE = Reader(
    game="off_line",
    hooks=(Hook(
        path="Racing/off-line/web_build/src/js/script.js",
        sha256="9a5bdb2ef5087c8f4d6561299d996147952642ac4634053018e41733282cce30",
        append=reader_js(
            "const s = g.state === play ? 'playing' : g.state === end ? 'terminal' : 'menu';"
            "return {state: s, value: Math.floor(score / 10)};"),
    ),),
)

ASTEROID_CAPITALIST = Reader(
    game="asteroid_capitalist",
    hooks=(Hook(
        path="Action/asteroid-capitalist/web_build/dist/app.js",
        sha256="9e2953a511d63e12c5d0171b58750d8dce6f6f8660d184d558fbcfb80057fefb",
        # x is private to the bundle: hand it out where it is created. x.world is set
        # when the first game starts and never cleared.
        replace=(("var x={score:0};", "var x={score:0};globalThis.__localGame=x;"),),
        append=reader_js(
            "const x = globalThis.__localGame;"
            "if (!x) return {state: 'loading', value: 0};"
            "return {state: x.world ? 'playing' : 'menu', value: x.score};"),
    ),),
)

BLARGLIKE = Reader(
    game="blarglike",
    hooks=(Hook(
        path="Adventure/blarglike/web_build/html5game/Blarglike.js",
        sha256="99b7a2a6ed3fca7d63fd2b5b0fc235f1ffc8fa9362e118f80bc230706bd15a17",
        append=reader_js(
            "const v = typeof global === 'undefined' ? undefined : global.gmlplayer_score;"
            "if (v === undefined) return {state: 'loading', value: 0};"
            "return {state: 'playing', value: Number(v), details: {"
            "floor: Number(global.gmlplayer_floor), nutrients: Number(global.gmlplayer_nutrients),"
            "battery: Number(global.gmlplayer_health)}};"),
    ),),
)

# Our own games share kit.js. It is our file and changes as we build, so its hash is taken as found, not pinned.
_KIT = "Ours/web_build/kit.js"
OURS = tuple(Reader(
    game=name,
    hooks=(Hook(
        path=_KIT,
        sha256=hashlib.sha256((ASSETS / _KIT).read_bytes()).hexdigest(),
        append=reader_js(
            "const o = globalThis.__ours;"
            "return o ? o.read() : {state: 'loading', value: 0};"),
    ),),
) for name, row in json.loads((ASSETS.parent / "games.json").read_text())["games"].items()
    if row["entry"].startswith("Ours/"))

# The practice pack's readers (D37), when scripts/add_pack_games.py has put its definitions beside this file. They are
# its author's work and are not in this repo. Each names a game file, its hash, and the JavaScript to add to it.
_PACK = Path(__file__).with_name("pack.json")
PACK = tuple(Reader(
    game=name,
    hooks=tuple(Hook(path=h["path"], sha256=h["sha256"], replace=tuple(map(tuple, h.get("replace", ()))),
                     append=reader_js(h["body"]) if h.get("body") else "") for h in row["hooks"]),
    aggregation=row.get("aggregation", "max"),
) for name, row in (json.loads(_PACK.read_text()) if _PACK.exists() else {}).items())

READERS = {r.game: r for r in (OFF_LINE, ASTEROID_CAPITALIST, BLARGLIKE, *OURS, *PACK)}
