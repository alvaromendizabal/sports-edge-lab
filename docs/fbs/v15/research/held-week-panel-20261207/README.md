# FBS weekly calibration of score distributions and native prices

The score-distribution classifier got **294 of 558 certified totals right (52.7%)** in 2026. Kalshi got 270 right on the same contracts and the fixed football score model got 257. The new classifier corrected 160 Kalshi misses and reversed 136 correct Kalshi calls. Its 95% paired week-block interval versus Kalshi ran from −1.3 to +8.7 percentage points. In 2025 it scored 102/196 against 108 for Kalshi. The 2026 result falls 97 correct calls short of 70% on this population.

The 42-day model that combines team forecasts with native prices got **327 of 621 certified spreads right (52.7%)**, compared with 315 for Kalshi and 314 for the fixed football model. Its paired interval versus Kalshi was −3.3 to +6.8 percentage points. Its 2025 record was 113/227 against Kalshi’s 118. The 2026 spread target requires another 108 correct calls. None of the tested spread or total policies reached 70%.

## Best observed among these registered policies

| Season | Market and proof | Highest-scoring policy | Correct / graded | Model / Kalshi on matched contracts | 95% Wilson |
|---|---|---|---:|---:|---|
| 2025 | Winner, established | Native price calibration | 468/606 | 376 / 371 (505) | 73.7%–80.4% |
| 2025 | Spread, certified | Score distributions | 121/227 | 121 / 118 (227) | 46.8%–59.7% |
| 2025 | Total, certified | 42-day sport and native prices | 111/196 | 111 / 108 (196) | 49.6%–63.4% |
| 2025 | Spread, observed | Score distributions | 209/391 | 209 / 198 (391) | 48.5%–58.3% |
| 2025 | Total, observed | Sport and native prices | 193/356 | 193 / 199 (356) | 49.0%–59.3% |
| 2026 | Winner, established | Native price calibration | 704/901 | 592 / 591 (780) | 75.3%–80.7% |
| 2026 | Spread, certified | 42-day sport and native prices | 327/621 | 327 / 315 (621) | 48.7%–56.6% |
| 2026 | Total, certified | Score distributions | 294/558 | 294 / 270 (558) | 48.5%–56.8% |
| 2026 | Spread, observed | 42-day sport and native prices | 471/897 | 471 / 458 (897) | 49.2%–55.8% |
| 2026 | Total, observed | Opposite model edge | 462/892 | 462 / 444 (892) | 48.5%–55.1% |

These are maxima chosen after comparing the held results of four winner policies and seven spread and total policies per population. Scorecards list tied and lower-scoring candidates. No native targets were graded in 2024, which prevents a canonical 2024–25 comparison at all five annual weightings. The 2026 results have prior design exposure. There are zero independently issued and settled picks from this batch.

## What changed in the model

The panel asks whether earlier settlements can improve how the model translates a pregame football score distribution and an exchange price into a side decision. The seven registered policies test sport-only inputs, a native-price calibration, both together, shorter memory, neighboring native strikes, forecast disagreement, and reversing the model's deviation from the market. Four apply to outright winners. The seven apply separately to spreads and totals. Each held-week fit scaled inputs using only its eligible training data. A 40-settlement minimum and fixed penalty were specified in advance. Every fallback stayed in its denominator. For the 121 outright winners with no verified paired T−15 asks in 2026, the price policies used the saved football probability as their baseline and an explicit missing-price indicator. The 592/780 model and 591/780 Kalshi comparison uses only winners with the paired price.

At Monday 00:00 UTC the fit included only earlier held weeks with native settlements strictly earlier than that Monday. Odds, forecast lineage, signed sides and outcomes all matched the same sealed native ticker. Each verified spread and total used the exact T−15 menu without a payout floor or cap. There were 844 weekly fits over 180 market and proof-specific week records. The replay produced 34,998 policy decisions on 5,646 underlying selected contract and proof records across the two seasons. Certified and observed populations overlap. Four policy decisions on one 2025 outright remain unsettled.

Changing 659 settlements at and after the November 16, 2026 weekly freeze preserved all 32,708 replayed forecast probabilities and sides through that held week. Later held weeks changed 350 sides after the revised outcomes became eligible. A fresh run reproduced the complete saved decision ledger byte for byte.

## Scientific work queued for the owner

The feature-removal study withholds one predictor family and compares it with the complete model on identical held-out fixtures. It covers the incumbent score signal, eight-game team scoring tails, scored points, opponent-adjusted points, native overround, price curvature, neighboring strikes, and score disagreement where applicable. Overround here means the sum of the two native purchase asks above one. There are 38 tasks per season across five populations.

Bounded local qualification completed three of 76 tasks. Removing the fixed-model predictor family in 2025 left outright accuracy at 458/606, reduced certified spread accuracy from 120/227 to 108/227, and reduced certified total accuracy from 107/196 to 106/196. V162 production subsequently completed the other 73 comparisons. [All 76 production comparisons](../v162-production/README.md) Each comparison has a task-specific fingerprint and a durable checkpoint in the owner package. Public results keep their production or qualification status.

[All validation scorecards](scorecards.csv) · [Weekly fits and matched uncertainty](results.json) · [Timing checks](timing-checks.json) · [Three qualification comparisons and the remaining task IDs](qualification-sample.json) · [Season census, missing contracts and matched controls](../../current/README.md)
