# NBA season results and latest picks

**[Open the NBA season dashboard](https://sports-edge-lab-nba.alv-mendizabal.chatgpt.site/)** · [Browse by week](https://sports-edge-lab-nba.alv-mendizabal.chatgpt.site/#games) · [Compare performance](https://sports-edge-lab-nba.alv-mendizabal.chatgpt.site/#performance) · [Run progress](https://sports-edge-lab-nba.alv-mendizabal.chatgpt.site/#progress)

The December 8 dashboard covers **1,231 fixtures across 25 weeks**. All 340 finals show the model pick, Kalshi pick and settlement for winner, spread and total. The score archive includes 16 original pregame projections and 324 reconstructions from dated inputs. A separate forward pass produced scores for 890 scheduled matchups. The remaining Cup slot awaits its participants. The 12:36:52 p.m. Pacific issue covers all 43 fixtures from December 8–15. [Every week on GitHub](weeks/README.md) · [Updated fixture CSV](all-games-and-results.csv) · [Cross-sport validation](../research/2026-12-08-fbs-return/README.md)

**[Download all 1,231 games, contract grades and available picks in one CSV](all-games-and-results.csv)** · [Browse a game by date](games/README.md) · [Open the December 8–15 board](upcoming.md)

The December 8 season census contains 340 finals and 891 scheduled fixtures. Each final has three grades, with both model and Kalshi evaluated on the same contract. The spread and total maximize the smaller of the two gross payouts in the available menu, without a floor or cap.

| Market | Primary archive leader | Model | Kalshi | Correct calls short of 70% |
|---|---|---:|---:|---:|
| Winner | Weekly market correction using archived family probabilities, tied with its full version | 235/340 (69.12%) | 226/340 (66.47%) | 3 |
| Spread | NFL team-score tail, blended equally with the NBA market | 196/340 (57.65%) | 185/340 (54.41%) | 42 |
| Total | Rest-only XGBoost and two linear basketball/market models tied | 204/340 (60.00%) | 195/340 (57.35%) | 34 |

Both winning methods fit on prior settled weeks and used Kalshi during the first 43 games. The family-only version changed 17 Kalshi picks and won 13 of those disagreements. The full version changed 31 and won 20. They disagree on 16 games. The earlier basketball-only PyTorch model scored 234/340. Across 20,000 resamples of the 47 Pacific game dates, the descriptive 95% interval for the family-only lift was +0.32 to +4.72 percentage points. The full model’s interval was −0.65 to +6.10 points. Both intervals follow model selection on this season, and neither represents independently issued live picks. [Paired comparison](winner-paired-uncertainty.csv) **Predictive superiority remains unproven.** Earlier-season nominees scored 226, 162 and 195 across these same 340 games. The published pregame board has four settled, matched issues per market. Those picks scored 2/4, 2/4 and 1/4 against Kalshi’s 3/4, 4/4 and 3/4. [Full model definitions, ties and paired uncertainty](closest-matched/README.md)

## Winner result under a different historical source rule

A separately registered NBA score-distribution challenger reached **237/340 (69.71%)** on winners against Kalshi's **226/340 (66.47%)**. It made 152 direct decisions from scores recovered using time-stamped Kalshi settlements. On the other 188 games it used Kalshi's side. The direct decisions scored 99/152 against 88/152. The same rule scored 224/340 using official NBA score timestamps (262 direct decisions) and 219/340 using ESPN final-action timestamps (253 direct decisions). The earlier 238/340 count changed after the replay used verified HTTP retrieval times for five schedule records. The corrected exchange-source result is one call short of 70%. These retrospective results measure sensitivity to the historical inputs. The two corrections fitted on prior weeks remain the primary archive leaders at 235/340.

[Compare the three historical input rules and their matched decisions on the dashboard](https://sports-edge-lab-nba.alv-mendizabal.chatgpt.site/#performance?cohort=witness) · [Score projection audit on GitHub](../research/2026-12-08-fbs-return/projection-performance.md)

[Every source-specific model and Kalshi decision](../research/2026-12-08-fbs-return/score-source-decisions.csv) · [Weekly and evidence-matched comparisons](../research/2026-12-08-fbs-return/score-source-comparisons.csv)

## Decisions that differed from Kalshi

The representative family-only winner policy agreed with Kalshi on 323 games. In the other 17 games, it was right 13 times. On spreads it was right on 83 of 155 disagreements. On totals the representative tied leader was right on 34 of 59 disagreements. The baseline and model share the same outcome on all other picks. [All 231 disagreements with prices, dates and results](model-kalshi-disagreements.csv)

## New validation

The next two register reviews, through entries 213 and 220, added 69 full-season comparisons and 23,460 matched decisions. The comparison across three score sources and three markets above is reported separately. [FBS and concurrent project comparisons](../research/2026-12-08-fbs-return/README.md) · [Score-source comparison](../research/2026-12-08-fbs-return/projection-performance.md)

All 49,082 archived policy decisions were repriced first. Every compared probability, vote, grade and lineage field matched the recovered production checkpoint. The new validations added 114 full-season scorecards and 38,760 game-level decisions. These comprise 18 family-election comparisons, 48 continuous-forecast comparisons, 42 weekly calibration and NCAA transfer comparisons, and six sports-only or signed-object comparisons. The season aggregates were visible when the tests were designed.

| New method | Winners | Spreads | Totals |
|---|---:|---:|---:|
| Weekly family-probability correction (transfer 208) | **235/340** | 191/340 | 177/340 |
| Weekly election among ten prior-nominated families, archived pregame inputs | 225/340 | 175/340 | 197/340 |
| Fixed vote among the same ten families, archived pregame inputs | 225/340 | 176/340 | 199/340 |
| Best result with a direct signal within the new eight-family continuous study, per market | 228/340 | 190/340 | 182/340 |
| Matched Kalshi control | 226/340 | 185/340 | 195/340 |

The eight-family winner median used recorded forecasts on 110 games and the market on 230. The prior-season fitted spread model used direct inputs on 319. The recorded raw median was the strongest totals variant with any direct contribution. [Weekly elections, family votes and all eight weeks](weekly-family-election/README.md) · [Eight-family calibration, continuous forecasts and 48 matched scorecards](../research/2026-12-08-continuous-archive/README.md)

Giving a genuinely signed forecast first priority on two games per market yielded 204 winners, 161 spreads and 165 totals. [Signed-component study](../research/2026-12-08-continuous-archive/signed-component.md)

The NBA adaptation of the NCAA sports-only rule supplied a basketball-model signal on 319 games and used the registered home/under default on 21. It scored **205/340 winners, 163/340 spreads and 164/340 totals** on the same selected contracts. [The sports-only choices for every game](../research/2026-12-08-continuous-archive/sport-only.md)

The broader archive includes 5,808 frozen forecasts, 38,852 previously scored settings, 640 matched feature ablations and 284 family, feature and calibration comparisons. Four historical donor methods still need source data or a defined NBA equivalent: a timestamped lineup change with its fitted response, an NBA interpretation of football play EPA, dated FBS conference odds and residuals, or signed itinerary and weather exposure. [Every registered method through the 208-entry cutoff](transfer-audit-through-208.csv) · [All 640 paired feature ablations](registered-194/README.md)

A later registered transfer from the NFL added 42 comparisons and 14,280 held game decisions. The group-average probability correction uses a Monday lock and at least 32 earlier settled games. It scores the chosen contract at its observed price. In the exact-only winner subset the full version scores 234/338 against 225/338. The family-only version scores 233/338 and gets both earlier-priced games right. [Transfer 208 design and all 14,280 decisions](../research/2026-12-08-continuous-archive/through-208.md) · [All 42 settings in the latest transfer](newest-42-scorecards.csv) · [All newly tested methods by evidence tier](new-models-by-evidence.csv) · [All 1,020 selected contracts and named picks](completed-selections.csv)

## What prices exist

The December 8 sweep of the five venue calendars returned 1,558 in-season events matching 360 games. Every final had winner, spread and total listings. Of the 891 scheduled games, 20 had at least one listed event and 871 had none. The latest eight-day subscription capture returned 100 two-sided pairs across two games, including alternates. Six fresh picks used December 8 quotes from 12:36:30 p.m. Pacific and were issued at 12:36:52 p.m. Pacific. Eighteen earlier contract picks retain their issue times. Each of the other 105 market slots has its missing input, and 22 have a standalone winner forecast. [Season listing census](season-event-census/README.md) · [All quote and issue times](full-eight-day-slate.csv)

Of the 340 finals, 338 have verified numerical prices at exact T−15 for all three markets. Brooklyn at Chicago and Golden State at New Orleans use the 00:40:36 UTC subscription snapshot, 4 minutes 24 seconds before the 00:45:00 cutoff. The following snapshot arrived 36 seconds after the cutoff. For 259 spreads and 126 totals, the evidence also proves the best two-sided payout over the entire native menu. The best observed model on those contracts scored 155/259 against 148/259 and 74/126 against 72/126, respectively. [Every winner, spread and total with missing exact-price or market-wide evidence](cutoff-evidence-gaps.csv) · [Original per-strike coverage and proof cohorts](all-season-scorecard.md)

Across all 340 graded games, two winner rows lack a numerical exact-cutoff pair, 81 spread rows lack market-wide proof, and 214 total rows lack market-wide proof. The gap file identifies every affected game and contract, with the number of rival strikes still unresolved where available.

## Reading the CSV

The game ID preserves leading zeros. Each market has its own issue state and timestamp. For finals, the model column gives the retrospective season leader. The prior nominee, weekly elected member and fixed family vote have separate columns. For upcoming games the model column contains a genuinely issued contract pick when a price was available. A standalone winner has its own forecast and issue fields. Blank grades belong to unplayed games. Contract asks are in units of a one-dollar payoff. The event columns indicate the venue series in which each fixture was listed.

## Latest production execution

The December 8 journal begins at 12:22:35 p.m. Pacific, before the owner assigned its 12:22:38 run ID. It ends at 12:26:56 p.m. Pacific, 261.209 seconds after the first logged step. All five stages and 30 substages completed, with 201 activities, 765 journal entries and zero logged failures. The return verified 165 GitHub files. [Explore the full progress journal](https://sports-edge-lab-nba.alv-mendizabal.chatgpt.site/#progress) · [Production shareable outputs](../owner-runs/20261208T202238.547884Z-3163cf/shareable/)
