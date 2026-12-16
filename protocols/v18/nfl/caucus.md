# NFL V18 · How the All-Pro Panel votes

[V18 season split and test eligibility](../seasons.md) · [NFL quote and clock rules](owner.md#nfl-quote-and-clock-rules)

Use [target construction](../target-construction.md) and the [four-venue source matrix](../venue-models.md) for all panels. Train each regular sportsbook on itself. For Kalshi start with DraftKings plus eligible native Kalshi history. For Polymarket US start with FanDuel plus eligible native US history. Audit global Polymarket separately. For Polymarket US, validate and select exclusively on Kalshi 2025–26. Use Kalshi alone for that election’s support, controls, thresholds, delegates, weights, cutoffs and tie breaks. Label it “Kalshi 2025–26 validation” and test the frozen choices only on Polymarket US 2026–27. Use each other venue’s own quotes in both phases. If an election has no eligible validation questions, report the gap. Use the exact pair or latest eligible earlier pair. Keep a late pregame pair separate. An approved shifted decision uses its actual time and its own policy ID. Repeat the comparison without shifts. Never grant the original cutoff credit for a later quote, input or calculation. Calculate all controls and vote weights on the assigned source. Keep the historical vote counts and fallback IDs under their original rules.

**Train on 2020–21 through 2024–25. Use 2025–26 for validation only and 2026–27 for testing only. Football uses start years 2020–2024 for training, 2025 for validation and 2026 for testing. Keep postseason with its starting season.**

Use three expanding training folds predicting seasons starting in 2022, 2023 and 2024 from earlier training seasons. Verify feature clocks, labels and eligibility separately for each fold. Fit final candidates on the five training seasons before validation. Fit transforms, calibrators and learned ensemble weights exclusively within training. Freeze the registry, scoring rules and eligible questions before validation. Freeze the selected pipeline, thresholds, ranks, fallback, votes and publication policy before opening the test. No validation or test fitting, post-selection refits or test-driven revisions.

Keep prior editions, signed decisions, locks, cohorts and scores under their original labels. Recheck every reused result against V18 input clocks and training boundaries. A prior winner has no automatic V18 eligibility. Isolate exposed results from selection and report them only as historical evidence. Register exposure and freeze times. Only genuinely unseen outcomes can support an independent test. If none qualify, show zero and wait for future eligible games.

[Owner guide](owner.md) · [Execution prompt](run.md) · [R248 comparison](../../../docs/nfl/v17/r248-207.md) · [R247 archive](../../../docs/nfl/v17/r247-207.md) · [Game center](https://nfl.janusforecast.com/)

Apply the [shared election](../caucus.md) with these NFL-specific clocks, frozen populations and contest rules. Before each round consume the [other projects’ trials](../exchange.md) and return matched findings.

The All-Pro Panel is a vote among models. Each **family** is a forecasting method. Each **delegate** is one trained model with a particular set of inputs and a fixed rule for choosing a side. Each **ballot** answers one exact question, such as whether the home team will cover a particular spread at a particular book. Elect separately for spread, total and winner. Report spread and total accuracy separately.

**The All-Pro Panel is exploratory.** Keep the published leader, five selectable models, original weekly locks and Circa picks intact. Agreement measures how the eligible models voted. It cannot tell us the probability that a pick will win.

## 1. Elect representatives before seeing current outcomes

1. Freeze the candidate registry, game IDs, lines, scoring rules, data versions and validation folds. Train on 2020–2024 only. Fit preprocessing, calibrators and ensemble weights within training folds only. Keep 2026 outcomes out of election, weighting and tie breaking.
2. Start with the eight [forecast families](challenger-roster.json) — XGBoost, LightGBM, CatBoost, TensorFlow, PyTorch, Ridge, ExtraTrees and RandomForest. Compare eligible configurations, calibrations and decision policies within their family. Exclude shuffled controls. Report additional classifiers, blends, ensembles, stacks and other challengers separately unless their eligibility, family assignment and compatible targets were registered before evaluation. An extra output, alias or storage format earns no additional seat.
3. Require the same graded weekly questions for every candidate in 2025 validation only. Rank by **matched validation accuracy** at full precision. Break ties by lower validation Brier loss on comparable probabilities, then the registered task tuple and policy index in ascending order. The tuple records family, feature mask, configuration, target style, recency setting and control flag. Log missing or incomplete candidates.
4. Within each market and family, scan in rank order. Admit up to **100 delegates**. Skip any feature mask already seated in that family. Require a candidate to disagree with **each** seated delegate on at least 5% of the 2025 validation decisions. Count differing sides on the same ordered rows. For example, with 201 validation decisions, 10 differences fail and 11 pass. Leave vacancies open. Report exact and near duplicates, repeated masks, unexamined candidates after the cap and ballots shared across families. Shared ballots remain visible in each family and reduce the effective diversity of the vote.
5. Freeze the roster and points before repricing. The original eight families can seat at most 800 delegates per market. Include each additional registered family with eligible candidates in an expanded election subject to the same diversity and support rules. Report the baseline and expanded tallies separately. Publish how many actually qualified. Record the election version and any difference from the prior roster. Retain prior votes under their original versions.

## 2. Decide who can vote on this line

Apply [market and clock rules](../markets.md) at all nine cutoffs. Identify the game and schedule version, venue, product, contract, signed line, orientation, grading terms, cutoff and timing basis. Compare the two sides of that same question. Reprice a compatible score forecast at the actual line. A classifier tied to another strike must abstain.

Require all model inputs by the quote, before kickoff. Verify actual archived values and clocks, including finite weekly prices and every availability flag when the model needs them. Keep missing and late inputs separate. Changing the quote alone leaves older team form unchanged. Each voting candidate must combine football inputs with the exact predicate, signed line when applicable, and both payouts. Preserve legacy market-independent votes in their original historical comparison only.

Show the model input, quote, observation, calculation and deadline times. Keep closest historical prices separate from prices available by the decision. A later quote or calculation earns no on-time credit. Keep prices without verified contract identity and settlement terms in the price-only view. No verified question means a visible gap.

## 3. Count three votes on identical questions

| Rule | What counts | What can abstain |
|---|---|---|
| Popular vote | One vote for each eligible delegate | Missing or late delegates |
| Equal families | One vote per family for its majority side among eligible delegates | A family tied between sides or with no eligible voters |
| Validation points | Each family puts its frozen points on its majority side | A tied, absent or zero-point family casts no points |

For validation points, calculate each seated delegate’s adjusted accuracy once on 2025 validation as `(correct + 50) / (graded + 100)`. Take the median of these adjusted values within the family. The family’s weight is the amount above 50%, floored at zero. An empty family has zero weight. A weak family can still participate in the first two tallies.

Allocate up to 10,000 points per market, capped at 2,000 per family. With fewer than five positive weights, the budget is 2,000 times the number of positive weights. Divide it proportionally, fixing families at the cap and redistributing the remainder among uncapped positive weights until all fit. Round down, then assign leftover points by largest fractional remainder, with alphabetical family ID breaking ties. Keep unassigned points and points withheld on a game separate. Never transfer a missing family’s points to the voters who showed up.

A strict majority decides each tally. Show a tie or an empty tally as **no majority**. In a full matched replay only, score that row with the predeclared [market control](../markets.md) and label it **fallback**. Keep direct results separate. An unsupported question stays missing. Never present a fallback as a vote.

## 4. Show participation alongside the decision

Display votes for each side, eligible delegates over occupied seats, vacancies, missing and late inputs, families with a majority, tied and absent families, and allocated versus cast points. Reconcile eligible + missing + late with occupied seats. Preserve the original tally even when support is thin.

Flag **low turnout** if fewer than 10% of occupied seats vote **or** fewer than five families have a majority with at least 10% of that family’s occupied seats voting. A family with no seats cannot qualify. This warning changes only the display. It never changes a vote, a grade, the denominator or an earlier issue. Test any alternative participation rule as a separate registered policy.

For example, the [R246 Pittsburgh–Jacksonville preview](../../../docs/nfl/v17/r246-caucus.md) had two eligible total delegates out of 800. Both chose Over 37.5. Report **2–0 for Over, 2/800 eligible, low turnout**. The other 798 delegates supplied no evidence for either side.

## The complete game ledger

Freeze the 208 official finals through December 14, 2026 as exposed history. Preserve the December 13 snapshot of 207 and the separately appended Pittsburgh at Jacksonville final. The 208 games contribute 5,616 questions per venue and 22,464 across all four venues before additional designs. Keep their IDs and append each later final once. In every current-season comparison, start from the full ledger and attach each result by stable game ID. Require all game IDs exactly once within each venue, market, contract design, cutoff and timing view. Reject duplicate, missing or substituted IDs even if the counts agree. The 207-game snapshot spans 5,589 game, market and cutoff combinations, or 22,356 across the four venues before extra designs. These are repeated observations of 207 games.

Compare the five selectable models, published leader, control, previous election and three voting rules on identical questions. Keep one row even if a participant abstained, the price was unavailable or a settlement was unresolved. Separate missing inputs from missing quotes. Preserve signed lines, offer and calculation times, turnout and the reason for every exclusion. A control fallback can cover a tie or empty election only on an eligible, verified question under the recorded replay rule. Record gaps for unsupported questions.

Lead with correct over all official finals and show the graded count and each ungraded reason in every panel and export. The graded count plus all ungraded counts must equal the official count. Report accuracy as correct divided by graded decisions on the matched subset. Display direct decisions and fallback-inclusive results separately. Keep the on-time comparison, broader pregame replay and later reconstruction distinct. A recovered quote never backdates a calculation or creates a signed grade. Keep the first 194 finals available on the original basis alongside the expanded comparison. Retain weekly locks and the separate Circa card.

## Recheck the cause of a loss

In the R248 [207-game replay](../../../docs/nfl/v17/r248-207.md), the popular vote lost disagreements with the published first rank 28 to 53 on spreads and 38 to 77 on totals. The first rank used season results. In a separate [reconstruction](../../../docs/nfl/v17/r248-repriced.md), the vote beat the new validation leader but trailed the market control in both markets. Compare the correct opponent on each line. Do not merge these two tables.

Use [the turnout audit](../../../docs/nfl/v17/r248-turnout.csv) to separate missing inputs from correlated errors. On 179 games with 800 voters the popular vote chose the home team to cover 107 times and Over 130 times. The observed counts were 79 and 94. Register direction and availability checks using training folds only. Any design prompted by exposed results requires a fresh, unseen test. Test a reserve with the same market inputs and fewer sport features, raw versus calibrated forecasts and each family’s removal. Keep the original ballot as a comparator. Do not derive a live threshold by fitting these 179 results.

## 5. Score, audit and publish

- Publish all three rules against the fixed published leader, validation leader, market control and previous election on identical sealed rows. Show both the original cohort and the expanded eligible cohort. Lead with Kalshi spreads one hour before kickoff and totals five minutes before kickoff. Provide all nine cutoff views. Preserve ties, pushes and refunds under the exact contract terms.
- Report correct/graded, unrounded rates for comparisons, displayed percentages, direct and fallback records, ties, empty votes, exclusions and pending outcomes. Include how often only one side of each comparison was right. Reconcile direct + tied + empty with the graded matched count. Do not count one game at nine cutoffs as nine independent games.
- Follow [paired evaluation](../models.md). Include week-level uncertainty, adjustment for multiple comparisons, shuffled controls and the results after omitting each family in turn. Keep public summaries free of private model data. Preserve identities, input versions, points, question hashes and original signed receipts privately so another reader can reproduce the tally.
- Keep validation, season-selected replay, earlier weekly locks and independently signed future decisions separate. A preview, a retrospective recalculation and an unsigned call earn zero independent grades. Before testing, require independent qualification and strict matched validation improvement over the eligible incumbent. A tie keeps that incumbent. Test scores are for reporting only. Preserve adverse results and incomplete searches in the audit.
- Track [accuracy milestones](../accuracy-priorities.md) separately for spreads and totals at 66.9%, 70% and then the NFL goal of 75%. Report missing evidence and the gap to each goal. Track 75% for winner separately. Winner accuracy plays no part in the spread and total milestones.
