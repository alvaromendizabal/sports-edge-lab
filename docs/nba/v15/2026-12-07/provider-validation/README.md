# NBA historical provider-price validation

The Odds API returned Kalshi winner, spread and total prices for all 336 completed 2026–27 games in this review. Each snapshot was the latest available before the official T−15 decision, 4 minutes 23–24 seconds earlier. We selected each spread and total from the canonical and alternate markets by its highest smaller gross payout, with no floor or cap. Equal smaller payouts were resolved by the larger counterpart payout and then by ticker. The exact T−15 Kalshi comparison uses its own price and selection for each game. [Exact-cutoff report](../expanded-studies/README.md) · [Upcoming picks](../upcoming.md) · [Coverage for every final](completed-fixtures.csv)

| Provider snapshot population | Best tested | Matched shorter-payout market | Direct model / market fallback |
|---|---:|---:|---:|
| Winner, both offers positive size | 229/333 | 222/333 | 107 / 226 |
| Winner, all displayed prices | 230/336 | 223/336 | 110 / 226 |
| Spread, best observed | 192/336 | 180/336 | 336 / 0 |
| Total, best observed | 200/336 | 191/336 | 110 / 226 |

These are the highest retrospective results after comparing methods on the current season. The eight-game team-score model blended with the market led spreads. A saved linear forecast led totals. On the 336-game population, reaching 70% required 44 more correct spread picks and 36 more correct total picks. The provider quoted the two winners as separate team YES contracts. Three games had zero displayed size on one team. The team was Phoenix when Dallas visited, New Orleans when Phoenix visited, and Detroit when Orlando visited.

### Earlier-season choices

We also tested the methods previously selected using earlier NBA seasons. Each choice was frozen before its performance on these provider-priced contracts was measured. The winner methods selected using one and two earlier seasons each scored **223/333** against **222/333** with positive size, and **224/336** against **223/336** using all displayed prices. Both used direct forecasts for all held winners.

| Population used to choose the method in 2025–26 | Held provider result | Matched market | Direct model / market |
|---|---:|---:|---:|
| Previously best-observed spreads | 156/336 | 180/336 | 319 / 17 |
| Previously proven-best spreads | 181/336 | 180/336 | 336 / 0 |
| Previously best-observed totals | 191/336 | 191/336 | 0 / 336 |
| Previously proven-best totals | 172/336 | 191/336 | 319 / 17 |

Each line nominee was tested on all 336 held games. The older 2024–25 archive had zero matched spread or total contracts for a two-year choice. The official owner also publishes its canonical accuracy and Brier rankings. [Canonical earlier-season rankings](../expanded-studies/canonical-prior-season-ranking.csv)

### Contract coverage

The source supplied 10,349 positive-size spread pairs and 9,069 total pairs. All listed contracts in the returned menus had paired positive-size offers on 104 spread and 76 total fixtures. The other fixtures retain the best pair observed. The provider and exact Kalshi selections agreed on 297/336 observed spreads and 290/336 observed totals. They agreed on 236/258 spreads and 122/126 totals with independently proven exact Kalshi selections. No provider snapshot supplied a new exact cutoff observation.

The no-refit replay covered original score laws, 5,808 archived point-forecast settings and registered cross-project procedures. Independent checks reproduced all 1,341 leader sides and their direct/fallback assignments across the overlapping winner panels and the two line markets. [Matched native results and historical methods](../expanded-studies/README.md)

### Validation of saved model families

On the 336-final checkpoint the owner recovered 758 verified provider responses across 211 cutoff times. A separate replay froze six families using earlier NBA seasons and graded the saved decisions on the same 2026–27 provider contracts. The independent check reproduced all 116 graded scorecards, 30 feature comparisons and 16 calibration comparisons. The two-model agreement choices reached 221/333 winners, 175/336 spreads and 169/336 totals. Their matched Kalshi controls reached 222/333, 180/336 and 191/336. [Earlier-season model families and controlled comparisons](odds-family-historical.md)

On these finals the native archive held exact pairs for 6,904 of 11,760 listed spreads and 8,683 of 53,236 listed totals. Individual rival quotes and bounds still established the best payout on 258 spreads and 126 totals. [All listed strikes and missing exact pairs](../../owner-runs/20261208T014437.421266Z-22b4d9/shareable/exact-cutoff-strikes.csv.gz) · [Every final and its selected market](completed-fixtures.csv)
