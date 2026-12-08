# Seven further shared results and two NCAA weekly tests

Seven donor records arrived after the 117-entry freeze. The receiving comparison includes each new source in both Division I schedules through register entry 124, Git blob `26c535f3bb47d9d287d941f26c86923e5e178a09`. Two NFL procedures could be run on the existing NCAA public histories. The weekly expert rule added 144 scorecards and 81,315 decisions. The market-offset calibration added 64 scorecards and 36,140 decisions. Each procedure kept the existing Kalshi control, target membership and issue clocks. No previous global accuracy leader was surpassed.

[All 14 receiving dispositions](post-freeze-dispositions.csv) · [Shared register at the watermark](https://github.com/alvaromendizabal/sports-edge-lab/blob/90b30ffc8fec51dff05f2c8a1b1c1ae08907294e/protocols/v15/transfer-ledger.jsonl) · [Original 117-entry intake](../README.md)

## Primary policies on identical contracts

The first model uses family-balanced votes with expanding learning rate 0.25. With enough earlier native settlement clocks, the second fits a logistic offset to paired market prices and archived pregame signals, using ridge penalty 16. Its fitted count excludes periods with fewer than 25 eligible earlier contracts and rows without numerical market probabilities. All rows stay in the accuracy denominator. The separate maxima in the last two columns use the nine registered expert settings and four registered offset settings.

| Division | Market and evidence | Kalshi | Primary expert | Primary offset | Offset fitted | Highest observed expert | Highest observed offset |
|---|---|---:|---:|---:|---:|---:|---:|
| Men | Winner, native exact | 586/818 | 589/818 | 586/818 | 0 | 589/818 | 586/818 |
| Men | Winner, provider observed | 920/1,246 | 920/1,246 | 920/1,246 | 0 | 920/1,246 | 920/1,246 |
| Men | Spread, certified | 100/198 | 102/198 | 101/198 | 166 | 102/198 | 103/198 |
| Men | Spread, native observed | 671/1,189 | 677/1,189 | 676/1,189 | 951 | 677/1,189 | 677/1,189 |
| Men | Spread, provider observed | 618/1,124 | 618/1,124 | 616/1,124 | 923 | 618/1,124 | 628/1,124 |
| Men | Total, certified | 99/189 | 94/189 | 95/189 | 159 | 95/189 | 97/189 |
| Men | Total, native observed | 680/1,206 | 668/1,206 | 653/1,206 | 970 | 674/1,206 | 665/1,206 |
| Men | Total, provider observed | 707/1,354 | 691/1,354 | 659/1,354 | 1,081 | 708/1,354 | 676/1,354 |
| Women | Winner, native exact | 156/196 | 156/196 | 156/196 | 0 | 156/196 | 156/196 |
| Women | Winner, provider observed | 153/179 | 153/179 | 153/179 | 0 | 153/179 | 153/179 |
| Women | Spread, certified | 55/102 | 58/102 | 52/102 | 59 | 58/102 | 53/102 |
| Women | Spread, native observed | 248/374 | 244/374 | 241/374 | 346 | 248/374 | 245/374 |
| Women | Spread, provider observed | 89/152 | 89/152 | 89/152 | 77 | 89/152 | 89/152 |
| Women | Total, certified | 40/71 | 40/71 | 41/71 | 39 | 40/71 | 41/71 |
| Women | Total, native observed | 254/377 | 254/377 | 248/377 | 309 | 254/377 | 250/377 |
| Women | Total, provider observed | 144/260 | 144/260 | 143/260 | 104 | 144/260 | 144/260 |

The men’s certified spread votes picked 102/198 against 100/198, with the offset picking 101/198. The women’s certified spread votes picked 58/102 against 55/102. The offset primary picked one additional women’s certified total, 41/71 against 40/71. On men’s observed provider totals the offset primary lost 48 calls versus Kalshi, 659/1,354 against 707/1,354. No spread or total candidate achieved 70%.

## Clocks and scope

Experts were the original archived mix, components, prior-tournament and paired-error settings, with equal mass per source family and a separate shorter-payout expert. Each week used only labeled contracts from strictly earlier weeks whose native settlement was witnessed before Monday’s Pacific freeze. An observed provider target could join an earlier native settlement only for the identical game, cutoff, ticker, signed terms and grade. A missing stored opinion cast the control vote. The weekly expert selector required 25 earlier grades. The public settlement study contains no winner contract clock that passes this join. Winner experts retained their initial weights and the offset retained the control.

The offset uses the paired-market log odds, the family-balanced votes, the fixed leave-out curve and its equal blend with the timely frozen score probability and market probability. It preserves the neutral deviation when the constituent signals are absent. The optimizer penalizes the intercept and all slopes. Independent verification reproduced all fit gradients, per-row held predictions, earlier settlement counts, expert selections and paired scorecards. The preceding alternate-line results were known at registration.

[Expert registration](../weekly-expert-registration.json) · [Offset registration](../weekly-offset-registration.json) · [Expert verification](verification.json) · [Offset verification](offset-verification.json)

| Division | Expert scorecards, decisions and freezes | Offset scorecards, predictions and coefficients |
|---|---|---|
| Men | [Scores](ncaam-weekly-scorecards.csv) · [Decisions](ncaam-weekly-decisions.csv.gz) · [Weights](ncaam-weekly-weights.csv.gz) | [Scores](ncaam-offset-scorecards.csv) · [Probabilities](ncaam-offset-decisions.csv.gz) · [Coefficients](ncaam-offset-weights.csv.gz) |
| Women | [Scores](ncaaw-weekly-scorecards.csv) · [Decisions](ncaaw-weekly-decisions.csv.gz) · [Weights](ncaaw-weekly-weights.csv.gz) | [Scores](ncaaw-offset-scorecards.csv) · [Probabilities](ncaaw-offset-decisions.csv.gz) · [Coefficients](ncaaw-offset-weights.csv.gz) |

The public reproducer takes the division’s alternate-line decision ledger, previously published receiver votes, settlement choices, native fixture ledger and provider target table. The offset also reads the published direct frozen-component probabilities. The two verifier scripts independently recount the saved rows and check their time ordering.

[Original 34-policy decision ledgers](../../README.md) · [Dated settlement choices](../../../2026-12-07/receiver-panel/) · [Historical component probabilities](../../../2026-12-07-late/) · [Eight prior receiver votes](../../../../current/validation-2026-12-07-1949/)
