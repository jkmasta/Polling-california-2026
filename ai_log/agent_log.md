# AI agent log

Required by the PS 101 syllabus: every use of generative AI is disclosed. One entry per agent run, newest last. Full chat sessions are saved separately in this folder.

## 2026-10-14 — Claude (chat session)
- **Asked:** choose a research topic, write the proposal and plan, build the proposal deck, compile sources, find polls.
- **Changed:** created README.md, SOURCES.md, the folder structure and the first poll inventory (7, then 8 polls).
- **Sources:** listed in SOURCES.md, sources 1–34.

## 2026-10-28 — Claude, three search agents run in parallel
- **Asked:** find October 2026 governor and proposition polls; fill blank fields in existing rows.
- **Agents:** governor-poll search, proposition-poll search, gap filler. Claude then re-opened the key pages to confirm the agents' numbers before adding them.
- **Changed:** added Emerson College (released Oct. 21) and SurveyUSA / ABC 10News (Sept. 15–20); added Berkeley IGS #2026-20 proposition results; filled PPIC September and July fields and NBC/Telemundo method details from the releases.
- **Not added (could not verify; pages blocked):** SurveyUSA Oct. 19–24; Citrin Center / Verasight Oct. 9–14 and Sept. 11–16. Listed in SOURCES.md.
- **Sources:** SOURCES.md, sources 35–40.

## 2026-10-28 — Claude
- **Asked:** set up Claude Code agents for the project.
- **Changed:** added CLAUDE.md (project rules), `.claude/agents/` (poll-finder, source-checker, results-collector, analysis-builder), `data/clean/polls.csv` (now the source of truth) and `scripts/make_inventory_xlsx.py`.

## 2026-11-01 — Claude, two poll-finder agents run in parallel (final pre-freeze check)
- **Asked:** find polls released since Oct. 28; retry three polls that were blocked earlier. Agents reported only; Claude re-opened every source page before changing data.
- **Changed:** added PPIC October (Oct. 16–22), Berkeley IGS #2026-22/#2026-23 (Oct. 19–25), SurveyUSA (Oct. 19–24, via Desert Sun), ActiVote (two releases); filled Emerson field dates and mode from Emerson's own release.
- **Not added:** Citrin Center / POLITICO October and McLaughlin / California Post (only partial details in a Forbes roundup); a NY Post/AOL lead turned out to be a December 2025 poll. Listed in SOURCES.md.
- **Sources:** SOURCES.md, sources 41–49.

## 2026-11-01 — Claude
- **Asked:** add the Citrin Center / POLITICO October poll from page text Jason pasted (POLITICO blocks automated access).
- **Changed:** added the Oct. 9–14 poll to polls.csv with method details; vote-share cells left blank because the report gives only a 20-point margin. Source 50.

## 2026-11-02 — Claude
- **Poll freeze recorded.** `data/clean/polls.csv` is frozen as of commit `e28817e` (16 polls). No polls may be added after Nov. 2, 2026 (CLAUDE.md analysis rules). A `polls-final` git tag could not be pushed from this session; Jason can add it from his computer with `git tag polls-final e28817e && git push origin polls-final`.

## 2026-11-09 — Claude
- **Found:** no results had been collected since the poll freeze; the election-night snapshot (Nov. 3) was never taken.
- **Changed:** created `data/clean/results.csv` with an interim snapshot of the AP count as shown on KQED's results pages (Nov. 8–9, about 77% of expected vote counted), and a raw record in `data/raw/results/`. The Secretary of State site and the Wayback Machine could not be opened from this session.
- **Still needed:** an official SoS snapshot, and election-night numbers (to be recovered from an archived copy of the SoS page or timestamped election-night reports).

## 2026-11-09 — Claude
- **Changed:** appended the official Secretary of State snapshot (as of Nov. 9, 2026, 5:14 p.m.; governor and all 14 propositions) to `data/clean/results.csv`, from screenshots Jason took of electionresults.sos.ca.gov. Screenshots saved in `data/raw/results/`. Percentages re-computed from the vote counts and match the site. The earlier AP/KQED rows stay in the file as an interim snapshot.

## 2026-11-09 — Claude
- **Election-night snapshot not recoverable.** Jason checked Internet Archive copies of electionresults.sos.ca.gov/returns/ballot-measures and the governor page from Nov. 4, 2026; both were blank (the site's bot protection, Incapsula, appears in the capture). The optional election-night vs. final-count comparison is dropped; instead, the count shift will be tracked from the Nov. 9 SoS snapshot forward.
