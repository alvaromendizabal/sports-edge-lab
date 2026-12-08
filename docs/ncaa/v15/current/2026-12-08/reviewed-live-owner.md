# Shared NCAA owner with live progress and independent market leaders

On December 8, 2026, the shared executable qualified at 2:18:59 PM Pacific and its checksum-guarded launcher was promoted at 2:19:06 PM Pacific. Both the shared SageMaker installation and the immutable S3 release were checked after upload. The owner launches the next main run. [Public weekly dashboard](https://ncaa-basketball-weekly-desk.alv-mendizabal.chatgpt.site/) · [Normalized verification](reviewed-live-verification.json)

## Live progress

The previous launcher buffered short stage messages until the process exited. On the SageMaker terminal, the old pipeline held a test record for 3.014 seconds. The replacement delivered the same record in 0.012 seconds with three seconds of work still underway. The launcher writes the live output to the terminal and the log file together.

Each division displays its stage, substage, processed/total, remaining, reused, new, failed, active workers and queue. Ranking, fixture inputs, individual reviewed market decisions, and saving the results have separate totals. GitHub publication has six milestones and a heartbeat. The first live qualification panel appeared at 3.05 seconds. The final replay counted 1,032/1,032 men’s and 882/882 women’s weekly game-market decisions, three ranking panels per division and five saved products per division. The monitor captured 1,104 stage observations.

| Qualification | Verified |
| --- | ---: |
| Combined, resumed, interrupted, per-division and production-checkpoint cases | 7/7 |
| Package tests | 52/52 |
| Package members | 382 |
| Independently compared replay tables | 32/32 |
| Rows reconciled across the 32 replay tables | 84,707/84,707 |
| Current leader historical directions | 5,879/5,879 |
| Eight-day game-market slots accounted for | 1,914/1,914 |

| Artifact | SHA-256 |
| --- | --- |
| Shared executable | `6944f82ba748191645e79bb47c6c3454544afed823e74999d2baf9b09d8f6eff` |
| Launcher | `8f50eee448eaefaba4527f3e3da5a2fb5c48c8d81a51b1c4383ce022d95737e7` |
| Qualification receipt | `932581dcecd0cd5aef90bb57fbee3e845c316772da02082675d19aba24d91033` |

## Projections and validation

The production rule ranks distinct side predictions on the same current-season games and contracts. It independently selects winners, spreads and totals for each division. The reviewed leaders issued 261 new December 8–15 picks and changed 44 previously priced sides. Of those 261 issues, 176 use December 8 quotes and 85 use the latest retained eligible December 7 quote. Each game card preserves the actual quote time. Nine earlier pregame issues retain their original clocks. All 1,644 remaining entries name a specific missing input. [Every pick, price, clock and missing input](reviewed-1337/README.md) · [All NCAA games and Kalshi listings](season-1331/README.md)

Season selection is retrospective. Earlier weekly fits use only settlements available at that week’s lock. Each projection identifies the dated forecast, the two-sided market control, and whether the policy used its forecast or a registered fallback. The women’s winner and spread leaders used their direct signals on 9/322 and 24/438 comparisons. The independently verified NFL inverse Extra Trees transfer evaluated 127 college objects and 741,063 held decisions without displacing a leader. Live issuance requires eligible constituents for the selected policy. The output records a specific reason on any game where those inputs are missing.

[Best observed, exact and certified results](../README.md) · [Thirty policies and model features](../../dashboard/reviewed-top-five.csv) · [Search the feature guide](https://ncaa-basketball-weekly-desk.alv-mendizabal.chatgpt.site/features.html) · [Historical feature and model comparisons](../../research/2026-12-08-through-213/historical-methods.md)

## Start from a SageMaker terminal

The launcher checks the executable against its content digest and the matching seven-case qualification receipt. Its final scorecard reads the current signed division returns, including returns completed with missing source inputs. Eight signed-status checks and three ordinary launcher commands verified the terminal scorecard selection. The command uses the shared owner’s default ceilings for both divisions.

```bash
p="$HOME/sports-edge-lab/projects/ncaa_basketball/releases/v15_t15_maximin/6944f82ba748191645e79bb47c6c3454544afed823e74999d2baf9b09d8f6eff/RUN_NCAA_REVIEWED.sh"
sha256sum --check <<< "191b478d748ead947349c46dec4e11c48aad257d0147d5e82628270e3f9b7560  $p" && bash "$p"
```
