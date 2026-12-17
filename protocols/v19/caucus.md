# How the All-Pro Panel votes

Follow the [four-venue model and market-error protocol](venue-models.md). Train DraftKings and FanDuel on their own lines. Compare separate DraftKings and FanDuel fits on both exchanges at every cutoff. Keep the original native-history recipes as controls. Follow the [training comparison](venue-models.md#compare-the-two-sportsbooks). Select Polymarket US models, policies, delegates and cutoffs on **Kalshi 2025 only**. Freeze and test on **Polymarket US 2026 only**. Use each other venue’s own quotes for selection and testing. Keep historical, validation and verified forward boards separate.

**[Kalshi coverage first](kalshi.md).** Follow [target construction](target-construction.md) for every season, venue and game. Freeze winner, spread and total prices and gaps at all nine cutoffs before fitting. Refresh before selection. Keep each approved shift at its actual pregame time and repeat the comparison without shifts. Never select on test data.

Combine sport features with [the actual line and both quoted payouts](line-inputs.md) in every new candidate. Reprice every supported target at its decision time. Test movement, freshness, interactions and earlier out-of-fold market errors on matched questions. Report training gaps separately.

[Season rules](seasons.md) · Train on 2020–21 through 2024–25. Validate on 2025–26 only. Freeze before testing on 2026–27. Football uses the starting year. No refit on validation or test.

A **family** is a forecasting method. A **delegate** is one fitted model with a fixed input set and decision rule. Its **ballot** answers one exact market question. The All-Pro Panel counts these ballots three ways. Agreement measures participation and direction. It does not estimate the probability of winning.

Run this procedure independently for [NFL](nfl/owner.md), [FBS](fbs/owner.md), [NBA](nba/owner.md), [NCAA men](ncaam/owner.md) and [NCAA women](ncaaw/owner.md). Preserve each competition’s membership, schedule revisions, postseason, weekly locks and signed issues. Follow the [NFL roster, historical cohorts, priority cutoffs and contest rules](nfl/caucus.md) for NFL. Keep Circa separate. Share methods through the [knowledge exchange](exchange.md). Refit and qualify locally. Never pool grades, copy fitted weights or give another competition’s winner a seat.

## Elect delegates before scoring

1. Follow the [trial registry](frontier.md) and [model selection rules](models.md). Freeze the competition, market, venue, contract design, cutoff, timing basis, features, scoring, comparators, eligibility and stopping rule. Preserve original registered elections and their validation questions when repricing. Elect winner, spread and total separately. A result for one panel cannot select another panel’s leader.
2. Fit every transform, learner, calibration and stack inside the training period, 2020–24 by season start. Elect only on the 2025 validation season. Freeze delegates, weight allocations, fallback and tie rules before opening the 2026 test results. No later refits.
3. Compare configurations, calibrations, inversions and policies within their registered family. Exclude shuffled controls. Keep classifiers, blends, ensembles and stacks separate unless family membership and compatible targets were registered in advance. An alias, duplicate encoding or extra output earns no seat.
4. Rank complete candidates on identical ordered validation questions by the unrounded 2025 accuracy. Break ties by lower validation Brier loss when probabilities are comparable across the tie group, then ascending registered task tuple and policy index. Record the family, feature mask, configuration, target style, recency, control flag and stable identity.
5. Scan each family in rank order. Seat up to **100 delegates**. Reject repeated feature masks and require at least **5% disagreement with every seated delegate** in that family across the combined validation decisions. On 501 decisions, 25 differences fail and 26 pass. Leave vacancies open. Record incomplete candidates, duplicates, near duplicates, repeated masks, unexamined candidates, shared ballots across families and roster changes. Version and freeze the roster and points before repricing.

Publish each family’s nominee, active seats, votes, vacancies and reasons. Give every eligible family a chance to participate before allocating more seats. The 100-seat limit per family is independent of the top 100 models reviewed for historical standings. Keep the simple five-model majority separate from the three panel votes.

## Check every question

Start from the [official ledger](coverage.md) at [all nine cutoffs](markets.md). Preserve one row per game per panel, including missing prices and unsettled games. Reject duplicate, substituted or missing IDs. Seal sorted target keys and terms separately from results. Require the same fixture revision, source, product, period, signed strike, direction, overtime and settlement terms. Reprice compatible score distributions at that line. A classifier tied to a different strike abstains. Unverified contracts stay price-only.

Require actual archived values, finite market levels and availability flags for every required input by the quote and before play. A new price cannot restore missing weekly features. Every new delegate must use sport inputs, the evaluated line and both payouts. Record input, quote, observation, calculation, issue and deadline clocks. Separate closest historical, available-at-decision, later reconstruction and as-issued records. A recovered price cannot backdate a calculation.

## Count three votes

| Rule | Each side receives |
|---|---|
| Popular vote | One vote per eligible delegate choosing it |
| Equal families | One vote per family with a strict majority for it |
| Validation points | The frozen points of each family with a strict majority for it |

Tied and absent families withhold their family vote and points. A zero-weight family can still participate in the first two tallies.

For each seated delegate compute `(correct + 50) / (graded + 100)` on 2025 validation only. Take the within-family median, subtract 0.5 and floor at zero. Empty families receive zero weight.

With `P` positive families, allocate `min(10,000, 2,000 × P)` points proportionally. Cap each family at 2,000 and redistribute excess proportionally among uncapped positive families until all fit. Round down, then assign remaining points in descending fractional remainder order, breaking ties alphabetically by family ID. Track unallocated and withheld points separately. Never redistribute at game time.

Require a strict majority of votes or points cast. A tie or empty tally means **no panel pick**. Only a full matched replay may use the predeclared, causally available market control on a verified binary question. Label it **fallback**. Unsupported questions remain gaps. Honor pushes, voids and refunds.

Show each side’s count, occupied seats and vacancies. List eligible, missing and late delegates, families with a majority, tied and absent families, and points allocated and cast. Reconcile eligible + missing + late to occupied seats. Flag **low turnout** below 10% overall participation or when fewer than five families have a majority with at least 10% of their own occupied seats voting. Empty families cannot qualify. The warning changes no vote or grade.

## Diagnose failures and test repairs

In the [NFL R248 replay](../../docs/nfl/v17/r248-caucus.md), the popular vote and published leader disagreed on 115 direct total calls at five minutes. The leader won 77 of those disagreements and the vote won 38. Measure who wins disagreements before trusting consensus.

Preregister each repair and its rejection criterion. Mirror the same tests in each sport using local chronological folds, identical targets, exposure, budgets and fallback rules.

| Suspected weakness | Test against the unchanged election |
|---|---|
| Shared errors | Measure ballot overlap and joint mistakes. Remove each family in turn with other weights frozen. Test diversity thresholds and capped cluster votes separately. |
| Poor weights | Compare headcount, equal families and frozen points. Test shrinkage, caps and a convex blend learned on earlier out-of-fold predictions. Compare every member and each omitted family. |
| Missing inputs | Split disagreements by turnout, feature age and missing or late inputs. Delay optional releases and remove movement and age features in turn. Keep sport inputs, the line and both payouts in every roster. |
| Direction bias | Compare home and Over call rates with outcomes. Verify team reversal, equality and strike monotonicity. Pair every inversion with its original. Test recalibration and thresholds on inner folds. |

## Verify and decide

Compare all three rules with the previous election, five selectable policies, published and validation leaders and fixed control. Show original and expanded cohorts separately. Reconcile official finals to graded plus exclusions by reason. In complete binary replays, direct + tied + empty must equal graded. Report correct/graded, percentages, direct and fallback records, ties, empty tallies, pending outcomes and all four paired correctness cells. Separate recovered coverage from flips on common rows.

Apply [paired uncertainty and multiplicity checks](models.md) with week or slate blocks, shuffled controls and family removals. Repeated cutoffs share games. Investigate any winning negative control. Publish gaps, failed tests and null results. Track [spread and total milestones](accuracy-priorities.md) separately at 66.9% and 70%, then 75% for each sport. Track 75% for winners independently.

Keep the All-Pro Panel exploratory. Report validation, current evaluation and independent forward results separately. Reject a repair that fails its registered test or gains only by dropping rows. Preserve weekly locks, season-selected replays and original receipts separately. Require independent verification of immutable inputs, points, ballots, timing and settlements, then a strict matched improvement at the preregistered forward review before promotion. Ties retain the incumbent. Unsigned previews and reconstructions earn zero independent grades. Publish sanitized results. Keep private identities, versioned inputs, hashes and receipts available for audit.
