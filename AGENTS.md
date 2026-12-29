# Working on the gaming agent

An agent for the Kaggle Generalist Gaming Agent contest, and first of all a project to show (D5). Read
[DECISIONS.md](DECISIONS.md) before changing how something works: what looks odd is probably a recorded decision,
cited by number (D1, D2, ...). The plan and dates are in [PLAN.md](PLAN.md).

## Layout

Update this section when the layout changes.

- `gga_agent/body.py`: starts a game, notices when it has stopped, starts it again (D6, D14). Its thresholds are
  the constants at the top of the file, never literals in the code.
- `gga_agent/controls.py`: turns a game's controls text into keys. The only place that reads that text. `parse` is
  brain 2's reading and does not change; `learned` puts a model's reading of the same text beside it, for brain 4, and
  takes nothing away (D38).
- `gga_agent/sight.py`: small pictures, moving things, and what moved along with a key. Used by the skills.
- `gga_agent/brains/`: one file per brain, all with the methods of `Brain` in `__init__.py`.
- `agents/`: small entry files for the runner, one per brain, plus `probe.py` and `nothing.py` for checking the set-up.
- `readers/`: our score readers for the sample games and for our own, and `pause.py`, a stand-in for the organisers'
  pause policy. Local runs only, never part of a submission.
- `games/`: our own practice games. `kit.js` holds menus, endings, input, look and score; each HTML file holds one game.
- `scripts/`: `wsl_setup.sh` sets up the runner in `~/gga` (once), `run_local.sh` plays games, `summarize.py` prints
  the table, `add_our_games.py` puts `games/` into the
  runner and `add_pack_games.py` the practice pack, when it is in `data/gga-practice-pack` (D37), into the
  runner (called by the others), `play_ours.sh` runs `scripted_play.py`, which plays our own games with sight of their
  inner state, for reference scores (D10, D18). `time_model.py` times a local vision model on saved frames, and
  `read_test.py` marks what it reads on them against our readers' log (D25). `brief_test.py` marks how it
  reads controls texts for the keys, with no picture: it sends brain 4's own question (D38). Its own texts are made up or
  taken from the pack; `--texts` marks texts the reading was not built with (`experiments/briefs_fresh.json`) against a bar. `point_test.py` marks where it points,
  on pictures recorded from our own games (`play_ours.sh GAME MINUTES --record DIR`, with `--rest N` for a player
  that pauses between moves). `model_server.sh` installs, starts and stops the model server that brain 3 asks,
  inside WSL (D29). `compare.sh` plays two brains side by side on the same seeds, and `compare_table.py` prints the
  result (`--games` for games whose values cannot be averaged, as in the pack). `compare_games.sh` plays a whole
  comparison of that kind with nothing done by hand: the fresh texts, every pair, the pairs to play again, the table. `make_notebook.py` writes the Kaggle notebook and `play_notebook.py` plays a game into it through the
  contest's gateway, on this machine (D31). Neither submits anything.
- `tests/`: one check per row of the table below. `made_up.py` holds the made-up games that the brain tests play.
- `experiments/`: `README.md` (how we compare), `log.md` (what happened), `games.md` (our own games),
  `submitting.md` (how a version gets to Kaggle).
- `data/`, `runs/` and the papers in `references/` are gitignored.

## Rules that must not break

- **The agent never learns which game it is playing.** No game names, ids or per-game rules in `gga_agent/` (D6).
- **The agent sees only what a player sees.** Nothing in `gga_agent/` may read a score, a reader or a game's state.
- **Our own games never rank versions** (D11). Nor does the building half of the practice pack, and its comparison
  half is played only in a comparison (D37, the split is in `experiments/log.md`).
- **Write the prediction and the rule for deciding in `experiments/log.md` before a comparison starts.** Never edit
  them afterwards; add the result above them.
- **A comparison uses new seeds,** not the ones used while building.
- **While a batch runs, do not touch `agents/`, `gga_agent/`, `readers/`, `scripts/run_local.sh` or `~/gga`.** Each game
  loads them fresh, so an edit changes half of the comparison.
- **This repo is public.** No contest files, no personal details, nothing from private projects.

## Checks

Run one at a time, and only the one that covers the change until the end.

| Changed | Run |
|---|---|
| `controls.py` | `python3 tests/test_controls.py`. If the question `BRIEF` changed: `python3 scripts/brief_test.py` with the model server |
| `body.py`, a brain | `~/gga/venv/bin/python tests/test_body.py`, then 2 minutes on all four sample games |
| `sight.py`, `skills.py` | `~/gga/venv/bin/python tests/test_skills.py`, then the line above |
| `brains/thinker.py` | `~/gga/venv/bin/python tests/test_thinker.py` (about 100 s), then 2 minutes on all four sample games with `scripts/model_server.sh start` and `GGA_MODEL_HOST=http://127.0.0.1:11435` |
| `brains/watchers.py` | `~/gga/venv/bin/python tests/test_watchers.py` (about 20 s), then 2 minutes on all four sample games with `scripts/model_server.sh start` and `GGA_MODEL_HOST=http://127.0.0.1:11435`. Look for `heard` in a game's `steps.jsonl`: with no model answering (`GGA_STYLE_MODEL`, default `qwen3.5:27b`, must be on the server) brain 4 plays its first stage and says nothing |
| `games/` | `node tests/test_games.mjs` |
| `scripts/read_test.py` | `python3 tests/test_read_test.py` |
| `scripts/point_test.py` | `python3 tests/test_point_test.py` |
| `scripts/compare_table.py` | `python3 tests/test_compare_table.py` |
| `scripts/brief_test.py` | `python3 tests/test_brief_test.py` |
| `scripts/compare_games.sh` | `python3 tests/test_compare_games.py`, inside WSL (a few seconds, no game and no model) |
| `scripts/make_notebook.py`, or anything in `gga_agent/` before a submission | `~/gga/venv_server/bin/python tests/test_notebook.py` (its first lines say how to make that environment), then `scripts/play_notebook.py` as its first lines say |
| Documents only | check that local links open; no test run |

- **Keep the machine responsive:** heavy runs have frozen it. One game at a time, half the cores: `JOBS=1 LP_NUM_THREADS=4 nice -n 5 taskset -c 0-3 bash scripts/run_local.sh ...`
- Runs on the 5090 machine only in a time window Owen has given. There a game needs 8 cores to reach full speed
  (D22): `LP_NUM_THREADS=8 ... taskset -c 0-7`, still one game at a time.

## Before calling a change ready

Tests check the code as it runs. These check what tests miss.

- **Look at the run, not only the score.** Count the time spent in menus, at game over and in play. The first
  comparison was won by a brain that wasted 79% of its decisions in one game (D9).
- **Every threshold, tripped.** For each new limit: what happens when it fires wrongly, what that costs, and which
  test shows it.
- **An unfamiliar game.** What does the change do in a turn-based game, a mouse-only game, and one whose menu moves?
- **Many games in a row.** One agent plays all 32, so what does it carry over from the last game, on purpose or not?
- **A review the author did not do,** from the files alone, before a result is relied on.

## Documents and commits

- When behaviour changes, update DECISIONS.md, the plan and the log in the same change. A choice made by default is
  still a decision: record it, and mark who made it.
- Record measured results, with the number of runs. Say what was not tested.
- Test a new check by planting a mistake it should catch.
- Search with `rg`. No em dashes. No AI authorship lines or session links in commits, pull requests or documents.
- Pushing needs Owen's yes, each time.
