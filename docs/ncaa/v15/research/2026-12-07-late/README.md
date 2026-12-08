# NCAA basketball validation after the 6:47 p.m. Pacific owner returns

The shared owner saved independent men’s and women’s checkpoints on December 7. The raw archives passed SHA-256 verification for all 4,217 men’s and 3,012 women’s members. The signed forecast comparison used the existing 2,497 men’s and 990 women’s 2026–27 forecast objects. It reproduced 9,286 and 3,836 market–policy comparisons, respectively, and 40 frozen-component comparisons per division. The earliest eligible score commitment determines a direct grade. Each decision states its original issue time, the market snapshot and any market fallback.

## Current-season controls

Each row includes every game with a resolvable shorter-payout control for that evidence class. The first count is the best observed eligible policy. Leaders can include control fallbacks and are selected on these 2026–27 validation outcomes. The prior-season archives have yet to establish a historically proven champion.

| Division | Market and price evidence | Policy correct / matched | Kalshi correct / matched | Direct calls on example leading policy¹ |
|---|---|---:|---:|---:|
| Men | Winner · native winner | 591/818 (72.2%) | 586/818 | 78 |
| Men | Winner · provider as of T−15 | 926/1,244 (74.4%) | 918/1,244 | 77 |
| Men | Spread · market-wide exact T−15 | 108/198 (54.5%) | 100/198 | 52 |
| Men | Spread · best observed exact T−15 | 683/1,189 (57.4%) | 671/1,189 | 90 |
| Men | Spread · provider as of T−15 | 629/1,123 (56.0%) | 618/1,123 | 149 |
| Men | Total · market-wide exact T−15 | 108/189 (57.1%) | 99/189 | 189 |
| Men | Total · best observed exact T−15 | 687/1,206 (57.0%) | 680/1,206 | 620 |
| Men | Total · provider as of T−15 | 713/1,352 (52.7%) | 707/1,352 | 26 |
| Women | Winner · native winner | 160/196 (81.6%) | 156/196 | 73 |
| Women | Winner · provider as of T−15 | 156/179 (87.2%) | 153/179 | 9 |
| Women | Spread · market-wide exact T−15 | 60/102 (58.8%) | 55/102 | 36 |
| Women | Spread · best observed exact T−15 | 248/374 (66.3%) | 248/374 | 374 |
| Women | Spread · provider as of T−15 | 92/152 (60.5%) | 89/152 | 16 |
| Women | Total · market-wide exact T−15 | 43/71 (60.6%) | 40/71 | 23 |
| Women | Total · best observed exact T−15 | 259/377 (68.7%) | 254/377 | 134 |
| Women | Total · provider as of T−15 | 149/260 (57.3%) | 144/260 | 21 |

¹ Direct support follows each study’s label. Choosing the market control itself counts as a control decision. [All tied policies and direct support](../../current/best-observed.json).

## Coverage and quote proof

Both gross prices, quote and snapshot clocks, source hash and named outcome are published for each selected contract. Each price came from The Odds API with `bookmakers=kalshi`. Historical spreads and totals included primary and alternate lines. All 2,956 spread/total pairs were independently reconstructed from both original provider legs, including 306 selections sourced from alternate-line markets. Both winner prices were independently verified on all 1,427 winner targets. Every selection matched the signed return. The latest reported quote preceded its cutoff in every case. Verified native exact evidence retains its independent scorecard. [Independent price checks](pair-replay.json).

| Division | Official finals | Provider winners / spreads / totals | Missing game–market rows | Earlier evening winners / spreads / totals |
|---|---:|---:|---:|---:|
| Men | 2,011 | 1,248 / 1,132 / 1,378 | 2,275 | 1,115 / 988 / 1,200 |
| Women | 1,960 | 179 / 157 / 289 | 5,255 | 149 / 130 / 213 |

The newer signed checkpoint recovered 455 additional men’s and 133 additional women’s provider targets. Every earlier evening target was retained. Thirty-five winner source references changed to an independently saved copy carrying the same eligible quote and snapshot clocks. Native evidence covered 1,548 men’s and 1,559 women’s winners. Men had 198 certified spreads and 189 certified totals, with 1,189 and 1,206 best-observed pairs. Women had 102 and 71 certified, with 374 and 377 best-observed. All current finals have an individual missing-input reason wherever a contracted grade is unavailable. The refreshed announced census retains Northwest Indian at Idaho on December 19, an upcoming men’s fixture missing from the production checkpoint.

[Men’s provider targets and missing rows](../../current/ncaam/provider-scorecard.md) · [Women’s provider targets and missing rows](../../current/ncaaw/provider-scorecard.md) · [Men’s certified results](../../current/ncaam/exact-regrade/README.md) · [Women’s certified results](../../current/ncaaw/exact-regrade/README.md)

## New cross-sport receiving tests

Earlier NCAA work repriced signed margins, totals and frozen distributions. Two more recent NFL receiving studies added a paired forecast-error rule and estimates built from earlier postseason team scores. Their NCAA receiving tests were registered before grading at commit `76c072b68cc48b980fa71500888314cab790ae0f`. Each Division I study separately tested five postseason estimators and three forecast-error estimators. Every rule keeps the same control and denominator. The eight rules produced 128 scorecards and 72,240 game–market–policy decisions. Multiple evidence classes can include the same game. The results are retrospective.

The men’s nearest-160 score-error rule improved best-observed native totals to 687/1,206 against 680 for Kalshi. Two prior tournament games per team gave 713/1,352 on provider totals against 707, with 26 direct calls. The women’s prior four-game offense-only rule scored 156/179 provider winners against 153 on nine direct calls. Other transfers reversed or tied these gains on separate evidence populations. The highest men’s certified spread among these eight rules was 103/198, and its highest certified total was 103/189. The corresponding women’s results were 55/102 and 40/71. The established certified leaders continued to lead.

The 2024–25 and 2025–26 historical tournament data provided 89 men’s and 74 women’s source-timed, jointly team- and score-verified games for the postseason predictors. Each missing historical team score, source clock, opposing ask or residual sample used the matched control. Independent historical holdout results and newly dated validation are separate from this current-season receiver comparison.

| Division | All methods and decisions | Weekly freezes and prior score sources | Signed archive validation |
|---|---|---|---|
| Men | [64 scorecards](ncaam/scorecards.csv) · [All decisions](ncaam/validation-rows.csv.gz) | [Freezes](ncaam/freezes.csv) · [Source clocks](ncaam/prior-source-scores.csv) | [All archived policies](ncaam/archive_model_scorecards.csv.gz) · [Coverage and support](ncaam/archive_panel.json) |
| Women | [64 scorecards](ncaaw/scorecards.csv) · [All decisions](ncaaw/validation-rows.csv.gz) | [Freezes](ncaaw/freezes.csv) · [Source clocks](ncaaw/prior-source-scores.csv) | [All archived policies](ncaaw/archive_model_scorecards.csv.gz) · [Coverage and support](ncaaw/archive_panel.json) |

[Registered methods](registration.json) · [Study implementation](receiver.py) · [School and market specificity, source receipt](companion-receipt.json) · [Validation summary](summary.json)

The registry freeze included 100 distinct source records. Each division has a disposition for every source, including methods requiring missing pregame inputs. [200 receiver dispositions](all-source-dispositions.csv) · [Independent earlier regular-season validation](../2026-12-07-regular-season/README.md).
