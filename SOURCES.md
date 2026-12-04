# Sources

Project: *Polling California 2026: How Accurate Were the Polls?*
Jason Kamau, PS 101 (The 2026 Midterm Elections), Caltech, Fall 2026

Every source used in the proposal deck and research plan, with where it is used. Web pages were accessed October 13–14, 2026. Save a PDF copy of each web source in `data/raw/` so the project can be checked even if a page changes or disappears.

---

## 1. Course materials

| # | Source | Used for |
|---|---|---|
| 1 | Alvarez, R. Michael. *PS 101: The 2026 Midterm Elections - Course Schedule and Outline.* Caltech, Fall 2026. | Deadlines (Timeline slide); project, replication and AI-disclosure requirements |
| 2 | Alvarez, R. Michael. *PS 101: The 2026 Midterm Elections - Course Introduction.* Lecture slides, Sept. 29, 2026. | Props 39 and 40 highlighted; 14 statewide measures; the professor's project ideas |
| 3 | Alvarez, R. Michael. *Polling and Election Prediction: Should We Believe the Pundits?* Lecture slides, Oct. 6, 2026. | All 2024 polling-error figures on the "Why This Matters" slide; margin-of-error-on-a-lead rule; total survey error framework |

## 2. Polling research (cited through the Oct. 6 lecture)

| # | Source | Used for |
|---|---|---|
| 4 | AAPOR Task Force on 2024 Pre-Election Polling. *An Evaluation of the 2024 General Election Polls.* American Association for Public Opinion Research, Oct. 2025. https://aapor.org/wp-content/uploads/2025/10/AAPOR-Task-Force-on-2024-Pre-Election-Polling_Report.pdf (Assigned course reading.) | Error method (two-party margin, signed and absolute error); 2016/2020/2024 direction of error; 2018 +0.1 and 2022 −0.6; 2024 Senate 3.3 / governor 5.0 / House 7.0; swing 2.3 vs. non-swing 4.3. Figures taken from the Oct. 6 lecture slides, which cite Table 2.1.1, Table 2.2.1 and Sections 2.1–2.9. | Checked against the report Dec. 3, 2026: Senate 3.3, House 7.0 and governor 5.0 (Sec. 2.1, p. 15; Table 2.1.1); swing-state 2.3 vs. other-state 4.3 are *presidential* polls (Table 2.1.1, pp. 13–14); 2018 +0.1 and 2022 −0.6 (p. 5; Sec. 2.2, p. 17); error definitions (Sec. 1, p. 12).

## 3. Polls (primary data)

| # | Source | URL | Used for |
|---|---|---|---|
| 5 | PPIC Statewide Survey. *Californians and Their Government*, event briefing slides, Sept. 16, 2026. | https://www.ppic.org/wp-content/uploads/event-briefing-cag-survey-september-2026-91626.pdf | Field dates Sept. 4–10; 1,103 likely voters; ±3.8; online, Ipsos KnowledgePanel |
| 6 | PPIC. "Likely Voters Send Mixed Signals on Billionaire Wealth Tax; Becerra Maintains Wide Lead over Hilton." Press release, Sept. 15, 2026. | https://www.ppic.org/?p=103715 | Prop 39 (55% No); Props 1 and 37 are housing bonds; 14 measures |
| 7 | PPIC. "Voters Are Displeased by Long Ballots and Split on Ballot Propositions." Blog post, Sept. 24, 2026. | https://www.ppic.org/?p=103785 | Becerra vs. Hilton; Prop 40 52% Yes / 46% No; most propositions since Nov. 2016 |
| 8 | PPIC Statewide Survey. *Californians and Their Government*, full report, Sept. 2026. | https://www.ppic.org/pdf/ppic-statewide-survey-californians-and-their-government-september-2026.pdf | Full question wording and toplines (to enter into `polls.csv`) |
| 9 | PPIC Statewide Survey. Full crosstabs, likely voters only, Sept. 2026. | https://www.ppic.org/wp-content/uploads/crosstabs-likely-voters-0926.pdf | Exact likely-voter percentages (to enter into `polls.csv`) |
| 10 | Berkeley IGS Poll #2026-16. "Proposition 40, state's Billionaires Tax initiative, holds narrow lead." Release, Aug. 14, 2026. | https://escholarship.org/content/qt2zw023kt/qt2zw023kt.pdf | Field dates Aug. 3–9; 4,207 registered / 2,310 likely voters; ±2.5; online, English and Spanish, email and text invitations; Prop 40 48% Yes / 41% No |

## 4. News coverage

| # | Source | URL | Used for |
|---|---|---|---|
| 11 | LAist. "California billionaires tax has slim lead in new poll." Marisa Lagos (KQED, republished by LAist), Sept. 16, 2026. | https://laist.com/news/politics/california-billionaires-tax-lim-lead-poll | Prop 40 is a one-time 5% tax; Props 41/42 nullify it if they get more votes; Prop 39 43% Yes / 55% No |
| 12 | KQED. "California Billionaire Tax Has Strong Support of Democratic Voters, New Poll Shows." Marisa Lagos, Aug. 14, 2026. | https://www.kqed.org/news/12095116 | Cross-check of IGS Prop 39 and Prop 40 results |
| 13 | KQED. "California Billionaires Tax Has a Slim Lead in New Poll, but Still 'a Lot of Work to Do.'" Marisa Lagos, Sept. 16, 2026. | https://www.kqed.org/news/12099825/california-billionaires-tax-has-a-slim-lead-in-new-poll-but-still-a-lot-of-work-to-do | Cross-check of Props 40–42 rules |
| 14 | Daily Republic. "Poll: Californians split on proposed tax on billionaires, sour on voter ID requirement." Apparently a Los Angeles Times story syndicated by Tribune News Service; no byline or date on the page (mid-Aug. 2026, from "released Friday" and the Aug. 3–9 field dates). | https://www.dailyrepublic.com/news/poll-californians-split-on-proposed-tax-on-billionaires-sour-on-voter-id-requirement/article_9019612d-fade-42e7-ad42-eae177ab1222.html | IGS poll co-sponsored by the Los Angeles Times; IGS Props 41 and 42 results |
| 15 | FOX 11 Los Angeles. "Election 2026 Voter Guide: What's on the California General Election ballot." | https://www.foxla.com/election/election-2026-california-voter-guide | Results website address; 30-day canvass |

## 5. Election administration (results data)

| # | Source | URL | Used for |
|---|---|---|---|
| 16 | California Secretary of State. "Secretary of State Shirley N. Weber, Ph.D., Issues Unprocessed Ballots Report." Press release, June 4, 2026. | https://www.sos.ca.gov/administration/news-releases-and-advisories/2026-news-releases-and-advisories/california-secretary-state-shirley-n-weber-phd-issues-unprocessed-ballots-report | Counties have up to 30 days to count and certify ("Data: The Results" slide) |
| 17 | California Secretary of State. Election results website. | https://electionresults.sos.ca.gov | Official results (to collect after Nov. 3) |

## 6. Background (proposal document only, not on slides)

| # | Source | URL | Used for |
|---|---|---|---|
| 18 | California Secretary of State. "Statewide Ballot Initiative Guide." | https://www.sos.ca.gov/elections/ballot-measures/how-qualify-initiative | Signature requirements (546,651 statute; 874,641 constitutional amendment) |
| 19 | Ballotpedia News. "Reform California submits 1.3 million signatures for voter ID initiative." Mar. 3, 2026. | https://news.ballotpedia.org/2026/03/03/reform-california-submits-1-3-million-signatures-for-voter-id-initiative/ | Prop 39 signature history |
| 20 | GrowSF. "14 State Ballot Measures." July 2, 2026. | https://growsf.org/news/2026-07-02-14-state-measures/ | Overview of the 14 measures (advocacy group: use for orientation only) |
| 21 | The Hill (via Yahoo News). "Will the 2026 midterms be a 'blue wave'? Here's what to watch as polling ramps up." | https://www.yahoo.com/news/articles/opinion-2026-midterms-blue-wave-150000878.html | FiveThirtyEight and Monmouth polling institute closures (opinion piece) |

## 7. Additional polls found October 14, 2026

| # | Source | URL | Used for |
|---|---|---|---|
| 23 | Berkeley IGS Poll #2026-19. Release, Sept. 24, 2026. | https://escholarship.org/content/qt08s5x10r/qt08s5x10r.pdf | Governor poll, Sept. 15–20; 4,512 likely voters; ±2.0; online, English and Spanish. Becerra 58%, Hilton 33%, undecided 9%. No proposition results in this release. |
| 24 | Arm, Jesse, Matthew Shor and Karl Abramson. "California's Contradictions: Survey Analysis of 2026 Voter Preferences Statewide and in Los Angeles." Manhattan Institute, Oct. 9, 2026. | https://manhattan.institute/article/californias-contradictions-survey-analysis-of-2026-voter-preferences-statewide-and-in-los-angeles | Governor and Prop 40 poll, Sept. 24 – Oct. 1; 1,000 likely voters; ±3.1; mixed mode (live cell phone, text-to-web, online panel). Governor: Becerra 55%, Hilton 38%, undecided 7%. Prop 40: support 35%, oppose 50%, undecided 15%. Sponsor is a conservative think tank. |
| 25 | ABC7 Los Angeles. "Becerra maintains commanding lead over Hilton in California governor's race, poll shows." Aug. 14, 2026. | https://abc7.com/post/xavier-becerra-maintains-commanding-lead-over-steve-hilton-california-governor-race-poll-shows/19674942/ | IGS August governor result: Becerra 55%, Hilton 37%, undecided 7% |
| 26 | Newsweek. "Steve Hilton's chances of beating Becerra to flip California for GOP: poll." Aug. 13, 2026. | https://www.newsweek.com/steve-hiltons-chances-of-beating-becerra-to-flip-california-for-gop-poll-12319793 | Cross-check of IGS August sample and governor result |
| 27 | Newsweek. "Steve Hilton within single digits of Xavier Becerra in California: new poll." Aug. 24, 2026. | https://www.newsweek.com/steve-hilton-within-single-digits-of-xavier-becerra-in-california-new-poll-12360243 | Hilton-campaign poll by David Wolfson, Aug. 14–16; 912 registered voters; ±3.3; text-to-web. Becerra 49.2%, Hilton 41%, undecided 9.8%. **Campaign-sponsored internal poll.** |
| 28 | Newsweek. "Steve Hilton vs. Becerra: latest California polls." Sept. 17, 2026. | https://www.newsweek.com/steve-hilton-vs-becerra-latest-california-polls-midterms-12456366 | Poll roundup; PPIC June 29 – July 6 governor result: Becerra 61%, Hilton 36% |
| 29 | ABC30 Fresno. "Xavier Becerra's lead over Steve Hilton widens in California governor's race, new poll shows." Sept. 17, 2026. | https://abc30.com/post/democrat-xavier-becerras-lead-republican-steve-hilton-widens-california-governors-race-new-poll-shows/19841236/ | PPIC September governor result: Becerra 60%, Hilton 38% |
| 30 | CalMatters. "Billionaire tax proposition poll" (newsletter). Sept. 16, 2026. | https://calmatters.org/newsletter/billionaire-tax-proposition-poll/ | PPIC September: Prop 41 51% Yes; Prop 42 54% Yes (full figures in source 8: Prop 41 51–44, Prop 42 54–43) |
| 32 | PPIC. "PPIC Statewide Survey Data 2026." | https://www.ppic.org/data-set/ppic-statewide-survey-data-2026/ | PPIC's downloadable survey data |
| 33 | The Hill. "Prop 40 support drops." Sept. 21, 2026. | https://thehill.com/homenews/campaign/6103019-prop-40-support-drops/amp/ | UC Berkeley Citrin Center / POLITICO poll, Sept. 8–14; 2,418 registered voters; ±2.7. Prop 40: 45% support, 43% oppose, 12% undecided. Original Citrin Center or POLITICO release not yet found. |
| 34 | Edelman, Adam. "California poll: Voters back a billionaire tax, but the proposal falls short of majority support." NBC News, Sept. 30, 2026. | https://www.nbcnews.com/politics/2026-election/california-poll-voters-back-billionaire-tax-proposal-falls-short-major-rcna600354 | NBCUniversal Local / Telemundo Station Group poll, Sept. 21–24; likely voters; ±4. Prop 40: 48% Yes, 38% No, 14% undecided. Prop 39: 49% Yes, 42% No, 9% undecided. Method details in source 39. Page blocks automated access; text supplied by Jason from a browser, Oct. 14, 2026. |
| 35 | Berkeley IGS Poll #2026-20. Release, Sept. 25, 2026. | https://escholarship.org/content/qt3w14s99c/qt3w14s99c.pdf | Proposition results from the same Sept. 15–20 survey as source 23; 4,512 likely voters; ±2.0. Yes–No–Undecided: Prop 39 39–52–9; Prop 40 45–42–13; Prop 41 37–33–30; Prop 42 43–34–23 (also Prop 3 54–34–13, Prop 4 35–35–30, Prop 43 31–40–29). Ballot title and summary read before each question. |
| 36 | ABC 10News San Diego. "Poll: Xavier Becerra leads California gubernatorial race in statewide survey." Sept. 22, 2026. | https://www.10news.com/americavotes/poll-xavier-becerra-leads-california-gubernatorial-race-in-statewide-survey | SurveyUSA poll for ABC 10News / San Diego Union-Tribune, Sept. 15–20; 1,000 adults interviewed. Governor: Becerra 55%, Hilton 33%. Prop 39: 48% Yes, 38% No. Prop 40: 48% Yes, 40% No. |
| 37 | Newsweek. "Steve Hilton's chances as he faces Republican backlash over new ad." Oct. 4, 2026. | https://www.newsweek.com/steve-hiltons-chances-as-he-faces-republican-backlash-over-new-ad-12522090 | SurveyUSA governor result is among 742 likely voters, ±4.6 |
| 38 | FOX40. "New poll shows Becerra with wide lead over Hilton in California governor race." Oct. 21, 2026. | https://fox40.com/inside-california-politics/new-poll-shows-becerra-with-wide-lead-over-hilton-in-california-governor-race/amp/ | Emerson College / Inside California Politics poll, released Oct. 21; 1,000 likely voters; ±3.1. Becerra 60%, Hilton 33%, undecided 7%; with leaners 64–36. Field dates not stated. |
| 39 | NBC Los Angeles. "Poll: How California voters view Trump and Newsom's performance." Sept. 30, 2026. | https://www.nbclosangeles.com/elections/poll-california-voters-trump-newsom-performance/3949090/ | Method for source 34's poll: conducted by Mason-Dixon Polling & Strategy; 625 registered voters who said they are likely to vote; live telephone; ±4 |
| 40 | PPIC Statewide Survey. *Californians and the Environment*, July 2026. | https://www.ppic.org/pdf/ppic-statewide-survey-californians-and-the-environment-july-2026.pdf | Governor, June 29 – July 6: Becerra 61%, Hilton 36%, don't know 2%; 1,003 likely voters, ±3.8 |
| 41 | Emerson College Polling. "California 2026 Poll: Xavier Becerra holds 27-point lead over Steve Hilton." Oct. 21, 2026. | https://emersoncollegepolling.com/california-2026-poll-xavier-becerra-holds-27-point-lead-over-steve-hilton/ | Emerson's own release: field Oct. 17–19; 1,000 likely voters; ±3.1; MMS text-to-web plus online panels. Becerra 60, Hilton 33, undecided 7. Confirms source 38. |
| 42 | PPIC Statewide Survey. *Californians and Their Government*, October 2026. | https://www.ppic.org/pdf/ppic-statewide-survey-californians-and-their-government-october-2026.pdf | Field Oct. 16–22; 1,086 likely voters; ±3.8; online. Governor 61–37. Yes–No: Prop 39 41–58; Prop 40 46–52; Prop 41 48–49; Prop 42 51–47. |
| 43 | Berkeley IGS Poll #2026-22 (propositions). Release, Oct. 29, 2026. | https://escholarship.org/content/qt72722408/qt72722408.pdf | Field Oct. 19–25; 1,477 likely voters; ±3. Yes–No–Undecided: Prop 39 37–57–5; Prop 40 42–50–8; Prop 41 38–47–16; Prop 42 43–45–12. |
| 44 | Berkeley IGS Poll #2026-23 (governor). Release, Oct. 30, 2026. | https://escholarship.org/content/qt7z31p3cb/qt7z31p3cb.pdf | Same survey as source 43. Becerra 61, Hilton 34, undecided 5. Funded in part by the Los Angeles Times. |
| 45 | Segura, Daniella. "Poll shows Becerra maintaining wide lead in California governor's race." Desert Sun (USA TODAY Network), via Yahoo News, Oct. 27, 2026. | https://www.yahoo.com/news/politics/articles/poll-shows-becerra-maintaining-wide-172203075.html | SurveyUSA poll, Oct. 19–24, released Oct. 26; 799 likely voters of 1,000 surveyed. Becerra 54, Hilton 32, undecided 14. Prop 39 49–42–10; Prop 40 44–43–13. |
| 46 | ActiVote. California governor poll, Oct. 31, 2026. | https://www.activote.net/polls/2026/ca-governor/2026-10-31/ | Field Oct. 17–31; 400 likely voters; average expected error 4.9. Becerra 63.2, Hilton 36.8 (two-way). |
| 47 | ActiVote. California governor poll, Oct. 16, 2026. | https://www.activote.net/polls/2026/ca-governor/2026-10-16/ | Field Sept. 24 – Oct. 16; 400 likely voters; ±4.9. Becerra 62.8, Hilton 37.2 (two-way). |
| 48 | Lagos, Marisa. "Is California's proposed billionaire tax in trouble? New polls find bad news." KQED, Oct. 29, 2026. | https://www.kqed.org/news/12106950/is-californias-proposed-billionaire-tax-in-trouble-new-polls-find-bad-news | Cross-check of IGS and PPIC October results. Describes Props 41 and 42 as "slightly ahead," which the IGS release contradicts (see quality notes). |
| 49 | Dorn, Sara. "Latest polls in 2026 midterms." Forbes, Oct. 30, 2026. | https://forbes.com/sites/saradorn/2026/10/30/latest-polls-in-2026-midterms-democrat-adam-hamilton-ahead-in-kansas-senate-race-in-2-polls | Lead only: reports a Citrin Center / POLITICO poll released Oct. 19 (Prop 40 46–43) and a McLaughlin & Associates poll for the California Post (Prop 40 35–53). Neither added; see "not yet verified." |
| 50 | Jones, Blake and Melanie Mason. "Raman's apology and polling on Newsom." POLITICO California Playbook, Oct. 21, 2026. | https://www.politico.com/newsletters/california-playbook/2026/10/21/ramans-apology-and-polling-on-newsom-01128744 | Citrin Center / POLITICO poll fielded by TrueDot, Oct. 9–14; 1,149 registered voters (±3.2) including 909 likely voters (±3.6); online, English and Spanish, Verasight sample. Becerra "on track to beat" Hilton "by a 20-point margin" (no shares given). Page blocks automated access; text supplied by Jason, Nov. 1, 2026. |

Sources 22 (Haznos) and 31 (270toWin) were removed: aggregator pages are not used, only polls with a verified result from the pollster or a news report of it.

## 8. National comparison (added Nov. 13, 2026)

| # | Source | URL | What it supports |
|---|---|---|---|
| 51 | Keeter, Scott. "A First Look at Polling Performance in 2026." Pew Research Center, Nov. 6, 2026 (updated Nov. 12, 2026). | https://www.pewresearch.org/short-reads/2026/11/06/a-first-look-at-polling-performance-in-2026/ | National benchmark in `data/clean/national_benchmarks.csv`: signed error (Dem margin in count minus Dem margin in final polling average) for 12 Senate races, 15 governor races and the national House vote; results as of Nov. 11. Polls understated the Democratic margin by at least 2 points in 21 of 27 races; mean understatement about 4 points; Pennsylvania governor (−2.2) the only race overstating Democrats; Alaska Senate excluded. California is not among Pew's races, and the piece does not cover ballot measures. Page read Nov. 13, 2026. PDF copy saved by Jason Nov. 16, 2026 (page dated Nov. 12): `data/raw/national/2026-11-16_pew_keeter_first_look_polling_2026.pdf`; all 28 values in `national_benchmarks.csv` re-checked against it. |

## Poll inventory (general election, as of Nov. 1, 2026)

"Verified" means the numbers were read from the pollster's own release or a news report of it. Polls found only on aggregator websites are not included. The same data, with margins calculated, is in `data/clean/polls.csv` and the generated spreadsheet.

| Pollster (sponsor) | Field dates | Sample | Governor (Becerra–Hilton) | Propositions (Yes–No) | Status | Source # |
|---|---|---|---|---|---|---|
| ActiVote | Oct. 17–31 | 400 likely voters (±4.9) | 63.2–36.8 | — | Verified | 46 |
| Berkeley IGS (LA Times) | Oct. 19–25 | 1,477 likely voters (±3) | 61–34 | 39: 37–57; 40: 42–50; 41: 38–47; 42: 43–45 | Verified | 43, 44 |
| SurveyUSA | Oct. 19–24 | 799 likely voters | 54–32 | 39: 49–42; 40: 44–43 | Verified (news report) | 45 |
| PPIC | Oct. 16–22 | 1,086 likely voters (±3.8) | 61–37 | 39: 41–58; 40: 46–52; 41: 48–49; 42: 51–47 | Verified | 42 |
| Emerson College (Inside California Politics) | Oct. 17–19 | 1,000 likely voters (±3.1) | 60–33 | — | Verified | 41 |
| ActiVote | Sept. 24 – Oct. 16 | 400 likely voters (±4.9) | 62.8–37.2 | — | Verified | 47 |
| Citrin Center / POLITICO (TrueDot) | Oct. 9–14 | 909 likely voters (±3.6) | 20-point Becerra lead; shares not reported | — | Verified (news report) | 50 |
| Manhattan Institute | Sept. 24 – Oct. 1 | 1,000 likely voters (±3.1) | 55–38 | 40: 35–50 | Verified | 24 |
| Mason-Dixon (NBCUniversal Local / Telemundo) | Sept. 21–24 | 625 registered, likely to vote (±4) | — | 39: 49–42; 40: 48–38 | Verified (news report) | 34, 39 |
| Berkeley IGS | Sept. 15–20 | 4,512 likely voters (±2.0) | 58–33 | 39: 39–52; 40: 45–42; 41: 37–33; 42: 43–34 | Verified | 23, 35 |
| SurveyUSA (ABC 10News / San Diego Union-Tribune) | Sept. 15–20 | 742 likely voters (±4.6) | 55–33 | 39: 48–38; 40: 48–40 | Verified (news report) | 36, 37 |
| Citrin Center / POLITICO | Sept. 8–14 | 2,418 registered voters (±2.7) | — | 40: 45–43 | Verified (news report) | 33 |
| PPIC | Sept. 4–10 | 1,103 likely voters (±3.8) | 60–38 | 39: 43–55; 40: 52–46; 41: 51–44; 42: 54–43 | Verified | 8 |
| Hilton campaign (David Wolfson) | Aug. 14–16 | 912 registered voters (±3.3) | 49.2–41 | — | Verified; internal poll | 27 |
| Berkeley IGS / LA Times | Aug. 3–9 | 2,310 likely voters (±2.5) | 55–37 | 39: 42–51; 40: 48–41; 41: 35–37; 42: 40–37 | Verified | 10 |
| PPIC | June 29 – July 6 | 1,003 likely voters (±3.8) | 61–36 | — | Verified | 40 |

Proposition figures are among likely voters unless noted.

## Polls known to exist but not yet verified (Nov. 1, 2026)

Open these in a browser; if the numbers check out before the Nov. 2 freeze, add them.

| Poll | What is known | Where to verify |
|---|---|---|
| Citrin Center / POLITICO Prop 40 result | Forbes (source 49): a Citrin Center / POLITICO release dated Oct. 19 with Prop 40 46–43. The Oct. 9–14 poll (source 50) reports no proposition results, so it is unclear which survey this is. | Search POLITICO for its Prop 40 poll story around Oct. 19 |
| McLaughlin & Associates for the California Post | Forbes (source 49): Prop 40 35 support, 53 oppose, 12 undecided; release date not given ("Friday"). GOP-aligned pollster. | Search the California Post / New York Post for the original report |
| UC Berkeley Citrin Center / Verasight, Sept. 11–16 | Seen only on an aggregator: 1,983 likely voters, Becerra 54, Hilton 36. May or may not be the same survey as the Sept. 8–14 Citrin / POLITICO poll already in the inventory. | https://www.politico.com/newsletters/california-playbook/2026/09/25/xavier-becerras-dispassionate-supporters-01092984 |
| SurveyUSA, Oct. 19–24 (original report) | Already in the inventory from a news report (source 45); the report itself would give MOE, sponsor and Props 41–42. | https://results.surveyusa.com/client/PollReport.aspx?g=b118a915-559d-4669-b870-8a3eae933903 |

---

## Notes on source quality

- **Primary sources** (the pollsters' own releases, the Secretary of State, the syllabus and lectures) carry every number in the analysis. News articles are used only to cross-check them.
- **AAPOR figures** were first taken from the Oct. 6 lecture slides. On Dec. 3, 2026 each was checked against the AAPOR report itself (source 4, with section and page numbers). All match. One wording fix: the 2.3 vs. 4.3 comparison is for *presidential* polls in swing states vs. other states, which the report describes as states "not the primary focus of the campaigns."
- **Sponsored polls:** the Hilton campaign poll (internal) and the Manhattan Institute poll (conservative think tank) are real data but have a sponsor with a stake in the result. Record the sponsor in `polls.csv` and test whether these polls differ from the nonpartisan ones.
- **News reports that misstate a poll:** a Mercury News report (reprinted by CPA Practice Advisor) gives PPIC's Prop 40 result as 52–42; PPIC's own release says 52–46. Always use the pollster's release when the two disagree.
- **KQED vs. Berkeley IGS (October):** KQED described Props 41 and 42 as "slightly ahead"; the IGS release tables and text show both behind (41: 38–47; 42: 43–45). The release is used.
- **ActiVote:** its release pages do not describe how respondents are recruited, and its field periods are long (2–3 weeks). Treat its results with care until its methodology page is checked.
- **Pew's polling averages (source 51)** are built from aggregator averages (RealClearPolitics, Silver Bulletin, FiftyPlusOne). That is Pew's published method, cited as Pew's finding. The no-aggregator rule covers this project's own poll data, which still comes only from verified releases. Pew's numbers may change as counts finish; recheck before the final report.
- **Dates checked Dec. 3, 2026:** sources 11 and 13 Sept. 16, 2026; source 12 Aug. 14, 2026. Source 14 shows no date or byline; it is used only as a cross-check.
