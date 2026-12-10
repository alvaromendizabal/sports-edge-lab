# NFL V15 validation through 192 finals

The registered weekly selector got **125 of 191 winners (65.4%), 94 of 192 spreads (49.0%), and 105 of 192 totals (54.7%)**. The fixed Kalshi control got 129, 99, and 101 right on the identical games and contracts. Totals gained four correct picks against the control. All three markets remain below the 70% goal on the full observed population.

Latest saved-model picks (unavailable public artifact; original target: `latest-pregame.md`) · Frozen leader picks on the same quotes (unavailable public artifact; original target: `frozen-leader-pregame.md`) · All 272 regular-season fixtures (unavailable public artifact; original target: `../v15-validation/season-fixtures.csv`) · Coverage gaps and pending games (unavailable public artifact; original target: `../v15-validation/missing-games.csv`)

## Which weekly rule was tested?

Before each held week's first T−15, the retrospective rule selected an original-direction saved forecast separately for winners, spreads and totals, using only earlier settlements. The candidate pools contained 320, 400 and 160 choices, respectively. The first four weeks used the registered market fallback. Later weeks also used that fallback when inputs for the selected forecast were missing.

The December 7 production return preserved 39 weekly decisions across 13 weeks. For week one, all three histories were empty. For the other 36 decisions, the latest eligible settlement preceded the first held cutoff by at least 44 hours and 19 minutes. All 39 cutoffs matched the season schedule. These are reconstructed weekly decisions. Earlier inspection of 2026 outcomes influenced the research design. Weekly decisions and source clocks (unavailable public artifact; original target: `weekly-freezes.csv`) · Method and original registration (unavailable public artifact; original target: `../v15-validation-20261206/validation.md`)

| Market and line coverage | Correct / graded | Accuracy (95% Wilson) | Kalshi | Model only / Kalshi only correct | More correct for 70% |
|---|---:|---:|---:|---:|---:|
| Winner | 125/191 | 65.4% (58.5–71.8%) | 129/191 | 3 / 7 | 9 |
| Spread, best observed | 94/192 | 49.0% (42.0–56.0%) | 99/192 | 15 / 20 | 41 |
| Spread, market-wide certified | 86/178 | 48.3% (41.1–55.6%) | 91/178 | 15 / 20 | 39 |
| Total, best observed | 105/192 | 54.7% (47.6–61.6%) | 101/192 | 31 / 27 | 30 |
| Total, market-wide certified | 92/175 | 52.6% (45.2–59.8%) | 89/175 | 29 / 26 | 31 |

## Highest counts after reviewing the policies

NFL team correction tied for the most correct winners and led on spreads. The compact NFL sport-plus-market portfolio led on totals. The intervals below describe the selected policies’ observed accuracy. The existing week-block 95% intervals for their observed advantage over Kalshi span −1.1 to +9.1 percentage points on spreads and −5.9 to +11.3 points on totals. The independent forward sample has zero settled grades.

| Market and line coverage | Correct / graded | Accuracy (95% Wilson) | Kalshi | Model only / Kalshi only correct | More correct for 70% |
|---|---:|---:|---:|---:|---:|
| Winner | 132/191 | 69.1% (62.2–75.2%) | 129/191 | 4 / 1 | 2 |
| Spread, best observed | 106/192 | 55.2% (48.1–62.1%) | 99/192 | 26 / 19 | 29 |
| Spread, market-wide certified | 97/178 | 54.5% (47.2–61.6%) | 91/178 | 25 / 19 | 28 |
| Total, best observed | 107/192 | 55.7% (48.7–62.6%) | 101/192 | 33 / 27 | 28 |
| Total, market-wide certified | 96/175 | 54.9% (47.5–62.0%) | 89/175 | 32 / 25 | 27 |

Ten matched scorecards with losses, direct picks and fallbacks (unavailable public artifact; original target: `validation-scorecard.csv`) · [Week-block uncertainty and policy comparisons](../v15-validation-192-20261206/README.md)

## Exact-cutoff coverage and original issues

Pregame official NFL and club publications establish the scheduled start used for **all 192 finals**. We compared the 576 sealed market cutoffs with each game's published kickoff minus 900 seconds. The May 14 league schedule supplies the matching start for 185 games. Later official notices or pregame guides establish the seven revised starts across weeks 5, 9, 11 and 12. All 192 schedule witnesses and the seven revisions (unavailable public artifact; original target: `schedule-witnesses.csv`)

The 10:52 a.m. Pacific December 7 owner return covers 192 completed fixtures, 80 scheduled regular-season fixtures, and zero completed postseason games. The Giants–Commanders tie has no winning team. The other 191 winners and all 192 spreads and 192 totals matched native settlements and official scores. Each model and the control received the same native contract and signed terms.

For completed games, the selector uses both native purchase asks at scheduled kickoff minus 900 seconds. It ranks full-game spreads and totals separately by the larger of the two asks, smallest first, then by the smaller ask, then by ascending native ticker. This maximizes the lower gross payout with no floor or cap. The control takes the shorter gross payout and native NO on a tie. A possible better rival remains unresolved on 14 spreads and 17 totals across 26 games. The certified subsets retain the identical observed contracts. Missing rival tickers and evidence hashes (unavailable public artifact; original target: `../v15-validation-20261206-2244/certificate-gap-audit.csv`) · [Exact target specification](../../../../../protocols/v15/target.md)

The NFL calendar has six wild-card slots on January 16–18, four divisional slots on January 23–24, two conference championship games on January 31, and Super Bowl LXI on February 14. Those 13 slots belong to the 2026 season. The December 7 fixture request yielded no verified team pairings for those slots. The regular-season ledger retains 24 future games with kickoff time TBD. [NFL playoff calendar and slot count](../t15-20261206/POSTSEASON_CALENDAR_AUDIT.md)

Eleven December 6 finals had forecasts issued before cutoff and side decisions reconstructed after settlement. Houston–Pittsburgh had a forecast issued at 11:54:59 a.m. Pacific on December 6, an exact native cutoff at 5:05 p.m., and three saved sides issued at 5:06:18.824 p.m., before the 5:20 p.m. kickoff. The forward record preserves December 6's 7:10:13 p.m. conditional commitments on 700 listed contracts across 15 fixtures and the separate 10:14:01 p.m. leader issues. Grading those issues requires a match to the actual fixture, cutoff, ticker, and native terms. At the production snapshot, zero of the 15 fixtures had a settled forward grade. Original twelve-game issue classes (unavailable public artifact; original target: `../v15-forecast-validation-20261206-2210/clock-and-orientation.json`) · Houston–Pittsburgh issue clocks (unavailable public artifact; original target: `../v15-validation-192-20261206/owner-issue-and-history.json`) · Forward commitment (unavailable public artifact; original target: `../v15-validation-191-20261206/forward-receipt.json`) · Original 15-game leader issues (unavailable public artifact; original target: `../v15-forecast-validation-20261206-2210/leader-previews.md`)

The earlier 179- and 180-game winner releases retain eleven feature-clock warnings referenced by the NFL owner master. Those flags concern input availability for the inherited winner forecasts. The eleven December 6 side replays above have a separate issue-time audit. Both retain their original timing classifications. [NFL owner history and clock exceptions](../../../../../protocols/v15/nfl/owner.md#resume-from-evidence-already-purchased)

Completed-game forecast, original side and replay clocks (unavailable public artifact; original target: `completed-issue-clocks.csv`)

## Earlier-season validation

The production return now has **99 of 855** observed game-market grades in 2025, covering **55 of 285** regular-season and postseason fixtures. The earlier edition had 66 grades. The frozen 2024-only NFL model recorded the following retrospective validations.

| Market and line coverage | Correct / graded | Accuracy (95% Wilson) | Kalshi | More correct for 70% |
|---|---:|---:|---:|---:|
| Winner | 25/39 | 64.1% (48.4–77.3%) | 25/39 | 3 |
| Spread, best observed | 17/38 | 44.7% (30.1–60.3%) | 18/38 | 10 |
| Spread, market-wide certified | 16/33 | 48.5% (32.5–64.8%) | 16/33 | 8 |
| Total, best observed | 12/22 | 54.5% (34.7–73.1%) | 14/22 | 4 |
| Total, market-wide certified | 12/21 | 57.1% (36.5–75.5%) | 13/21 | 3 |

Of the 756 outstanding 2025 game-markets, 659 await native evidence, 87 were deferred by the shared source limit, six need a prior kickoff-schedule witness, and four have unresolved contract evidence. Across 285 fixtures in 2024, the three inspected native series yielded zero matched games. The 50/50 two-season historical ranking and its alternative year weights therefore remain unavailable. 2025 matched scorecard (unavailable public artifact; original target: `historical-2025-scorecard.csv`) · All 855 registered 2025 game-markets (unavailable public artifact; original target: `historical-2025-coverage.csv`)

## Cross-sport methods on NFL games

The FBS earlier-settlement weighting rule recorded 127/191 winners, 91/192 spreads, and 85/192 totals on the 2026 observed contracts. Its controls recorded 129, 99, and 101. A separate score-history method transferred from women's and men's NCAA basketball completed 34 NFL jobs, including six new comparisons and 28 reused results. Blending its football forecast equally with the native market tied the observed winner lead at 132/191, with eight gains and five losses versus Kalshi. It scored 93/192 spreads and 90/192 totals on those contracts. Neither transfer improved the incumbent spread or total record. FBS-to-NFL comparison (unavailable public artifact; original target: `../v15-validation-20261206-2244/fbs-transfer-repaired-2026.csv`) · NFL score-history comparison (unavailable public artifact; original target: `../v15-validation-192-20261206/transfer-validation.csv`)

Verified production publication (unavailable public artifact; original target: `../v15-validation/sync-receipt.json`) · Rechecked populations, chronology and source hashes (unavailable public artifact; original target: `validation-audit.json`)

## New comparison on the same contracts

A single agreement rule required the weekly team model and the weekly sport-plus-market portfolio to agree before changing the shorter-payout side. Its held-week decisions produced **127/191 winners, 100/192 spreads and 101/192 totals**. On spreads it gained nine picks and lost eight against Kalshi. On totals it gained 18 and lost 18. On certified contracts it scored 92/178 spreads against 91 and 90/175 totals against 89. These are retrospective results with previous season exposure and zero independent grades. The separate recipe was fixed before this comparison ran. The SHA-256 registration digest is `8d1edb2e4db03fd30f3d9d28a14684cfea4f857f2a58c31c4145840ce49dda75`. Matched counts and intervals (unavailable public artifact; original target: `agreement-validation.csv`)

On December 7, 62 successful exchange responses rechecked all 31 open spread and total proofs. Exact-cutoff minute data and containing-hour quote bounds left 45 potentially better rival contracts unresolved. All 31 best-observed tickers were unchanged. Individual rivals, cutoff times and response hashes (unavailable public artifact; original target: `rival-evidence.csv`)

## Owner release and calendar

Cold and warm qualifications of the installed NFL executable completed on the owner Space. Each finished its bounded 352-task scientific queue with zero failed tasks. The cold run processed 382 archive tasks, and the warm run reused all 382. The warm invocation exited successfully in 54 seconds with the next game still hours away. Separate verification covered every member of each durable return and the identical Space and S3 executable bytes. The main production launch belongs to the owner. Qualification evidence (unavailable public artifact; original target: `qualification-public.json`)

December 7–14 pregame picks (unavailable public artifact; original target: `latest-pregame.md`) · 12:13 p.m. issue (unavailable public artifact; original target: `1213-pregame/latest-pregame.md`) · Following Monday–Sunday calendar (unavailable public artifact; original target: `following-week.md`)

Circa Million Week 13 closed Saturday, December 5. At the December 7 review, Week 13 was the newest official contest line sheet. Week 14 remains pending the official Thursday release. No new five-game card qualified for publication on December 7. [Official contest index](https://www.circasports.com/circa-million) · [Official Week 13 line sheet](https://www.circasports.com/wp-content/uploads/2026/12/Circa-Sports-Million-VIII-Contest-Point-Spreads-Week-13.pdf)
