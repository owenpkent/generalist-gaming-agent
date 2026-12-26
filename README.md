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

Checks: `python3 tests/test_controls.py`, `~/gga/venv/bin/python tests/test_body.py` and, for our own practice
games in [games/](games/), `node tests/test_games.mjs`.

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
