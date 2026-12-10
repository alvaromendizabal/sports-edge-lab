# NFL held-out validation and upcoming picks

[Later validation and 10:44 p.m. weekly picks](../v15-validation-20261206-2244/README.md)

**192 NFL games had finished as of Sunday, December 6.** On those games the strongest observed spread policy got 106 right and the strongest total policy got 107 right. Their respective Kalshi controls got 99 and 101 right on exactly the same contracts. The 70% threshold is 135 correct in each market. Selecting these leaders after reviewing the season exposes their 2026 records to selection.

| Market and line evidence | Model correct / graded | Model accuracy (95% Wilson) | Matched Kalshi | Model only / Kalshi only right | More correct for 70% |
|---|---:|---:|---:|---:|---:|
| Winner, verified | 132/191 | 69.1% (62.2–75.2%) | 129/191 | 4 / 1 | 2 |
| Spread, best observed pair | 106/192 | 55.2% (48.1–62.1%) | 99/192 | 26 / 19 | 29 |
| Spread, best pair proven across menu | 97/178 | 54.5% (47.2–61.6%) | 91/178 | 25 / 19 | 28 |
| Total, best observed pair | 107/192 | 55.7% (48.7–62.6%) | 101/192 | 33 / 27 | 28 |
| Total, best pair proven across menu | 96/175 | 54.9% (47.5–62.0%) | 89/175 | 32 / 25 | 27 |

Every final has a verified spread pair and a verified total pair. Fourteen spread menus and seventeen total menus have an unresolved rival. The Giants–Commanders tie accounts for the single ungraded team winner. All 272 regular-season fixtures are visible, including the 80 still to play. Postseason fixtures enter as played. The team-correction policy led spreads and tied for the winner lead. The compact sport-plus-market policy led totals. The week-cluster 95% intervals for advantage over Kalshi span −1.1 to +9.1 percentage points on spreads and −5.9 to +11.3 on totals. Validation has yet to establish a superior policy prospectively.

All 272 fixtures (unavailable public artifact; original target: `season-fixtures.csv`) · Every missing or pending game and market (unavailable public artifact; original target: `missing-games.csv`) · Direct/fallback counts, paired results and uncertainty (unavailable public artifact; original target: `matched-leaders.csv`) · [Preserved 191-final edition](../v15-validation-191-20261206/README.md)

At exactly 900 seconds before scheduled kickoff, the selector chooses one full-game contract per line market by maximizing the smaller of its two reciprocal buy-ask payouts, then the larger, then ascending native ticker. It applies no payout floor or cap. Every model and Kalshi receive the same signed line and settlement. Kalshi picks the shorter gross payout and breaks ties with native NO. The observed and certified grades use the same contract wherever both are available.

[Mobile dashboard with both forecast boards](index.html)

## Why changing between the model and Kalshi cannot reach 70% on these games

On 67 of 192 spreads and 58 of 192 totals, the model and Kalshi picked the same losing side. Even with advance knowledge of every outcome where they disagreed, choosing the better of those two sides would yield at most **125/192 spreads** and **134/192 totals**. Each market requires 135 correct. The quarterback challenger caught 23 of the shared spread misses and 32 of the shared total misses. Switching to it wholesale also lost 36 spreads and 47 totals that both incumbents got right. This arithmetic uses settled validation games and supplies no new forecast.

Matched common misses and recoveries by each challenger (unavailable public artifact; original target: `joint-error-ceiling.md`)

## Picks for December 6–13

The 27 games have 81 named picks under the saved score-distribution policy. For Sunday’s 12 finished games it scored **7/12 winners, 3/12 spreads and 7/12 totals**. Kalshi scored 7, 3 and 8. Eleven games use retrospective side replays. The Houston–Pittsburgh sides were issued 78.824 seconds after cutoff and before kickoff. Those Sunday records describe the timing and accuracy of that policy.

For the 15 future games, a second board now shows the picks of the season-leading policies. Their original forecasts were recorded at 10:14 p.m. Pacific with the 10:08 p.m. quotes. These leaders disagree with the saved score-distribution board on eight spreads and seven totals. At issue their forward grade count was zero. For Dallas at Seattle, Monday at 5:00 p.m. Pacific is the decision deadline. The leaders’ early picks are Seattle to win, Dallas +6.5 and Over 51.5. The saved distribution picked Seattle to win, Seattle −6.5 and Under 51.5. The final native pair and sides can change by T−15.

All 15 future leader previews (unavailable public artifact; original target: `leader-previews.md`) · All 27 games, plus December 14 (unavailable public artifact; original target: `weekly-picks.md`) · Sunday side-by-side grades (unavailable public artifact; original target: `sunday-pick-grades.csv`) · Schedule and native quote clocks (unavailable public artifact; original target: `board-receipt.json`)

## What the additional comparisons established

The new quarterback and opponent model used NFL team offense and defense, projected starters, home field and rest as known before the start of each validation week. Four fixed policies used those signals. The primary market blend got 126/191 winners, 89/192 spreads and 84/192 totals. Its team-only counterpart got 126, 91 and 99 right. The transferred NCAA women’s basketball rule used Kalshi when a forecast was within two football points of the selected line. It scored 97/192 in each line market. Both studies kept the existing leaders. All new 2026 results are held-week replays after earlier exposure to the season. Flipping held settlements in the qualification tests left the predictions unchanged.

Quarterback study and four fixed policies (unavailable public artifact; original target: `qb-validation.md`) · Matched head-to-heads against incumbents (unavailable public artifact; original target: `qb-incumbent-comparison.csv`) · Cross-sport validation (unavailable public artifact; original target: `close-gate.md`) · Source clock and signed settlement audit (unavailable public artifact; original target: `clock-and-orientation.json`) · [Earlier registered portfolios](../v15-validation-192-20261206/README.md)

## Historical validation and owner return

The December 6, 9:52 p.m. production run finished at 10:15 p.m. Pacific. Its verified 1,670-file return added 13 held-out 2025 game-market grades, bringing the total to 59 of 69 registered rows. Ten remain blocked by source evidence. The historical baseline scored 13/20 winners, 10/19 spreads and 10/20 totals. The matched market scored 13, 10 and 13. The new quarterback model and cross-sport study also report their own results for the same available line markets. In 2024 the three inspected native series yielded zero matching games. The two-season 50/50 ranking and its alternative year weights are unavailable.

Five of the ten 2025 gaps lack proof of an open native contract. Three have newly recognized postseason wording that can be retried against native quotes. In the remaining two, the exchange’s written postseason round conflicts with the official fixture. All gaps stay visible. Certification applies to the selected line. Evidence for a proven-best policy remains insufficient.

Historical matched scores (unavailable public artifact; original target: `historical-2025-scorecard.csv`) · Every historical fixture and market, including all outside the registered panel (unavailable public artifact; original target: `historical-2024-2025-all-games.csv`) · Catalog matches by season (unavailable public artifact; original target: `historical-season-fixtures.csv`) · Each graded historical contract (unavailable public artifact; original target: `historical-2025-matched.csv`) · All ten registered source blockers (unavailable public artifact; original target: `historical-2025-registered-unresolved.csv`) · Verified production return (unavailable public artifact; original target: `verified-owner-return.json`)

## Three additional postseason contracts recovered

After the production run, a bounded recovery independently graded three more 2025 postseason contracts. The saved forecast picked Denver −2.5 correctly against Buffalo, Over 44.5 correctly in that game, and New England +4.5 incorrectly against Seattle. All three selected lines were certified best across their native menus. Seattle won 29–13. The saved forecast missed a spread the market got right. All 59 previous grades reproduced.

The latest historical sample now has **62 of 69 registered game-markets graded** with seven blocked. On observed lines the frozen 2024-only forecast scored **13/20 winners, 11/21 spreads and 11/21 totals**, against Kalshi's **13, 11 and 14**. On market-wide certified lines the counts are **13/20, 10/20 and 11/20**, against **13, 10 and 13**. The preceding production report and the separately qualified additions retain their own provenance. The 2024 denominator remains zero.

Named selections and native settlements (unavailable public artifact; original target: `historical-postseason-contracts.csv`) · Full qualification and matched counts (unavailable public artifact; original target: `historical-postseason-qualification.json`) · Native source dates and evidence digests (unavailable public artifact; original target: `historical-postseason-sources.json`)

The quarterback challenger was replayed without a refit on the 62-row sample. It picked 11/21 observed spreads and 13/21 totals correctly. The cross-sport rule scored 12/21 and 13/21. Both were compared to Kalshi’s 11/21 spreads and 14/21 totals. The source gaps and 23-fixture registration limit the reach of these historical comparisons.

Latest historical fixture and gap ledger (unavailable public artifact; original target: `historical-2024-2025-all-fixtures-with-qualification.csv`) · Frozen historical forecast (unavailable public artifact; original target: `historical-2025-scores-with-qualification.csv`) · Quarterback model (unavailable public artifact; original target: `qb-2025-supplement.csv`) · Cross-sport rule (unavailable public artifact; original target: `close-gate-2025-supplement.csv`)

## Qualified owner release

The new executable displays the verified best-observed records at startup. It checks the underlying fixture, quote, settlement and policy identities before reusing the prior scorecard. The earlier startup display showed the saved forecast with fallback (129 winners, 99 spreads, 100 totals). The validated file and the frozen cohort share the same source records for the strong-policy comparison.

The final release reproduces all 62 historical grades from the verified production return and read-only exchange evidence. Three newly recognized postseason cases are recomputed from authenticated responses, with each grade compared to its previously frozen contract, probability and settlement. Seven registered historical game-markets remain blocked. A malformed clock or missing target now leaves the individual game-market unresolved while other games can still be graded. All 45 original forward picks retained their identities.

Both cold and warm checks ran in the existing SageMaker Space. The cold check completed 349 tasks, with 8 new products and 341 reused. The warm check completed 349, with 3 new and 346 reused. Both reconstructed the returned files. The package has matching Space and S3 SHA-256 **`df17416a9a256700e2431fe4e855b89c2479f71379001ba29d1b6996492d37c7`**. The owner controls the main launch.

Final executable and verification evidence (unavailable public artifact; original target: `release-verification.json`) · Forward grading integrity checks (unavailable public artifact; original target: `forward-input-verification.json`) · Earlier engineering qualification (unavailable public artifact; original target: `release-verification-2215-baseline.json`)
