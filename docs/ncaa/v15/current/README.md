# NCAA Division I basketball · December 7, 2026

The season includes **2,013 men’s finals and 1,962 women’s finals**. The 7:58 p.m. Pacific board covers all 598 fixtures from December 7 through 14. The current-season leaders crossed 70% on matched winners in both divisions. Their best spread and total records remain below 70%. Coverage is incomplete, and current-season selection affects the leaders.

| Division | Announced / final | Latest picks and issue times | Full-season fixtures |
|---|---:|---|---|
| Men | 6,087 / 2,013 | [319 games](ncaam/picks-with-times.md) | [Season ledger](ncaam/fixtures.csv.gz) |
| Women | 5,786 / 1,962 | [279 games](ncaaw/picks-with-times.md) | [Season ledger](ncaaw/fixtures.csv.gz) |

The refresh obtained 37 priced men’s winners, 29 spreads and 43 totals. It checked event-level alternate lines for 43 games. Relative to the latest signed production board, two spread selections and one total selection changed side or line. The women’s Kalshi feed returned zero current listings. The board preserves 68 earlier priced women’s winners, two spreads and three totals at their original issue clocks. Every upcoming game with an unpriced market identifies the evidence available. [Refresh receipt](pregame-refresh-dec07-1955.json) · [Changed picks and quote times](pregame-refresh-dec07-1955.csv) · [Latest three finals](later-finals-dec07-1955.csv).

## Current-season matched validation

Each row gives the highest observed 2026–27 policy on its full matched population. Kalshi is the shorter-payout control on the identical games and contracts. Certified lines have market-wide proof at T−15. Best-observed lines have verified prices at T−15 and include the certified subset. The winner leaders supplied 64 direct calls for men and 43 for women. Their other matched calls used the registered fallback. The intervals are Wilson 95% intervals for the observed record and exclude model-selection uncertainty.

| Division | Market and proof | Graded targets / finals | Leader correct / matched | Kalshi correct / matched | Leader accuracy (95% interval) | More correct for 70% |
|---|---|---:|---:|---:|---:|---:|
| Men | Winner · verified | 1,548/2,013 | 591/818 | 586/818 | 72.2% (69.1–75.2%) | 0 |
| Men | Spread · certified | 198/2,013 | 108/198 | 100/198 | 54.5% (47.6–61.3%) | 31 |
| Men | Spread · best observed | 1,189/2,013 | 683/1,189 | 671/1,189 | 57.4% (54.6–60.2%) | 150 |
| Men | Total · certified | 189/2,013 | 108/189 | 99/189 | 57.1% (50.0–64.0%) | 25 |
| Men | Total · best observed | 1,206/2,013 | 687/1,206 | 680/1,206 | 57.0% (54.2–59.7%) | 158 |
| Women | Winner · verified | 1,559/1,962 | 160/196 | 156/196 | 81.6% (75.6–86.4%) | 0 |
| Women | Spread · certified | 102/1,962 | 60/102 | 55/102 | 58.8% (49.1–67.9%) | 12 |
| Women | Spread · best observed | 374/1,962 | 248/374 | 248/374 | 66.3% (61.4–70.9%) | 14 |
| Women | Total · certified | 71/1,962 | 43/71 | 40/71 | 60.6% (48.9–71.1%) | 7 |
| Women | Total · best observed | 377/1,962 | 259/377 | 254/377 | 68.7% (63.9–73.2%) | 5 |

The women’s best-observed spread leader ties the Kalshi control. The women’s best-observed total leader needs five more correct calls on the same 377 games. For spreads and totals the exchange’s 2024–25 validation denominator is zero for the identified products. The required two-season weighting cannot establish a historically proven champion. [Historical validation](historical.md) · [2026–27 policy identities and ties](best-observed.json).

## Most recent provider observation by T−15

The independent historical replay selected 4,386 of 11,925 game–market slots. The men's ledger has 3,761 selected and 2,278 missing. The women's ledger has 625 selected and 5,261 missing. Every missing slot has a game and a reason.

| Division | Earlier provider market | Highest observed correct / matched | Kalshi correct / same games |
|---|---|---:|---:|
| Men | Winner | 927/1,245 | 919/1,245 |
| Men | Spread | 630/1,124 | 618/1,124 |
| Men | Total | 713/1,353 | 707/1,353 |
| Women | Winner | 156/179 | 153/179 |
| Women | Spread | 92/152 | 89/152 |
| Women | Total | 149/260 | 144/260 |

[Policy names, direct decisions and fallback counts](best-observed.md) · [Men’s individual missing markets](ncaam/provider-gaps.csv.gz) · [Women’s individual missing markets](ncaaw/provider-gaps-latest.csv.gz) · [Men’s exact target ledger](ncaam/exact-regrade/fixtures.csv.gz) · [Women’s exact target ledger](ncaaw/exact-regrade/fixtures.csv.gz) · [Matched native and provider regrade on the newest production return](validation-2026-12-07-1949/README.md).

## Historical forecasts and source recovery

The audit screened all 3,487 signed current-season files from 6,485 distinct saved forecast files. Of these, 1,027 men’s and 73 women’s files had timely inputs for at least one direct graded call. Recounting 128 earlier cross-sport scorecards reproduced all 72,240 decisions. A correction removed fallback-only calls from the shared-direct columns in 9,308 of 13,122 archive comparison records. All full-population correct/graded totals reconciled. On the newest census the same 128 comparisons covered 72,264 decisions. The newly registered FBS-derived blend covered 16 independent men’s and women’s panels and 9,033 matched decisions, including 113 direct calls. It improved neither division’s spread or total leader. [Family audit, corrected support and transfer scorecards](../research/2026-12-07-night/README.md) · [Blend results on the latest three finals](../research/2026-12-07-night/updated-census/README.md).

Archived provider responses independently establish the scheduled tip before T−15 for 140 men’s and 56 women’s fixtures previously missing that evidence. These rows still need an executable native cutoff pair or other evidence for grading. [Men’s schedule witnesses](../research/2026-12-07-night/ncaam-schedule-witnesses.csv) · [Women’s schedule witnesses](../research/2026-12-07-night/ncaaw-schedule-witnesses.csv) · [Verification](../research/2026-12-07-night/schedule-audit.json).

The three latest finals added one usable earlier provider observation. For Ole Miss against William & Mary, the snapshot was at 4:40:36 p.m. Pacific and the exact cutoff was 4:45 p.m. The saved forecast correctly picked Ole Miss to win, William & Mary +21.5, and over 158.5. Kalshi’s shorter-payout side correctly picked the winner. Neither of the two Montana State games supplied a matched historical Kalshi listing in the searched responses. [All nine game–market records](later-finals-dec07-1955.csv).

[Original signed men’s scorecard and grades](../owner-runs/ncaam/latest/README.md) · [Original signed women’s scorecard and grades](../owner-runs/ncaaw/latest/README.md) · [Earlier public analysis with original issue clocks](https://github.com/alvaromendizabal/sports-edge-lab/blob/b1cc80f58d59a573acca00fc95635328b9b7bfbc/docs/ncaa/v15/current/README.md) · [Owner launch](launch.md)
