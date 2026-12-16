# NFL results through Week 14

**R271 finished. No market reached 75% across 208 finals.** That takes 156 correct picks for each venue, market and cutoff. The highest historical counts were 152 winners at DraftKings, 136 spreads at Kalshi and 139 totals at DraftKings. These are retrospective records. R271 added zero independently verified pregame picks.

## Week 15

[Game desk](https://nfl.janusforecast.com/) · [Latest picks and agreement](NFL-Week15-Latest-v20.csv) · [Every pick and model record](NFL-Week15-Picks-v20.csv) · [Two-hour comparison and coverage](R271-Kalshi-timing.md)

The December 16 snapshot includes all 16 games at four venues, ten cutoffs and three markets. That gives 1,920 lines with 9,600 individual picks. There are 1,728 early forecasts and 192 reconstructed questions. For each line, the majority comes first. Selecting an individual model shows its own pick and replay results, and each team record opens the earlier decisions, lines, scores and running record.

For Kalshi, DraftKings and FanDuel the latest view compares available historical leaders at the same observed line. A specific cutoff narrows the pool to that deadline. A saved classification for a different spread cannot supply today's pick. Polymarket US uses only the order and deadline selected from FanDuel 2025. It uses Polymarket US prices and 2026 records. Official validation choices and forward records remain separate from these historical comparisons.

For San Francisco at Los Angeles, the Kalshi snapshot shows San Francisco on the No LAC contract (5 of 5), SF −10.5 (4 of 5), and Over 49.5 (5 of 5). At the five-minute setting, the spread vote is LAC +10.5 (3 of 5). That deadline has its own eligible lineup. Prices may change before kickoff. Voting strength is agreement among models. Training history appears beside each model. In the restored weekly forecasts, 142 of 192 inputs were available, including form through November 24 and some 2021 unit profiles. No current injury or weather update was verified for these picks.

The live and [offline checks](NFL-v22-local-verification.json) covered all 19,200 team buttons and all 600 historical top-five positions. The [season results](R271-replay.csv) reflect the completed R271 study. R272 stopped December 16 with 106,678 checkpoint rows retained, including two failures. See [coverage by season and cutoff](coverage.md). New prices recovered after the study freeze are evaluated separately. Ties and pushes are listed apart from missing quotes. The timing study shows actual observation times and keeps later prices out of the original decisions.

## Where the 136 records came from

- **Kalshi spread, one day before kickoff.** Huber got 136/208 against 120/208 for the market. Its inputs included past prediction errors, common opponents, rest, coaching, the line and both payouts. Only this cutoff reached 136 for spreads in the saved shortlists.
- **Kalshi total, five minutes before kickoff.** The reversed Ridge model got 136/208 against 104/208. It used team strength and weekly prices. Of 208 decisions, 194 came directly from the model and 14 used the market fallback. Nine decisions came after the cutoff. On the 199 decisions by the cutoff, Ridge got 131 right and the market got 98. Reversed Extra Trees also recorded 136 at 30 and 15 minutes.
- **Different leaderboards answer different questions.** The historical list includes earlier editions and their original timing rules. The R271 list froze five models in validation order before scoring 2026. The best of its 100 at a cutoff is a hindsight comparison. A historical score alone cannot supply a new pick without the saved model and the inputs it needs for that line.

## Results by venue

Each score column shows the highest **number correct out of 208** across ten cutoffs. The columns can peak at different cutoffs. Compare methods on the same row of [R271-replay.csv](R271-replay.csv) for a fair head-to-head. The last column gives the range of games with a decisive grade at each cutoff.

| Venue | Market | Saved history | R271 best of 100 | Frozen #1 | Frozen five majority | Best of 47 combinations | Graded |
|---|---|---|---|---|---|---|---|
| Kalshi | Winner | 151 | 147 | 144 | 143 | 146 | 207 |
| Kalshi | Spread | 136 | 133 | 124 | 123 | 130 | 207–208 |
| Kalshi | Total | 136 | 132 | 115 | 116 | 122 | 207–208 |
| DraftKings | Winner | 152 | 151 | 139 | 142 | 146 | 207 |
| DraftKings | Spread | 127 | 125 | 117 | 113 | 124 | 202–204 |
| DraftKings | Total | 139 | 123 | 115 | 109 | 122 | 208 |
| FanDuel | Winner | 148 | 148 | 147 | 144 | 144 | 207 |
| FanDuel | Spread | 132 | 127 | 119 | 119 | 121 | 203–206 |
| FanDuel | Total | 138 | 130 | 111 | 112 | 120 | 208 |
| Polymarket US | Winner | 97 | 97 | 93 | 92 | 95 | 125–128 |
| Polymarket US | Spread | 22 | 22 | 18 | 18 | 20 | 13–28 |
| Polymarket US | Total | 23 | 22 | 19 | 19 | 20 | 13–28 |

The [historical five](R271-history.csv) come from 23,792 distinct model, venue, market and cutoff records. Each row shows the model, feature groups, direct calls, fallbacks, late decisions and matched market score. The [validation five](R271-validation.csv) include the training source, pricing inputs, matched accuracy and 95% Wilson intervals. Those intervals are descriptive and do not adjust for searching many models.

## Why the panels can trail one model

The **All-Pro Panel** tests one vote per delegate, equal weight by algorithm and validation-based weights. All 33 algorithms had representatives in every validation group. The broader vote had 3,008–3,300 delegates per group. R271 also compared 44 combinations trained on earlier seasons. The family stacks drew on 74–97 representatives per group, each evaluated on games outside its own training fold. Only 36 of 120 frozen top fives contained five distinct algorithms. The five agreed unanimously on 7,705 of 20,336 graded comparisons. More votes can reinforce a shared error.

| Method | Beat / tied / lost to frozen #1 | Beat / tied / lost to market |
|---|---|---|
| Frozen #1 | — | 58 / 6 / 56 |
| Five-model majority | 61 / 8 / 51 | 63 / 9 / 48 |
| Popular vote | 63 / 12 / 45 | 62 / 17 / 41 |
| Equal-family vote | 68 / 12 / 40 | 63 / 13 / 44 |
| Validation-weighted vote | 70 / 7 / 43 | 63 / 14 / 43 |

Each comparison uses the same games and lines in one venue, market and cutoff. The five-model majority corrected 1,913 errors by the first choice and overturned 1,806 correct calls. The same games appear at multiple cutoffs. Vote counts measure agreement. They do not estimate the chance of winning.

## Coverage and failures

The 2025 season had 285 games, including 13 playoff games. Of 25,650 selection questions across Kalshi, DraftKings and FanDuel, 24,333 graded. Another 1,233 lacked an eligible price pair, 46 tied or pushed, 26 had unverified winner terms and 12 depended on an unresolved schedule revision. **Polymarket US used FanDuel validation exclusively** and was scored only on its own 2026 questions. Each other venue used its own quotes for both stages.

The 2026 replay preserves the first 207 finals and adds Pittsburgh at Jacksonville as game 208. Every venue has 6,240 questions across ten cutoffs and three markets. The [coverage report](R271-coverage.csv) accounts for every question and separates exact from earlier prices.

| Venue | Paired prices | Graded | Missing eligible pair | Tie or push |
|---|---|---|---|---|
| Kalshi | 6,238 | 6,228 | 2 | 10 |
| DraftKings | 6,240 | 6,173 | 0 | 67 |
| FanDuel | 6,240 | 6,202 | 0 | 38 |
| Polymarket US | 1,733 | 1,733 | 4,507 | 0 |

Kalshi lacked the five-day spread and total for Chicago at Green Bay. Polymarket US had prices for just 13–28 spreads or totals per cutoff. Missing quotes and ties earn no correct pick and remain separate from losses. Of 20,336 graded questions, 2,876 used an exact pair and 17,460 used the latest eligible earlier pair. In 2,179 cases that pair was over a day old. A reconstructed price does not establish that a pick was issued.

## Research record

R271 trained on 1,408 games in 2020–24 with expanding folds for 2022, 2023 and 2024. The final fit used training seasons only. The [fit report](R271-fits.csv) covers 28 scikit-learn algorithms plus XGBoost, LightGBM, CatBoost, PyTorch and TensorFlow in each market. All 2,292,903 admitted settings finished. Of 9,171,612 fits, 2,040,384 were new and 7,131,228 were verified prior fits. All 510,096 new saved models reproduced their recorded predictions with zero side changes and no refits.

A further 2,434 proposed settings lacked training support. Of these, 1,824 lacked a source in training, 450 lacked a verified native pool and 160 had fewer than 48 decisive early games. Injury evidence was sparse and the R271 injury features had no observed 2026 entries. Projected weather coverage varied by deadline. A listed feature group does not imply every input was observed.

**R272 research plan.** The archived inputs support 675,226 additional settings, or 2,700,904 fits. The plan includes 228 derived features, 480 selections inside training folds and 552 searches across all 1,023 nonempty subsets of ten feature groups. Tests remove pressure, passing, rushing, penalties, coaching, opponent comparisons, forecast weather and injury information in turn. They also compare price movement, freshness and earlier market errors. Eight new combinations test two sets of 102 and 142 weekly inputs so models can make picks when fewer fields are available. These are planned comparisons. R271 remains the last completed result in this report.
