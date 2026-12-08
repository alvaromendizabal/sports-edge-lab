# NBA reviewed models for new winner, spread and total picks

[NBA dashboard](https://sports-edge-lab-nba.alv-mendizabal.chatgpt.site/) · [All 1,231 games](../../2026-12-08/all-games-and-results.csv) · [Season validation and individual quote gaps](../../2026-12-08/season-results.md)

The December 8 comparison covers every one of the 340 completed NBA games. Each market has 340 binary grades on identical contracts for the model and the Kalshi favorite. Forced-side fallbacks remain in the denominator. A new issue uses the highest season accuracy for that market under the reviewed formula, including its documented fallback when a numerical forecast is unavailable. Current-season outcomes were visible when choosing the policy to issue. Future issues keep their own timestamps.

| Market | Season-selected policy | Correct / graded | Kalshi | Still needed for 70% |
|---|---|---:|---:|---:|
| Winner | Paired team scores from Kalshi-settled games | 237/340 (69.71%) | 226/340 | 1 |
| Spread | NFL team-margin tail with a half-market blend | 196/340 (57.65%) | 185/340 | 42 |
| Total | XGBoost, rest only, half-menu fallback | 204/340 (60.00%) | 195/340 | 34 |

The 237-winner result used the direct scoring model 152 times (99 right, Kalshi 88 right) and the market on 188 games. Prior game scores came from uniquely identified venue settlement bounds and eligible, independently dated official schedule captures. The same model scored 224/340 with NBA final-score clocks and 219/340 with ESPN final-action clocks. None of the three season leaders establishes predictive superiority. The total field has three tied first-place settings. The established deterministic representative is the T−60 raw rest-only XGBoost recipe. It used its dated XGBoost output on 110 games, the alternate-price formula on 227 further games, and the paired price favorite on three. [Score-source timing and lower-coverage models](../2026-12-08-fbs-return/projection-performance.md)

## Top five in each market

All eligible settings tied for the fifth displayed place are included. The rank is one plus the count of settings with a higher correct count. Within ties, the issuing representative comes first, then the stable method ID. Different model and fallback definitions can issue exactly the same directions. The separate ballot file groups identical 340-game prediction sequences and shows the first five distinct sequences plus ties.

| Market | Rank | Model and policy | Model | Kalshi | Exact-T−15 model / Kalshi |
|---|---:|---|---:|---:|---:|
| Winner | 1 | Paired team scores from Kalshi-settled games | 237/340 | 226/340 | 237/338 vs 225/338 |
| Winner | 2 | Weekly NBA family-probability correction | 235/340 | 226/340 | 233/338 vs 225/338 |
| Winner | 2 | Weekly NBA family and Huber correction | 235/340 | 226/340 | 234/338 vs 225/338 |
| Winner | 4 | PyTorch MLP, basketball without last ten, alternate-menu fallback | 234/340 | 226/340 | 233/338 vs 225/338 |
| Winner | 5 | Weekly NBA Huber correction | 233/340 | 226/340 | 232/338 vs 225/338 |
| Winner | 5 | PyTorch MLP, basketball without last ten, market fallback | 233/340 | 226/340 | 232/338 vs 225/338 |
| Winner | 5 | PyTorch MLP, basketball without last ten, alternate-menu fallback | 233/340 | 226/340 | 232/338 vs 225/338 |
| Winner | 5 | PyTorch MLP, basketball without last ten, half-menu fallback | 233/340 | 226/340 | 232/338 vs 225/338 |
| Spread | 1 | NFL team-margin tail with a half-market blend | 196/340 | 185/340 | 195/338 vs 184/338 |
| Spread | 2 | FBS team-scoring distribution with a half-market blend | 194/340 | 185/340 | 193/338 vs 184/338 |
| Spread | 2 | NCAA team-residual correction, 84-day half-life | 194/340 | 185/340 | 193/338 vs 184/338 |
| Spread | 4 | Prior-season basketball and team-residual stack | 192/340 | 185/340 | 190/338 vs 184/338 |
| Spread | 4 | NCAA team-residual correction, expanding history | 192/340 | 185/340 | 191/338 vs 184/338 |
| Total | 1 | XGBoost, rest only, half-menu fallback | 204/340 | 195/340 | 202/338 vs 193/338 |
| Total | 1 | Linear regression, basketball and market, half-menu fallback | 204/340 | 195/340 | 202/338 vs 193/338 |
| Total | 1 | Linear regression, basketball–market interactions, half-menu fallback | 204/340 | 195/340 | 202/338 vs 193/338 |
| Total | 4 | XGBoost, rest only, market fallback | 203/340 | 195/340 | 201/338 vs 193/338 |
| Total | 4 | Linear regression, basketball and market, market fallback | 203/340 | 195/340 | 201/338 vs 193/338 |
| Total | 4 | Linear regression, basketball–market interactions, market fallback | 203/340 | 195/340 | 201/338 vs 193/338 |

[Ranked settings, features, deployed routes and source clocks](reviewed-models.csv) · [Machine-readable model cards](reviewed-top-five.json) · [Five distinct decision sequences with all ties](five-distinct-ballots-and-ties.csv) · [Every finalist pick, contract and grade](reviewed-game-decisions.csv.gz)

## What was checked

The owner repriced 5,808 saved numerical forecasts and independently reconstructed 38,852 setting/market scorecards. All correct counts, control counts, direct and fallback counts, paired disagreements and scoreboard denominators matched the newest verified 1:31 p.m. Pacific production return. Additional source-matched studies through entry 222 were compared on their common 340-game panels. Provider-specific alternate contract panels and smaller exact or proof subsets are reported on their own targets. Timestamped forward picks remain separate.

For recorded B101 arms, fixture ID and scheduled tip must agree, the feature cutoff must precede the decision time, and both original computation and issuance must already have happened. The weekly corrections require strictly earlier weeks and already settled outcomes before the Monday lock. The pretrained preseason stack used only prior-season outcomes. Reconstructed models and rescored combinations are labeled as retrospective. Venue and quote cutoff verification applies independently to each input. 338 games per market had an exact-T−15 numerical pair. Two used the closest earlier snapshot from 4 minutes 24 seconds before the cutoff.

The directional choices of three independent winning models need not imply a unique pair of team points. The team-scoring source, projection issue status and market-selection policy belong in separate fields. Native alternate-menu fallback requires the original fixture, signed line, opposing contract, sufficient other strikes and matching source clock. When those inputs are missing, the verified rule uses its paired-price favorite.

[Reproduction and public file hashes](verification.json) · [Registered receiving extension for 223–225](receiving-223-225-registration.md)

## Latest cross-project comparison

The fixed NBA intake through entry 225 added 44 scorecards and 13,586 matched decisions. The source of the selected spread rule reproduced all 340 original directions. An earlier-settled weekly model election scored 215/340 winners, 173/340 spreads and 180/340 totals. [All 225 dispositions, source point projections and matched decisions](receiving-223-225/README.md)

[Independent reconstruction of all 1,020 reviewed decisions, entered source clocks and the exact 50% winner rule](serving-parity.md)
