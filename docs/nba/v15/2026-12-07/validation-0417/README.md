# NBA validation through December 7, 2026

[Launch the current verified NBA owner in SageMaker](../../launch.md) · [Release recorded with this earlier edition](../qualified-d991129eabe0.md)

The NBA confirmed **340 completed games** at 04:26 UTC on December 8. Each of the 340 fixtures has a winner, spread and total record. The exact-cutoff comparisons have two-sided prices and settled outcomes for **338 games** in all three markets. The subscription archive supplies earlier spread and total snapshots for **340/340 games**.

[December 7–14 picks and issue times](../pregame-history/0426z-odds-api/README.md) · [All 340 completed fixtures and missing inputs](completed-fixtures.csv) · [1,700 exact target and settlement rows](exact-target-outcomes.csv.gz)

## Models and Kalshi on identical contracts

For spread and total, the owner ranks each eligible two-sided contract by the smaller gross return per unit bought on its two sides. It selects the highest value without a payout floor or cap. “Proven best” requires evidence that no eligible rival can displace the selected line. “Best observed” compares verified pairs while recording any unresolved rivals. The winner control is the side with the smaller gross payout.

The historical nomination was chosen using 2025–26. The base-model column reports the strongest trained-only policy within the owner’s current-season score table. The last model column shows the highest score after examining all eligible registered recipes on 2026–27. Both columns include same-season selection. Each cell uses the same contracts as its Kalshi comparison.

| Target at T−15 | Historical nomination | Base model | Kalshi | Best this season | Additional correct for best to reach 70% |
|---|---:|---:|---:|---:|---:|
| Winner | 225/338 | 221/338 | 225/338 | 233/338 (68.9%) | 4 |
| Spread · proven best | 147/259 | 146/259 | 148/259 | 153/259 (59.1%) | 29 |
| Spread · best observed | 161/338 | 182/338 | 184/338 | 195/338 (57.7%) | 42 |
| Total · proven best | 64/126 | 70/126 | 72/126 | 74/126 (58.7%) | 15 |
| Total · best observed | 193/338 | 181/338 | 193/338 | 202/338 (59.8%) | 35 |

The two-season winner nomination also scored 225/338. The qualified earlier history lacks a first-season matched spread or total population for a two-season nomination. The base winner had 222 correct across all 340 settled games and 221 correct on the 338 with a verified exact Kalshi control. The threshold for 70% on 338 games is 237 correct in each market.

[Matched counts and model identifiers](matched-scorecard.csv) · [Frozen historical nominations and missing populations](frozen-historical-choices.csv) · [Original, pregame-issued predictions](original-pregame.md)

## Every missing game and quote

The 1,700 target rows include 1,401 selected, settled contracts and 299 unresolved target rows. No selected contract was awaiting settlement or void in this census. The scorecard CSV reports correct, wrong and matched counts, plus 95% Wilson intervals for each model and for Kalshi. These intervals describe uncertainty within each observed population. Same-season model selection adds uncertainty beyond those intervals.

Brooklyn at Chicago and Golden State at New Orleans both finished on December 7. Their native winner contracts settled, and both lack a verified two-sided winner price at T−15. Their spread and total menus also lack verified exact cutoff pairs. The subscription has earlier spread and total snapshots for both games.

Across all 340 fixtures, native records established 16,409 exact two-sided prices among 66,328 listed contracts. The exact menu comparison could certify 259/340 spread lines and 126/340 total lines. The contract-level missing-price file includes the named rivals and indicates which could change first place. The games without a verified native menu appear separately in the fixture table.

[All completed games](completed-fixtures.csv) · [Every listed contract with a missing pair or unresolved proof](missing-native-quotes.csv.gz) · [Coverage counts](coverage.json)

### Miami at Indiana

Indiana beat Miami 138–110. At the 23:45 UTC cutoff, the winner contract settled for Indiana, the market-wide proven spread settled for Indiana −3.5 and the best-observed total settled for Over 232.5. The archive contained 143 potential rivals that prevented a market-wide certificate for the total. The pre-tip publication had a different total, Under 240.5. Both its original line and its issue time are retained in the originals table. [Contract tickers, settlement clocks and source fingerprints](../validation-0246/miami-exact-settlement.csv) · [Published originals and grades](original-pregame-decisions.csv)

## The Odds API subscription at or before T−15

The historical responses were taken 263 or 264 seconds before exact T−15. The five requested markets were winner, featured spread, featured total, alternate spreads and alternate totals at Kalshi. The following are retrospective maxima selected on 2026–27 within the subscription analysis.

| Subscription price population | Model | Kalshi |
|---|---:|---:|
| Winner with positive size | 232/337 | 225/337 |
| Winner including displayed pairs without positive size | 233/340 | 226/340 |
| Spread with positive size | 193/340 | 183/340 |
| Total with positive size | 203/340 | 194/340 |

All 340 games had displayed winner prices. Dallas at Phoenix, Phoenix at New Orleans and Orlando at Detroit lacked positive displayed size on both sides. All three subscription snapshots were taken 264 seconds before the cutoff. [Their displayed winner tickers, quote clocks and source receipts](displayed-winner-gaps.csv) The subscription supplied positive-size spread and total pairs for all 340 games. Every listed line in the provider response was paired in 104 spread menus and 76 total menus. These counts describe the provider’s returned menu. Each snapshot row records its clock, the next available clock, pair coverage and a specific gap.

[All 1,020 subscription game-markets and clocks](subscription-coverage.csv) · [Frozen and same-season subscription scorecards](subscription-scorecard.csv)

## Historical features, models and cross-sport tests

The owner repriced the saved NBA forecasts, reviewed 5,808 archived model ledgers across 10 families and 37 feature sets, and checked 28 calibration policies, 24 negative controls, 90 original ablation rows, 16 training-screen recipes and 389 paired contrasts. The newly tested registered methods include earlier quotes on the same contract and alternate-price curves. The archive combinations produced 34,464 scorecards and 9,991,728 decisions, with zero base-model refits. These decision counts overlap on common NBA games.

The feature inventory names seven families needing additional NBA inputs or qualification. Those include possession and free-throw reconciliation, availability and minutes, five-player stints, and historical event clocks. The donor table documents register entries through 117 and identifies the methods with actual NBA receiver grades.

[Registered receiving methods and donor coverage](market-receivers.md) · [99 new or recovered receiving scorecards](market-receiver-scorecards.csv) · [Specific feature inputs](feature-input-gaps.csv)

[74 receiving scorecards, the independent payout audit and the NBA applicability of the FBS weather result](postfreeze-340.md)

[Conditional payout bounds across 12,479 unresolved native rivals](conditional-grid-340.md) · [Archive counts and evidence fingerprints](conditional-grid-340.json)
