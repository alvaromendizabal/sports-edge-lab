# Can similar past games improve the family vote?

The published first rank kept its lead in all 60 comparisons with the new blend covering every eligible line. The initial version had gaps. On the rows it could cover, it finished behind 59 times and tied once. We retained the five existing ranks, weekly locks and separate Circa decisions.

This NFL V17 study used a local qualification run. The 206 finals had already informed earlier research. The published first ranks were chosen in season replays. The new forecasts were computed after those games. No independent forward grades were added.

## Same games and strikes

| Kalshi replay | Eligible | Published first rank | Market control | New blend with full fallback |
|---|---:|---:|---:|---:|
| Spread at T−1h | 194 | 124 | 106 | 104 |
| Total at T−5m | 197 | 129 | 97 | 91 |

The spread review excluded 12 late rows. The total review excluded nine. On the original 194 finals, the T−5m total record was 128/194 for the published first rank, 96/194 for the market control and 89/194 for the new blend. The registered 2024 and 2025 selections used no 2026 results.

## What we tested

Two new regression families compared each game with 32 games sampled from earlier seasons. Gaussian and Laplace functions assign different weights to dissimilar games. Both used the frozen annual transforms from R221. We also verified and reused the R235 Fourier forecasts. Feature history begins in 2020. The complete weekly line cohort starts in 2021 and covers regular-season games.

For each new family we ran all 1,023 nonempty subsets of ten feature groups, four settings, two recency weights, direct and market-residual targets, and five annual origins from 2022 through 2026. Each fit produced margin and total together. Four workers completed **163,680 new annual fits and 160 shuffled controls**. We checked 81,840 prior annual fits and 80 controls by checkpoint digest. Treatments included all single groups and all single-group omissions. This scope covers these three families only.

Each family screened 32,736 ordinary policies per market including reversals. We ranked by the mean of the 2024 and 2025 nonpush weekly-line accuracy rates, then Brier loss and stable identity. The probability screen used a normal approximation with a 14-point scale. Each of the six rosters filled 100 seats. Every member used a different feature set and disagreed with every earlier member of that family on at least 5% of validation decisions. This separate study adds no seats to the existing [18-family caucus](vote-methods.md).

We compared popular and reliability-weighted votes within each family. We also tested an equal blend and a probability blend of the three leading policies, including removal of each family in turn. The probability blend minimized Brier loss in ten-point weight increments using earlier out-of-fold seasons. For 2026 it assigned 40%, 40% and 20% to Gaussian, Laplace and Fourier on spreads. For totals it selected Laplace alone. These are blending coefficients. No voting fraction represents a win probability.

| Blend validation | 2024 | 2025 | Equal-season accuracy |
|---|---:|---:|---:|
| Spread | 151/250 | 129/251 | 55.90% |
| Total | 149/248 | 148/254 | 59.17% |

The representatives were selected on both validation seasons. Their validation results are exposed to that search. Only the weight fit for a given year used strictly preceding out-of-fold errors. Unsupported historical Polymarket US ladders remain a gap.

## How much of the schedule could the blend cover?

Each comparison requires the same game, venue, question, deadline, observation and line. Inputs had to be available by the quote. Weekly market features additionally required observed values and all three availability indicators. A no-market alternative backed up each family leader when needed. Missing clocks still blocked 898 spread and 922 total rows. The initial blend remains unranked on incomplete panels.

After identifying these gaps we froze a **separate exploratory fallback** using only prior or lagged inputs before calculating the panel accuracy summaries. It restored all remaining eligible rows. This fallback was unavailable as an original decision. At five days before kickoff the initial blend had just 15 or 16 rows per panel from three weeks. The few individual methods ahead of the first rank on restricted rows covered only 14 to 16 games.

| Rows across 30 panels per market | Spread | Total |
|---|---:|---:|
| Potential rows across 206 finals | 6,180 | 6,180 |
| Missing questions | 112 | 19 |
| Excluded by deadline review | 321 | 321 |
| All required leaders available | 4,780 | 4,849 |
| Used a no-market substitute | 69 | 69 |
| Needed the additional prior or lagged substitute | 898 | 922 |
| Total eligible comparisons | 5,747 | 5,840 |

Repeated games across venues and cutoffs cannot be pooled as independent observations. On rows shared with the earlier validation-weighted caucus, the extended blend was ahead in 12 spread panels, level in three and behind in 15. The corresponding total counts were five, seven and 18. There was no basis to replace the published lineup.

## Checks and files

A second calculation rebuilt every extended prediction from individual forecast values and clocks. It verified all 600 seats and recounted 1,560 comparisons. Removing each weekly availability indicator or moving the weekly clock after the observation blocked affected test calls. The statistical checks use two-sided whole-week sign changes and Holm adjustment separately over 60 comparisons for each blend. Three adjusted differences favored the published spread leader. No adjusted difference favored the new blend. With at most 14 weeks and extensive reuse of outcomes, uncertainty remains substantial.

- [Validation and weights](landmark-validation.csv) and [annual weighting sensitivity](landmark-sensitivity.csv)
- [Matched panels and cohort hashes](landmark-panels.csv) and [individual votes, controls and omissions](landmark-comparisons.csv)

In the panel file, original fields cover the incomplete blend on its supported rows. Other accuracy fields refer to the extended blend. Wilson limits are proportions. Paired difference limits are percentage points from 5,000 resamples of the represented weeks, with little information in the smallest panels. In the comparison file, every method, first rank, control and extended blend share the row's matched denominator.

The initial registration SHA-256 is `31450623ac84df05e1c2c37705a2bfd5a190274af0d3ffd9a9dfc0998c9e89b0`. The pre-replay election digest is `8d063a9b3fe0e0c0fd1335107e0e476243b1aadef5252cc66a1ce66b174eb6ab`. The fallback extension digest is `cb162863ef765ea70a6e212df794154cda2ffab8daece3b7c94875e39ff32500`.
