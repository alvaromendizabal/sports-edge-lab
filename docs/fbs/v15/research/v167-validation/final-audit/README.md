# Historical FBS model and source coverage

Through December 7 at 4:02 p.m. Pacific, the shared transfer ledger contained **79 unique records**. Its first 74 entries match the V166 donor crosswalk record for record. Five were added. The table identifies where each was tested. Counts refer to decisions, cards or games as labeled, and the same game can appear in multiple experiments. [Pinned ledger](https://github.com/alvaromendizabal/sports-edge-lab/blob/7b94bd117743fce3651f47d89d59a1a7391d1b5e/protocols/v15/transfer-ledger.jsonl) · [Original 74-entry crosswalk](../../v166-validation/transfer-inventory.csv)

| Added method or control | Receiving project | Held result |
|---|---|---|
| Weekly selection using earlier disagreement between 13 model families | FBS | 280 comparisons, 322,504 held decisions across 2025–26. The 2025-selected rules scored 685/901 winners, 327/658 certified spreads and 310/606 certified totals in 2026. |
| Complementary native winner prices | FBS | Authenticated pairs for 36 additional games. The fixed model scored 587 to Kalshi’s 620 on the expanded 816-game comparison. |
| Separate team-scoring tails from NBA and men’s college basketball | FBS | The primary 2026 total scored 287/606 to Kalshi’s 300/606. All 12 annual cards trailed their matched controls. |
| FBS chronological team-points models and forecast pools | NBA | NBA tested six FBS procedures plus a panel rule on basketball. Its retrospective spread maximum was 152/257 to 146/257 for Kalshi. |
| Saved football models, bookmaker lines and conference-specific score errors | FBS | An independent reconstruction reproduced 570 annual cards and 328,263 held decisions. |

[Family routing and winner controls](../../v166-validation/README.md) · [Team-total tail results](../../v166-validation/strict-tail/strict-tail.md) · [Bookmaker and conference results](../book-conference/README.md)

## What the historical models established

The saved archive covers 2,700 fitted prediction artifacts from seven distribution campaigns, 39,232 annual spread and total scorecards, 76 paired feature removals, 1,485 historical spread policies, six archive ensemble methods and 60 weekly policies. The earlier inventory identifies calibration, blend and feature-selection tests. Some scorecards use the fixed forecast when the archived forecast lacks a qualified issue time. In the five-campaign 2026 panel, 2,670 of 3,384 cards in each certified line market had at least one timely direct call. [Methods, dates and direct-call coverage](../../v166-validation/historical-methods-inventory.md)

The bookmaker and conference study selected its recipes using 2025 results. Winner reached 70% on all completed games. Spread and total remained below 70% on certified contracts.

| 2026 market | Selected model | Matched model | Matched Kalshi |
|---|---:|---:|---:|
| Winner | 693/901 (76.9%) | 579/780 | 591/780 |
| Certified spread | 333/658 (50.6%) | 333/658 | 331/658 |
| Certified total | 288/606 (47.5%) | 288/606 | 300/606 |

Removing the preseason conference feature from the primary recipe added three correct winners, 14 spreads and ten totals. Adding the dated sportsbook features improved winners by 28 and spreads by eight while costing ten correct totals. These comparisons kept the model, prior-game eligibility, fallback and held contracts fixed. [Paired feature removals and prospective issue](../book-conference/README.md)

Fully dated, paired tests still require inputs for pace, explosive plays, returning production, transfers, starter and coaching changes, player availability and game-day weather. The availability pilot directly covered 27 games and the play-efficiency transfer covered 427. The two-prior-season selection rule also lacks a qualified 2024 native population. These gaps limit claims about the best model across all historical proposals. [Historical feature and selection inventory](../../v166-validation/historical-methods-inventory.md)

## Fixture and quote coverage

The published season file contains **949 unique fixture slots**. It covers 901 completed games, 41 upcoming games with named teams and seven postseason games awaiting participants. Both venue boards carry three market rows per outstanding slot, or 144 per board. Only Navy at Army falls in the December 7–14 Pacific reporting window. [Season census](../../../current/season.csv) · [Rolling weekly picks](../../../forward/week.md)

| Immutable December 7 edition | Named games with winner picks | With spreads | With totals |
|---|---:|---:|---:|
| Kalshi at 23:51 UTC | 41/41 | 5/41 | 1/41 |
| DraftKings via The Odds API at 23:54 UTC | 41/41 | 41/41 | 41/41 |

Both editions issued Navy, Army +1.5 and Over 37.5 for Navy at Army. Kalshi’s quotes were timestamped 23:51:28 UTC and the three issue times were 23:51:28.654756, 23:51:28.752408 and 23:51:28.851744 UTC. DraftKings’ quote was timestamped 23:50:18 UTC and its three selections were issued at 23:54:39.381172 UTC. Each timestamp precedes kickoff. The rolling weekly page can contain later issues. [Native issues](../../../forward/pregame-20261207T235129Z-04646dec/all-upcoming.csv) · [DraftKings issues](../../../forward/pregame-20261207T235439Z-draftkings/picks.csv)

All 901 completed games have a historical DraftKings source row in the V167 provider audit. Native certification requires a signed contract and proof that its lower-paying price wins the full native menu at exact T−15, with ties resolved under the owner rules. The 2026 certified populations in the production return are 658/901 spreads and 606/901 totals. A bookmaker snapshot, an incomplete native menu or a successful HTTP response alone cannot establish the winning native contract. [Provider-source reconciliation](../provider-source-coverage.md) · [Native uncertainty and possibilities](../README.md)
