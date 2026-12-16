# NFL · V18 execution prompt

[Owner guide](owner.md) · [Four-venue research](../venue-models.md) · [All prompts](../short-prompts.md)

Copy this block into the matching project chat.

```text
Follow https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v18/nfl/owner.md and https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v18/venue-models.md in full.

Resume NFL only in ~/Janus/nfl/. Keep weekly locks, flex revisions, Circa and postseason. Reconcile 285 validation games (13 postseason) and all 208 exposed finals (207 + PIT–JAX), then append. Preserve R258–R260. Check R261 (r261-b23d47838f34) and newer jobs before acting. Preserve the Space and checkpoints. Never duplicate a job. Apply V57 and refresh features.

Kalshi first. Archive all four venues, every game, ten cutoffs and three markets. Freeze gaps before fitting and refresh before selection. Require exact or latest earlier eligible pairs.

Train 2020–2024 with expanding 2022–24 folds. Train each sportsbook on itself. Add eligible native history to DraftKings for Kalshi and FanDuel for Polymarket US. Audit global Polymarket separately. Compare both books individually and together, native-only, pooled and price-free models.

Reprice exact predicates, signed lines and both payouts. Test movement, freshness, interactions and out-of-fold market errors. Include pregame conditions, projected weather, pressure, passing, rushing, penalties and coaching, opponent comparisons and injury ablations.

Preserve verified work. Attempt 28 methods, tune 25+ distinct sklearn algorithms per spread and total plus five external families. Resume the 1,023 subsets, stacking and three votes.

For Polymarket US, validate and select exclusively on FanDuel 2025–26. Freeze its models, policies, delegates and cutoffs. Reprice and test only on Polymarket US 2026–27. Label the FanDuel selection basis. Use each other venue’s own quotes for selection and testing. Hold unsupported questions. Freeze before testing. Never refit. Before validation, save and verify all fitted transforms, estimators, calibration and ensemble states for future scoring. After freeze, score new games only with those states. Archive each original predeadline decision with its evidence and independent timestamp. Keep experimental previews unsigned. Keep historical leaders, validation challengers and verified forward records separate. Beat each venue and target 75% independently for winners, spreads and totals.

After each verified final and run, refresh all model and control records. Regrade up to 100 validation-frozen models per venue, cutoff and market. Show correct/all finals, matched accuracy and exclusions. Reorder historical top fives by correct count, then matched accuracy. Keep validation slots fixed. Put five switchable individuals above the All-Pro Panel. Show live validation leaders, IDs and input summaries. Verify Week 15 and later native lines, source clocks and signed issues. Verify results, failures and all views on nfl.janusforecast.com, GitHub and offline. Preserve 27 Week 14 graphics and later approved Stories, Cutback #53 and Porcelain default/reset. Report every 10–15s. Verify worker and cost limits. Qualify, upload and return one SHA-256-guarded command. I launch unless explicitly delegated for this run.
```
