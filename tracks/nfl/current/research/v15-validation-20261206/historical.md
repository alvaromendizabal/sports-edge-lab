# NFL 2024 and 2025 held-out validation

The 2024–2025 policy ranking remains provisional. The census covered 285 regular-season and postseason games in each season. Full pagination of the three native event series found no 2024-season event for any of those games. The catalog is scoped to the audited series and the documented team aliases. Each unmatched fixture and each ungraded matched event is retained in the [historical ledger](historical-fixtures.csv).

| NFL season | Native winner / spread / total events matched to fixtures | Winner / spread / total graded with held-out forecasts |
|---|---|---|
| 2024 | 0 / 0 / 0 of 285 each | 0 / 0 / 0 |
| 2025 | 280 / 284 / 284 of 285 each | 1 / 1 / 0 |

The 50/50 annual accuracy ranking, weighted Brier tiebreaker and four alternate annual weightings are unavailable. All require graded games in both years. A fixed two-game probe targeted the Dallas–Washington and Detroit–Minnesota Christmas games covered by the same preseason schedule announcement. The native archive returned HTTP 429 after two requests. A paced retry recovered the Dallas winner before a second HTTP 429. Both totals and the Detroit winner and spread remain unresolved. Most other 2025 events still require quote, terms and settlement recovery.

## Dallas at Washington, December 25, 2025

The NFL announced the 1 p.m. Eastern kickoff on May 14. At the 17:45 UTC decision deadline, the canonical winner contract was Dallas YES at $0.79 versus NO at $0.22, ticker `KXNFLGAME-25DEC25DALWAS-DAL`. Both native team markets specify half settlement on a tie. The two-sided prices on the canonical Dallas market establish the shorter-payout control. Native YES settled at 21:15:50 UTC.

The V15 observed and certified spread coincided at Dallas −9.5 YES for $0.49, paying 100/49 gross, and Washington +9.5 NO for $0.52, paying 25/13. The exhaustive two-part catalog yielded 17 open spreads, 13 exact minute-close pairs and four rivals whose native hourly bid/ask bounds established a larger maximum purchase ask than $0.52. Among exact pairs the winning ascending ask tuple was (13/25, 49/100, `KXNFLSPREAD-25DEC25DALWAS-DAL9`). Dallas won 30–23. Native NO settled at 21:35:59 UTC. [Official kickoff announcement](https://www.nfl.com/news/2025-nfl-schedule-release-cowboys-commanders-lions-vikings-netflix-christmas)

| 2025 retrospective validation | Pilot decision | Correct / wrong / graded | Matched Kalshi control | Model only / control only | Direct / fallback / missing on this target | 95% Wilson | Brier | More correct for 70% on graded set |
|---|---|---|---|---|---|---|---:|---:|
| Winner | Dallas, 57.20% given a decisive game | 1 / 0 / 1 | Dallas, 1/1 | 0 / 0 | 1 / 0 / 0 | 20.65–100% | 0.1832 | 0 |
| Spread, both target definitions | Washington +9.5, 71.00% | 1 / 0 / 1 | Washington +9.5, 1/1 | 0 / 0 | 1 / 0 / 0 | 20.65–100% | 0.0841 | 0 |
| Total | Unavailable | 0 / 0 / 0 | Unavailable | Unavailable | No verified sample total | Unavailable | Unavailable | Unavailable |

Each decision was a retrospective validation of the registered N202 sport-only original-direction ridge recipe trained on 2024. The spread and winner each have **one** graded game. The seasonal target coverage is 1/285 for each, with 284 ungraded. All 285 totals remain ungraded in this historical audit.

The retained 2026 N202 heads and calibrated distributions used 2025 results. For this audit the original 2024 pilot ridge weights and their transforms were reconstructed from their fold-specific archived selected features, using 285 games from 2024. The score law used 162 held-out 2024 errors from a separately reconstructed 123-game 2024 seed fit. Independently generated 2025 forecast means matched all 285 saved original pilot residual identities for each of margin and total to within 1.5 × 10⁻¹⁴, with outcomes opened for that numerical check after the forecast seal. These agreement counts measure reconstruction accuracy and do not count as game grades. This retrospective sample included a previously studied Dallas spread. Original as-issued forecasts are unavailable.

The score-data snapshot published December 24, 2025 at 23:45:17 UTC reproduced all twelve missing prior-game inputs for the two nominated games exactly at float32 precision. The pilot consumed earlier results only. The authenticated historical input and native source receipts are recorded in the [machine evidence](historical-evidence.json). [Pre-cutoff source revision](https://github.com/nflverse/nfldata/commit/402cd20d5c35de98b565a9886db0bf09d8bb8b95)

The training-source audit compared all 6,991 NFL fixtures through the end of the 2024 season in the original retrospective source with the pre-target December 24, 2025 revision. Every field used by the sport-only pilot was identical. The one differing field was a vendor game identifier. Thirteen postseason 2024 training rows had the original 72-hour prior-score embargo and lacked individual weekly publication witnesses. The vintage comparison establishes availability of the same raw football inputs before the two 2025 validation targets.
