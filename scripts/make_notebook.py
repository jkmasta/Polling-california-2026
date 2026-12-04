"""Writes notebooks/analysis.ipynb for the Polling California 2026 project."""
import sys
import nbformat as nbf

out = sys.argv[1]
nb = nbf.v4.new_notebook()
cells = []
md = lambda s: cells.append(nbf.v4.new_markdown_cell(s))
code = lambda s: cells.append(nbf.v4.new_code_cell(s))

md("""# Polling California 2026: poll accuracy analysis

How accurate were 2026 pre-election polls of California's governor race and statewide propositions (Props 39–42), and did they lean toward one side?

**Method** (fixed in advance; see `CLAUDE.md`): AAPOR's 2024 evaluation as presented in PS 101, Oct. 6, 2026.
- Two-party margin = 100 × (Yes − No) / (Yes + No), undecideds dropped; Becerra in place of Yes for governor.
- Signed error = poll margin − actual margin (positive = poll overstated Yes / Becerra). Absolute error = |signed error|.
- Main window: polls released Aug. 1 – Nov. 2, 2026. Likely voters preferred.
- Results are the latest official Secretary of State snapshot and are **not final** until certification (Dec. 11, 2026).

Run top to bottom; every number below comes from `data/clean/polls.csv` and `data/clean/results.csv`.""")

code("""from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path.cwd().parent if Path.cwd().name == "notebooks" else Path.cwd()
DATA = ROOT / "data" / "clean"
OUT = ROOT / "outputs"
(OUT / "figures").mkdir(parents=True, exist_ok=True)

ELECTION_DAY = pd.Timestamp("2026-11-03")
WINDOW_START, WINDOW_END = pd.Timestamp("2026-08-01"), pd.Timestamp("2026-11-02")
CONTESTS = {  # contest name -> (poll column for Yes/Becerra, poll column for No/Hilton, result choice Yes, result choice No)
    "Governor": ("becerra", "hilton", "Becerra", "Hilton"),
    "Prop 39": ("prop39_yes", "prop39_no", "Yes", "No"),
    "Prop 40": ("prop40_yes", "prop40_no", "Yes", "No"),
    "Prop 41": ("prop41_yes", "prop41_no", "Yes", "No"),
    "Prop 42": ("prop42_yes", "prop42_no", "Yes", "No"),
}
pd.set_option("display.width", 160)""")

md("## 1. Load the data")
code("""polls = pd.read_csv(DATA / "polls.csv", dtype=str)
num_cols = ["sample_size", "moe"] + [c for pair in CONTESTS.values() for c in pair[:2]]
for c in num_cols:
    polls[c] = pd.to_numeric(polls[c], errors="coerce")
for c in ["field_start", "field_end", "release_date"]:
    polls[c] = pd.to_datetime(polls[c], errors="coerce")
polls["poll_id"] = [f"P{i+1:02d}" for i in range(len(polls))]

results = pd.read_csv(DATA / "results.csv")
results["is_sos"] = results["source_url"].str.startswith("https://electionresults.sos.ca.gov")
results["snapshot_ts"] = pd.to_datetime(results["snapshot_time"].str.slice(0, 22), errors="coerce", utc=True)
sos = results[results["is_sos"]]
# Latest official snapshot for EACH contest (some snapshots cover only the governor race).
latest_ts = sos.groupby("contest")["snapshot_ts"].transform("max")
snap = sos[sos["snapshot_ts"] == latest_ts]
SNAPSHOT_LABEL = snap["snapshot_time"].min()   # oldest snapshot in use, for labels
_t = pd.Timestamp(SNAPSHOT_LABEL[:16])
SNAPSHOT_PRETTY = f"{_t:%b.} {_t.day}, {_t.year}, {_t.hour % 12 or 12}:{_t:%M} {'p.m.' if _t.hour >= 12 else 'a.m.'} PT"
print(f"{len(polls)} polls loaded")
print("Results: latest official Secretary of State snapshot for each contest")
display(snap[snap["contest"].isin(list(CONTESTS))].drop_duplicates("contest")[["contest", "snapshot_time", "precincts_or_ballots_reported"]])""")

md("## 2. Actual two-party margins (as of the snapshot)")
code("""actual = {}
for contest, (_, _, yes_choice, no_choice) in CONTESTS.items():
    rows = snap[snap["contest"] == contest].set_index("choice")["votes"]
    y, n = rows[yes_choice], rows[no_choice]
    actual[contest] = {"yes_votes": y, "no_votes": n, "yes_share": 100 * y / (y + n), "margin": 100 * (y - n) / (y + n)}
actual = pd.DataFrame(actual).T.astype(float)   # full precision is used for all calculations
actual.round(1)""")

md("## 3. Poll errors\n\nOne row per poll × contest. Polls with no vote shares for a contest (e.g. the Citrin Center / POLITICO October poll, which reported only a margin) are left out of that contest.")
code("""def poll_date(r):
    # Date used for timing: end of fieldwork; release date if field dates are missing.
    return r["field_end"] if pd.notna(r["field_end"]) else r["release_date"]

def window_date(r):
    # Date used for the Aug. 1 - Nov. 2 window: release date; end of fieldwork if release date is missing.
    return r["release_date"] if pd.notna(r["release_date"]) else r["field_end"]

SPONSORED = ["Hilton campaign", "Manhattan Institute"]
rows = []
for _, r in polls.iterrows():
    for contest, (ycol, ncol, _, _) in CONTESTS.items():
        y, n = r[ycol], r[ncol]
        if pd.isna(y) or pd.isna(n):
            continue
        poll_margin = 100 * (y - n) / (y + n)
        signed = poll_margin - actual.loc[contest, "margin"]
        rows.append({
            "poll_id": r["poll_id"], "pollster": r["pollster"], "contest": contest,
            "organization": "Berkeley IGS" if "Berkeley IGS" in r["pollster"] else "PPIC" if "PPIC" in r["pollster"] else r["pollster"],
            "type": "Governor" if contest == "Governor" else "Proposition",
            "date": poll_date(r), "in_window": WINDOW_START <= window_date(r) <= WINDOW_END,
            "days_before": (ELECTION_DAY - poll_date(r)).days,
            "population": "Likely voters" if str(r["population"]).startswith("Likely") or "likely to vote" in str(r["population"]) else "Registered voters",
            "sponsored": any(s in r["pollster"] for s in SPONSORED),
            "status": r["status"], "moe": r["moe"],
            "poll_yes": y, "poll_no": n,
            "poll_margin": round(poll_margin, 1),
            "actual_margin": round(actual.loc[contest, "margin"], 1),
            "signed_error": round(signed, 1), "abs_error": round(abs(signed), 1),
        })
err = pd.DataFrame(rows)
err["moe_on_lead"] = 2 * err["moe"]
err["outside_moe"] = np.where(err["moe"].isna(), np.nan, err["abs_error"] > err["moe_on_lead"])  # unknown when no MOE was published
err.to_csv(OUT / "poll_errors.csv", index=False)
print(f"{len(err)} poll-contest comparisons; {err['in_window'].sum()} in the main window")
err.sort_values(["contest", "date"])[["pollster", "contest", "date", "poll_margin", "actual_margin", "signed_error", "abs_error", "moe_on_lead", "outside_moe", "in_window"]]""")

md("## 4. Summary: main window (Aug. 1 – Nov. 2)")
code("""main = err[err["in_window"]]
def summarize(df, by):
    g = df.groupby(by)
    return pd.DataFrame({
        "n": g.size(),
        "mean_signed_error": g["signed_error"].mean().round(1),
        "mean_abs_error": g["abs_error"].mean().round(1),
        "share_outside_moe_pct": (g["outside_moe"].mean() * 100).round(0),  # among polls that published an MOE
    })
by_type = summarize(main, "type")
by_contest = summarize(main, "contest")
by_type.to_csv(OUT / "summary_by_type.csv"); by_contest.to_csv(OUT / "summary_by_contest.csv")
print("By contest type"); display(by_type)
print("By contest"); display(by_contest)""")

md("### Final polls only (fielded in the last month, Oct. 3 – Nov. 2)\n\nThe fairest test of a poll is its closest-to-election reading.")
code("""late = main[main["days_before"] <= 31]
late_summary = summarize(late, "contest")
late_summary.to_csv(OUT / "summary_final_month.csv")
late_summary""")

md("## 5. By pollster, population and sponsorship")
code("""by_pollster = summarize(main, "organization").sort_values("mean_abs_error")
by_pop = summarize(main, "population")
by_sponsor = summarize(main.assign(sponsor=np.where(main["sponsored"], "Sponsored (campaign / think tank)", "Nonpartisan")), "sponsor")
for name, t in [("by_pollster", by_pollster), ("by_population", by_pop), ("by_sponsorship", by_sponsor)]:
    t.to_csv(OUT / f"summary_{name}.csv")
display(by_pollster); display(by_pop); display(by_sponsor)""")

md("## 6. Did error shrink closer to Election Day?")
code("""prop = main[main["type"] == "Proposition"]
r_all = np.corrcoef(main["days_before"], main["abs_error"])[0, 1]
r_prop = np.corrcoef(prop["days_before"], prop["abs_error"])[0, 1]
print(f"Correlation of absolute error with days before election: all contests r = {r_all:.2f}; propositions r = {r_prop:.2f}")
print("(Positive r means polls taken earlier missed by more.)")""")

md("## 7. Competing measures: did polls rank Props 40, 41 and 42 in the right order?\n\nRanked by Yes share. The order matters because Props 41 and 42 can nullify Prop 40.")
code("""actual_order = actual.loc[["Prop 40", "Prop 41", "Prop 42"], "yes_share"].sort_values(ascending=False)
actual_rank = " > ".join(actual_order.index)
print(f"Actual order by Yes share: {actual_rank}  ({', '.join(f'{k} {v:.1f}%' for k, v in actual_order.items())})")
rank_rows = []
for _, r in polls.iterrows():
    shares = {f"Prop {p}": r[f"prop{p}_yes"] for p in (40, 41, 42)}
    if any(pd.isna(v) for v in shares.values()):
        continue
    order = " > ".join(sorted(shares, key=shares.get, reverse=True))
    rank_rows.append({"pollster": r["pollster"], "field_end": r["field_end"].date(), **shares, "poll_order": order, "matches_actual": order == actual_rank})
ranking = pd.DataFrame(rank_rows)
ranking.to_csv(OUT / "props_40_42_ranking.csv", index=False)
ranking""")

md("## 8. Charts")
code("""ACCENT, INK, GRID = "#C0504D", "#000000", "#BFBFBF"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "axes.edgecolor": INK, "axes.labelcolor": INK,
                     "xtick.color": INK, "ytick.color": INK, "axes.spines.top": False, "axes.spines.right": False})

# Figure 1: signed error by contest, each poll a dot (main window)
order = list(CONTESTS)
fig, ax = plt.subplots(figsize=(9, 4.8))
for i, c in enumerate(order):
    d = main[main["contest"] == c]
    jitter = np.linspace(-0.15, 0.15, len(d)) if len(d) > 1 else [0]
    ax.scatter(d["signed_error"], np.full(len(d), i) + jitter, s=40, color=INK, alpha=0.75, zorder=3)
    ax.plot([d["signed_error"].mean()] * 2, [i - 0.3, i + 0.3], color=ACCENT, lw=3, zorder=4)
ax.axvline(0, color=GRID, lw=1, zorder=1)
ax.set_yticks(range(len(order)), order)
ax.invert_yaxis()
ax.set_xlabel("Signed error, points (poll margin − actual margin)\\n← understated Yes / Becerra     overstated Yes / Becerra →")
ax.set_title(f"Poll errors by contest (dots = polls, red = mean)\\nResults as of {SNAPSHOT_PRETTY} (latest count; not yet certified)", loc="left", fontsize=12)
fig.tight_layout(); fig.savefig(OUT / "figures" / "signed_error_by_contest.png", dpi=200); plt.close(fig)

# Figure 2: absolute error vs days before election
fig, ax = plt.subplots(figsize=(9, 4.8))
for t, marker in [("Governor", "s"), ("Proposition", "o")]:
    d = main[main["type"] == t]
    ax.scatter(d["days_before"], d["abs_error"], marker=marker, s=40, color=INK if t == "Proposition" else ACCENT, label=t, alpha=0.8)
ax.invert_xaxis()
ax.set_xlabel("Days before Election Day (end of fieldwork)")
ax.set_ylabel("Absolute error, points")
ax.set_title("Did polls get closer as the election approached?", loc="left", fontsize=12)
ax.legend(frameon=False)
fig.tight_layout(); fig.savefig(OUT / "figures" / "abs_error_vs_days.png", dpi=200); plt.close(fig)
print(sorted(p.name for p in (OUT / "figures").glob("*.png")))""")

md("""## 8a. Robustness checks

Likely vs. registered voters was a question in the Oct. 15 proposal; dropping the sponsored polls was added in the Nov. 12 progress report, after the first results. Rerun the main summary (1) with likely-voter polls only and (2) without the two sponsored polls (Hilton campaign, Manhattan Institute).""")
code("""checks = []
for label, df in [("All polls (main result)", main),
                  ("Likely-voter polls only", main[main["population"] == "Likely voters"]),
                  ("Without sponsored polls", main[~main["sponsored"]])]:
    t = summarize(df, "type").reset_index()
    t.insert(0, "check", label)
    checks.append(t)
robustness = pd.concat(checks, ignore_index=True)
robustness.to_csv(OUT / "robustness_checks.csv", index=False)
robustness""")

md("""## 8b. Exploratory: do undecided voters explain the lean toward Yes?

*Added Dec. 2, 2026, after the results were known and in response to class feedback on Dec. 1 (why do proposition polls overstate Yes?). This is exploratory, not one of the tests fixed in advance.*

The scoring method drops undecided respondents, which assumes they split like everyone else. Here each proposition poll is rescored assuming instead that **every** undecided respondent voted No: margin = Yes − (No + undecided), with undecided = 100 − Yes − No as published. This is the most No-leaning case, not an estimate of what undecideds actually did.""")
code("""props = main[main["type"] == "Proposition"].copy()
props["undecided"] = 100 - props["poll_yes"] - props["poll_no"]
props["margin_all_undecided_no"] = props["poll_yes"] - (props["poll_no"] + props["undecided"])
props["error_all_undecided_no"] = props["margin_all_undecided_no"] - props["actual_margin"]
und = props.groupby("contest").agg(n=("pollster", "size"), mean_undecided=("undecided", "mean"),
                                   mean_signed_error=("signed_error", "mean"),
                                   mean_error_if_all_undecided_no=("error_all_undecided_no", "mean")).round(1)
und.loc["All propositions"] = [len(props), props["undecided"].mean(), props["signed_error"].mean(),
                               props["error_all_undecided_no"].mean()]
und = und.round(1)
und.to_csv(OUT / "exploratory_undecided.csv")
print("Polls overstating Yes - standard:", int((props["signed_error"] > 0).sum()), "of", len(props),
      "| if all undecideds voted No:", int((props["error_all_undecided_no"] > 0).sum()), "of", len(props))
print("Correlation of undecided share with signed error:", round(props["undecided"].corr(props["signed_error"]), 2))
und""")

md("""## 8c. A closer look at the Prop 39 miss

*Descriptive follow-up, named in the Nov. 12 progress report after the first results; not one of the tests fixed in advance.*

Prop 39 (voter ID) had the largest average miss. This splits its polls, and Prop 40's for comparison, into the two pollsters that showed Prop 39 winning (SurveyUSA, Mason-Dixon) and the two that polled most often (Berkeley IGS, PPIC). The SurveyUSA and Mason-Dixon numbers come from news reports, and their question wording was not available, so differences in wording and method cannot be separated from a pollster (house) effect here.""")
code("""p39 = main[main["contest"].isin(["Prop 39", "Prop 40"])].copy()
def firm_group(o):
    if "SurveyUSA" in o or "Mason-Dixon" in o: return "SurveyUSA / Mason-Dixon"
    if o in ("Berkeley IGS", "PPIC"): return "Berkeley IGS / PPIC"
    return "Other"
p39["firm_group"] = p39["organization"].map(firm_group)
prop39_look = p39.groupby(["contest", "firm_group"]).agg(n=("signed_error", "size"), mean_poll_yes=("poll_yes", "mean"),
                                                        mean_signed_error=("signed_error", "mean")).round(1)
prop39_look.to_csv(OUT / "prop39_look.csv")
display(prop39_look)
p39[p39["contest"] == "Prop 39"].sort_values("date")[["organization", "date", "poll_yes", "poll_no", "signed_error"]]""")

md("""## 9. California vs. national 2026 polling accuracy (Pew)

*Added Nov. 13, 2026 at Prof. Alvarez's request. This is a descriptive comparison, not one of the tests fixed in advance.*

Benchmark: Scott Keeter, "A First Look at Polling Performance in 2026," Pew Research Center, Nov. 6, 2026 (updated Nov. 12), results as of Nov. 11. Pew compares the **final polling average** (mean of RealClearPolitics, Silver Bulletin and FiftyPlusOne) with the count in 27 Senate and governor races, plus the national House vote. California is not one of Pew's races.

Pew's sign is the opposite of ours (Pew: vote − poll), so Pew's numbers are flipped here: negative = polls understated Democrats / Becerra.

**California analog (our construction):** Pew scores an average of the final polls, not each poll. The closest match in our data is the mean margin of the governor polls fielded in the final month (Oct. 3 – Nov. 2). Its signed error equals the mean signed error of those polls. We built our own average from verified polls instead of using an aggregator's.""")
code("""nat = pd.read_csv(DATA / "national_benchmarks.csv")
nat["signed_error"] = -nat["pew_error"]          # convert to this project's sign (poll - actual)
nat["abs_error"] = nat["signed_error"].abs()
races = nat[nat["office"].isin(["Senate", "Governor"])]
nat_summary = races.groupby("office").agg(n=("state", "size"), mean_signed_error=("signed_error", "mean"),
                                          mean_abs_error=("abs_error", "mean"),
                                          understated_dem=("signed_error", lambda s: int((s < 0).sum())))
nat_summary.loc["All 27 races"] = [len(races), races["signed_error"].mean(), races["abs_error"].mean(), int((races["signed_error"] < 0).sum())]
nat_summary.loc["House (national vote)"] = [1, nat.loc[nat["office"].str.startswith("House"), "signed_error"].iloc[0],
                                           nat.loc[nat["office"].str.startswith("House"), "abs_error"].iloc[0], 1]

gov_late = late[late["contest"] == "Governor"]
gov_all = main[main["contest"] == "Governor"]
ca = pd.DataFrame({
    "n": [len(gov_late), len(gov_all)],
    "mean_signed_error": [gov_late["signed_error"].mean(), gov_all["signed_error"].mean()],
    "mean_abs_error": [abs(gov_late["signed_error"].mean()), gov_all["abs_error"].mean()],
    "understated_dem": [int((gov_late["signed_error"] < 0).sum()), int((gov_all["signed_error"] < 0).sum())],
}, index=["CA governor: average of final-month polls", "CA governor: individual polls, Aug. 1 - Nov. 2"])
comparison = pd.concat([nat_summary, ca]).round(1)
comparison.index.name = "benchmark"
comparison.to_csv(OUT / "national_comparison.csv")

gov_nat = races[races["office"] == "Governor"]["abs_error"]
ca_late_abs = abs(gov_late["signed_error"].mean())
rank = int((gov_nat > ca_late_abs).sum()) + 1
print(f"CA final-month governor miss ({ca_late_abs:.1f}) would rank #{rank} largest of {len(gov_nat) + 1} governor races")
comparison""")

md("""## 10. Notes and limitations
- **Results are not final.** The snapshot above is the Secretary of State's unofficial count; mail and provisional ballots are still being counted, and margins can move. Rerun this notebook after each new snapshot.
- **Small numbers.** Each contest has only a handful of polls, so averages describe these polls, not polling in general.
- **Sponsored polls** (Hilton campaign, Manhattan Institute) and **registered-voter polls** are kept but summarized separately.
- **Data issues recorded in `polls.csv` notes:** SurveyUSA's Prop 40 population (October) and its September likely-voter count come from news reports; ActiVote does not describe its recruitment; the Citrin Center / POLITICO October poll reported no vote shares.
- **Election-night comparison dropped:** no election-night snapshot could be recovered (see `ai_log/agent_log.md`).""")

nb["cells"] = cells
nb["metadata"]["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
nbf.write(nb, out)
print("wrote", out)
