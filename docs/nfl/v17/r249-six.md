# NFL R249 · Six tests of model voting

**Spread at one hour.** The highest observed score among the six was 113/207 (54.59%) for Learned. Its margin was -16 correct picks against the published leader and +2 against the market. It needed 43 more correct picks to reach 75% on the same 207 games.

**Total at five minutes.** The highest observed score among the six was 122/207 (58.94%) for Contrarian. Its margin was -13 correct picks against the published leader and +18 against the market. It needed 34 more correct picks to reach 75% on the same 207 games.

These are exploratory replays of completed 2026 games. We had already seen outcomes and earlier voting errors. The six rules were fixed before inspecting R249 votes. The reference leader was chosen using season results. The five individual challengers were chosen using 2024 and 2025 weekly validation. There are no new signed grades. Keep weekly locks, flex revisions and Circa unchanged.

[Each pick](r249-six-games.csv) · [Paired tests](r249-six-paired.csv) · [All panels](r249-six.csv) · [Earlier 194 games](r249-six-first.csv)

## Spread · one hour before kickoff

The first column includes late records. The next column counts only the caucus or individual model’s own calls on those same games. A fallback uses the fixed market side. The published leader lacks a direct or fallback flag for the thirteen added games. The on-time column retains the archived deadlines. Recovered lines can differ, so the published leader has no result in that column.

| Method | All originals | Direct hits | Fallback hits | On time | Recovered by deadline |
|---|---:|---:|---:|---:|---:|
| Published leader | 129/207 (62.32%) | 116/180 | 8/14 | 124/194 (63.92%) | — |
| Market benchmark | 111/207 (53.62%) | — | — | 106/194 (54.64%) | 110/207 (53.14%) |
| 1 · TensorFlow | 113/207 (54.59%) | 100/179 | 13/28 | 108/194 (55.67%) | 112/207 (54.11%) |
| 2 · PyTorch | 97/207 (46.86%) | 84/179 | 13/28 | 92/194 (47.42%) | 96/207 (46.38%) |
| 3 · LightGBM | 107/207 (51.69%) | 94/179 | 13/28 | 102/194 (52.58%) | 106/207 (51.21%) |
| 4 · RandomForest | 97/207 (46.86%) | 84/179 | 13/28 | 92/194 (47.42%) | 96/207 (46.38%) |
| 5 · ExtraTrees | 107/207 (51.69%) | 94/179 | 13/28 | 102/194 (52.58%) | 106/207 (51.21%) |
| Contrarian | 103/207 (49.76%) | 93/189 | 10/18 | 97/194 (50.00%) | 103/207 (49.76%) |
| Diversity | 110/207 (53.14%) | 97/179 | 13/28 | 105/194 (54.12%) | 109/207 (52.66%) |
| Dynamic | 107/207 (51.69%) | 94/179 | 13/28 | 102/194 (52.58%) | 106/207 (51.21%) |
| Elite | 102/207 (49.28%) | 89/179 | 13/28 | 97/194 (50.00%) | 101/207 (48.79%) |
| Learned | 113/207 (54.59%) | 100/179 | 13/28 | 108/194 (55.67%) | 112/207 (54.11%) |
| Specialist | 109/207 (52.66%) | 96/179 | 13/28 | 104/194 (53.61%) | 108/207 (52.17%) |
| Popular vote | 103/207 (49.76%) | 93/189 | 10/18 | 97/194 (50.00%) | 103/207 (49.76%) |
| Equal families | 102/207 (49.28%) | 90/186 | 12/21 | 96/194 (49.48%) | 102/207 (49.28%) |
| Validation points | 102/207 (49.28%) | 93/190 | 9/17 | 96/194 (49.48%) | 102/207 (49.28%) |
| R248 popular vote | 104/207 (50.24%) | 95/192 | 9/15 | 98/194 (50.52%) | 104/207 (50.24%) |
| R248 equal families | 104/207 (50.24%) | 94/189 | 10/18 | 98/194 (50.52%) | 104/207 (50.24%) |
| R248 validation points | 104/207 (50.24%) | 95/192 | 9/15 | 97/194 (50.00%) | 104/207 (50.24%) |

### What changed when the six opposed the published leader?

| Challenger | Challenger alone correct | Leader alone correct | Change | 95% weekly interval in points | Adjusted paired p |
|---|---:|---:|---:|---:|---:|
| Contrarian | 31 | 57 | -26 | -20.37 to -4.76 | 1 |
| Diversity | 40 | 59 | -19 | -16.75 to -1.92 | 1 |
| Dynamic | 38 | 60 | -22 | -16.75 to -4.85 | 1 |
| Elite | 35 | 62 | -27 | -21.26 to -4.95 | 1 |
| Learned | 41 | 57 | -16 | -13.79 to -1.51 | 1 |
| Specialist | 39 | 59 | -20 | -16.11 to -3.38 | 1 |

The learned rule picked home covers 109 times against 97 actual home covers. Removing one family at a time left 101 to 113 correct picks. The contrarian test changed 2 popular choices, of which 1 improved and 1 worsened. Its 90% threshold was motivated by R248 on these games. That prior exposure rules out independent confirmation here.

## Total · five minutes before kickoff

The first column includes late records. The next column counts only the caucus or individual model’s own calls on those same games. A fallback uses the fixed market side. The published leader lacks a direct or fallback flag for the thirteen added games. The on-time column retains the archived deadlines. Recovered lines can differ, so the published leader has no result in that column.

| Method | All originals | Direct hits | Fallback hits | On time | Recovered by deadline |
|---|---:|---:|---:|---:|---:|
| Published leader | 135/207 (65.22%) | 122/180 | 6/14 | 130/198 (65.66%) | — |
| Market benchmark | 104/207 (50.24%) | — | — | 98/198 (49.49%) | 104/207 (50.24%) |
| 1 · RandomForest | 90/207 (43.48%) | 76/179 | 14/28 | 84/198 (42.42%) | 90/207 (43.48%) |
| 2 · XGBoost | 95/207 (45.89%) | 81/179 | 14/28 | 89/198 (44.95%) | 95/207 (45.89%) |
| 3 · TensorFlow | 92/207 (44.44%) | 78/179 | 14/28 | 86/198 (43.43%) | 92/207 (44.44%) |
| 4 · PyTorch | 95/207 (45.89%) | 81/179 | 14/28 | 89/198 (44.95%) | 95/207 (45.89%) |
| 5 · ExtraTrees | 94/207 (45.41%) | 80/179 | 14/28 | 88/198 (44.44%) | 94/207 (45.41%) |
| Contrarian | 122/207 (58.94%) | 115/192 | 7/15 | 117/198 (59.09%) | 122/207 (58.94%) |
| Diversity | 92/207 (44.44%) | 78/179 | 14/28 | 86/198 (43.43%) | 92/207 (44.44%) |
| Dynamic | 93/207 (44.93%) | 79/179 | 14/28 | 87/198 (43.94%) | 93/207 (44.93%) |
| Elite | 93/207 (44.93%) | 79/179 | 14/28 | 87/198 (43.94%) | 93/207 (44.93%) |
| Learned | 92/207 (44.44%) | 78/179 | 14/28 | 86/198 (43.43%) | 92/207 (44.44%) |
| Specialist | 96/207 (46.38%) | 82/179 | 14/28 | 90/198 (45.45%) | 96/207 (46.38%) |
| Popular vote | 94/207 (45.41%) | 87/192 | 7/15 | 89/198 (44.95%) | 94/207 (45.41%) |
| Equal families | 94/207 (45.41%) | 86/191 | 8/16 | 89/198 (44.95%) | 94/207 (45.41%) |
| Validation points | 93/207 (44.93%) | 86/192 | 7/15 | 88/198 (44.44%) | 93/207 (44.93%) |
| R248 popular vote | 96/207 (46.38%) | 89/192 | 7/15 | 91/198 (45.96%) | 96/207 (46.38%) |
| R248 equal families | 95/207 (45.89%) | 87/190 | 8/17 | 90/198 (45.45%) | 95/207 (45.89%) |
| R248 validation points | 95/207 (45.89%) | 88/192 | 7/15 | 90/198 (45.45%) | 95/207 (45.89%) |

### What changed when the six opposed the published leader?

| Challenger | Challenger alone correct | Leader alone correct | Change | 95% weekly interval in points | Adjusted paired p |
|---|---:|---:|---:|---:|---:|
| Contrarian | 27 | 40 | -13 | -11.82 to -0.98 | 1 |
| Diversity | 39 | 82 | -43 | -31.58 to -9.31 | 0.01801 |
| Dynamic | 40 | 82 | -42 | -31.63 to -8.46 | 0.0277 |
| Elite | 40 | 82 | -42 | -30.62 to -8.91 | 0.0277 |
| Learned | 39 | 82 | -43 | -31.28 to -9.55 | 0.01801 |
| Specialist | 35 | 74 | -39 | -30.14 to -6.80 | 0.0361 |

The contrarian rule picked Overs 104 times against 111 actual Overs. Removing one family at a time left 113 to 123 correct picks. The contrarian test changed 104 popular choices, of which 66 improved and 38 worsened. Its 90% threshold was motivated by R248 on these games. That prior exposure rules out independent confirmation here.

## How the six rules work

- **Contrarian** — Reverse the popular choice only when both turnout and agreement reach 90%. The threshold was inspired by prior results on this same season.
- **Diversity** — A small group of historically accurate models votes. Each added member must disagree with every seated member on at least 10% of validation decisions.
- **Dynamic** — Earlier annual reliability sets each vote’s weight. The 2025 record counts twice as much as 2024, with weights frozen for 2026.
- **Elite** — The three family leaders with the strongest weaker season get one vote each.
- **Learned** — A blend learns nonnegative weights from held-season decisions and freezes them before replaying 2026.
- **Specialist** — Three families vote based on how reliably they predicted their chosen side in earlier seasons.

Five rules draw from one validation representative per family. The contrarian rule uses the full popular election. Missing input clocks or ineligible prices block votes. A tied or empty vote contributes the market fallback only to the inclusive score. The diversity rule elected five representatives each for spreads and totals. For winner calls only one qualified because the other ballots were too similar. Ballot shares are not calibrated probabilities.

## Coverage and uncertainty

Each of 580 panels retains 207 games. Four venues, ten cutoffs, three markets and several contract and timing definitions generate repeated observations. Of these panels, 400 had at least one grade, 101 had 207, and 180 had no verified grade. Each of six methods was applied to 79,081 eligible questions. That is 474,486 decisions and 30,000 paired summaries. Do not pool them into a season rate. Every unsupported row retains its original reason in the full panel export.

We compared each rule against thirteen fixed rivals in each of the two original samples. The 156 primary contrasts include exact two-sided tests on discordant pairs, a separate sign test over 14 week blocks and Holm correction within each test type. The intervals use 10,000 whole-week bootstrap resamples. Within-week outcome shuffles test whether a similar gain occurs under randomized results. There are only fourteen weeks. Carryover between weeks and earlier inspection limit inference. Other panels are descriptive. The full data include direct-only intersections, marginal accuracy intervals, and family removals with the other weights held fixed. For the market comparison the direct-only sample includes every direct challenger call.

A gain confined to fallbacks cannot justify a policy change. Require stricter matched wins against the incumbent and market in an independent future review before any switch.

In the game records, 1 means home or Over and 0 means away or Under. For spreads the threshold is the required home margin, so its sign reverses for display as a home handicap. For totals it is the quoted points threshold. The approved market rules govern ties and voids. The original column may include observations or calculations after the deadline. An on-time quote does not establish an issued forecast.

[Game panels and missing reasons](r249-six-all.json.gz) · [All pairings](r249-six-all-pairs.csv.gz) · [Family removals](r249-six-drop.csv.gz) · [Anchor data](r249-six.json)

Trial registration SHA-256 `b833f7de60ae582ff932c625516fb72e81b72fb3193ff842a33a8a134b1939b2`.

## Additional check against all five published ranks

This descriptive check was added after the six-rule trial. The five historical ranks were selected with 2026 outcomes and may represent different model versions over time. On all 207 archived Kalshi questions each of the five beat all six voting challengers in both markets. These rankings provide no independent forward evidence.

| Published rank | Spread · one hour | Total · five minutes |
|---|---:|---:|
| 1 | 129/207 | 135/207 |
| 2 | 127/207 | 134/207 |
| 3 | 127/207 | 132/207 |
| 4 | 126/207 | 133/207 |
| 5 | 128/207 | 133/207 |

[Archived rank picks](r249-six-published.csv) · [All historical rank comparisons](r249-six-published-pairs.csv.gz)

Secondary comparisons expose any missing rank and report matched counts. Only identical questions qualify. Unknown direct status on the later thirteen games stays outside the both-direct subset.
