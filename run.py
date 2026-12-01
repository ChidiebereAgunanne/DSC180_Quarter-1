"""Reproduce the project's results by running the notebooks from start to finish.

Usage:
    python run.py          # run the main analysis on the committed processed data
    python run.py --all    # rebuild the processed data from data/raw first, then run the analysis

Each notebook runs inside its own folder (its paths are relative to it) and is
saved with its outputs. Results are written to notebooks/out/ and notebooks/figures/.
"""
import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

DATA_NOTEBOOKS = [
    "notebooks/data_scraping/big_west_scraping.ipynb",  # -> bigwest_2019_2026_results.csv
    "notebooks/data_scraping/athete_profiles.ipynb",    # -> regular_season.csv
]
ANALYSIS_NOTEBOOKS = [
    "notebooks/season_best_replication.ipynb",          # -> notebooks/out/, notebooks/figures/
]


def run_notebook(rel_path):
    nb = ROOT / rel_path
    print(f"Running {rel_path} ...", flush=True)
    subprocess.run(
        [sys.executable, "-m", "jupyter", "nbconvert", "--to", "notebook",
         "--execute", "--inplace", nb.name],
        cwd=nb.parent,
        check=True,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--all", action="store_true",
                        help="rebuild the processed data from data/raw before running the analysis")
    args = parser.parse_args()

    notebooks = (DATA_NOTEBOOKS if args.all else []) + ANALYSIS_NOTEBOOKS
    for nb in notebooks:
        run_notebook(nb)
    print("Done. Results are in notebooks/out/ and notebooks/figures/.")


if __name__ == "__main__":
    main()
