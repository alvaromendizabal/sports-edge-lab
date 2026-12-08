# NBA model validation on all 340 completed games

The December 8 production return completed at 10:35 a.m. Pacific. Repricing its archived score laws reproduced **49,082 of 49,082** forecast rows, including the same side, probability, settlement and lineage. The new study scored 18 FBS and NCAA receiving comparisons on all 340 completed NBA fixtures. It also made 640 matched tests of removing basketball features and grouped the existing model comparisons by family, feature set, calibration and timing. [Repricing receipt](repricing-receipt.json) · [Every completed game, contract and leading pick](../closest-matched/closest-all-games.csv.gz)

| Market | Highest observed model on all 340 | Matched Kalshi | Exact T−15 subset, model / Kalshi | Certified highest-payout menu subset, model / Kalshi | Additional correct for 70% on all 340 |
| --- | --- | --- | --- | --- | ---: |
| Winner | 234/340 (68.82%), PyTorch MLP, basketball features excluding last-10, with native curve fallback | 226/340 (66.47%) | 233/338 and 225/338 | The winner uses the verified named team contract | 4 |
| Spread | 196/340 (57.65%), NFL team-score tail blended equally with the NBA market | 185/340 (54.41%) | 195/338 and 184/338 | 155/259 and 148/259 | 42 |
| Total | 204/340 (60.00%), three tied archived raw or mean-bias-corrected members | 195/340 (57.35%) | 202/338 and 193/338 | 74/126 and 72/126 | 34 |

Each cell uses identical fixtures and contracts for the model and control in that cell. The exact and certified columns give their own population leaders. The all-game leaders were selected on current-season results. Predictive superiority remains unproven. Independently recorded forward issues for the new policies total zero. The one-prior-season nominations scored 226, 162 and 195. The two-prior-season winner nomination scored 227. All four denominators were 340. [All three timing and evidence populations](../all-season-scorecard.md) · [Paired uncertainty and prior nominees](../closest-matched/README.md) · [Subscription-only comparisons](../subscription-positive/README.md)

## What the new historical model tests found

| NBA receiving model | Winner, model / Kalshi | Spread, model / Kalshi | Total, model / Kalshi |
| --- | --- | --- | --- |
| Raw archived basketball-only score | 207 / 226 | 170 / 185 | 170 / 195 |
| Prior fit using the score direction and market price | 225 / 226 | 186 / 185 | 178 / 195 |
| Prior fit using the team residual and market price | 226 / 226 | 182 / 185 | 163 / 195 |
| Full prior fit using score direction, team residual, interactions and team orientation | **229 / 226** | **192 / 185** | **161 / 195** |
| NCAA weekly election including the market-offset intercept | 223 / 226 | 187 / 185 | 194 / 195 |
| NCAA weekly election restricted to the market and 27 residual rules | 223 / 226 | 187 / 185 | 194 / 195 |

All 18 cells each grade 340 games. On the full preseason model, the model alone versus Kalshi alone was correct on 6 versus 3 winners, 63 versus 56 spreads and 43 versus 77 totals. Resampling 47 Pacific game dates together gave nominal 95% intervals for the difference of −0.87 to +2.68 percentage points for winners, −3.31 to +7.67 for spreads and −15.43 to −4.41 for totals. The new full model improved on the matched market for winners and spreads. Its total selections lost 34 correct calls to the market. [18 scorecards, Brier scores and disagreement counts](register194-scorecards.csv) · [Every one of the 6,120 game-level decisions](register194-decisions.csv.gz) · [Paired uncertainty, forecast and chronology checks](independent-verification.json)

FBS register entry 192 supplied the penalized preseason market-offset fit. The NBA version bound the same registered 120-minute raw basketball-only linear model for each score target before scoring the new variants. Earlier NBA records had a cutoff-qualified, chronologically reconstructed score direction for 1,056 of 1,060 training winners, 1,068 of 1,071 spreads and 1,063 of 1,066 totals. The earlier archive contains zero original recorded directions for those same members and seasons. In 2026–27 the reconstructed direction was available for 319 of 340 games per market, with original recorded direction for 110. Missing directions contributed zero to the donor design. The priced market offset, intercept and eligible residual features remained available. All nine calibrations used 2025–26 NBA settlements and standardized inputs within that fit. Existing base estimators required zero refits. [Registration and immutable model identities](registration.json) · [Training and held support](training-support.csv)

The two NCAA receipts, entries 193 and 194, share the same ballot. Each Monday the NBA recreation used the frozen preseason nominee until 32 earlier current-season settled games qualified. The expanded ballot added the reduced stack and fitted intercept to the market and 27 residual rules. The narrower sensitivity used only the market and those 27 rules. An independent last-week reversal of all four NBA results in each market preserved all 6,120 forecast probabilities and calls, nine fitted calibrations and 24 earlier-settled weekly choices. [All Monday decisions and latest admitted outcome times](register194-weekly-locks.csv)

## Features, calibration and ensembles

The 5,808-member archived model inventory includes linear, tree, boosting, neural and blend families, 37 feature arms and 28 archived calibration settings. The 284 group summaries show the highest measured result for each family, feature, calibration and timing group on the same all-game population. These groups overlap. A comparison of group maxima can change several modeling choices at once. [Family, feature and calibration summary](register194-family-comparisons.csv) · [All original 38,852 matched scorecards](../closest-matched/closest-scorecards.csv.gz)

The 640 new paired contrasts held estimator family, nominal horizon, archived output target, raw calibration and timing lane constant and changed the basketball feature set. Across 320 winner comparisons, removing a feature group improved 135, worsened 153 and tied 32. For spreads the split was 86, 64 and 10 of 160. For totals it was 83, 61 and 16 of 160. Each row retains the 340-game matched result, direct-input overlap, changed correct calls in each direction and both immutable member IDs. Multiple settings share games and related models. [All controlled feature ablations](register194-feature-ablations.csv)

The intake audit lists all 194 source entries reviewed at registration. Four still lack specific required NBA inputs, including a qualified lineup event with its fitted response, an NBA equivalent for prior-play EPA, source-dated sportsbook and residual inputs for the FBS conference comparison, or a signed NBA route and weather-forecast exposure. Partial and donor-specific studies have their own dispositions. [All 194 findings and remaining dependencies](register194-full-audit.csv)

## Schedule, sources and price gaps

Every one of the 340 completed games has three matched, settled contracts. The pure subscription table and the combined source table each preserve their own selected contract and control. Where the exact native book is available it supplies 338 games in each combined market. Brooklyn at Chicago and Golden State at New Orleans have earlier The Odds API Kalshi snapshots four minutes 24 seconds before T−15, both with the next provider snapshot after T−15. The provider market update preceded the cutoff by four minutes 33 seconds. The price selection maximizes the smaller opposing gross payout without a floor or cap. Exact full-menu proof covers 259 spreads and 126 totals. [Both games and all six earlier quotes](../closest-matched/closest-price-gaps.csv) · [All 1,231 scheduled games](../all-season-scorecard.md) · [Current eight-day board](../upcoming.md)
