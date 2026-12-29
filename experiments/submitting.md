# Submitting to Kaggle

How a version goes from this repo to a score. The steps on Kaggle's pages were gone through once, on 2026-12-28,
with brain 2 (D35).

One submission a day, and a run that fails still uses it up. Pushing and submitting both need Owen's yes, each time.

## Before

1. **The code is committed,** and the working tree is clean: the notebook names the commit it came from.
2. **Make the notebook:** `python scripts/make_notebook.py skills` writes `runs/notebook/skills.ipynb`.
3. **Check it here,** as the table in [AGENTS.md](../AGENTS.md) says: `tests/test_notebook.py`, then
   `scripts/play_notebook.py`.
4. **Write in [log.md](log.md) what is expected,** before the score is known.

## On Kaggle

1. **The contest's page, Code, New Notebook.** A notebook started there has the contest's data attached, and is private.
   For a later version, open the notebook we already have ("GGA brain 2 skills") and press Edit.
2. **File, Import Notebook, the File tab:** choose `skills.ipynb`, then Import. It replaces the cells that were there.
3. **In the panel on the right, under Session options:**
   - Internet: off. A new notebook starts with it on, and the Submit button needs it off.
   - Accelerator: GPU RTX Pro 6000 (Claude's default, 2026-12-28, not yet put to Owen). The first submission
     went with None. By one participant's timing three of the four sample games run at about half speed on that
     machine, which is reckoned to have cost brain 2 little ([log](log.md), 2026-12-28). Scores from one machine
     can be compared, and a brain with a model needs this one. Saving a version on it is said to count against
     the week's GPU allowance. The others are GPU T4 x2 and TPU v5e-8, not timed by anyone we read.
   - Input, further up, lists the contest's data.
4. **Save Version, with "Save & Run All (Commit)".** Name the version after the commit. This run is not scored. With
   brain 2 it took 30 seconds.
5. **Read the version's Logs tab.** It must show `check passed`, and the server's line that it wrote the placeholder
   `submission.parquet`. A failure in the check stops the version, which is the point: in the scored run an error
   inside the agent only shows as a low score.
6. **The version's Output tab: click `submission.parquet` in the file list, then "Submit to Competition".** With
   another file selected, the dialog says it cannot find the output file. Add a description with the commit, then Submit.
7. **The contest's Submissions tab** shows the run and, later, the score. Kaggle runs the notebook again by itself and
   plays all 32 games into it. The contest's Data page says about 6 hours. The first one took between six and a half
   and eight and a quarter hours.

## After

- **Write the score in [log.md](log.md),** above what was expected, with the commit and the date.
- **One score says little.** The Data page says the same notebook submitted again typically moves by 0.001 to 0.01.
  Another team's repeats were further apart, 0.365 to 0.388 ([how we compare](README.md)).
- **A score is one average over 16 games.** It does not say which games went well.

## Not known yet

- How fast the games run on each machine, by our own measure, and on which machine the scored run is played.
  One participant timed them at about half speed with no accelerator and at full speed on GPU RTX Pro 6000, and
  says himself that the scoring machine is not visible ([log](log.md), 2026-12-28).
- Whether the scored run of 6 to 8 hours counts against the week's GPU allowance, and how many hours that allows.
- How a model is attached and served there (open in [DECISIONS.md](../DECISIONS.md)). Brain 2 needs none.
