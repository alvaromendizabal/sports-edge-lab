# NFL owner executable and validation

The qualified owner is installed in SageMaker. The driver checks the executable before running the main job.

```bash
cd /home/sagemaker-user
printf '%s  %s\n' a2acda9cbf79421ad864ca603a7e3a5e4295f26097ef76f281ba84fe1e1884e3 nfl_v15_7178b26c80e7.py | sha256sum -c - && python3 -u nfl_v15_7178b26c80e7.py --run-owner
```

[Guarded launch script](launch-nfl-v15-7178b26c80e7.sh) · [Weekly game cards](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/) · [Published picks and original issue clocks](../../upcoming-game-cards/README.md) · [Progress dashboard from the verified run](warm-progress.html)

The private owner ZIP carries the executable, execution source, line-level validation, receipts and cards. From the extracted directory, run `python3 nfl_v15.py` for the local accuracy report, or export the tables with `python3 NFL_V15_T15_THREE_MARKET_7178b26c80e7.pyz --validation-only --export-report ./report`. The reporting command uses the Python standard library. Main-run authority remains with the owner.

## 2026 validation

| Market | Best observed | Same-contract Kalshi | Certified best observed | Same-contract Kalshi |
|---|---:|---:|---:|---:|
| Winner | 139/192 (72.40%) | 130/192 | 138/191 (72.25%) | 129/191 |
| Spread | 116/193 (60.10%) | 100/193 | 108/178 (60.67%) | 91/178 |
| Total | 112/193 (58.03%) | 101/193 | 101/175 (57.71%) | 89/175 |

The weekly selector for winners used outcomes settled before the weekly lock and reached **138/192 (71.88%)**, compared with 130/192 for Kalshi. Retrospective spreads need 20 more correct grades for 70%, and totals need 24. All three populations retain the fixed shorter-payout side of the same contract. The separately registered inverse-direction totals diagnostic reached 122/193 (63.21%) against 101/193 for Kalshi. Choosing it from strictly earlier weeks reached 106/193 (54.92%). Its certified counts were 110/175 and 95/175, respectively, against 89/175. Its direction was suggested after examining 2026. All market selections use complete native pairs with no payout floor or cap. Certification applies to source clock and search coverage. None of the model leaders has independent evidence proving it is best.

The full source census covers 2,289 historical game-markets across 763 settled fixtures. It produced 993 grades, one tied ungraded decision and 1,295 missing provider observations. All 578 gradable 2026 decisions are present across 193 settled fixtures. Six earlier independent calls cover the same three Dallas–Seattle contracts. Forty-five current challenger calls on 15 games have original issue receipts and await their outcomes. The weekly board preserves the three Dallas–Seattle calls and all 45 upcoming winner, spread and total picks. Each card carries issue and quote times.

[Accuracy data](observed-and-certified.json) · [Every ungraded game-market](missing-game-markets.csv) · [Latest provider-identity checks](../../upcoming-game-cards/historical-provider-identities.csv)

## Native qualification

| SageMaker check | Cold | Warm |
|---|---:|---:|
| Stages and substages | 7/7 · 45/45 | 7/7 · 45/45 |
| Scientific tasks | 27,756/27,756 | 27,756/27,756 |
| Scientific tasks reused | 346 | 27,753 |
| Scientific tasks newly executed | 27,410 | 3 |
| Manifest members verified in Space and S3 | 3,610/3,610 | 3,610/3,610 |
| Pending execution / failures | 0 / 0 | 0 / 0 |

Logging displays all seven stages, the 45 substages, per-stage and per-task counters, percentage complete and remaining units. The last production run `20261208T062122Z-629683e3b9` accounted for **30,362/30,362** registered tasks, including 29,086/29,086 scientific decisions and 675 historical source dispositions. Of those 675 records, 235 already have grades from other verified evidence, while 440 still lack eligible prices. The current run’s totals remain visible after completion.

[Cold progress](cold-progress.html) · [Warm progress](warm-progress.html) · [675 historical source dispositions](source-task-dispositions.csv) · [Qualification receipt](qualification.json)

The new executable restores saved work by its inputs and source identity. Four new native substages grade preseason point-error priors, registered FBS and NBA receiving models, joint alternate-line score distributions and archived NFL gamebook play-style forecasts. A separate analysis repriced 36,960 archive-and-gamebook settings under earlier-week locks. The joint score and gamebook studies retained the same observed champions.

Executable SHA-256 `7178b26c80e7513a392934e4bc98b0b1730d8681b2f70a1a4a73dd0655c55699` (22,651,926 bytes). Private owner ZIP SHA-256 `bad7765c7831dde3ed757bdb649d20ef67cbde0da65d33d88eb8d3e58716dda6` (84,541,101 bytes). The production pointer remained `20261208T062122Z-629683e3b9` through both qualifications.
