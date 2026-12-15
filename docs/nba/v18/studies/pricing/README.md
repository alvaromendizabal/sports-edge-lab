# NBA V18 R2 · Do quoted payouts improve predictions?

**No result here changes the published picks.** Neither spreads nor totals reached 66.9%, 70% or 75% at any supported cutoff. There were no eligible Kalshi spread or total prices for training. This supplementary study uses DraftKings for both markets. It cannot establish an improvement on a Kalshi record.

## Five minutes before tipoff

Five minutes provided the widest coverage. Each comparison covers the same 1,048 of 1,322 games in 2025–26 (79.27%). All 1,048 observations preceded their deadline. The other 274 games had no qualifying pair by then. No fallback filled those gaps.

The table compares two forecasts built from identical sets of methods. Each method gets one equally weighted probability. A method missing either fit drops out of both forecasts. The comparison uses a fixed setting, so it avoids picking each method's best result on these games.

| Market | Change | Methods | With change | Without change | Net correct | Change in percentage points (95% interval) |
|---|---|---:|---:|---:|---:|---:|
| Spread | Add both payouts to the signed line | 28 | 524/1,048 | 505/1,048 | +19 | +1.81 (−0.27 to +3.83) |
| Total | Add both payouts to the line | 28 | 519/1,048 | 530/1,048 | −11 | −1.05 (−2.95 to +0.91) |
| Spread | Add price history to derived prices | 27 | 522/1,048 | 524/1,048 | −2 | −0.19 (−2.35 to +1.82) |
| Total | Add price history to derived prices | 28 | 507/1,048 | 517/1,048 | −10 | −0.95 (−2.98 to +0.85) |
| Spread | Add injury scenarios to matchup inputs | 27 | 501/1,048 | 502/1,048 | −1 | −0.10 (−2.50 to +2.35) |
| Total | Add injury scenarios to matchup inputs | 28 | 482/1,048 | 497/1,048 | −15 | −1.43 (−3.52 to +0.81) |

The injury scenarios estimate lost and recovered production using prior rotations, workload shifts, returns, continuity and opponent fit. Only 800 of the 1,048 games supported both teams' scenarios. Missing inputs have indicators. As a check, substituting injury inputs from an unrelated earlier game produced 21 more correct spreads and 23 more correct totals than the current scenarios. These estimates do not establish a causal effect.

## Interpreting the search

The highest accuracy found among the tested five-minute configurations was 563/1,048 spreads (53.72%) and 566/1,048 totals (54.01%). These selected results needed another 223 and 220 correct calls respectively to reach 75% on the graded games. The shorter-payout control scored 536/1,048 and 515/1,048. Both selected models had worse Brier loss than the control. Searching many configurations on the same season favors lucky results.

The [paired comparisons](paired.csv) give both sides' correct counts and disagreements at every supported cutoff. Weekly bootstrap intervals use 4,096 resamples, keeping games on the same slate together. There were only 30–34 observed weeks per panel. No comparison survived a Holm correction across 428 two-sided weekly sign tests at 5%. This exploratory check uses 8,192 random sign patterns per comparison and does not validate the selected maxima. Each game can appear at several cutoffs. No complete ten-cutoff result is available.

## Scope and limits

- Only 25 of 120 combinations of venue, market and cutoff have matched historical support. The training pairs all come from 2024–25. No price-aware annual training fold was possible. Validation used 2025–26 only. There was no test evaluation, promotion or independent issue.
- The 19,347 training and 24,076 validation records count repeated games at different cutoffs. Of the validation records, 4,605 were exact and 19,471 earlier. No nearest-late observations entered. Native Kalshi winner contracts account for four panels. DraftKings has seven per market. No venue substitutes for another.
- Each spread uses the home handicap and each total the quoted threshold. The paired models take both actual gross payouts in fitting and prediction. Winners use the home-side predicate without a point line. Direct binary fitting omits 115 spread and 54 total training pushes. All validation lines here are half points, while roughly half the training lines are integers.
- Prices lack certified full menus and order size. Price changes use earlier comparable observations. An opening quote is unverified. Injury reports had to precede or match the represented quote. Roster links and schedules were reconstructed. Historical settlement assumes 24 hours after tip.
- All 28 scikit-learn methods produced at least one graded result at each supported spread and total cutoff. Each market completed 2,539 of 2,548 fits. The broader local study completed 8,718 of 8,792 fits and generated 8,373,157 predictions. The 74 exclusions comprise 28 singular covariance estimates, 27 optimizer failures, 16 spatial median failures and three invalid divisions. No external library or reduced subset grid ran in this local study.

## Reading the tables

[Panels and controls](panels.csv) · [Support gaps](support-gaps.csv) · [Fit counts and checksums](summary.json) · [Failures](failures.csv)

[All local configurations](configurations.csv.gz) · [Algorithm leaders](families.csv.gz) · [Input variants](variants.csv.gz) · [Calibration bands](calibration.csv.gz) · [Changes by method](paired-methods.csv.gz)

Use the same panel for any comparison. Rankings use correct calls, then lower Brier loss and stable ID. Wilson intervals describe individual counts. The probability estimates lack independent annual calibration. Calibration bands group the positive side's forecast probability into tenths, with the top band including 1. The listed basketball groups describe inputs offered to each training pipeline. Some methods reduce them during fitting.

The price-free variant predicts scores or winners from basketball data. It answers the actual question at grading. Adding the line also changes how the training target is defined. The paired variant adds two payouts. Derived inputs add implied probabilities, margin and quote age. Movement adds prior observations. Matchup adds interactions with pace, rest, travel, rotations and opponent strength. Injury adds availability estimates and their price interactions. The two omission variants remove movement or matchup interactions. The lag control substitutes earlier injury inputs. The market variant learns from market data alone. The separate fixed control takes the shorter payout, breaking ties toward the home side or Under on DraftKings and NO on Kalshi.
