# FBS archive, alternate lines and earlier quotes on the 2026 validation schedule

The 2026 certified spread leader in this study picked **355/658** against Kalshi's **331/658** on the same contracts. It corrected 138 Kalshi misses and gave back 114. On the combined observed spread panel, a different archived football opinion with the same fallback picked **484/899** against **460/899**. Each advances the earlier comparable archive high by one correct call. The fixed fallback averages the selected price and a probability estimated independently from other contemporaneous strikes using the preseason scoring variance.

The 117-record shared ledger was frozen at Git blob `d97fc23c247e31d75670abc05e38f9c880b644db`. Fourteen records arrived after the independent V170 prior-playoff study. The receiving replay scored 59 original saved policy IDs under three archive rules. It also tested the opponent-adjusted scoring, same-contract timing, alternate-strike, archived-election and postseason rule families. The raw policy IDs include the originally registered NFL total reversal. No additional inversion was generated. The published register contains the exact intake. Historical code or weights with no registered receiving method or timely FBS prediction remain outside this test.

[Per-record receiving map](incoming-receiving-map.csv) · [Frozen full ledger](registry-freeze-117.jsonl) · [Pre-score primary registration](registration.json) · [Separately preregistered NCAA comparison](postseason-registration.json)

## Highest observed within the primary receiving study

| Evidence | Market | Correct / graded | Kalshi, same contracts | Only model correct | Only Kalshi correct | Held policy |
|---|---|---:|---:|---:|---:|---|
| Exact pair or established winner | Winner | 594/780 | 591/780 | 5 | 2 | `archive_confirm__joint_margin_b3b59c676851` |
| Exact pair or established winner | Spread | 355/658 | 331/658 | 138 | 114 | `archive_else_half__joint_margin_a57b871ec2a9` |
| Exact pair or established winner | Total | 313/606 | 300/606 | 54 | 41 | `archive_confirm__fbs_nfl_tree_total_calibrated_q45` |
| Latest observed by cutoff | Winner | 680/874 | 677/874 | 5 | 2 | `archive_confirm__joint_margin_b3b59c676851` |
| Latest observed by cutoff | Spread | 484/899 | 460/899 | 178 | 154 | `archive_else_half__joint_margin_21be93b59987` |
| Latest observed by cutoff | Total | 458/900 | 446/900 | 243 | 231 | `archive_else_curve__fbs_nfl_tree_total_reversed_q45` |
| The Odds API observed | Winner | 580/765 | 578/765 | 4 | 2 | `archive_else_curve__dk_bias_saved_cdf` |
| The Odds API observed | Spread | 336/630 | 330/630 | 135 | 129 | `rating_365_r12_quarter` |
| The Odds API observed | Total | 388/765 | 383/765 | 48 | 43 | `curve_pairwise_half_market` |

The table ranks methods after examining 2026 outcomes. No method has an independent prospective claim to be best. For comparison, the opponent-adjusted variant and market blend chosen using only the prior 2025 exact native assessments scored 584/780 matched winners, 333/658 certified spreads and 277/606 certified totals. On those same rows Kalshi scored 591, 331 and 300. Only winners exceeded the separate 70% goal. The certified spread high was 106 additional correct calls short of 70%. The V170 archive still leads these new total policies. The FBS production winner cohort includes 901 fixtures, of which 874 have a matched control using all admissible sources. Panels overlap.

## What an earlier subscribed quote added

There were 437 certified spreads where an opposing subscribed pair on the identical settled ticker was seen within five minutes before its final exact native observation. The earlier-price rule scored 338/658 against 331/658 after filling other matched rows with the fixed market side. It corrected nine calls and gave back two. For totals it found 508 earlier observations and scored 298/606 against 300/606. The subscription-only panels have one retained historical snapshot and supply zero qualifying two-snapshot comparisons for this five-minute rule. Complementary outright YES purchases carry two distinct IDs. Their original target and clock witnesses must both match.

## Accounting and clock evidence

The primary study retained 1,835,490 archived decisions and 290,360 ordinary decisions. Independent reconstruction verified all 3,280 scorecards against official finals, signed contracts, quotes, and matched model/control outcomes over 7,733 distinct signed targets. The source prices and selected strikes came from the verified V170 manifest `c85841f658545c9165292b3376e7ade6b445a94e9bdbfd3772b2066b9e7a6e6c`. Pricing observations were frozen at or before the held T−15 cutoff. The observed subscription rows preserve their source and quote clocks. They add no exact-cutoff certifications.

The replay reused the SHA-guarded V158 team-score distributions. The 185 incremental opponent-adjusted fits cover four fixed designs over 37 weekly freezes, including one extra robust fit per week. Preseason history included 873 then-available 2024 FBS-involved finals and 934 prior 2025 finals. The two-season early-score history was constrained by dated scoreboard editions, native settlement and 48-hour maturity. The model input and forecast timestamps precede the held outcome. Independent prospective issues and grades were zero.

[Primary scorecards with direct/fallback counts and intervals](v171-receiving-scorecards.csv) · [Signed per-policy ordinary decisions](v171-receiving-decisions.csv.gz) · [Every original-policy choice by signed contract](v171-archive-votes.zip) · [Per-game alternate and prior-quote evidence](v171-market-components.csv.gz) · [Previously settled selections](v171-weekly-selections.csv.gz) · [Every ratings freeze](v171-weekly-ratings.csv) · [Input receipts](v171-receiving-proof.json) · [Independent recount](v171-independent-checks.json)

## NCAA transfer and regular-season checks

The NCAA procedure retains each historical team's paired points scored and conceded when combining prior postseason games. The earlier FBS playoff study also provides a pooled distribution. Direct review of the registered NCAA implementation identified the within-game pairing distinction, so its football counterpart was frozen and tested separately. Nine policies produced 93,330 held calls on the 10,370 game/market/panel rows. There are 144 full-population and 144 regular-season-only scorecards. The separate regular-season views test the tournament-to-regular-season transfer using fixtures officially classified as regular season. They overlap the full panels.

The highest NCAA receiver scored 336/658 on certified spreads versus 331 and 302/606 on certified totals versus 300. On subscription-only totals the paired residual market blend scored 392/765 versus 383. Project leaders remain ahead on the full certified panels.

[NCAA full and regular-season scorecards](v171-ncaa-scorecards.csv) · [Each football receiving decision](v171-ncaa-decisions.csv.gz) · [Source clocks](v171-ncaa-proof.json) · [Independent NCAA recount](v171-ncaa-checks.json)

## Reproduce

Unpack the replay archive and set `FBS_V170_RETURN` to its signed logical-file ZIP, `FBS_V170_MANIFEST` to the authenticated manifest, `FBS_V158_RELEASE` to the saved SHA-guarded score-law package and `FBS_V167_RELEASE` to the package carrying the authenticated frozen postseason scores. Use Python 3.12 with NumPy and SciPy. Run `python study.py`, `python verify.py`, `python postseason.py` and `python verify_postseason.py`. The archive includes the pinned earlier official score editions, their source metadata, model code and derived integrity checker. Archive matrices store policy by game, row-major packed binary bits, little-endian within each byte. Every panel carries its indexed signed contract IDs and ordered archived policy IDs.

[Replay sources and original scoreboard editions](receiving-replay.zip) · [SHA-256 member list](SHA256SUMS)
