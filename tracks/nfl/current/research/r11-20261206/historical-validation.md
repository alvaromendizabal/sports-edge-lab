# NFL historical validation coverage

The primary two-season policy ranking remains provisional. No winner, spread or total event from the three native series used by R11 matched any of the 285 regular-season and postseason fixtures in the 2024 season. The fully paginated catalogs for those series contain no dated event in the 2024 season window. Kalshi did offer championship contracts in January 2025. Those settle on a title and have different terms. Other historical series would require their own documented identity and terms before use.

| NFL season | Fixtures | Winner events matched | Spread events matched | Total events matched |
|---|---:|---:|---:|---:|
| 2024 | 285 | 0 | 0 | 0 |
| 2025 | 285 | 280 | 284 | 284 |

Counts match a single native event ticker by game date and both teams using documented team aliases. The match is a discovery lead. Eligibility requires separate proof of schedule, native terms and paired quotes. The 2025 catalogs contained 283 winner events, 285 spread events and 285 total events in the season window before matching to games. Reschedules and unmatched tickers remain open. The 50/50 historical accuracy and the 40/60, 30/70, 20/80 and 10/90 alternatives are unavailable until both seasons have graded predictions.

## A 2025 spread reconstructed at the exact cutoff

Dallas visited Washington on December 25, 2025. The NFL announced a 1 p.m. Eastern kickoff on May 14. At **12:45 p.m. Eastern (17:45:00 UTC)** the native market contained 17 spreads. The 2025 rule wording put the matchup before the winning margin. The R11 parser rejected that wording. A historical adapter now recognizes the literal sentence, checks the teams, date, signed strike and native subtitle, and passes the original market record through the same exact payout selector. Four missing one-minute price pairs were ruled out using the native hourly price bounds. One spread qualified.

| Native ticker | YES purchase | NO purchase | Ranking tuple | Settlement |
|---|---|---|---|---|
| KXNFLSPREAD-25DEC25DALWAS-DAL9 | Dallas −9.5 at $0.49, pays 100/49 | Washington +9.5 at $0.52, pays 25/13 | (1/13, 75/637, KXNFLSPREAD-25DEC25DALWAS-DAL9) | NO, 21:35:59.815240 UTC |

The archived YES ask and the complement of the same native bar's closing YES bid establish the two purchase asks under binary settlement. No model or outcome enters selection. A second run from cached evidence reproduced the target digest `a341f4ad4f293eb82c6f96d1c322ffd109669627d025913052408fd13a8d53a9`. This is one verified 2025 target. It contributes no 2026 prediction and gives no model an accuracy grade.

[2024 game ledger](historical-catalog-2024.csv) · [2025 game ledger](historical-catalog-2025.csv) · [Catalog page URLs and byte hashes](historical-source-audit.json) · [Reproduce the historical target with the qualified R11 zipapp](historical-spread-probe.py) · [NFL kickoff announcement](https://www.nfl.com/news/2025-nfl-schedule-release-cowboys-commanders-lions-vikings-netflix-christmas) · [Kalshi January 2025 announcement](https://news.kalshi.com/p/game-on-kalshi-sports-trading-is-now-100-legal-in-all-50-states-2)
