# Does agreement between model families add evidence?

Across the 60 spread and total comparisons, reducing the weight of families that often voted alike improved on the fixed weighted vote in 43 comparisons, tied in 14 and lost in three. **The original first-ranked method stayed ahead in every comparison.** No family removal changed that result. The published five picks, weekly locks and Circa decisions are unchanged.

All scores below are historical replays. The same games appear in multiple comparisons. Counts of comparisons cannot establish the probability of a successful pick.

## Who gets a ballot?

The [delegate list](caucus-roster.csv) covers the R218 and R221 elections. The candidate inventories for those elections contain 1,183,445 R221 entries per market and 32,736 R218 entries for spread and winner each, with 65,472 R218 entries for total. Entries include policy variants. Later research models remain outside this frozen election.

Each market retained **1,767 of 1,800 seats across 18 families**. Form and weekly filled 67 seats and each other family filled 100. Validation ranking used the average of 2024 and 2025 accuracy, lower Brier loss and a stable identity. A delegate must have a distinct feature set and disagree with each earlier member of its family on at least 5% of the common validation games. The [family audit](vote-families.csv) records exact duplicate validation ballots across families. Spread had one pair across Bayes and discriminant and Linear and GLM. Total had one across Ensemble and Ridge. We found none for winner.

The popular vote counts every eligible delegate. The equal vote counts each decisive family once. For the fixed weighted vote, add 50 wins and 50 losses to each delegate’s record for each validation year. Take the lower of the two annual family medians and keep only the excess above 0.5. Apportion 10,000 points proportionally, cap each family at 2,000, redistribute excess, then use largest remainders with alphabetical ties. A family with a tie or no ballots casts no points. Delegate selection and weighting used the same validation years, so validation strength may be optimistic.

## What changed in the test?

The diversity vote starts with those same validation weights. Within each source, cutoff and market, the replay fixes weights five days before the first scheduled game of a week. Earlier weeks qualify only if their last kickoff was at least seven days before that lock. Reconstructed lock times do not certify an original decision.

For a pair of families, use only earlier calls where both chose a side. Let A be their agreements and B their disagreements. Their penalty is `(max(0, A - B) / (32 + A + B)) ** 2`. The 32 neutral observations limit early reactions to small samples. Divide each family’s original positive edge by one plus the sum of penalties against the other positive families before allocating points. This discount uses earlier ballots only. Shared errors remain possible and agreement can also reflect real information.

Check the [weekly points](vote-weeks.csv) against the [family order and edge fractions](vote-families.csv). The first eligible week starts at the fixed weights. Keep each family’s full allocation for its strict majority. A zero point difference is missing. Neither the 2026 score nor the leader's grade enters the weights. A separate control permutes weights by sorting families by SHA-256 of the compact JSON array containing the panel key and family name.

## What counted?

We reused the [corrected market availability checks](market-gate.csv) and the [timing review](deadline-audit.csv). We excluded late quotes and late Sunday reconstructions. Earlier games remain historical. Each comparison requires the same game, source, line, settlement and time cutoff. These are 30 comparisons per market across Kalshi, DraftKings and FanDuel. Polymarket US has no matching historical ladder. No signed grades were added.

| Comparison across all cutoffs and sources | Spread | Total |
| --- | ---: | ---: |
| Finals per comparison | 206 | 206 |
| Available game and line rows | 6,068 | 6,161 |
| Late rows excluded | 321 | 321 |
| Rows remaining | 5,747 | 5,840 |
| Rows without a decisive family | 898 | 0 |
| Paired with the original leader | 4,849 | 5,840 |
| Shared by all four voting rules and the leader | 4,718 | 5,693 |
| Changes from the weighted vote on shared rows | 29 | 64 |
| Comparisons ahead of the weighted vote | 17 | 26 |
| Comparisons tied with the weighted vote | 10 | 4 |
| Comparisons behind the weighted vote | 3 | 0 |

The [comparison file](vote-panels.csv) separates the direct leader comparison from the shared subset, weekly adaptive vote pairs and permutation controls. Its two-sided test reverses the sign of the paired difference for entire weeks, enumerating every sign pattern. Holm adjustment covers the 60 direct comparisons. Some differences favor the original leader even after adjustment. The leader itself was selected using season results. These tests cannot correct for all earlier reuse of outcomes.

The [3,240 removal tests](vote-ablations.csv) cover 18 omissions for each of three voting rules in 60 comparisons. Hold points fixed and remove exactly one family. Compare accuracy only where both calls exist. Separately report lost and gained calls. In 254 spread rows and 280 total rows at least one omission flipped the diversity vote. Each row counts once, even if several removals flipped it.

## Reproduce the comparisons

The [compressed ledger](vote-ledger.csv.gz) uses the same family order as the family file. Y means a positive call for home cover or over, N means the opposite and A means abstention. The numerical votes use +1, −1 and 0. The label is the settled side. Leader and control are correctness indicators. Group by panel and game before grading. The common columns require a nonzero vote for every method in that group. For removals subtract the selected family’s signed points before resolving the sign. Never pool the resulting game rows into one season record.

The study was registered after earlier results were public and before this new calculation. The registration digest is `7802648a92b979ac829b76f12c13a86d4c77025d392c4ab3b6310e7900d5d2c2`. A separate arithmetic check rebuilt all 840 point allocations and 3,240 removals from the public records.
