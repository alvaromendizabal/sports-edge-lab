# V164 qualification and owner handoff

V163 is the newest completed production owner. V164 passed a cold interruption and pristine resume on the owner’s runtime. The cold process returned 75 at its deliberate checkpoint. The resumed process finished all stages with exit code 0. The reconstructed return contains 76 files and the qualification board contains 52 files. The production return, issue archive and recovery history remain available. [V163 production](../../execution-latest.md) · [V156–V158 recovery](../../../v14/owner-status.md)

## Progress and recovery

The owner reported 21 substages. The longest interval between progress records was 4.5 seconds. The interrupted cold qualification took 42.7 seconds. The resumed pass took 33.3 seconds. All 27 journal groups were recovered. The competing-owner lock returned 73. The worker, wall-time and compute-budget rejection tests each returned 2. Space and S3 package bytes matched.

[See the terminal output for all 21 substages.](terminal-example.txt)

## Fixed model on the completed 2026 fixtures

| Market | Proof | Model correct / graded | Matched model / Kalshi (games) | Unresolved | Additional correct for 70% |
|---|---|---:|---:|---:|---:|
| Winner | established | 670/901 | 558 / 591 (780) | 0 | 0 |
| Spread | certified | 314/621 | 314 / 315 (621) | 280 | 121 |
| Total | certified | 258/559 | 258 / 271 (559) | 342 | 134 |
| Spread | observed | 446/897 | 446 / 458 (897) | 4 | 182 |
| Total | observed | 422/892 | 422 / 444 (892) | 9 | 203 |

The 2026 ledger includes 901 finals, 41 named upcoming games and seven open postseason slots. Every completed spread and total uses the historical native T−15 comparison. The observed group includes fixtures with a potentially better unresolved rival. The higher-ask Kalshi control has 780 matched winners. These rows are retrospective saved-forecast replays.

[Proof and coverage gaps](owner-board/coverage-gaps.csv.gz) · [Settled targets and model results](owner-board/targets-and-picks.csv.gz) · [All fixtures](owner-board/season.csv) · [Fixed model and exact matched price control](owner-board/validation-headlines.csv)

## Highest observed across comparable 2026 studies

These are the highest counts after examining 2026 outcomes. Every eligible scorecard uses the same target population and the same matched Kalshi cohort. The row-level audit provides the paired uncertainty and common fixture counts.

| Market | Proof | Highest correct / graded | Matched model / Kalshi (games) | Picks short of 70% |
|---|---|---:|---:|---:|
| Winner | established | 704/901 | 592–593 / 591 (780) | 0 |
| Spread | certified | 337/621 | 337 / 315 (621) | 98 |
| Total | certified | 293/559 | 293 / 271 (559) | 99 |
| Spread | observed | 482/897 | 482 / 458 (897) | 146 |
| Total | observed | 462/892 | 462 / 444 (892) | 163 |

[Complete comparable scorecard counts](owner-board/season-leaders.json) · [Row-level matched counts and uncertainty](../v164-archive-audit/leader-intervals.json)

## Local and owner validation

The local historical audit reproduced all 2,970 original annual counts for the 1,485 fixed spread policies. The V15 regrade produced 3,174,930 spread decisions. Six FBS ensemble methods drew on 58 saved experts in 14 families. The separately registered NCAA women’s prior-strength transfer gained 11 correct certified totals against its five-unit FBS reference, with 274/559 against Kalshi’s 271/559. The 2024 historical season has no qualifying native markets. Each of these tests has zero independently settled forward issues.

[Local comparisons, family registration and transfer records](../v164-archive-audit/README.md) · [Full verified return and guard receipt](qualification.json)

The qualification verified the 80 prior score-distribution tasks, 30 anchor comparisons and 76 feature-removal comparisons. It evaluated 20 of the 60 newly registered weekly portfolio comparisons. Forty remained for the owner run. The full local historical and transfer studies are available in the linked research reports.

## Owner launch

| Checked artifact | SHA-256 |
|---|---|
| Guard | `7f37e883edad6492ad509a16f799859816d00e212ee217145c67642a1dac2fff` |
| Executable | `9a4cc054b4b75025e63de2816b763a58272cde702d7f42e8a944faa98598e5c7` |
| Qualification manifest | `44a6406e492896b8dac022d9a804e002d8a6cec8b3d8c484f2f91010e2df7c17` |
| Qualification board | `56dd05ccbfc216e9cc27305e3ab2c7247398c7d9d790d3aba364add3bd29f96f` |
| Independent qualification receipt | `5039004cbe0e939ec6c7b8a01be38305c50d9dc79552767e01904e09b11c9c4d` |

The verified V163 export was published by the connected project writer. All ten generated files matched the committed bytes. The FBS owner Space has no configured repository publisher in its login or interactive shell. V164 reports this separately from its verified S3 result and preserves the handoff. [V163 public edition on GitHub](../../owner-runs/README.md)

Run the guarded command in the prepared owner Space.

```bash
cd /home/sagemaker-user && echo "7f37e883edad6492ad509a16f799859816d00e212ee217145c67642a1dac2fff  FBS_V164_LAUNCH_9a4cc054b4b7.sh" | sha256sum --check --strict - && bash ./FBS_V164_LAUNCH_9a4cc054b4b7.sh
```

[Qualification board receipt](public-board-receipt.json) · [Public member digests](board-member-digests.json) · [Current picks and quote and issue clocks](../../forward/week.md) · [Native issue receipt](forward-receipt.json)
