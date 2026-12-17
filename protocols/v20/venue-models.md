# Two training windows on one NFL schedule

## Freeze each track separately

A fits seasons 2020–24 with expanding folds predicting 2022–24 from earlier years. Select on 2025. For Polymarket US use Kalshi 2025 only. For the other three venues use their own 2025 questions. Freeze the selected states, weights, thresholds, cutoffs, fallback rules and source choices before reading 2026 grades. Preserve the original 2025 winners.

B fits 2020–25. Add a fold predicting 2025 from earlier seasons. The 285 games in that season now belong to training. Evaluate and select on each target venue’s own 2026 schedule through the latest verified final. Label the result **2026 validation**. Only a separate later issue can earn forward credit. Do not use 2026 errors or grades to fit, calibrate, stack or alter features for either track. A 2025 fit from B cannot supply a held 2025 score. Keep A and B states, histories, calibration and scores independent.

In both tracks, match regular DraftKings and FanDuel training separately on identical Kalshi and Polymarket US contracts. Train the sportsbook targets on their own books. Keep native and pooled experiments separately identified. Use the [venue rules](../v19/venue-models.md) for matching and settlement. The B validation assignment above replaces the earlier US validation transfer for B alone.

## What counts as parity

Build one registry from all historical runs plus every new trial. Pair each algorithm, target, training source, cutoff, feature and interaction set, mask, seed, setting, transformation, calibration, budget and decision rule across tracks. The training window and resulting earlier folds differ. Reuse cached work only after verifying its exact identity and predictions. Carry over a research design by refitting it for B. Never transfer A’s weights or fill a missing B result with A’s pick.

Publish counts by track and family for expected, attempted, restored, newly fitted, verified, blocked, failed and outstanding work. Show the oldest unpaired design and the reason. Separate historical catch-up from parity within the newest batch. A small matched batch can finish while the older backlog remains open. Paired comparisons require the same eligible questions. Publish the separate wider results with their support.

Retain [all 28 named methods and the five additional families](../v19/algorithms.md), including XGBoost, LightGBM, CatBoost, PyTorch and TensorFlow. Compare at least 25 distinct scikit-learn algorithms for spreads and for totals. Test the earlier masks, combinations, stacks, [three panel votes](../v19/caucus.md), ensemble families and price control on identical contracts. Report gains, losses, ties, fallback calls, uncertainty and incomplete searches. Do not combine votes across tracks without a separate registered comparison.

## Which pick appears

At every venue, market and cutoff, regrade the complete eligible historical registry including older models outside the first 100. Rank both tracks together by 2026 correct calls over all official finals. Keep the incumbent on an exact matched tie, then use the frozen tie order. Avoid a tie rule based on unequal validation seasons. Keep alternate strikes, late snapshots and different timing policies on separate tables. Expose both books, both tracks and the overall leader. Fill the top five with eligible distinct fits and distinct ballots. A model’s creation date does not disqualify it from replay.

Lead with the best eligible model’s pick, tracking the rank, source, year window, actual terms and decision time. Preserve the highest historical record with its explanation when a missing state or input prevents repricing. Show the next supported call with its own identity. Preserve the five-model vote, All-Pro Panel and ensembles as separate comparisons. Never select the successful book or model separately for each settled game. When new grades reorder the display, prior issues and captured previews stay intact.
