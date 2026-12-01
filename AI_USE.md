# AI Use

This file describes how we used AI tools in this project, as required for the Quarter 1 report. Instead of listing every prompt word for word, we group our prompts into categories. Each category describes what we asked for, what the AI produced, and how we checked it. The last section explains how AI-written code was tested.

**Tools used**

- **Claude (claude.ai chat):** used for analysis code, explanations of code, and writing and editing the report and README.
- **Claude Code (command-line coding assistant):** used at the end of the project to check that the repository reproduces our results and to prepare the repository for submission.

**Work done without AI:** choosing the research question, scraping the raw data from [TFRRS](https://www.tfrrs.org/) with [parse.bot](https://parse.bot/), the data-cleaning notebooks (`notebooks/data_scraping/big_west_scraping.ipynb` and `athete_profiles.ipynb`), including the hand-verified list of bad marks

---

## 1. Building the analysis notebook

**What we asked:**
- Build the season-best model described in our paper. Rank each athlete's best outdoor mark from best to worst in every event, give the top 8 championship points, and add up points by team. We also asked for the EDA and for the model's results to be reported.
- Put the analysis in a Jupyter notebook instead of separate Python scripts.
- Write the data-cleaning steps directly into the notebook, following our model script without importing it, so that the notebook runs on its own.

**What the AI produced:** `notebooks/season_best_replication.ipynb`, with sections for cleaning, EDA, the model, evaluation (team-total error, Spearman correlation, winner accuracy, scorer precision and recall, place accuracy, and a last-year baseline), robustness checks, and a written summary of the findings. It also produced the figures in `notebooks/figures/` and the tables in `notebooks/out/`.

**What we checked:** that the notebook runs from top to bottom without errors, and that the numbers stayed the same each time the code was restructured. The AI also pointed out a problem in our original model script: its "everyone" field included schools that did not compete in that year's championship (UC San Diego before 2025, CSU Bakersfield in 2019). The notebook limits each season's field to schools that actually competed.

## 2. Labeling meets as indoor or outdoor

**What we asked:**
- Find a way to separate indoor and outdoor marks without using the weather columns in the data.
- Label every meet in the regular-season data as indoor or outdoor.
- Keep the labels in one place instead of both a dictionary in the notebook and a CSV file.

**What the AI produced:** first, a rule-based labeling: "Indoor" in the meet name, an indoor-only event such as the 60 m, or a December–January date. It then built a full list of all 437 meets (121 indoor, 316 outdoor), saved as `data/processed/meet_venues.csv`. Each meet was labeled from its name, date and events, and the 10 meets whose labels were changed by hand have a reason in the `note` column. We could not scrape venue type from TFRRS, so this file was created by AI.

**What we checked:** the AI compared its labels with the weather columns in a one-time check outside the notebook. The 10 meets where the two disagreed were reviewed individually, and one remains uncertain (noted in the CSV). The model's results were identical with either labeling method. The notebook stops with an error if any meet is missing from the CSV, so new meets cannot be labeled silently.

## 3. Understanding and debugging code

**What we asked:** explanations of specific lines and variables in the notebook, for example what a column was used for in a filter, what the variable `sb_p` means (a season best on the log performance scale), and how to fix a pandas error (calling `.unique()` on a two-column DataFrame instead of using `.drop_duplicates()`).

**What the AI produced:** plain-language explanations with small examples, and corrected code that we then ran ourselves.

## 4. Writing and editing the report

**What we asked:**
- **Framing the paper:** how to write the abstract so that it connects replicating the season-best method to the recruiting problem, and how to end it with a short summary of our findings.
- **Rephrasing for clarity:** making paragraphs in the introduction, motivation, related work, EDA, results and limitations easier to read, including explaining track and field to readers who are new to the sport.
- **Related work:** restructuring our summaries of prior studies (Liu; Dabbs; Henson) so that they support a replication study, and explaining terms such as what it means to "fit" a model.
- **Results and conclusion:** stating which field (entrants or everyone) a result came from, and writing a conclusion with natural transitions and a clear takeaway on how to improve the model.
- **Limitations:** describing data gaps, such as missing championship entry lists and athletes with no regular-season mark in their event.
- **README:** listing the repository's file paths, summarizing the major findings, and describing the purpose of each file.

**What the AI produced:** suggested rewrites in LaTeX, each with a short explanation of what changed, and a draft conclusion section.

**What we checked:** we reviewed each suggestion before adding it to the report. The AI also flagged claims for us to verify ourselves, for example that MeetScorer scores performance lists the same way our replication does.

## 5. LaTeX formatting and structure

**What we asked:** how to move the data-cleaning details and a data overview table into an appendix while keeping cross-references working, how to label sections, tables and appendix items, and when to use `\citet` instead of `\citep`.

**What the AI produced:** the `\label`/`\ref` changes, the table placement settings, and suggestions on what to keep in the main text and what to move to the appendix.

## 6. Checking claims and citations

**What we asked:** whether specific sentences were accurate or overclaimed. The AI pointed out:
- that calling MeetScorer "the only research" was an overclaim, and that it is a commercial tool, not research
- that a citation's author and year did not match the paper we were summarizing
- that the conclusion referred to a model (Liu's random sampling model) that the introduction had not yet introduced

We fixed these in the report.

## 7. Reproducibility and repository setup (Claude Code)

**What we asked:** to check whether the project is reproducible and to fix any problems, to add a requirements file, to add a single command that reproduces the results, to resolve a Git push conflict, and to write this file and the contribution statement.

**What the AI produced:**
- a fix for a wrong output path in `athete_profiles.ipynb`
- `requirements.txt`
- `run.py`
- updates to the replication and data-source sections of the README
- removal of stray system files from Git
- this file

---

## How the AI-written code was tested

1. **Running the notebook from start to finish.** After every change, the notebook was run from the first cell to the last without errors.
2. **Comparing results across versions.** Whenever the code was restructured (scripts to notebook, cleaning written into the notebook, weather-based to list-based indoor/outdoor labels), we checked that the key results did not change. For example, the average team-total error stayed at 10.3 points for the entrants field and 11.4 for the everyone field.
3. **Checks built into the notebook** (section 1.6 and the evaluation):
   - no rows are dropped because of unreadable dates
   - every event name maps to an event code
   - each athlete appears at most once per event per championship
   - the share of championship athletes found in the regular-season data is reported
   - each gender has 21 events
   - every meet has an indoor/outdoor label
   - predicted and actual totals for each championship are close to the roughly 819 points available (21 events × 39 points)
4. **Robustness checks:** the model was rerun using only wind-legal marks and again with indoor marks included. Team-total error changed by less than half a point.
5. **Full reproduction from raw data:** Claude Code cloned the repository into a clean folder and ran `python run.py --all`, which rebuilds the processed data from `data/raw/` and reruns the analysis. Every output table in `notebooks/out/` was byte-for-byte identical to the committed version, and the figures had the same content.
