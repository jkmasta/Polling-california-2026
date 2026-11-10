# Polling California 2026: How Accurate Were the Polls?

Jason Kamau · PS 101 (The 2026 Midterm Elections), Caltech, Fall 2026 · Prof. R. Michael Alvarez

This project measures how close public pre-election polls came to the official results for California's November 3, 2026 governor race and statewide propositions, using the error method from AAPOR's evaluation of the 2024 polls.

## Folders

| Folder | Contents |
|---|---|
| `data/raw/` | Saved copies of poll releases, source pages and results downloads |
| `data/clean/` | `polls.csv` (source of truth), the generated poll inventory spreadsheet, `results.csv` (after Nov. 3) |
| `scripts/` | `make_inventory_xlsx.py` rebuilds the spreadsheet from `polls.csv`; `make_notebook.py` writes the analysis notebook |
| `notebooks/` | `analysis.ipynb`: rebuilds every table and chart from the CSVs |
| `outputs/` | Tables and charts written by the notebook (regenerated on every run) |
| `ai_log/` | AI use log and session records, as the syllabus requires |
| `.claude/agents/` | Claude Code agents for this project (see below) |

## Claude Code agents

Open this folder in VS Code with the Claude Code extension (or run `claude` here). Project rules are in `CLAUDE.md`; every agent follows them.

| Agent | Use it to | Example request |
|---|---|---|
| `poll-finder` | Find and verify new polls, add them to `polls.csv` (until the Nov. 2 freeze) | "Use the poll-finder agent to check for new California polls" |
| `source-checker` | Re-check every number against its source | "Use the source-checker agent to audit polls.csv" |
| `results-collector` | Save official results snapshots after Nov. 3 | "Use the results-collector agent to save the latest results" |
| `analysis-builder` | Build and run the analysis notebook | "Use the analysis-builder agent to build the error analysis" |

You can also type `@` in Claude Code and pick an agent from the list.

## Sources

All sources are listed in [SOURCES.md](SOURCES.md).

## Key dates

| Date | Deliverable |
|---|---|
| Oct. 15, 2026 | Proposal deck |
| Nov. 2, 2026 | Poll file frozen (done: commit `e28817e`, 16 polls) |
| Nov. 12, 2026 | Progress report deck |
| Dec. 1, 2026 | Lightning presentation |
| Dec. 6, 2026 | Final report deck and this repository |
| Dec. 10, 2026 | Final briefing |

## Reproduce

```
pip install -r requirements.txt
cd notebooks && jupyter nbconvert --to notebook --execute --inplace analysis.ipynb
```
