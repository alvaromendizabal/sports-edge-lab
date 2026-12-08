# NBA three-market validation on the same fixtures

Winner, spread and total all had a matched exact T−15 price and settled native contract on **338 of 340 completed NBA fixtures**. Requiring market-wide proof of both the spread and the total leaves **114 fixtures**. Every number in a row below uses the same fixtures, selected contracts, native side orientations and final settlements as its Kalshi comparison.

| Common fixtures | Market | Best previously observed model | Kalshi | Primary prior-season global selection | Prior-season B101 selection |
|---|---|---:|---:|---:|---:|
| 338, best observed spread and total | Winner | 233/338 | 225/338 | 208/338 | 208/338 |
| 338, best observed spread and total | Spread | 195/338 | 184/338 | 161/338 | 161/338 |
| 338, best observed spread and total | Total | 202/338 | 193/338 | 193/338 | 193/338 |
| 114, certified spread and total | Winner | 81/114 | 81/114 | 66/114 | 66/114 |
| 114, certified spread and total | Spread | 60/114 | 61/114 | 64/114 | 59/114 |
| 114, certified spread and total | Total | 65/114 | 64/114 | 60/114 | 60/114 |

The winner leader and Kalshi both reached 71.1% on the 114-game intersection. The same leader scored 68.9% on all 338 matched winners. Neither line market reached 70% on either intersection. All three exposed selections were correct together on 72/338 games and 17/114 games. Kalshi called all three correctly on 78/338 and 29/114.

The exposed policies are the ones already published on their full individual market populations. They were chosen after comparison with the 2026–27 outcomes. We carried those identical decisions onto the intersection without selecting a new winner there. The primary historical procedure used 50/50 validation-season weighting for winners. The line policies had priced validation contracts only in 2025–26. The B101 column follows the original frozen selection, including its market fallback when selected. The downloadable scorecards preserve the policy ID, earlier weighting, paired disagreements, eligible rows, Wilson interval and additional correct calls needed for 70%.

The observed and certified groups overlap. The remaining two games in the observed comparison were Brooklyn at Chicago and Golden State at New Orleans. Both had established winners but lacked exact two-sided control prices. The certified comparison excludes 226 fixtures, including games where one of the two market-wide ranks remained unresolved.

An independent recount used all 1,700 native target and settlement records from the production evidence archive. It regraded native YES/NO from the official scores, verified the shorter-payout side from the recorded purchase asks, and checked every individual decision against its original game, ticker and contract fingerprint. The matched scorecard and full-fixture inventory reproduced the December 8 production release byte for byte.

[All scored policies](summary.csv) · [Exact fixture counts and fingerprints](cohorts.csv) · [Every fixture and its coverage reason](fixture-coverage.csv) · [How many games had all three correct](three-market-results.csv) · [Input and output hashes](verification.json) · [Independent recount](independent-recount.json) · [Full published NBA scorecard](../owner-scorecard.md)
