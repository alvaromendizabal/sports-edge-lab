# R244 • Spread validation and replay

**The original Kalshi one-hour record remains 124/194.** The new spread leader improved earlier validation to 60.4773%, up 0.9952 percentage points from the previous choice. It did not surpass the archived first rank on any of 120 matched panels. The selection and independent issue records remain separate.

| Earlier weekly validation | 2024 | 2025 | Equal-year mean |
|---|---:|---:|---:|
| R243 PyTorch | 150/250 | 148/251 | 59.4821% |
| R244 XGBoost | 149/250 | 154/251 | 60.4773% |

We ranked the registered R244 spread candidates by the mean of the annual rates, then Brier loss and stable identity. One fewer correct call in 2024 and six more in 2025 improved the mean. The same years selected the policy. The selected historical rate does not establish future accuracy. These data do not support a spread milestone.

The selected policy takes the median of three probabilities derived from historical score errors. One uses all eligible earlier errors, another weights recent seasons more heavily, and the third adjusts for the size of the spread. Calibration for each season used earlier out-of-fold forecasts only. An independent reconstruction matched the annual hits, probability losses and all 2026 decisions.

## Kalshi spread at one hour

| Matched panel | Graded | First rank | Control | Previous | R244 | Direct |
|---|---:|---:|---:|---:|---:|---:|
| First 194 by deadline | 194 | 124 | 106 | 98 | 101 | 179 |
| First 194 closest | 194 | 124 | 105 | 98 | 101 | 179 |
| Expanded strict | 194 | 124 | 106 | 98 | 101 | 179 |
| Expanded inclusive | 207 | 129 | 111 | 103 | 106 | 179 |

The first 194 finals retain their original comparisons. The closest observation can be after the deadline. Strict adds a Week 14 game only when the archived quote and first-rank calculation met the cutoff. Inclusive also admits later pregame observations. The 13 extra games at this one-hour deadline all required market fallback. The previous column follows the R243 validation leader on the same questions. It has no effect on the R244 choice.

The audit covers 23,259 repeated questions with 19,127 direct projections and 4,132 market fallbacks. It includes three venues, ten deadlines and four overlapping cohorts. The Q242 column uses the earlier XGBoost family member. Paired tests compare the R244 challenger with archived first rank on identical rows. The CSV reports 2,000 week resamples, 2,000 within-week permutations and Holm correction over 120 tests.

**Pittsburgh at Jacksonville has no direct R244 spread call.** The required weekly market block is incomplete. The latest price can supply the control but cannot repair that missing input. Every displayed R244 spread for this game is a market fallback. No signed issue, weekly lock or Circa pick changed.

[Paired results](r244-challenge.csv) · [Latest preview and historical counts](r244-challenge.json)
