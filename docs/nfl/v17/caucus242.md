# NFL 2026 • Can earlier games improve a family vote?

**The ranking stands.** The original Kalshi first ranks scored **124/194 spreads at one hour** and **128/194 totals at five minutes**. The previously documented strict five-model vote scored 128 and 131 on the same questions. The new adjustments improved neither reference vote. No 18-family vote beat its corresponding first rank across 480 comparisons.

[Paired tests](caucus242-tests.csv) · [Ballot coverage](caucus242-turnout.csv) · [Original delegate roster](caucus-roster.csv) · [Five-model replay](quorum-methods.md)

## When to follow the vote

We examined the games where a vote disagreed with the market. At the start of each week we counted the earlier disagreements it had won and lost. We added 10 neutral wins and 10 neutral losses and followed the vote in a new disagreement only if this adjusted success rate exceeded 52%. Otherwise we kept the control. This was a replay using a fixed rule. The outcomes never determined delegate membership or the original point allocations.

| Vote | Spread panels improved / tied / worse | Total panels improved / tied / worse |
|---|---:|---:|
| All delegates | 28 / 0 / 2 | 28 / 0 / 2 |
| One per family | 16 / 6 / 8 | 28 / 0 / 2 |
| Validation points | 20 / 1 / 9 | 28 / 0 / 2 |
| Discount for similar families | 25 / 3 / 2 | 27 / 0 / 3 |
| Separate strict five-model vote | 0 / 0 / 26 | 1 / 0 / 25 |

The table compares each adjustment with its own unadjusted vote. None of the gains survived correction for multiple comparisons. The correction helped many weak votes but usually hurt the strict five-model vote. Eight panels lacked complete input checks for those five models and were omitted from that test. The five-model roster was originally selected with 2026 outcomes visible.

## Which ballots counted?

We matched 11,509 graded questions from the first 194 finals across Kalshi, DraftKings and FanDuel at all ten deadlines. Each question used the same fixture, line, observation, deadline and result as the archived first rank. The by-deadline quotes were priced again after the games. These panels reuse the same fixtures.

The original 18 families held 1,767 of 1,800 possible seats per market. Each family could seat 100 models, with one per feature subset and at least 5% disagreement between every pair on matched 2024 and 2025 decisions. Selection weighted both seasons equally, with Brier loss and stable identity breaking ties. The validation vote used each family's weaker annual median after adding 50 wins and 50 losses to each delegate. Only an edge above 50% earned points, capped at 2,000 of 10,000 per family. Family ties and absences withheld their points. A tied or empty final vote used the control. Vote shares do not measure win probability.

The audit counted 15,661,657 ballots cast and 4,674,746 absent across the repeated questions. Families tied 1,550 times and had no votes 41,360 times. They cast 92,909,200 of 115,090,000 available validation points. Among 9,178 family pairs with common votes across panels, 89 agreed on every shared vote. Only five of those pairs shared at least 50 votes. We applied the archived market input corrections and independently rechecked all 1,880 rows lacking the full weekly block. Excluding residual models on those rows as well left the corrected tallies unchanged.

The similarity discount divides each family's points by one plus the sum of squared positive pairwise agreement scores. A score is agreements minus disagreements divided by common votes plus 20. Both the similarity measure and the decision adjustment used only games in earlier weeks whose kickoff was more than seven days before the earlier of that week's first five-day deadline and its earliest quote. This delay approximates result availability. No original publication receipt is inferred.

## How to read the evidence

Matched rank counts higher scores among the tested rules, archived first rank and control. The two-sided paired tests compare discordant calls against first rank. A separate audit compares each adjustment with its original vote. Holm correction covers 584 and 292 tests respectively. The CSV includes Wilson intervals, 2,000 week-block resamples of the change in percentage points and 2,000 within-week label shuffles. The shuffles recalculate the adjustment and hold the underlying rosters fixed. None of 54 nominal gains against first rank survived correction. The weekly locks, Circa and independent record remain unchanged.

Registration SHA-256 is `031be610809fc859e6ed63c335e0ff994fcbe5305fda6507177a703c9b5e7722`.
