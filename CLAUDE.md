# Polling California 2026: project rules for Claude

Jason Kamau's PS 101 (The 2026 Midterm Elections, Caltech, Fall 2026, Prof. R. Michael Alvarez) research project. It measures how close public polls came to the official results for California's Nov. 3, 2026 governor race (Xavier Becerra, D, vs. Steve Hilton, R) and statewide propositions, especially Props 39–42.

## Files

| Path | What it is |
|---|---|
| `data/clean/polls.csv` | **Source of truth** for poll data. One row per poll. |
| `data/clean/Polling_California_2026_Poll_Inventory.xlsx` | Generated from `polls.csv`. Never edit by hand; run `python scripts/make_inventory_xlsx.py`. |
| `data/clean/results.csv` | Official results snapshots (created after Nov. 3). |
| `data/raw/` | Saved copies of source pages and results downloads. |
| `notebooks/analysis.ipynb` | The analysis; must rebuild every number from the CSVs. |
| `SOURCES.md` | Every source, numbered, with what it supports. Plus the poll inventory table. |
| `ai_log/agent_log.md` | Log of every AI agent run (required by the syllabus). |

## Data rules (non-negotiable)

1. **Verified only.** A poll's numbers count only if read on the pollster's own release, or in a named news outlet's report of that poll. Open the page; search snippets are not enough.
2. **No aggregators as sources.** 270toWin, RealClearPolitics, Wikipedia tables, uspollingdata and similar sites may be used only to discover that a poll exists. Then find the original release or a news report.
3. **Never estimate or fill in a number.** If a field is not stated, leave the CSV cell blank and say so in `notes`.
4. **When sources disagree, the pollster's release wins.** Record the disagreement in `notes` and in SOURCES.md's quality notes.
5. **Label your own framing.** Anything that is general knowledge or interpretation, not from a source, must be labeled as such.
6. **Polls that can't be verified yet** go in SOURCES.md under "Polls known to exist but not yet verified," with the URL to check, never in `polls.csv`.

## Analysis rules (fixed in advance; do not change after seeing results)

- **Poll freeze:** no poll may be added to `polls.csv` after Nov. 2, 2026. If asked to add one later, refuse and point to this rule unless Jason explicitly overrides it.
- **Window:** polls released Aug. 1 – Nov. 2, 2026. Earlier polls stay in the file but are flagged as outside the main window.
- **Likely voters** when a pollster reports both likely and registered voters.
- **Question wording:** use the version closest to the official ballot label.
- **Margin:** two-party margin = 100 × (Yes − No) / (Yes + No), undecideds dropped; Becerra in place of Yes for governor.
- **Errors:** signed error = poll margin − actual margin (positive = poll overstated Yes / Becerra); absolute error = |signed error|. Method from AAPOR's 2024 evaluation as presented in the Oct. 6, 2026 lecture.
- **Results** are reported "as of" a stated timestamp until certified.

## Working conventions

- After changing `polls.csv`, run `python scripts/make_inventory_xlsx.py` and update the poll inventory table in SOURCES.md.
- Every new source gets the next number in SOURCES.md, with its URL and exactly what it supports.
- Append one entry to `ai_log/agent_log.md` per agent run: date, agent, what it was asked, what it changed, sources opened.
- Commit messages say what data changed and from which source.
