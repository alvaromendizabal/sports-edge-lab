# NCAA Division I women’s basketball · V18 execution prompt

**[Kalshi coverage first](../kalshi.md).** Before training or selection, recover winner, spread and total prices for every game at all ten cutoffs in 2025–26 validation and 2026–27 testing. Archive both ledgers and report gaps separately. Keep all four venues. Never select on test data.

[Use the actual line and both quoted payouts as model inputs](../line-inputs.md) in training and at inference. Reprice every supported target at its cutoff. Test price-free, line-only, paired-price, movement and interaction variants chronologically. Report gaps in historical training prices separately.

[V18 season split and test eligibility](../seasons.md) · [Injury impact](../injuries.md) · [Algorithm requirements](../algorithms.md) · [Stories](../stories.md)

[Feature engineering](../features.md) · [Owner directive](owner.md) · [Full supplement](supplement.md) · [Election](../caucus.md) · [Shared research](../exchange.md) · [All prompts](../short-prompts.md)

```text
Follow https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v18/ncaaw/owner.md

Kalshi first. Before training or selection, recover and archive every game at all ten cutoffs for winner, spread and total in 2025–26 validation and 2026–27 testing. Use authorized The Odds API history, alternates and native bid/ask archives. Report exact, earlier, late, missing and pending rows by source. Never substitute another venue or select on test data.

Train and predict with the actual signed spread or total and both quoted payouts. For winners use the exact predicate and quoted sides. Reprice each cutoff. Compare price-free, line-only, paired-price, movement and interaction variants chronologically. Show missing training prices.

Train on 2020–21 through 2024–25. Use 2025–26 for validation only and 2026–27 for testing only. Keep postseason with its starting season. Fit only on training data. Use chronological out-of-fold predictions only within training. Select models, policies and delegates on validation alone. Freeze all choices before opening eligible test outcomes. Never refit after selection. Report previously seen test games as historical replay only.

Resume Division I women only. Keep separate team IDs, fits, locks and grades. Include small programs, neutral events, conference tournaments and national postseason. Recover verified work in ~/Janus/ncaaw/. Apply V57 verified private S3 archiving, oldest eligible closed work first, targeting 1 TB free. Refresh one entry per feature before research. Keep fast exact local history and qualified lossless Parquet.

Cover every official game, all ten cutoffs and four venues. Reprice supported lines. Show gaps, direct calls and fallbacks. Separate on-time calls, reconstructions and verified forward issues.

Build new basketball features and interactions, including shot quality, rotations, travel, rest and back-to-backs, markets, common and unique opponents and training-only errors. Estimate injury impact, lost and recovered production from cutoff-time replacements, workload, returns, continuity and matchups. Report chronological ablation gains separately for spreads and totals.

Review all five projects. Fit locally within training only. Test all 28 listed methods and tune at least 25 distinct scikit-learn algorithms, counting variants once. Test combinations, recombinations and out-of-fold cross-family ensembles. Publish the complete algorithm leaderboard, failures and contributions. Elect up to 100 diverse delegates per family and market on 2025–26 validation only. Compare popular, equal-family and validation-weighted votes with leaders and markets on identical questions at and across cutoffs. Report turnout and disagreements. Target 75% separately for spreads and totals.

Publish switchable top-five winner, spread and total picks to ncaaw.janusforecast.com, GitHub and offline. Give each model a brief feature summary in plain language. Preserve approved Stories by team, matchup, week or slate, season and category. Use Cutback #53 only. Default and reset to Porcelain.

Show progress. Use up to 47 qualified workers solo or 42 or fewer shared. Verify $2.57/hour on ml.c7i.12xlarge. Separate elapsed compute from the $200 guard. Qualify and upload. Return one guarded command. I launch the main. Only launch on explicit request for this run.
```
