# NBA owner R7.1 · December 8, 2026

The full-season comparison contains **340 games and 1,020 graded game-markets**. R7.1 reports both source choices on every main run. It carries the sealed prices, winner recovery receipts and the model-level, per-game and full-season exports. [Every matched contract and decision](closest-matched/README.md) · [Subscription-only decisions](subscription-positive/README.md) · [Eight-day board](../owner-runs/current-board.md)

| Market | Best observed policy using the closest eligible price | Model | Matched Kalshi | 70% requires |
|---|---|---:|---:|---:|
| Winner | PyTorch neural network, basketball features excluding the last-ten-game arm, T−120, native price-curve fallback | 234/340 (68.82%) | 226/340 (66.47%) | 4 more correct |
| Spread | NFL team scoring-tail estimate blended equally with the matched market | 196/340 (57.65%) | 185/340 (54.41%) | 42 more |
| Total | Three tied archived settings, including T−60 XGBoost on rest features with a half-market price-curve fallback | 204/340 (60.00%) | 195/340 (57.35%) | 34 more |

The three outcomes were selected retrospectively. A model selected before the season from one prior season scored 226/340 winners, 162/340 spreads and 195/340 totals. The two-season winner nominee scored 227/340. A proven predictive champion and each 70% target remain open.

Independent native evidence provided exact T−15 prices for 338 games per market. On Brooklyn at Chicago and Golden State at New Orleans, the subscription snapshot was 264 seconds before the cutoff. Exact asks and evidence covering all rival lines establish the market-wide best spread on 259 fixtures and the best total on 126. On these certified lines the best observed policies scored 155/259 spreads versus 148/259 for Kalshi, and 74/126 totals versus 72/126. All spread and total selections maximize the smaller gross payout across both sides, including alternate lines, with unrestricted payouts.

The subscription comparison recovered both sides for Dallas at Phoenix, Phoenix at New Orleans and Orlando at Detroit. Their later snapshots had a zero-size side. The nearest earlier positive-size snapshots fell 864, 864 and 563 seconds before the respective cutoffs. The subscription-only leaders across all 340 games scored 233 winners, 196 spreads and 203 totals. The matched Kalshi counts were 226, 183 and 194.

## Coverage and prior work

The official 2026–27 schedule contains 1,231 fixture IDs, including 340 completed and 891 future. The eight-day board covers 43 games and all 129 market slots. The five open venue calendars and the subscription inventory have separate event and fixture tables. Missing quotes are identified game by game with their specific inputs. [Complete schedule and markets](season-markets-1006.csv.gz) · [Per-game price gaps](closest-matched/README.md)

The 09:49 Pacific production checkpoint had 326 verified files. Independent repricing reproduced all 49,082 saved forecast-policy rows from 968 declarations before testing the new challengers. The saved archive includes 5,808 model ledgers, 37 feature groups, 90 original feature-ablation rows, ten model families and 28 calibration policies. The registered receiving review through entry 190 includes the reduced prior-season residual stack. The closest-price validation compares 38,852 model-market settings and independently checks the leaders. Some original donor inputs still lack admissible historical NBA equivalents. The registry gives the disposition. [Full comparison and donor research](closest-matched/README.md)

## Release qualification

| Test | Steps | Returned files | Elapsed |
|---|---:|---:|---:|
| Existing NBA SageMaker Space, verified 10:06 source replay | 30/30 | 344 | 257.9 s |
| Separate clean replay of the full season | 30/30 | 344 | 435.5 s |
| Warm replay | 30/30 | 344 | 100.9 s |
| Restart after an interrupted checkpoint | 30/30 | 344 | 235.3 s |
| Seven-fixture bounded qualification | 30/30 | 344 | 122.0 s |

The live source capture issued six new picks at **10:06:49 Pacific** from quotes updated at **10:06:46**. The final executable used that signed capture on the existing NBA Space for release qualification. [All 3,693 season records](season-markets-1006.csv.gz) · [Coverage and current listings](season-coverage-1006.md)

The corrected progress display gives the closest-price replay a 1,020-contract denominator. Each bar has ten positions. The signed terminal records five stages and thirty steps, named activities, current/total work counts, remaining work and an elapsed-time reference. Step 4.10 reports eleven named studies. The main run remains owner-launched. [All 30 steps, eleven studies and measured contract counts](progress-7e5c8a416bbf.md) · [Guarded launch command](../launch.md)

| File | SHA-256 |
|---|---|
| Owner (274,349,784 bytes) | `7e5c8a416bbf7143f4e4449a5c0a6e528161bac4a36be1392aba0c80355e402d` |
| Private launcher | `3bc46fc492a84888759e53c8dc34b93784236a53da96989e510099f7c06c0d33` |
| Qualification | `d395cb5f93cdf362be52c3f1980fce57ba01e5e2bde65b65a61042a49e9dc8c8` |
| Stable Space script | `575f990e8e49d36d8eaf98bbadcdc0b0994781a66ce3c1f26750b55a7c5e6831` |
