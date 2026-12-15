# Janus Forecast NFL · R257 results

[Open the comparison](https://nfl.janusforecast.com/r257-full.html) · [Main site](https://nfl.janusforecast.com/) · [Playoff availability study](https://nfl.janusforecast.com/r257.html)

To explore the games offline, open `r257-full.html` in a browser and select a market, deadline and model. Each row compares calls on the same games, lines and deadlines. T1D means one day before kickoff, T2H two hours and T45M 45 minutes.

**R254 remains the default.** The R257 leader trailed it at every 2025 spread and total deadline. R257 gained one winner at the one-day deadline. No market reached 75%. These are results on the season used for selection.

| Strongest R257 deadline on 2025 validation | R257 | R254 | Market | More correct for 75% |
|---|---:|---:|---:|---:|
| Winner, 1 day | 161/221 (72.85%) | 160/221 | 148/221 | 5 |
| Spread, 1 day | 186/284 (65.49%) | 188/284 | 171/284 | 27 |
| Total, 45 minutes | 169/285 (59.30%) | 174/285 | 149/285 | 45 |

The 2026 replay covers 207 exposed finals. Game 208 is separate and ungraded. R258 introduces DraftKings pairs for 2020–24 training and reserves Kalshi pairs for 2025 validation and 2026 testing. The scores here predate that change.

## How much of the season was priced?

The 285 games include 13 postseason games. Across ten deadlines and three markets, 6,573 Kalshi pairs were exact and 1,892 were earlier. The remaining 85 first appeared too late. Of the 8,465 pairs available in time, we excluded 12 schedule conflicts, 153 winner questions without a verified contract and 10 tied or pushed results. That left 8,290 graded questions out of 8,550. A game can appear at many deadlines.

DraftKings, FanDuel and Polymarket US had no eligible pairs in the R257 validation archive. We left those comparisons empty. Source reports overlap because more than one provider can document the same quote. Use the venue summary to count each question once.

## How the methods compared

These are the means of ten separate validation percentages, weighting deadlines equally. Each deadline has its own selected leader. The fixed-model file instead follows a single model across all deadlines.

| Market | R257 | R254 | R255 | Market side | Popular vote | Equal families | Validation weights | Best training-fold ensemble |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Winner | 70.52% | 70.55% | 70.56% | 65.71% | 67.80% | 67.98% | 68.09% | 66.71% |
| Spread | 64.14% | 65.69% | 63.61% | 59.01% | 60.09% | 60.19% | 60.26% | 59.34% |
| Total | 58.21% | 61.37% | 57.96% | 50.08% | 53.53% | 53.75% | 53.64% | 52.76% |

R257 trained on football outcomes from 2020–24, predicting 2022, 2023 and 2024 from earlier seasons in turn. It applied Kalshi prices at prediction time. Each market and deadline had 3,300 elected delegates, 100 from each of 33 families. The votes and the ensembles all trailed the R257 individual leaders on these averages.

The search covered 28 scikit-learn algorithms plus XGBoost, LightGBM, CatBoost, PyTorch and TensorFlow. Across 1,023 feature subsets and 16 settings per method, 540,139 of 540,144 configurations completed. Of 2,160,576 planned fits, 2,160,571 succeeded, five reached iteration limits, zero were reused and zero remain pending. Five repricing rules produced 2,700,695 policies. The same score model can serve multiple markets, so adding fit counts across markets would overstate the work.

Each leader was chosen on 2025 results after comparing many alternatives. Its Wilson interval describes the graded games and does not account for that search. The same games recur across deadlines. The 2026 replay is historical evidence only. No independent forward result is claimed.

## Files

| Question | Files |
|---|---|
| Which calls won, and which differed? | [Deadline comparisons](panels.csv), [top five and their inputs](leaders.csv), [fixed models](fixed.csv), [historical replay](replay.csv) |
| What did the delegates decide? | [Turnout](turnout.csv), [votes, disagreements and fallbacks](votes.csv) |
| What was fitted? | [Fit counts](algorithms.csv), [excluded fits](failures.csv), [algorithm leaders](panel-best.csv), [across deadlines](across.csv), [pricing rules](price-policies.csv.gz) |
| Which games could be graded? | [2025 sources](2025-gap-report.csv), [2026 sources](2026-gap-report.csv), [four venues](venue-coverage.csv), [venue leaders](venue-leaders.csv) |
| How did the ensembles perform? | [Coverage](ensemble-coverage.csv), [top five](ensemble-top-five.csv), [all policies](ensemble-policies.csv), [calibration](ensemble-calibration.csv), [across deadlines](ensemble-across.csv) |
| How much did families add? | [Remove one family at a time](ensemble-family-removal.csv.gz), [family effects across deadlines](ensemble-family-across.csv) |

Decompress the two `.csv.gz` files to read them as CSV. [SHA256SUMS](SHA256SUMS) lists checksums for the comparison and tables.
