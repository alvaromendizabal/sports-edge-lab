# How the NFL dashboard’s projected scores performed

The full **integer probability distributions** from both selected model heads have now been reconstructed for every one of the 272 regular-season fixtures. At the 193 completed fixtures' actual Kalshi lines, selecting the higher-probability side gives **126/192 winners (65.63%), 95/193 spreads (49.22%) and 98/193 totals (50.78%)**. The matched Kalshi control scored **130/192, 100/193 and 101/193**. These are historical same-fit predictions. Thirteen games also have separately timestamped live forecasts. Every original-model probability on all 579 named game markets (unavailable public artifact; original target: `n231-pmf-game-markets.csv`) · Probability-model scorecards (unavailable public artifact; original target: `n231-pmf-scorecards.csv`)

| Probability decisions | Winner | Spread | Total |
| --- | ---: | ---: | ---: |
| Latest paired observation at or before T−15 | 126/192 | 95/193 | 98/193 |
| Exact native T−15 | 125/191 | 94/192 | 97/192 |
| Certified market-wide exact T−15 | 125/191 | 88/178 | 87/175 |

The original frozen coefficient files and paired source features were recovered. Applying the original inference code reproduced every archived mean, standard deviation and 10th, 50th and 90th percentile over both heads, as well as every win and tie probability in the margin model. The maximum difference across those archived checks was **0.0**. Summing actual discrete probability mass at the signed strike gives the reported directions. Every spread and total strike was a half-point, and zero signed probabilities were within 1e−12 of 50%. All 193 spread and total directions agreed with the archived median rule. The Week 5 Giants–Commanders forecast is displayed with its probability and official tie, with no binary grade. Reconstruction receipt (unavailable public artifact; original target: `n231-pmf-verification.json`)

The N231 models behind 14 of the 15 Week 14 scoreboards picked **126/192 winners (65.63%)**, **95/193 spreads (49.22%)** and **94/193 totals (48.70%)** when their archived mean score projections were compared with the actual named contracts. Kalshi’s shorter-payout side scored **130/192**, **100/193** and **101/193** on those same contracts. The recovered winner probabilities also scored 126/192. Comparing the archived integer medians with the strike produced 95/193 spreads and 98/193 totals. The fitted heads and point projections are available for every one of the 193 completed games. The Giants–Commanders Week 5 tie accounts for the single ungraded winner. All 193 games, projected team points, signed lines and outcomes (unavailable public artifact; original target: `n231-archive-game-markets.csv`) · Every scorecard (unavailable public artifact; original target: `n231-archive-scorecards.csv`)

| Population and decision rule | Winner | Spread | Total |
| --- | ---: | ---: | ---: |
| Latest observed pair at or before T−15, mean score | 126/192 | 95/193 | 94/193 |
| Same observed pairs, fixed Kalshi control | 130/192 | 100/193 | 101/193 |
| Exact native T−15, mean score | 125/191 | 94/192 | 93/192 |
| Same exact pairs, Kalshi | 129/191 | 99/192 | 101/192 |
| Market-wide certified exact T−15, mean score | 125/191 | 88/178 | 83/175 |
| Same certified pairs, Kalshi | 129/191 | 91/178 | 89/175 |
| Observed, archived score median at the strike | See winner probabilities above | 95/193 | 98/193 |
| Exact T−15, archived score median at the strike | See winner probabilities above | 94/192 | 97/192 |
| Certified T−15, archived score median at the strike | See winner probabilities above | 88/178 | 87/175 |

The reconstructed mean total and the median total chose opposite sides on 14 games. The median gained four net correct calls. The saved summaries include the required win, home and tie probabilities for outright forecasts, plus means and quantiles for margin and total. The compact summaries supported an earlier median check. The separately reconstructed probability matrices provide the full curve at each signed strike. On the entire played schedule the projected margin had a mean absolute error of **9.78 points** and the projected total **11.34 points**. Matrix sources and fit identities (unavailable public artifact; original target: `n231-source-matrices.csv`) · Calculation receipt (unavailable public artifact; original target: `n231-archive-verification.json`)

## Which score model appears on the board

For 14 Week 14 games, the displayed team points come from two N231 integer distributions. The margin model is a proportional-odds model using the presence/freshness features. The total is the LightGBM model with the beaten/lost control features. Both use their original raw conditional CDF, selected on equally weighted 2024 and 2025 CRPS. If the mean total is *T* and mean away-minus-home margin is *M*, the away projection is *(T + M)/2* and the home projection is *(T − M)/2*. Source hashes, teams, signed sides and probabilities reproduced for all **42/42** current N231 picks. The independent score/rest fit reproduced the remaining three. All 45 current source checks, quotes and issue clocks (unavailable public artifact; original target: `upcoming-projection-check.csv`)

| Dec. 8 board examples | Displayed team scores | Winner | Signed spread | Signed total |
| --- | --- | --- | --- | --- |
| Atlanta at Cleveland | ATL 18.61, CLE 22.93 | CLE (64.2%) | ATL +4.5 (50.6%) | Over 35.5 (65.1%) |
| Chicago at Miami | CHI 25.69, MIA 19.12 | CHI (70.8%) | MIA +16.5 (78.6%) | Over 42.5 (55.4%) |

Pittsburgh at Jacksonville uses the separate, uncalibrated prior-season score/rest model, giving **PIT 19.42, JAX 26.64**. That fit trained on 1,693 games through 2025. Its observed held-season scores were **119/192 winners, 87/193 spreads and 80/193 totals**. The fixed 2025 market calibration is a further, separately named model, whose 118/193 total result compares with 101/193 for Kalshi. Weeks 15–18 carry 64 additional score-only projections from the score/rest fit; those scores receive a market grade only after a verified contract and settlement exist. Calibrated total validation and original issue (unavailable public artifact; original target: `../../v15-owner-20261208-continuation/validation/README.md`) · Latest 14 calibrated total issues (unavailable public artifact; original target: `week14-frozen-totals.csv`)

## Which forecasts actually existed before kickoff

The original N231 model produced recoverable pregame integer distributions for **13 completed Week 13 games**. Repricing those original laws from their actual issue document yielded **8/13 winners, 4/13 spreads and 8/13 totals**. Kalshi had the same correct counts on those contracts. On the exact-T−15 subset the model got **7/12, 3/12 and 7/12**, against **7/12, 3/12 and 8/12**. The certified subset was **7/12, 3/11 and 6/11**, against **7/12, 2/11 and 7/11**. The rule that explicitly uses the shorter-payout side wherever the original timestamped N231 law is unavailable scored **130/192, 100/193 and 101/193** on the observed season. Those denominators include **179, 180 and 180** fallback calls. Original models, actual issue clocks, source coverage and separate fallback on every game (unavailable public artifact; original target: `projection-saved-game-audit.csv`)

The original saved-law document and a final independently timestamped side on precisely the graded contract answer different questions. Dallas–Seattle has both for all three markets. Its three saved calls won; its matching Kalshi control won two. The Dallas winner's side issued at **21:41:11 UTC December 7**, and the spread and total sides at **00:53:49 UTC December 8**. All three were earlier than T−15 and enter the observed population. The other 12 games have authentic pregame forecast documents and no verified original side issue for these chosen contracts. The 14 calibrated Week 14 issues from the preceding release are still unsettled at this source cut. Overlap between original issues and archived projections (unavailable public artifact; original target: `n231-archive-versus-issued.csv`)

The two original fitted archives each contain all 272 regular-season IDs for 2026, including numerical test forecasts for all 193 games now final. Only 179 outcomes were known to the archived scoring job. All grades here use independently checked, later native settlement on the selected contract. The source describes the 2026 matrix as previously exposed after primary freeze. The clinical features were reconstructed from dated weekly sources. The matrix has no recorded original per-row forecast issue. On the overlapping 13 games, the older archive and the later live inference differed in their projected team scores on all 13 and made four different spread calls. The two sets share the selected fits and have different input vintages. The original 2023–2025 fold scoring files were also verified, including 285 fixtures per year and pre-season-specific fit constraints. Historical 2025 and 2026 contracts (unavailable public artifact; original target: `n231-archive-game-markets.csv`)

## NFL tests of the registered cross-sport challengers

The intake froze at shared-register entry 213. Two NCAA entries nominate three calibrated experts. NBA and FBS entries rank prior-season families, re-elect using earlier settlements and evaluate complete continuous forecasts. The NFL receiver uses its retained score/rest law and eight-game estimates of points scored and conceded. It also tests an opponent-adjusted version, family medians, a signed-N231 fallback, 2025-only calibration, and weekly probability stacks and feature ablations. All methods face the identical paired contract. Source gates test chronological T−120 availability and separately require recorded T−120 input. The target quote remains at or before T−15. Pre-scoring registration (unavailable public artifact; original target: `registration.json`) · Prior-year nomination ranks (unavailable public artifact; original target: `receiver-prior-ranks.csv`)

| Earlier-only NFL comparison | Winner / 192 | Spread / 193 | Total / 193 |
| --- | ---: | ---: | ---: |
| Fixed prior nominee, chronological | 124 | 93 | 102 |
| Fixed three-expert majority | 126 | 88 | 111 |
| Monday re-election, minimum 32 previously settled matched contracts | 128 | 93 | 102 |
| Best observed in this new registered set | 131 | 102 | 113 |
| Matched Kalshi control | 130 | 100 | 101 |

Three winner settings reached 131/192. They were the 2025-calibrated opponent correction and two weekly probability stacks. The 102/193 spread rule accepted the signed N231 input by T−120 on nine games and used Kalshi on 184. The 113/193 total rule calibrated the joint sport forecast and eight-game scoring feature using 2025 inputs; it added 40 Kalshi misses and gave up 28 Kalshi wins. This new study contributed 351 population scorecards and 78 market/clock/week locks. Reversing all final-week outcomes changed zero held directions. These receiving rules have zero independent settled 2026 issues. The observed overall season leaders remain in the separate season-wide review (unavailable public artifact; original target: `../../v15-owner-20261208-continuation/validation/README.md`).

The men’s and women’s NCAA three-expert registrations share the procedure and were received once using NFL inputs. NBA’s eight separate basketball source families have no eight-way continuous, issue-timestamped NFL counterpart in both years. The local all-input and reduced-family comparisons expose the available support. FBS’s unpriced outright extension adds zero binary NFL outcomes, since the sole ungraded winner was a tie. NBA’s weekly raw/calibrated probability-pool study also received NFL archive-only and score-only ablations in the preceding release. All donor dispositions (unavailable public artifact; original target: `source-dispositions.csv`) · All new scorecards (unavailable public artifact; original target: `projection-scorecards.csv`) · Per-contract decision bits (unavailable public artifact; original target: `receiver-game-decisions.csv`) · Bit order (unavailable public artifact; original target: `receiver-order.json`) · All weekly clocks (unavailable public artifact; original target: `receiver-weekly-freezes.csv`)

70% is measured independently in each market. For the archived N231 mean-score forecast, the observed gaps are **9 more winners, 41 more spreads and 42 more totals**, on the current denominators. The previous reviewed season leader is distinct from the score model behind the scoreboard. None of these new retrospective evaluations establishes a proven predictive champion.
