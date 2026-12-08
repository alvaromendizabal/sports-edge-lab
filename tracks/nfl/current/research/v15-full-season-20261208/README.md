# NFL owner release · December 8, 2026

[All 2026 games and Kalshi listings](../../season-2026/README.md) · [Live season dashboard](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/) · [This week’s game cards](../../upcoming-game-cards/README.md) · [Validation report](validation/README.md) · [All progress stages](production-progress/README.md)

## Launch on the owner Space

The installed launcher verifies the full private executable before opening the registered NFL owner program. It runs in the foreground, retains the release’s compute and wall-time guards, and prints completed, total and remaining work for the seven stages and 47 substages. The HTML progress page and event log are written in the invocation directory. The owner launches the main run. From the SageMaker terminal:

```bash
bash /home/sagemaker-user/launch-nfl-owner-fd00fa44de57.sh
```

Executable SHA-256 `fd00fa44de5794bbad74e614a87aed5b3ca093c9b3a3dfbcefbaec1a726afc85`. [Guarded launch script](launch-full-owner.sh) · [Manifest and installed filename](release-manifest.json) · [Execution source](source/) · [Qualification evidence](proof/)

Both cold and warm qualified on the real Space using this release. Each completed 7/7 stages and 47/47 substages, reconstructed all 3,651 archived files and preserved 993/993 signed historical settlements. The cold run took 131.4 seconds. The warm run took 70.1 seconds and reused 27,757 of 27,761 bounded science jobs. Ten deterministic output files were byte-identical. Both qualifications spent zero paid credits. [Cold and warm readback](proof/cold-warm.json) · [Actual visual progress log](proof/progress.html) · [One-byte corruption rejection](proof/corrupt-launch-rejected.json)

The earlier production invocation completed 29,394/29,394 registered science tasks. Its public card view stopped at seven days. A separate cold run identified an equal-time quote replay that could discard the two verified Dallas–Seattle settlements. The new owner preserves the signed quote and settlement when the ticker and market state match. Its first repricing pass covers the saved 579 market selections. The next stage batches the five subscription markets per event, reuses archived receipts, checks previously observed event IDs beyond the current catalog, and records distinct source dispositions. New forecasts and pick issues receive real timestamps. [Earlier launch diagnosis](proof/original-launch-diagnosis.json) · [2026 grades with source and issue clocks](graded-2026-game-markets.csv)

## Validation against the shorter-payout side

Each cell gives model correct, Kalshi correct and the shared graded denominator. The fixed comparator buys the shorter-payout side on the exact same native ticker, breaking ties with NO. For spreads and totals the owner selects the contract with the highest lower payout, then uses the higher payout and ascending ticker to break ties. No floor or cap applies. The earlier-settled policies use only prior settled games for each weekly lock. Their lock times and original forecast and issue times have distinct fields. The exact and certified counts below are subsets of the observed population.

| 2026 market | At or before T−15 | Exact native T−15 | Exact, market-wide certified | Exact policy accuracy | More correct to reach 70% on exact panel |
|---|---:|---:|---:|---:|---:|
| Winner | 138 / 130 of 192 | 137 / 129 of 191 | 137 / 129 of 191 | 71.73% | 0 |
| Spread | 104 / 100 of 193 | 103 / 99 of 192 | 96 / 91 of 178 | 53.65% | 32 |
| Total | 112 / 101 of 193 | 111 / 101 of 192 | 101 / 89 of 175 | 57.81% | 24 |

The retrospectively highest ordinary settings scored 138/191 winner, 115/192 spread and 111/192 total on exact observations. On market-wide certified contracts the corresponding results were 138/191, 108/178 and 101/175. A separate Monday-frozen spread challenger scored 105/192. The inverted-total diagnostic reached 122/192 after its direction was proposed from the reviewed season, and reached 106/192 under the earlier-week diagnostic choice. There is no proven-best model. The independent settled population contains Dallas–Seattle only. On that game's three earlier observations, the original saved calls scored 3/3, frozen policies 1/3, and Kalshi 2/3. Independently settled certified coverage remains zero. [All nine matched counts](matched-accuracy.csv) · [Signed standings, intervals and paired disagreements](validation/signed-reference-standings.csv) · [Independent original sides, prices and clocks](../../upcoming-game-cards/dallas-settlement/README.md)

The new research examined the 185-entry source register, including the NBA prior-season election and NCAA native bracket rules. It generated 369 new scorecards from 23,704 held decisions. Earlier work includes eight estimator families, raw and calibrated versions, feature sources, 193 ablation rows and 108 frontier trials. The work preserved signed NFL inputs and reused verified fits. Source-only transfers and ideas without compatible NFL evidence retain individual dispositions. A 2025-only forecast and residual blend reached 107/192 exact totals. Each of the 45 unresolved rival lines was rechecked against cached paid snapshots. The closest price frame for those games was 264 seconds before T−15. [185 individual register dispositions](validation/challenger-inventory-185.csv) · [Individual rival clock checks](validation/rival-source-audit.csv) · [Every missing game and population](validation/all-missing-by-population.csv)

## Full-season and provider coverage

The season dashboard contains 321 named games and 963 game-markets, with 13 playoff bracket slots shown separately. All 79 future regular-season fixtures have forecasts. The exchange listed 224 regular-season games and all 49 preseason games. All 12,604 current-season and 26,608 all-year contract identities can be downloaded. All price acquisition uses The Odds API with `bookmakers=kalshi`. Live and archived event IDs were checked for every future fixture, including alternate spreads and totals. At the December 8 capture, 14 of 15 provider events contained a current Kalshi book. The other 64 known future event IDs returned HTTP 404. All 82 requests cost 70 subscription credits. [Market census](../../season-2026/season-market-census.csv) · [Native listing directory](../../season-2026/native-catalog/) · [Paid-source receipt](../../season-2026/season-census-receipt.json)

## Completed work and remaining sources

The newest main return started December 8 at 8:52 a.m. Pacific. Its 6,769 file hashes and the complete return SHA-256 verified. Of 30,670 tasks, 29,995 completed, 49 lacked source evidence and 626 earlier archive requests were deferred. All registered scientific tasks completed, with 27,351 new executions, 2,043 reuses and 488 new estimator fits. The three-market coverage gap is 855 game-markets in 2024 and 440 in 2025. The 2026 observed ledger has 193 complete games, 578 binary grades and one tied winner. [Stage and substage counts](production-progress/index.html) · [Every unfinished source task](production-progress/tasks.csv) · [Private owner bundle SHA-256 and storage readback](proof/delivery-readback.json)
