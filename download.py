"""Download the Kaggle competition files into data/ (gitignored).

Needs a Kaggle login and the competition rules accepted on its Kaggle page.
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent
os.environ["KAGGLEHUB_CACHE"] = str(ROOT / "data")  # must be set before the import

import kagglehub  # noqa: E402

path = kagglehub.competition_download("generalist-gaming-agent")
print("Path to competition files:", path)
