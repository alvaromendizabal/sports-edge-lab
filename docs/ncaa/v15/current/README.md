# NCAA Division I basketball · 2026–27 validation

The independent men’s and women’s scorecards grade winner, spread and total decisions against native Kalshi settlements checked against official finals. Spread and total each select the contract with the highest smaller gross payout at T−15. Both sides must be priced on one native contract. The target has no floor or cap.

[Men’s scorecard and eight daily boards](ncaam/README.md) · [Women’s scorecard and eight daily boards](ncaaw/README.md) · [Prior-season validation](historical.md)

## Original pregame scores repriced on the selected contract

| League | Market | All finals | Native settled & checked | Saved correct/graded | 95% Wilson | Model vs Kalshi correct / matched | Settled without saved decision |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Men | Winner | 1992 | 1348 | 93/133 (69.9%) | 61.7–77.1% | 69 vs 75 / 103 | 1215 |
| Men | Spread · certified | 1992 | 163 | 49/88 (55.7%) | 45.3–65.6% | 49 vs 49 / 88 | 75 |
| Men | Spread · best observed | 1992 | 301 | 74/129 (57.4%) | 48.7–65.6% | 74 vs 73 / 129 | 172 |
| Men | Total · certified | 1992 | 156 | 10/25 (40.0%) | 23.4–59.3% | 10 vs 16 / 25 | 131 |
| Men | Total · best observed | 1992 | 1063 | 54/130 (41.5%) | 33.4–50.1% | 54 vs 68 / 130 | 933 |
| Women | Winner | 1944 | 1365 | 93/119 (78.2%) | 69.9–84.6% | 50 vs 50 / 72 | 1246 |
| Women | Spread · certified | 1944 | 65 | 22/33 (66.7%) | 49.6–80.2% | 22 vs 17 / 33 | 32 |
| Women | Spread · best observed | 1944 | 280 | 65/110 (59.1%) | 49.7–67.8% | 65 vs 73 / 110 | 170 |
| Women | Total · certified | 1944 | 52 | 12/20 (60.0%) | 38.7–78.1% | 12 vs 9 / 20 | 32 |
| Women | Total · best observed | 1944 | 318 | 77/109 (70.6%) | 61.5–78.4% | 77 vs 72 / 109 | 209 |

Only forecasts with verified pregame issue and input clocks enter the saved-score comparison. The spread and total sides were repriced retrospectively. The certified and observed rows overlap. A shorter-price control can be unavailable on a verified outright winner.

## Broadest spread and total comparisons

Each row shows the highest observed accuracy among policies deciding every settled target in that evidence population. Selecting the leader on these same validation games exposes the result to selection bias. The fixed-denominator gap counts how many wrong picks would need to become correct.

| League | Market | Policy | Correct/graded | Accuracy | Shorter-payout control | Gap to 70% |
| --- | --- | --- | --- | --- | --- | --- |
| Men | Total · best observed | Shorter Kalshi payout | 596/1063 | 56.1% | 596/1063 | 149 |
| Men | Total · certified | Earlier-game score model | 91/156 | 58.3% | 81/156 | 19 |
| Men | Spread · best observed | Saved distribution with market fallback | 164/301 | 54.5% | 162/301 | 47 |
| Men | Spread · certified | Saved distribution with market fallback | 86/163 | 52.8% | 85/163 | 29 |
| Women | Spread · certified | Saved distribution with market fallback | 41/65 | 63.1% | 36/65 | 5 |
| Women | Spread · best observed | Shorter Kalshi payout | 184/280 | 65.7% | 184/280 | 12 |
| Women | Total · best observed | Original score with market fallback | 220/318 | 69.2% | 215/318 | 3 |
| Women | Total · certified | Original score with market fallback | 28/52 | 53.8% | 25/52 | 9 |

## League results and game boards

**Men** · 6,085 announced fixtures, 1,992 finals. Next scheduled T−15 is Mon Dec 7, 7:45 AM Pacific for Southern Va. at Western Caro. [Daily results and decisions](ncaam/README.md) · [Fixture ledger](ncaam/fixtures.csv.gz) · [Eight-day board](ncaam/week.csv) · [Matched comparisons](ncaam/matched.csv)

**Women** · 5,785 announced fixtures, 1,944 finals. Next scheduled T−15 is Mon Dec 7, 7:45 AM Pacific for Charleston So. at Ga. Southern. [Daily results and decisions](ncaaw/README.md) · [Fixture ledger](ncaaw/fixtures.csv.gz) · [Eight-day board](ncaaw/week.csv) · [Matched comparisons](ncaaw/matched.csv)

## Validation history

The two annual exchange rankings are unavailable for spreads and totals. Both native products began after the end of 2024–25. Current-season model selection remains exploratory. Each league retains its own policy registry, calibration and issue history. [Applicable historical coverage](historical.md) · [Research protocol](../../../../protocols/v15/ncaa/owner.md) · [Registered transfers](../../../../protocols/v15/transfer-ledger.jsonl)

[Saved forecast recovery and original issue clocks](recovery.md) · [Independent validation audit](public_validation_audit.json)

The men’s return includes the subsequent Tulsa–Missouri State final and its three verified settlements. Both targets had already been certified before the game ended. [Settlement receipts](latest_settlements.json)

The shared owner passed cold startup, interrupted resume, warm reuse and independent S3 byte verification for both competitions. The user launches the main run. [Qualification receipt](release.json)
