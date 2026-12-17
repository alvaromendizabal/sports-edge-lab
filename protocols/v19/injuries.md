# What changes when a player is unavailable?

**[Kalshi coverage first](kalshi.md).** Follow [target construction](target-construction.md) for every season, venue and game. Freeze winner, spread and total prices and gaps at all nine cutoffs before fitting. Refresh before selection. Keep each approved shift at its actual pregame time and repeat the comparison without shifts. Never select on test data.

Follow the [four-venue model and market-error protocol](venue-models.md). Train DraftKings and FanDuel on their own lines. Compare separate DraftKings and FanDuel fits on both exchanges at every cutoff. Keep the original native-history recipes as controls. Follow the [training comparison](venue-models.md#compare-the-two-sportsbooks). Select Polymarket US models, policies, delegates and cutoffs on **Kalshi 2025 only**. Freeze and test on **Polymarket US 2026 only**. Use each other venue’s own quotes for selection and testing. Keep historical, validation and verified forward boards separate.

[Season rules](seasons.md) · Train on 2020–21 through 2024–25. Validate on 2025–26 only. Freeze before testing on 2026–27. Football uses the starting year. No refit on validation or test.

For every sport, estimate how much production a team could lose, how much its replacements and returning teammates could recover, and what remains uncertain. Test whether those estimates improve spread and total decisions separately. An injury count alone cannot answer that question.

[Feature engineering](features.md) · [Price clocks](markets.md) · [Selection](models.md) · [Coverage](coverage.md) · [Reference example](reference/injury_impact.py) · [Checks](reference/test_injury_impact.py)

## Freeze the evidence first

1. For every official fixture, revision, venue and cutoff, resolve the earliest applicable decision, price, lock and cutoff deadline. Follow the [information rules](features.md#information-available-at-the-decision). Rebuild each historical snapshot. Keep contemporaneous calls, later reconstructions and verified forward issues separate. Preserve the original NFL weekly locks, flex revisions and Circa entries.
2. Keep each parent’s stable identity, source rights, first defensible release, receipt and revision times, effective roster dates, fit horizon and outdated or missing reason. Use only prior eligible assignments and settled efficiency observations. A practice report may enter at its release. A later inactive list, actual lineup, snap count, minutes played or postgame explanation cannot change an earlier feature.
3. Distinguish out, available, limited, uncertain and unknown. Estimate participation, workload restrictions and **joint** scenarios for related absences using earlier training folds. Calibrate separately by sport, role, source and time remaining where supported. Never assume that silence means healthy. Keep unequal coverage across teams visible. An unknown starter or a missing role forecast needs a gap or a registered fallback with its own label.

## Account for the work

Freeze a healthy reference rotation for the same opponent, pace and assignment opportunities. For each plausible lineup, give named players or registered reserve groups realistic workload caps. Allocate each vacated unit once. Check both the role total and each player’s combined limits across assignments. Keep unallocated volume explicit. Do not sum overlapping contributions such as a quarterback's yards and a receiver's yards on the same play.

| Input | Football examples | Basketball examples |
|---|---|---|
| Replacement talent and prior efficiency | Depth, earlier value per route or rush, pressures per pass rush, protection losses per snap | Scoring and defensive efficiency by role, shot quality and creation per possession |
| Assignment experience | Prior snaps at the specific protection, coverage or route assignment, including position changes | Earlier minutes as primary handler, screener, rim protector or point-of-attack defender |
| Redistributed workload | Vacated targets, carries and protection duties, with depth and fatigue limits | Expected minutes, touches, usage and substitution patterns under realistic rotation limits |
| Returning teammates and lineup continuity | Returning linemen, adjacent starts, familiar coverage pairs, shared work with the quarterback | Minutes restrictions, prior shared minutes, unit combinations and staggered creators |
| Opponent compatibility | Replacement tackle against the opposing edge rush, new coverage pair against target depth | Reserve handler against pressure, switching against spacing, rebound matchups |

Use each project’s own players, competitors and calendar. Check transfers, new assignments, sparse depth charts and bowl availability in FBS. Account for NBA rotation clocks, rest and back-to-backs. Estimate men's and women's college rotations independently. Shrink sparse estimates toward a local role prior learned on earlier data. Report the observed support, share relying on priors, scenario range and sensitivity to workload and status assumptions.

In a common unit, report healthy production, lost production on displaced assignments, recovered production on reassigned work, continuity effects and net change. Report the portion recovered by returners separately and count it only once. Hold opponents fixed when comparing scenarios. Model changes in overall pace or volume separately. Combine scenarios by their probabilities. Allow negative contributions and recoveries above the original loss. Treat these estimates as predictions of what could happen. They do not establish a causal injury effect.

## Chronological ablations

Register the hypothesis, data availability, expected populations, tuning budget and negative controls before inspecting held results. Fit all priors, probability models, workload estimates, interactions, selection, preprocessing and calibration on earlier training rows. Build derived training predictions out of fold. Use the single validation season beginning in 2025. Freeze before the 2026 test. Keep current-season labels outside selection. Retain all failures, including unsupported roles and late data.

- Compare the incumbent without injury inputs, status counts only, lost workload alone and the full replacement model. Add each input group separately, then remove each group from the full model and refit. Remove downstream combinations and learned features derived from an omitted group. Test returners separately from continuity, and opponent compatibility separately from general opponent strength.
- Keep sport inputs, the actual line and both payouts across all comparisons. Test injury interactions with price movement and freshness, then remove those interactions. Test earlier news vintages, swapped opponents and shuffled assignments within comparable prior roles. Quarantine any feature that passes only with later news. Verify that changing future reports and postgame player use cannot alter earlier snapshots.
- Within each sport, held season, venue, design, cutoff and timing basis, compare identical games, signed strikes, targets and settlement rules. Preserve the full official manifest. Show paired correct counts, matched denominator, gains, losses, percentage-point change, game-clustered uncertainty, calibration and stability. Report **spread and total accuracy separately**, including nulls and declines. Break out direct decisions, registered fallbacks and excluded rows with reasons. Report both matched coverage and the full-policy result. Across cutoffs use the registered aggregate and retain game clustering.
- Keep raw reports and fitted parameters private. Give the public model card a short explanation of the verified groups actually used. A synthetic example, a team story or an observed change in production cannot count toward any 75% accuracy target.

## Run the fictional example

From the repository root, run `python3 -B protocols/v19/reference/injury_impact.py`. Run the tests with `python3 -B -m unittest discover -s protocols/v19/reference -p 'test_injury_impact.py'`.

A starter usually takes ten assignments worth two units each. In a scenario with 40% probability, a returning reserve takes all ten. The reserve’s role prior of one unit and observed rate of two have equal exposure, giving an estimate of 1.5 per assignment. The expected loss is eight units, the expected recovery is six, and expected production falls from 20 to 18. The six recovered units already include the returner. These invented numbers describe workload arithmetic only.

The reference accepts one verified role at a time. The adapter must authenticate every input, precompute scenario probabilities, provide role-specific caps and check cross-role totals. Each row carries the latest availability across its inputs. Unsupported capacity yields a missing net estimate. After [auditing both decision ledgers](reference/game_ledger.py), pass one held comparison at a time to `paired_impact(full, without)` with separate `spread` and `total` keys. Positive change favors the full model. Zero paired games produce no accuracy estimate.
