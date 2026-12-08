# Eight NBA forecast families against Kalshi

On the 340 completed 2026–27 fixtures available December 8, the median of eight archived winner forecasts got 228/340 correct (67.1%). Kalshi got 226/340 (66.5%) on the same contracts. A spread stack trained on 2025–26 got 190/340 (55.9%) against 185/340 (54.4%). Kalshi led every total method that made any model decisions, with 195/340 (57.4%). [All 48 validation scorecards](matched-scorecards.csv)

| Market | Best observed here with model support | Correct / graded | Matched Kalshi | Model calls / market fallback | More correct for 70% |
|---|---|---:|---:|---:|---:|
| Winner | Median of eight calibrated probabilities with issues recorded by T−120 | 228/340 | 226/340 | 110 / 230 | 10 |
| Spread | Preseason market-offset logistic stack of eight calibrated margins | 190/340 | 185/340 | 319 / 21 | 48 |
| Total | Median of eight raw totals with issues recorded by T−120 | 182/340 | 195/340 | 110 / 230 | 56 |

The top winner ensemble got nine decisions right that Kalshi missed, and Kalshi got seven right that the ensemble missed. The spread stack won 66 disagreements and lost 61. Four total settings took the Kalshi side on all 340 games because they had zero eligible earlier-season forecasts for fitting. Their 195/340 equals the market baseline. Previous studies have inspected this cohort. There is no proven predictive champion or promotion. Other studies remain in the overall project ranking. [Current NBA results](../../2026-12-08/)

## The receiving study

The new registration fixed eight basketball-only families, two versions of their forecasts, two source-clock gates, and four forecasting rules before grading. The study oriented archived home-win probabilities, projected home margins and projected totals to the selected contract’s YES side, retaining each model’s distance from the actual strike. It tested the eight-family median, a preseason stack of eight continuous inputs, a prior-settled team residual alone, and a joint stack. The 24 eligible coefficient fits used 2025–26 outcomes. The 48 source-family variants remained frozen. [Registered design and families](registration.json)

| Source availability | Winner | Spread | Total |
|---|---:|---:|---:|
| Eligible 2025–26 market and residual inputs | 1,060 | 1,071 | 1,066 |
| 2025–26 contracts with all eight T−120 archived forecast inputs | 1,056 | 1,068 | 1,063 |
| 2026–27 contracts with all eight T−120 archived forecast inputs | 319 | 319 | 319 |
| 2026–27 contracts with all eight original source issues recorded by T−120 | 110 | 110 | 110 |
| 2025–26 contracts with all eight original source issues recorded by T−120 | 0 | 0 | 0 |

T−120 is the source forecast deadline. Market quotes used the exact native T−15 pair where available, then the latest eligible observed provider snapshot at or before T−15. All 1,020 selected game contracts had prices and grades. A recorded early source issue supports retrospective repricing of the source. These newly constructed ensembles have zero independent pregame issues on these games. The direct and fallback columns show where each model supplied a decision. [Decision verification](verification.json)

On the chronological archive, replacing raw forecasts with calibrated forecasts moved the preseason stack from 226 to 224 correct on winners, 186 to 190 on spreads, and 169 to 170 on totals. Adding the team residual to the calibrated inputs returned 224, 189 and 168. Removing all eight forecast features and using the residual alone returned 226, 182 and 163. [All methods and matched training support](matched-scorecards.csv)

## Register and replay

- NCAA men's and women's entries 196–197 introduced the same T−120 availability test and forecast/residual ablations. The NBA received their shared design once using its own continuous eight-family inputs.
- FBS entry 198 returned previously evaluated prior-price and weekly rules and controlled feature removals. The NBA retained its 640 earlier paired feature-ablation comparisons. Literal FBS bookmaker, conference and positive-volume trade arms require equivalent archived NBA data. [Earlier NBA study](../../2026-12-08/registered-194/)
- NFL entry 199 and FBS entry 200 contributed matched raw/calibrated comparisons and earlier-issue tests. The NBA received 24 paired comparisons on identical contracts. The weekly family election has its own registration and held decisions. [Weekly family study](../../2026-12-08/weekly-family-election/)
- Repricing preceded challenger scoring. The replay checked the December 8 11:22 a.m. Pacific production return, all 1,700 target records and 968 sealed original conditions. All 49,082 saved forecast decisions matched on probability, vote, settlement and lineage. [Repricing receipt](repricing-receipt.json)

The signed-component experiment and subsequent earlier-only probability studies are in the supplemental report. Both later weekly winner models reached 235/340 against 226/340. [Supplement through register entry 208](through-208.md) · [All 16,320 continuous-study choices](decisions.csv.gz) · [Detailed continuous scorecards](scorecards.csv) · [Archived member identities](families.csv)
