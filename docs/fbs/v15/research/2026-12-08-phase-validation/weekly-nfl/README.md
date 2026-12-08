# FBS validation of the NFL Monday policy freeze

The totals correction gained 13 correct calls over Kalshi on the 606 certified exact markets. It gained 24 on the broader sample of 900. The same transfer tied the control on certified spreads and lost four calls on exact winners. These results incorporate 15 weeks of local FBS history and zero new base-model fits.

| Market | Matched model | Matched Kalshi | Missing from 901 | Model alone correct | Kalshi alone correct |
|---|---:|---:|---:|---:|---:|
| Verified exact outright | 616/816 | 620/816 | 85 | 6 | 10 |
| Certified exact spread | 331/658 | 331/658 | 243 | 101 | 101 |
| Certified exact total | 313/606 | 300/606 | 295 | 116 | 103 |
| Latest verified outright at or before cutoff | 673/874 | 677/874 | 27 | 6 | 10 |
| Latest observed spread at or before cutoff | 455/899 | 460/899 | 2 | 136 | 141 |
| Latest observed total at or before cutoff | 470/900 | 446/900 | 1 | 158 | 134 |
| Subscription-only outright | 574/765 | 578/765 | 136 | 5 | 9 |
| Subscription-only spread | 319/630 | 330/630 | 271 | 102 | 113 |
| Subscription-only total | 399/765 | 383/765 | 136 | 149 | 133 |

The NFL winner receiver chooses among 27 existing settings using earlier weeks' native settlements. A single previously registered NFL setting governs spreads and totals. All football games in each price cohort counted, regardless of kickoff weekday. Every weekly choice was fixed at Pacific midnight on Monday before the games in that week. All prices came from the verified FBS export. The weekly correction used only earlier FBS games with a signed native pair and a dated same-contract settlement receipt that preceded the weekly freeze.

The available training evidence comprised 780 original outright contracts, 897 best-observed exact spreads and 892 best-observed exact totals from 2026. The opposing winner book brought the exact winner evaluation to 816. The inspected 2025 supplemental settlement receipts and the 2025 normalized-price file shared zero signed targets. The replay started the season with a market fallback until earlier FBS games qualified. Broader historical data with same-contract original settlement hashes could change the historical inputs and results.

Across 45 weekly market freezes the replay produced 74,987 held decisions and 92 scorecards. These totals count the same fixture repeatedly across policies and quote cohorts. This study produced zero independently issued forecasts. The signed component reports had previously exposed 2026 outcomes. The 2025–26 NBA and NCAA samples and the donor's NFL results contributed zero football grades.

[Matched scorecards, route counts and 95% intervals](scorecards.csv) · [Verification and source hashes](verification.json) · [Independent recount and held-week perturbation](independent-recount.json) · [Shared register dispositions](register-review.csv)

[Exact inputs for the remaining cross-family replay and per-family counts](portfolio-inputs.md)

A separate clock check joined all 1,704 earlier FBS phase-selection targets to their actual settlement clocks. In every one of the five comparison panels, the last regular-season selection game settled before the first 2025 postseason target. Every 2025 postseason target settled before the first 2026 cutoff. [Season and postseason clock checks](phase-clock-readback.json)
