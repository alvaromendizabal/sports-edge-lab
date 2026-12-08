# NFL owner release · December 8, 2026

[All 18 weeks on GitHub](../../upcoming-game-cards/weekly-results.md) · [December 8–15 game cards](../../upcoming-game-cards/weeks/week-14.md) · [Download the offline dashboard](NFL-2026-board.zip?raw=true) · [All completed contract decisions](paired-game-decisions.csv) · [Full validation and new forward issues](validation/README.md)

## Run on the owner Space

```bash
bash /home/sagemaker-user/launch-nfl-owner-37e3655a799d.sh
```

The launcher is already installed on the owner Space. The [launcher](launch-nfl-owner-37e3655a799d.sh) verifies all 64 hex digits of the private executable SHA-256 before running it. The default limits are 42 workers, $200 compute and 1,380 minutes. Production remains owner-launched.

```text
37e3655a799d1702c195d86378619b42f3a93b087c2a61fcb545d29d0616a1e8
```

The cold and warm qualifications passed on the actual Space in 113.51 and 57.33 seconds. Both completed 7/7 stages and 48/48 substages, repriced 579 selections, handled 27,764/27,764 scientific jobs, and verified 3,693 returned files. The warm qualification reused all eight registered programs. The original production pointer stayed on the December 8, 11:15 a.m. Pacific run. [Native qualification](qualification.json)

The standalone replay in the private delivery runs with Python and NumPy. From the extracted kit, run `python3 replay_validation.py --output ./replayed` to reproduce all 579 paired rows and the late cross-sport tests without a provider request. Both the new executable and data archive have SHA-256 receipts. [Private file identities and replay checks](owner-delivery.json) · [One-byte tamper and ledger-change tests](negative-tests.json) · [Live dashboard](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/)

## Scored 2026 contracts

Each cell gives model correct, Kalshi correct and the common binary denominator. Every model and its fixed shorter-payout control used the same game, line, side terms and source snapshot. Observed uses the last eligible snapshot at or before kickoff minus 15 minutes. Exact requires a verified snapshot at the cutoff. Certified also requires proof of the selected native market across the menu.

| Reviewed ordinary model | Observed | Exact | Certified |
|---|---:|---:|---:|
| Winner · team residual | 139 / 130 / 192 | 138 / 129 / 191 | 138 / 129 / 191 |
| Spread · Huber/Ridge confidence | 116 / 100 / 193 | 115 / 99 / 192 | 108 / 91 / 178 |
| Total · 2025-calibrated score law | 118 / 101 / 193 | 118 / 101 / 192 | 105 / 89 / 175 |

The earlier-settled weekly incumbents scored 137/191 winners, 103/192 spreads and 111/192 totals at exact T−15. At-or-before counts were 138/192, 104/193 and 112/193. Certified counts were 137/191, 96/178 and 101/175. All 193 completed regular-season games are present. The Giants–Washington tie has no binary winner grade. Dallas–Seattle has three earlier observations. Fourteen otherwise exact spreads and 17 otherwise exact totals lack market-wide certification. [Nine population scorecards](paired-scorecards.csv) · [Every missing contract by population](../v15-full-season-20261208/validation/all-missing-by-population.csv)

On exact spreads the fixed Huber/Ridge rule supplied a direct archived forecast on 144 contracts and scored 85, against 71 for Kalshi. The alternate-price curve supplied 48 and scored 30, against 28. The weekly spread selector took the fixed Kalshi side on 81 contracts and scored 40 on both sides of that comparison. [Per-source counts](decision-source-counts.csv)

The new total model used only 2025 settlements to fit its correction to the market price. It improved by seven exact grades over the incumbent stack. Twenty of the 131 prior-season totals had time-witnessed score-law inputs. The remaining earlier totals supplied the market offset. Validation on 2026 is retrospective. The 95% week-resampled interval for the new exact totals advantage over Kalshi spans −0.52 to +17.41 percentage points. Across older independently issued policies, six calls settled on the same three Dallas–Seattle contracts. The original score law went 3/3, the frozen leaders went 1/3 and Kalshi went 2/3. A proven-best model remains unestablished in each market. [Trials, settings, original clocks and prospective issues](validation/README.md) · [Prior 1,040-setting matrix and feature contrasts](../v15-owner-20261208-1100/validation/README.md)

## Fixtures and current prices

The regular-season ledger has 272 fixtures across 18 weeks. The full census adds 49 preseason games and tracks 13 postseason slots. The native catalog contains 12,604 contracts across 273 2026 matchups. The dated paid sweep checked all 79 archived upcoming event IDs. It returned 15 event menus. Sixty-four IDs returned HTTP 404. [All season fixtures](../../upcoming-game-cards/season-fixture-census.csv) · [All game-market records](../../upcoming-game-cards/season-market-census.csv) · [Every upcoming lookup](../../upcoming-game-cards/latest-provider-checks.csv)

The paid sweep ended at 11:33:37 a.m. Pacific. All 45 primary selections across 15 December 8–15 fixtures are published with original clocks. Twenty-eight use fresh paired spreads and totals. Seventeen preserve earlier paired prices. The new totals challenger issued 14 prospective calls at 11:37:22 a.m. The Chargers–Raiders total lacked a current pair. These calls have zero settlements. [All primary and earlier paired issues](../../upcoming-game-cards/week-picks.csv) · [14 challenger picks and the missing pair](../../upcoming-game-cards/week14-frozen-totals.csv)

The last two registered cross-sport comparisons used 44 archived NFL settings with a sport-only fallback. Their best observed settings scored 120/192 winners, 106/193 spreads and 85/193 totals. The 39 earlier-week nominations scored 113/192, 100/193 and 81/193. [All 141 scorecards](validation/sport-fallback-cards.csv) · [All 578 rows and direct forecast flags](validation/sport-fallback-votes.csv.gz)

## Source work and progress

The last main completed 47/47 substages and 29,401/29,401 scientific jobs in 466 seconds. Forty-nine source tasks lacked sufficient signed evidence and 626 older source requests were deferred. For 15 unresolved 2025 fixtures, 30 additional earlier provider menus yielded 50 targeted fixture-market observations and zero attributable opposing pairs. The replacement retries rate-limited requests using shared pacing and the provider retry time. It also repairs divisional-market recognition. The source queue continues to identify individual missing evidence.

The terminal lists every stage and substage at startup. Each registered replay now reports phases and measured work counts with completed, total and remaining values. The new per-game review substage links the weekly policy, reviewed forecast or fallback, native contract, shorter-payout control and settlement. Open `progress.html` in the invocation directory for the detailed run display. [Production task dispositions](../../upcoming-game-cards/production-task-dispositions/README.md) · [Qualification counters](qualification.json)

The offline archive contains all 100 files, including the two additional transfer comparisons. [Archive SHA-256 and file count](board-integrity.json)

Extract [the offline board](NFL-2026-board.zip?raw=true) and open `START.html` for the season, upcoming and settled-game views. The refreshed edition is also pinned [under the project’s dated dashboard](../../../../../docs/nfl/v15/2026-12-08-1133/index.md).
