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
- `gga/runner.py`: runs an agent locally. Local runs are unscored: the dataset ships no score readers.

## Running games locally

The organisers' runner is Linux-only, so it runs in WSL Ubuntu with a hidden browser. Setup needs no
sudo and keeps the runner, browser and libraries in `~/gga` inside WSL.

1. Once, from Git Bash in this folder, fetch the Linux build of uv:
   `uv pip install --target tools/uv-linux --python-platform x86_64-manylinux_2_28 --python-version 3.13 --only-binary :all: uv`
2. Once, inside WSL: `bash scripts/wsl_setup.sh`
3. Per run, inside WSL:
   `bash scripts/run_local.sh data/generalist-gaming-agent/submission/agent.py smoke --game off_line --minutes 1`

Results go to `runs/<name>/` (gitignored). Checked 2026-12-24: the template agent played Off Line for
one minute at full speed, 299 decisions, none refused or dropped. The other three games are not yet tried.

See [PLAN.md](PLAN.md) for the approach and dates.

## Licence

[MIT](LICENSE). The competition files are not included and keep their own terms.
