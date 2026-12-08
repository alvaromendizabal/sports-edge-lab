# NBA weekly performance and FBS model transfers

The full 2026–27 validation ledger has **340 completed games and 1,020 matched winner, spread and total contracts**. The latest owner return began at 12:22 p.m. Pacific on December 8. Repricing 49,082 saved forecast rows reproduced every original side, probability, settled grade and source fingerprint. The FBS transfers added 30 full-season comparisons. Their highest winner, spread and total counts were 228, 191 and 192 on 340 games. [Full season and every fixture](../../2026-12-08/season-results.md) · [Performance by Pacific week](weekly-performance.csv) · [Repricing receipt](repricing-receipt.json)

| Market | Season-wide best observed, correct / graded | Matched Kalshi | Additional correct calls needed for 70% | Same model on the 114 games with proof in all three markets | Same 114 games, Kalshi |
|---|---:|---:|---:|---:|---:|
| Winner | 235/340 (69.12%) | 226/340 (66.47%) | 3 | 82/114 | 81/114 |
| Spread | 196/340 (57.65%) | 185/340 (54.41%) | 42 | 59/114 | 61/114 |
| Total | 204/340 (60.00%) | 195/340 (57.35%) | 34 | 63/114 | 64/114 |

The winner representative is the weekly archive-family probability correction. The full weekly correction ties it on all 340 games. The spread model blends the eight-game team scoring tail with Kalshi. The total representative is the rest-only XGBoost model with an alternate-curve fallback, tied with two linear variants. The 114-game intersection requires an exact winner price and proof that the selected spread and total each maximized the smaller gross payout over the entire market. It holds the season representatives fixed. Across the individual proof panels, the season representatives earned 151/259 spreads and 71/126 totals. Rescanning the original registered candidates on each individual proof panel yielded 155/259 and 74/126. Those narrower groups can have different leaders. No new receiving rule has an independently issued result or an established predictive lead. [All 340 fixture memberships](fixture-evidence.csv) · [Fixed models by evidence cohort](current-leaders-common-fixtures.csv) · [Earlier leaderboard](../../2026-12-08/season-results.md)

## How the new methods performed

| Prior-season method transferred to NBA | Winner / 340 | Spread / 340 | Total / 340 |
|---|---:|---:|---:|
| Matched Kalshi | 226 | 185 | 195 |
| Market-only probability correction | 226 | 182 | 169 |
| Correction with eight games of NBA team scoring | 227 | 189 | 167 |
| Correction with opponent-adjusted eight-game scoring | 226 | **191** | 168 |
| Median of the two prior-nominated families, recorded by T−120 | 226 | 175 | **192** |
| Median of the three prior-nominated families, recorded by T−120 | **228** | 169 | 190 |
| Median of all eight families, recorded by T−120 | 226 | 175 | 182 |

The opponent-adjusted team points model gained six spread calls over Kalshi. A 10,000-draw paired bootstrap over 47 Pacific game dates put its nominal 95% difference at −4.17 to +7.73 percentage points. The correction missed 27 more totals than Kalshi. Each eight-game score source met its T−120 sport-input deadline on 330 of 340 games per market. The prior-season fits used 1,060 winner contracts, 1,071 spread contracts and 1,066 total contracts. None of the archived ridge input timestamps in this specific receiver passed T−120. Its price correction takes the registered zero-difference fallback. [All 120 scorecards](scorecards.csv) · [Uncertainty and Brier scores](paired-uncertainty.csv) · [Sport input coverage](support.csv)

The family median requires all nominated families. The chronological archive supplied all eight sources on 319 games per market, and 110 games had a recorded source meeting the stricter T−120 deadline. Reducing the family count changed the direction on some games, while the number of games with direct inputs stayed the same. The forward eligibility of an old component and the December 8 reconstruction of a new rule have separate issue times. The earlier ten-family election was recounted from its 6,120 original ballots. All 340 games had a paired winner market, so the FBS fallback for an unpriced winner had zero opportunities to change an NBA call. [Family nominations fixed on 2025–26](prior-family-ranks.json) · [Returned ten-family election](returned-family-election.csv) · [Dispositions for register entries 209–213](register-209-213.csv)

The registration froze before the new comparisons ran. Prior examination of this season makes these retrospective, selection-exposed validation estimates. Every one of the 10,200 new held decisions was joined independently to its selected ticker, fingerprint, cutoff, actual quote time, Kalshi side and settlement. A second optimizer reproduced all 4,080 directions in the prior-season probability corrections. The decisions are available in a compressed CSV. [Frozen registration](registration.md) · [All per-game decisions](decisions.csv.gz) · [Independent verification](verification.json)
