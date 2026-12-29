# generalist-gaming-agent

Working folder for the Kaggle competition
[Generalist Gaming Agent](https://www.kaggle.com/competitions/generalist-gaming-agent).

## Data

`data/generalist-gaming-agent/` is the competition download, unpacked. It is gitignored: do not commit it.

- Source: the Kaggle data page, downloaded by hand in the browser on 2026-12-24.
- Zip: 371.5 MB, sha256 `4389ccac9f11cadcd38c4a4cfd1fd742e86c602c0cd0381c607087a9e32301bb`.
- Unpacked: 725 files, 774.3 MB. All 62 game files match the organisers' `assets.sha256`
  (its paths are relative to `assets/`).
- Harness commit, from `dataset_provenance.json`: `5069720c6bd5b522081fedc2257be4952b14ae92`.

`download.py` is an alternative that needs a Kaggle API token. It has not been run.

## Where to start

- `submission/agent.py`: the organisers' template. Its docstring is the full agent contract.
- `games.json`: the four sample games, their controls and their reference scores.
- `gga/runner.py`: runs an agent locally. The dataset ships no score readers, so ours are in [readers/](readers/).

## Our agent

One body that starts and restarts any game ([gga_agent/body.py](gga_agent/body.py)), and swappable brains that
play it ([gga_agent/brains/](gga_agent/brains/)). Entry points are in [agents/](agents/), results in
[experiments/log.md](experiments/log.md), and what was decided and why in [DECISIONS.md](DECISIONS.md).

| Entry | Brain | State, 2026-12-28 |
|---|---|---|
| [agents/tryout.py](agents/tryout.py) | Presses the listed controls at random | the floor to beat |
| [agents/experimenter.py](agents/experimenter.py) | 1. Tests what each control does, then plays from that | built |
| [agents/skills.py](agents/skills.py) | 2. Skill library: aim, explore, repeat | the base (D21). On Kaggle, with no model: 0.041 on the public board, one run (D35) |
| [agents/thinker.py](agents/thinker.py) | 3. Thinker: the skill library, and a small vision model that reads the score for it | a first version (D28). In 10 minutes on each sample game it scored no differently from brain 2 (D32) |

Brain 4 (Watchers) has a first stage, [agents/watchers.py](agents/watchers.py): the skill library with the rest of what a
mouse can do (D36). A second stage has a local model read the controls
text for keys that the first reading misses, and nothing else is done on the model's word (D38): reviewed from the files
and tried in single runs only, not compared with brain 2. The comparison is written, with its rule and prediction, and
not run ([log](experiments/log.md)). What each brain is for is in [PLAN.md](PLAN.md).

Checks: one for each kind of change, listed in [AGENTS.md](AGENTS.md). They run one at a time.

## Running games locally

The organisers' runner is Linux-only, so it runs on Linux, or in WSL Ubuntu on Windows, with a hidden browser. Setup needs no
sudo and keeps the runner, browser and libraries in `~/gga`. On Linux with uv installed, skip step 1.

1. Once, from Git Bash in this folder, fetch the Linux build of uv:
   `uv pip install --target tools/uv-linux --python-platform x86_64-manylinux_2_28 --python-version 3.13 --only-binary :all: uv`
2. Once, inside WSL: `bash scripts/wsl_setup.sh`
3. Per run, inside WSL: `bash scripts/run_local.sh AGENT.py RUN_NAME MINUTES [GAME ...]`, for example
   `bash scripts/run_local.sh agents/probe.py try1 1`. With no game named it plays all four.
   `FRAMES=1` also saves what the agent saw.

Results go to `runs/RUN_NAME/` (gitignored), with a summary table at the end.

**Two games at a time** is the default (`JOBS=2`). Rendering is done on the CPU. In pairs the games ran at
0.93 to 1.00 of real time (Cavebots once lost 3 s partway through); with all four at once Blarglike fell to
0.73. Alone, Cavebots ran at 1.00. Use `JOBS=1` when a score will be compared with another; the summary
exits with an error below 0.95. Blarglike also stalls for about a second when it starts or changes floor,
so very short runs understate its speed.

On the 5090 machine a game needs 8 cores to reach full speed (D22), one game at a time:
`JOBS=1 LP_NUM_THREADS=8 nice -n 5 taskset -c 0-7 bash scripts/run_local.sh ...`

## Brain 3 and its model

Brain 3 asks a local vision model (`qwen3.5:4b`, through Ollama) for the score every 2 seconds, beside the play.
With no model server it plays as brain 2 does. For local games the server runs inside WSL, beside the games
(D29), and needs no sudo:

1. Once: `bash scripts/model_server.sh install` (about 5 GB to fetch, into `~/ollama`).
2. Per session: `bash scripts/model_server.sh start`, then
   `GGA_MODEL_HOST=http://127.0.0.1:11435 bash scripts/run_local.sh agents/thinker.py RUN_NAME MINUTES`.
3. Afterwards: `bash scripts/model_server.sh stop`, which gives the graphics card back.

## What the small model can see

Two tests on saved pictures, each with its prediction and its rule written before the run
([log](experiments/log.md)). They test the model, and rank no brain.

| Test | Pictures | Result, 2026-12-27 |
|---|---|---|
| Reading ([scripts/read_test.py](scripts/read_test.py)): the score, and play or menu | 95 frames of the sample games, marked against our readers | It reads the score at 640 pixels in the two games that could be marked. In Off Line it takes play for a menu, so brain 3 uses only the number (D28) |
| Pointing ([scripts/point_test.py](scripts/point_test.py)): the player's own thing, and a thing to go for | 200 pictures recorded from our own games, where the scripted players know the true places | It finds its own thing roughly and not a target: at best 16 of 40, where the bar was 32. Brain 3 does not point (D30) |

## Local scores

[readers/](readers/) reads each game's own score variable and applies the reference in `games.json`.
Checked 2026-12-24 against the number on screen, three moments per game: all nine matched.

| Game | Local score |
|---|---|
| Off Line | the number shown. That the 781 reference uses the same unit is an assumption |
| Asteroid Capitalist | the dollars shown |
| Blarglike | the score shown (floor x nutrients); checked only up to 2 |
| Cavebots | none yet: compiled WebAssembly |

These are estimates. The evaluation also applies game fixes and secret seeds that the download lacks.
[agents/probe.py](agents/probe.py) only exercises the games for these checks; it is not a real agent.

See [PLAN.md](PLAN.md) for the approach and dates.

## Licence

[MIT](LICENSE). The competition files are not included and keep their own terms.
