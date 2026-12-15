# NBA V18 · Kalshi price coverage before selection

The audit rebuilt the four-venue ledgers from archived source records at 2026-12-15T10:07:13-08:00 Pacific. The original 2026–27 schedule census was observed December 14, 2026 at 21:58 UTC. Final-status updates preserve the original 370 exposed games and put all 11 additions in a separate cohort. Game times and prices are historical reconstructions. No forecasts here carry independent forward credit.

| Kalshi only | Questions | Exact | Earlier | Late only | Missing | Held | Pending |
|---|---:|---:|---:|---:|---:|---:|---:|
| Validation, 1,322 finals | 39,660 | 13,595 | 3,649 | 19,016 | 3,400 | 0 | 0 |
| Test, original 370 finals | 11,100 | 3,869 | 4,658 | 2,141 | 381 | 51 | 0 |
| Test, 11 further finals | 330 | 0 | 174 | 66 | 90 | 0 | 0 |
| Test, 850 scheduled games | 25,500 | 0 | 3 | 0 | 144 | 6 | 25,347 |

Each game has winner, spread and total questions at ten cutoffs per venue. Validation includes 1,230 regular games, the separate Cup final, six play-in games and 85 playoff games. The test calendar includes the 1,230 regular games and the Cup final. Unassigned play-in and playoff slots await an official ID and time. Missing schedule witnesses are held. An empty archive does not establish that a market never opened.

[Validation by source](2025-gap-report.csv) · [Test by source](2026-gap-report.csv) · [Training history](training-gaps.csv) · [Audit hashes](evidence.json)

Use merged rows for totals. Native and provider rows overlap. Each merged row uses the last eligible intact pair by its deadline, with native first on a tie. A late quote can appear only in the separate nearest-snapshot comparison. Earlier quotes do not prove continued availability. Native minute-end bid and ask evidence is distinct from executable depth. No other book fills a gap. Polymarket US and FanDuel have no supported prices in the current files.

**Training covered 19,347 of 774,480 price questions.** The 6,454 games include the 91 supplemental games with no recovered pairs. Season 2024–25 supplied 19,017 DraftKings observations and 330 Kalshi winner observations. No Kalshi spread or total pair qualified in training. These rows cannot train a Kalshi price model. Partial price comparisons must stay on matched same-venue support.

The archive includes 112 shared historical requests, 24 alternate menus and 37 adjacent snapshots from The Odds API. All 4,950 previously authorized credits were accounted for. This rebuild consumed no new credits. The prior and rebuilt timely pairs match byte for byte. The next recovery step is to search unresolved native windows and unvisited event menus and adjacent cursors within fresh authorized capacity. Source payloads, provider receipts and the detailed recovery queue stay private.
