"""summarize.py RUN_DIR: one line per game, and exit 1 if any run is not usable.

`speed` is game time over wall time. Below MIN_SPEED the machine could not
keep up, which costs the agent reaction time, so the run is not comparable with others.
"""
import json
import sys
from pathlib import Path

MIN_SPEED = 0.95      # measured 0.93 to 1.00 with two games at once, as low as 0.73 with four
ok = True
print(f"{'game':<22}{'status':<14}{'steps':>6}{'raw':>9}{'score':>8}{'speed':>7}  problems")
for log in sorted(Path(sys.argv[1]).glob("*.log")):
    game = log.stem
    try:
        e = json.loads((log.with_suffix("") / game / "episode.json").read_text())
    except (OSError, ValueError) as exc:
        print(f"{game:<22}no result: {exc}")
        ok = False
        continue
    render = e.get("render_stats") or {}
    problems = {k: v for k, v in {
        "agent_errors": e.get("agent_errors"), "action_errors": e.get("action_errors"),
        "first_action_error": e.get("first_action_error"), "dropped": e.get("dropped"),
        "observer_failures": render.get("observer_failures"), "reader_lost": render.get("reader_lost"),
        "relaunches": render.get("relaunch_reasons")}.items() if v}
    speed = render.get("speed") or 0
    fmt = lambda v, n: "none" if v is None else f"{v:.{n}f}"
    print(f"{game:<22}{e['status']:<14}{e['steps']:>6}{fmt(e.get('raw_best'), 0):>9}"
          f"{fmt(e.get('score'), 4):>8}{speed:>7.2f}  {problems or '-'}")
    ok = ok and e["status"] == "ok" and speed >= MIN_SPEED
sys.exit(0 if ok else 1)
