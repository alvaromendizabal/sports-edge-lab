# V163 qualification and updated FBS validation

V162 was the newest completed production run when this qualification was recorded. The V163 guard passed a cold and resumed run in the owner Space on December 7. The qualification reconstructed the season on the updated native evidence. [V162 production record](https://github.com/alvaromendizabal/sports-edge-lab/blob/94466833bca479f3f60989d0503f02a30cc5fd2c/docs/fbs/v15/execution-latest.md) · [Subsequent V163 production results](../v163-production/README.md)

## Fixed model and matched Kalshi control

The 2026 fixture ledger includes all 901 finals, 41 named upcoming games and seven open postseason slots. Each certified spread or total has an exact T−15 pair with every potentially better native rival resolved. Observed rows retain games where the best observed pair can still be overtaken. The winner control requires two native asks. Kalshi picks the side with the shorter gross payout at the exact cutoff. These historical grades are saved-forecast replays.

| Market | Proof | Model correct / graded | Model / Kalshi correct (matched games) | Unresolved | Extra correct for model to reach 70% |
|---|---|---:|---:|---:|---:|
| Winner | established | 670/901 (74.4%) | 558 / 591 (780) | 0 | 0 |
| Spread | certified | 314/621 (50.6%) | 314 / 315 (621) | 280 | 121 |
| Total | certified | 258/559 (46.2%) | 258 / 271 (559) | 342 | 134 |
| Spread | observed | 446/897 (49.7%) | 446 / 458 (897) | 4 | 182 |
| Total | observed | 422/892 (47.3%) | 422 / 444 (892) | 9 | 203 |

The native proof added two 2025 spreads and six 2025 totals. In 2026 it added Houston–Utah Under 57.5, which both the model and Kalshi picked correctly. [All nine newly certified outcomes](../v163-native-proof/settled-new-targets.json) · [Coverage gaps](coverage-gaps.csv.gz) · [313 rival lookups and bounds](../v163-native-proof/checked-rivals.csv) · [Fixture ledger](season.csv) · [Per-game picks, targets and settlement](targets-and-picks.csv.gz)

## Forecasting studies

The V163 score-distribution recipes use earlier settled football scoring errors to price each native contract. The qualification evaluated all 30 anchor tasks and three of 80 additional owner tasks. Each task is one season, market, proof level and recipe. This left 77 owner tasks for the guarded production run on the same inputs. The resumed qualification restored all 33 completed tasks.

| Season | Market | Proof | Best qualifying recipe | Model correct / graded | Model / Kalshi correct (matched games) |
|---|---|---|---|---:|---:|
| 2025 | winner | established | `stack_local160` | 462/606 | 370 / 371 (505) |
| 2025 | spread | certified | `equal_global` | 126/229 | 126 / 119 (229) |
| 2025 | total | certified | `equal_global`, `stack_local160_market_half` | 111/202 | 111 / 114 (202) |
| 2025 | spread | observed | `equal_global` | 207/391 | 207 / 198 (391) |
| 2025 | total | observed | `stack_local160_market_half` | 200/356 | 200 / 199 (356) |
| 2026 | winner | established | `stack_local160_market_half` | 695/901 | 582 / 591 (780) |
| 2026 | spread | certified | `equal_global` | 317/621 | 317 / 315 (621) |
| 2026 | total | certified | `stack_local160_market_half` | 264/559 | 264 / 271 (559) |
| 2026 | spread | observed | `equal_global` | 454/897 | 454 / 458 (897) |
| 2026 | total | observed | `stack_local160` | 434/892 | 434 / 444 (892) |

Recipe selection uses the displayed outcomes. The prospective research issue for Army–Navy has no settled grade. [All V163 score-distribution scorecards, paired intervals and folds](score-transport-results.json) · [Highest observed across comparable qualification studies](highest-observed.md) · [Original V162-target experiment](../score-transport-20261207/README.md) · [Timestamped prospective research issue](../score-transport-20261207/army-navy-research-issue.json)

## Guarded owner handoff

The cold qualification exited 75 at its resumable stop. The resumed qualification restored 24 groups and exited 0. A concurrent invocation exited 73. Worker, cost and wall-limit probes each returned 2. Both stored copies matched. The original production manifest remained `aedffc1d444836efaaa419a37383744a10a7be597b97f8aff97f6e1c687da776`.

| Artifact | SHA-256 |
|---|---|
| Guard | `9e662884ce85eb561e6ac8e0e2c6451ced88981c72cae821ebeb2e097f78397a` |
| Executable | `f3888e6536fae0626f717f599e31f738545ad5cf2cdf53a7248713d6f4531f52` |
| Qualification manifest | `687d6f2165064cf700463d8b6100c6a4da912c5eece6ca6dec9000fac1d11027` |
| Qualification board | `d928fd48e773bc4bbc1a802ed2a1c099c3c4d2ab5da609dbd66a554b65964660` |
| Qualification receipt | `ca835ad31952f442c84c63158744307c0e7f9c5eae6e17ad3dfc670fd123aef3` |

The owner can launch V163 in the prepared Space with the verified command.

```bash
cd /home/sagemaker-user && echo "9e662884ce85eb561e6ac8e0e2c6451ced88981c72cae821ebeb2e097f78397a  FBS_V163_LAUNCH_f3888e6536fa.sh" | sha256sum --check --strict - && bash ./FBS_V163_LAUNCH_f3888e6536fa.sh
```

The launcher publishes the checked production return and public board to the owner’s S3 storage. This GitHub qualification page records the bounded run. [Guard tests and receipt](qualification.json) · [All 42 public board files and hashes](board-member-digests.json) · [Qualification board receipt](public-board-receipt.json) · [Genuine native forward receipt](forward-receipt.json) · [Latest market and issue times](../../forward/week.md) · [V156–V158 recovery](../2026-12-07-owner-audit/owner-recovery.json)
