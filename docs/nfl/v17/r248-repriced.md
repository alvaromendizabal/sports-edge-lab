# NFL R248 · Reconstructed prices for 207 finals

At one hour before kickoff, the popular vote covered **104 of 207 spreads** on the reconstructed Kalshi lines. At five minutes it got **96 of 207 totals** right. The popular vote made 192 direct calls in each market. The remaining 15 in each used the market control. Each of the two validation leaders scored 93/207. All results here are retrospective. No new signed issues, forward grades or changes to weekly locks or Circa resulted.

| Native Kalshi | Method | Correct | Direct correct | Control fallbacks |
|---|---|---:|---:|---:|
| Spread · T1H | Market control | 110/207 (53.14%) | — | 0 |
| Spread · T1H | First ranked model | 93/207 (44.93%) | 81/179 | 28 |
| Spread · T1H | First restricted model | 103/207 (49.76%) | 94/192 | 15 |
| Spread · T1H | First model with reserve | 97/207 (46.86%) | 88/192 | 15 |
| Spread · T1H | Popular vote | 104/207 (50.24%) | 95/192 | 15 |
| Spread · T1H | Equal families | 104/207 (50.24%) | 94/189 | 18 |
| Spread · T1H | Validation points | 104/207 (50.24%) | 95/192 | 15 |
| Total · T5M | Market control | 104/207 (50.24%) | — | 0 |
| Total · T5M | First ranked model | 93/207 (44.93%) | 79/179 | 28 |
| Total · T5M | First restricted model | 93/207 (44.93%) | 86/192 | 15 |
| Total · T5M | First model with reserve | 92/207 (44.44%) | 85/192 | 15 |
| Total · T5M | Popular vote | 96/207 (46.38%) | 89/192 | 15 |
| Total · T5M | Equal families | 95/207 (45.89%) | 87/190 | 17 |
| Total · T5M | Validation points | 95/207 (45.89%) | 88/192 | 15 |

## Why this differs from the original replay

The [published comparison](r248-grid.html) needs a first-rank pick on the identical question. Its original 194-game sample stays fixed. Of the 13 extra finals, the original archive had 13 late one-hour spread questions and nine late five-minute total questions. Here a separate comparison drops the published leader and reconstructs earlier quotes for the frozen R248 representatives and delegates. Changing the time can change the line, the market control and the eligible voters. A reconstruction cannot recover an absent pregame issue.

The study retains all 207 fixtures in 320 panels. Each uses one venue, contract design, market, cutoff and timing rule. The 160 latest-by-deadline panels kept 18,676 original questions and added 1,203, for 19,879 graded and 13,241 unavailable or excluded rows. Thirty-one panels have 207 grades. The 160 nearest-observation panels have 20,436 grades, including 6,896 observations after their deadlines. Forty have 207 grades. These totals overlap because the same game appears across panels. No percentages pool those repeated games.

We evaluated 3,971 recovered observations and 63,536 individual forecast probabilities. On 61,248 probabilities the strike was already registered and all decisions matched. The remaining 2,288 used the same frozen pricing rules at additional strikes. Original graded decisions and published exclusions take precedence over duplicates. Provider-only exchange prices remain ungraded where native contract identity and settlement were unverified. A tie or push is never a correct or incorrect call.

## Files and definitions

The [fixture ledger](r248-repriced.csv.gz) lists every game. The [coverage table](r248-repriced-coverage.csv) gives the reason for missing grades. The [matched ranking](r248-repriced-rank.csv.gz) orders 34 methods on the identical scored games in each panel. The [head-to-head table](r248-repriced-comparison.csv.gz) includes direct-only pairs and every disagreement count. The [observations](r248-repriced-observations.csv.gz) retain each new quote assessment, including duplicates and ungraded questions.

Ranked and restricted representatives retain their [2024–25 validation order](r248-validation.csv). The restricted view removes the weekly market group and residual target. Reserve first uses the ranked selection and then tries the same family’s restricted model. Each view also has an equal and a weighted eight-representative vote. Separate caucus rules evaluate up to 100 distinct delegates per family. The control supplies a fallback for missing model inputs, tied votes or no eligible votes. Direct-only denominators can differ. A high retrospective rank is no evidence of a signed pick.
