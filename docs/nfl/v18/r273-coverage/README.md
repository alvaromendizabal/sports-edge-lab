# NFL · Week 15 and the price coverage review

December 16, 2026 · [Game desk](https://nfl.janusforecast.com/) · [Coverage by season, venue and cutoff](https://nfl.janusforecast.com/coverage.html) · [Four-venue audit](NFL-Coverage.html)

**V19 rebuild.** Both qualification passes agreed on all 108 selections. Production started on December 16 with 44 approved training exclusions across five games. The [new target rules](https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v19/target-construction.md) use nine deadlines and Kalshi validation for Polymarket US. R271 is the last completed set of predictions. The game desk shows 192 Week 15 market lines for 16 games. Each market has a dated earlier set of five picks, the model inputs and a team history. A different line can change a pick. None of the archived picks has been newly issued on these refreshed prices.

[Week 15 lines](NFL-Week15-Lines-v24.csv) · [Saved picks](NFL-Week15-Latest-R271-Archive-v24.csv) · [Historical top five](NFL-2026-Historical-Top-Five-R271-Archive-v24.csv) · [R271 results and failures](../r271-results/)

| Data | Price pairs covered | Complete games |
|---|---:|---:|
| Training, 2020–24 | 75,988 / 76,032 | 1,403 / 1,408 |
| Validation, 2025 | 23,085 / 23,085 | 285 / 285 |
| Historical replay, 2026 | 22,464 / 22,464 | 208 / 208 |

The current review uses four venues and nine deadlines. It includes 12 earlier prices for a rescheduled game, five prices evaluated at their actual later times and 27 title-market pairs after only the two finalists remained. The replay includes Polymarket US displayed prices. These numbers measure availability. They do not indicate how many forecasts were issued, graded or correct.

## What the five games change

[Original 88 exceptions](All-gaps.csv) · [44 recovered pairs](Approved-recoveries.csv) · [Reported odds](Publication-comparison.csv) · [Planned model impact](Model-impact.csv) · [Impact by venue](Panel-impact.csv)

| Game | Remaining price pairs | What is missing |
|---|---:|---|
| 2020 Buffalo at Tennessee | 6 | Both books, all three markets at two days. First pairs were 14h55 and 15h45 late. |
| 2020 Washington at Detroit | 1 | FanDuel total at two days. Earliest available pair was 17h55 late. |
| 2020 Chicago at Green Bay | 1 | FanDuel total at two days. Earliest available pair was 23h35 late. |
| 2021 Miami at New York Jets | 18 | FanDuel winner and spread across nine cutoffs. |
| 2021 Cincinnati at Las Vegas | 18 | FanDuel winner and spread across nine cutoffs. |

A final search checked 1,076 historical requests for these five games. It retrieved all responses and found no additional qualifying pair. A pregame report gives a publication time. It cannot establish that the sportsbook still offered that price at the deadline. The 26 dated comparisons stay outside the primary count.

Keep every verified pair. A single-book model has at least 1,405 of the 1,408 games per market and cutoff before any stricter price-age or grading filters. A separate pooled model can use each real offer under its own source and give each game equal total weight. It covers 38,013 of 38,016 distinct game, market and cutoff combinations across the two books. Only the three Buffalo–Tennessee questions are missing from both. Compare the pooled and single-book methods in the 2022–24 expanding folds, using identical questions and keeping the final model selection in 2025. Never represent DraftKings odds as a FanDuel offer.

The 44 gaps touch 44 of the 108 primary venue, market and cutoff combinations. They affect the inputs for 1,170,526 of 2,915,182 planned configurations including pooled comparisons. Winners account for 524,872, spreads for 540,144 and totals for 105,510. These are planned configurations with at least one incomplete source. They are neither fit failures nor estimates of the impact on accuracy.

## What counts

[All seasons](By-season.csv) · [Nine cutoffs](By-cutoff.csv) · [Market detail](By-model-and-cutoff.csv) · [Actual decision times](Actual-time-validation.csv) · [US earlier observations](Polymarket-US-earlier.csv)

| Model venue | Training source | 2025 selection | 2026 replay |
|---|---|---|---|
| Kalshi | DraftKings | Kalshi | Kalshi |
| DraftKings | DraftKings | DraftKings | DraftKings |
| FanDuel | FanDuel | FanDuel | FanDuel |
| Polymarket US | FanDuel | Kalshi | Polymarket US |

The counts use distinct sources. Shared prices count once. No eligible native exchange training pairs were verified in this archive. The 2022 regular season and playoffs produced 284 finals after Buffalo–Cincinnati was canceled. Validation includes all 13 playoff games. The 2026 total includes Pittsburgh at Jacksonville once. Timing uses the known schedule revision. All records retain the original source and deadline.

- Twelve Tennessee–Houston pairs precede both the old and revised deadlines. The [Texans announced the revised kickoff](https://www.houstontexans.com/news/texans-to-cap-2020-w-home-game-vs-titans-daily-brew) before both observations. Both books were checked against the event ID and a second snapshot.
- Three DraftKings training pairs use their actual decision times, 3h05 or 3h25 after the two-day deadline. The Eagles–Giants Kalshi spread uses 47h03 before kickoff, and its total uses 47h07. None of the five enters a strict on-time record at 48 hours.
- At each of nine deadlines for both conference finals and the Super Bowl, all other teams had already been eliminated. Use each finalist’s own affirmative title quote, preserve both settlement predicates and grade titles separately. Excluding these 27 title pairs and the two Eagles–Giants exceptions leaves 23,056 ordinary on-time validation pairs.
- Polymarket US replay covers displayed pairs, including two earlier observations. A displayed price does not establish executable size, fill or separate side update times. The new selection basis is Kalshi 2025. The archived R271 lineup used FanDuel 2025. The 208 exposed finals are historical. There are zero verified forward results for the new run.

## Week 15

The archived Week 15 view has five picks for each of 1,728 combinations. The current price view contains 12 past-cutoff observations and 1,716 early previews. Use the quote date and the model’s original line to interpret each saved call. The original weekly locks and flex revisions, Circa, the postseason, the 27 Week 14 graphics and later Stories remain separate from the new coverage review. R272 remains stopped. No unattended refresh was scheduled.
