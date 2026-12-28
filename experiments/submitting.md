# Submitting to Kaggle

How a version goes from this repo to a score. Written 2026-12-28, before the first submission: **the steps on
Kaggle's pages are not yet confirmed there,** and button names may differ. They are corrected here as the first
submission goes through.

One submission a day (rules, [plan](../PLAN.md)). Pushing and submitting both need Owen's yes, each time.

## Before

1. **The code is committed,** and the working tree is clean: the notebook names the commit it came from.
2. **Make the notebook:** `python scripts/make_notebook.py skills` writes `runs/notebook/skills.ipynb`.
3. **Check it here,** as the table in [AGENTS.md](../AGENTS.md) says: `tests/test_notebook.py`, then
   `scripts/play_notebook.py`.
4. **Write in [log.md](log.md) what is expected,** before the score is known.

## On Kaggle

1. **Open the contest's page, then Code, then New Notebook.** A notebook started there has the contest's data attached.
2. **File, Import Notebook:** upload `skills.ipynb`. It replaces the empty notebook.
3. **Check the panel on the right.**
   - Input: the contest's data is listed. The first code cell stops with "attach the contest's data" if not.
   - Internet: off. The rules ask for it.
   - Accelerator: none for a brain without a model.
4. **Save Version, then "Save & Run All (Commit)".** This run is not scored. It takes a few minutes:
   - The check cell plays two made-up games and prints `check passed`. A failure here stops the version, which is
     the point: on Kaggle an error inside the agent only shows as a bad score.
   - The last cell writes the placeholder file `submission.parquet`. Without it Kaggle offers no Submit button.
5. **Open the saved version and press "Submit to Competition".** Kaggle now runs the notebook again by itself and
   plays all 32 games into it. With 10 minutes a game that is more than 5 hours. The limit is 9.
6. **Read the score** on the contest's Submissions page.

## After

- **Write the score in [log.md](log.md),** above what was expected, with the commit and the date.
- **One score says little.** Repeats of one notebook by another team scored 0.365 to 0.388
  ([how we compare](README.md)). Two versions within 0.02 are not told apart by one submission each.
- **A score is one average over 16 games.** It does not say which games went well.

## Not known yet

- Whether Kaggle's own machine has every package the agent needs. Here the notebook ran against the contest's
  server class and gateway (D31), not on Kaggle.
- How a model is attached and served there (open in [DECISIONS.md](../DECISIONS.md)). Brain 2 needs none.
