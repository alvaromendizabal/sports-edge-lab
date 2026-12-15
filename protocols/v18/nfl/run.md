# NFL · V18 execution prompt

**[Kalshi coverage first](../kalshi.md).** Freeze the 2025 validation and 2026 test quote ledgers before fitting. Use Kalshi for validation, selection and testing. Use regular DraftKings Sportsbook for 2020–2024 training. Recover every winner, spread and total pair at all ten cutoffs. Use the closest eligible earlier pair when the exact observation is missing. Refresh the dated gap reports before selection. Retain all four venues separately.

NFL validation covers 285 games including 13 postseason games. Preserve the 207-game snapshot and game 208 as separate parts of the 208 exposed test finals. Append subsequent finals once by stable ID. Exposed results remain historical replay only.

[Use the actual line and both quoted payouts as model inputs](../line-inputs.md) in training and at inference. Reprice every supported target at its cutoff. Test price-free, line-only, paired-price, movement and interaction variants chronologically. Report gaps in historical training prices separately.

[V18 season split and test eligibility](../seasons.md) · [Injury impact](../injuries.md) · [Algorithm requirements](../algorithms.md) · [Stories](../stories.md)

[Feature engineering](../features.md) · [Owner directive](owner.md) · [Full supplement](supplement.md) · [Election](../caucus.md) · [Shared research](../exchange.md) · [All prompts](../short-prompts.md) · [NFL rules](caucus.md)

```text
Follow https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v18/nfl/owner.md in full.

NFL only. Resume verified work in ~/Janus/nfl/. Check active jobs first. Leave the Space on. Preserve weekly locks, flex revisions, postseason and Circa. Apply V57 oldest eligible first, aim for 1 TB free, refresh unique features, retain fast exact history and verify lossless Parquet.

Kalshi first. Archive every game at all ten cutoffs for winner, spread and total. Use Kalshi for 2025–26 validation and selection (285 games including 13 playoffs) and 2026–27 testing (208 exposed finals, then append). Use regular DraftKings Sportsbook pairs for 2020–2024 training, exact or closest earlier at each cutoff. Never substitute another venue. Use authorized The Odds API history, alternates and native Kalshi bid/ask archives. Freeze source gaps before fitting and refresh before selection. Show exact, earlier, late, missing and pending rows. Keep all four venues separate.

Train and reprice on signed lines or exact winner predicates and both payouts. Compare price-free, line-only, paired, movement and interaction models. Use expanding folds predicting 2022–2024. Fit transforms, calibration and ensembles within training only. Select all choices including cutoffs and delegates on 2025 alone. Freeze before testing. Never refit. Label exposed games as replay.

Test football interactions, pregame observations and projected game weather, opponent strength, common and unique opponents, earlier errors and injury-related lost and recovered production. Report matched spread and total ablations separately.

Review five projects. Fit locally. Attempt 28 methods, tune and evaluate 25+ distinct sklearn algorithms each for spreads and totals plus five external families. Resume 1,023 subsets and out-of-fold ensembles. Compare three votes with leaders and markets, up to 100 diverse delegates per family and market. Target 75% each for winner, spread and total.

Publish the leaderboard, contributions, failures, gaps, fallbacks and switchable top-five picks with plain-language features. Verify nfl.janusforecast.com, GitHub and offline. Preserve 27 Week 14 graphics and later approved Stories. Cutback #53 only. Default and reset to Porcelain.

Show progress every 10–15 seconds. Separate planned, new, reused, failed and pending fits from outputs. Use up to 48 qualified workers solo or 42 or fewer shared. Verify $2.57/hour on ml.c7i.12xlarge. Separate elapsed compute from the $200 guard. Qualify, upload and return one SHA-256-guarded command. I launch unless I explicitly delegate this run.
```
