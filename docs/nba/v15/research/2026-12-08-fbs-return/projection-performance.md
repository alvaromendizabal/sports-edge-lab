# NBA projected scores and market decisions on 340 finals

[Open the interactive scorecard](https://sports-edge-lab-nba.alv-mendizabal.chatgpt.site/#performance?cohort=witness) · [Inspect all games by week](../../2026-12-08/weeks/README.md) · [Original and reconstructed point forecasts](../../2026-12-08/season-point-projections.csv)

All three markets below use the same 340 completed fixtures and the same per-game contracts as Kalshi. Two games use the latest eligible earlier quote. The other 338 have exact T−15 observations.

| Validation rule | Winner | Spread | Total |
|---|---:|---:|---:|
| Matched Kalshi | 226/340 | 185/340 | 195/340 |
| Primary archive leaders, chosen separately per market | 235/340 | 196/340 | 204/340 |
| Sides chosen from archived point forecasts | 220/340 | 164/340 | 166/340 |
| Existing forward-board recipe, replayed with official timing | 225/340 | 170/340 | 189/340 |
| Paired-score distribution using official NBA score timestamps | 224/340 | 180/340 | 190/340 |
| Same rule using reconstructed scores from Kalshi settlements | **237/340** | 189/340 | 189/340 |
| Same rule using ESPN final-action timestamps | 219/340 | 182/340 | 185/340 |

The Kalshi-settlement reconstruction scored **69.71%** on winners, one correct call short of 70%. It made 152 direct decisions and got 99 right, compared with 88 for Kalshi on those games. Its market fallback accounted for 138 correct calls on the other 188 games. The exact-price subset scored 237/338 against 225/338. On the 114 fixtures with simultaneous evidence for the winner and both market-wide optimal lines, it scored 82/114 against 81/114. Selection exposure and historical source availability limit what these results establish about future accuracy.

An earlier version reported 238 correct winners. Five schedule payloads contained internal timestamps that preceded their verified receipt. Applying the retrieval times changed the historical inputs and reduced the winner total by one. Both official probabilities and ESPN probabilities used more games with direct score inputs, 262 and 253 respectively.

The 340 team-score pairs include 16 preserved pregame score issues and 324 retrospective reconstructions from dated inputs. Their mean absolute errors are 11.49 NBA points for the margin and 15.35 for combined points. For the official final-score chronology, 339 fixtures have an official NBA game end time. Golden State at Phoenix has a dated NBA recap with the final score that bounds its publication time. [Every official score clock](../../2026-12-08/season-event-census/official-final-score-clocks.csv)

The frozen transfer review through register entry 220 added 39 full-season comparisons and 13,260 game decisions after the earlier 30 comparisons. The new weekly probability correction with shrinkage scored 231/340 winners, 175/340 spreads and 163/340 totals. The earlier primary archive leaders for the three markets retained their positions. [Earlier FBS returns and paired validation](README.md)

## Matched comparisons and verification

| Historical forecast | Direct decisions for each market | Winner | Spread | Total |
|---|---:|---:|---:|---:|
| Official NBA paired-score probabilities | 262 | 224/340 | 180/340 | 190/340 |
| Venue-settlement score reconstruction | 152 | 237/340 | 189/340 | 189/340 |
| ESPN verified final-action score reconstruction | 253 | 219/340 | 182/340 | 185/340 |

Each row keeps the last eligible two-sided contract and its two graded sides fixed. Only the date at which a previously played team's final score becomes available changes between these three policies. The decision file gives the market, fixture, exact contract, quote time, selected side, Kalshi favorite, settled side, direct/fallback status and both grades. [3,060 game and market decisions](score-source-decisions.csv) · [Season, week and evidence-subset comparisons](score-source-comparisons.csv)

The venue reconstruction identified one possible pair of integer scores in 232 prior finals by intersecting settled score and margin constraints and enforcing score parity. The reconstruction used the later of revision and settlement timestamps for each required observation. The eligible priors yielded 152 direct decisions in each market. Of the 152 direct winners, 25 were right when Kalshi was wrong and 14 were wrong when Kalshi was right. Requiring the verified ESPN final action to match both official points yielded 327 eligible source games. Thirteen final-action records conflicted with the final scoreboard and were excluded from that source. The replay also used eligible, separately timestamped official schedule snapshots. A final score's NBA recording time, a provider quote's observation time and the forecast's original or reconstructed issue status are distinct evidence.

The original owner forecast hierarchy used preserved pregame score issues where available, then its eligible fitted score model, then its recent team-score recipe. Its matched probabilities achieved 225 winners, 170 spreads and 189 totals. Taking directions directly from its displayed point forecast achieved 220 winners, 164 spreads and 172 totals. The hierarchy produced 340 margins and 324 full point pairs with mean absolute errors of 11.34 for margin and 15.08 for total. Market fallback covered 16 unavailable displayed totals. On the 16 preserved original pregame forecasts in the stored numeric archive, the point directions graded 9/16 winners, 6/16 spreads and 10/16 totals against Kalshi's 10/16 in each market. These cohorts identify the provenance and availability of the actual forecast.

The 235/196/204 primary archive counts came from the sealed saved forecasts and selected contracts. Replaying the five acquisition discrepancies changed the separate retrospective source-clock panels. It left the original archive inputs and match grades intact. Exposure to this season during selection precludes a proven predictive winner.

## Frozen cross-project intake

The fixed receipt covers all 220 transfer entries through the December 8 register snapshot. Each row names the original entry, its NBA disposition, its evidence or specific limitation and the supporting audit. Entries 209–213 added 30 complete season scorecards and 10,200 decisions. The later receipts added 39 complete season scorecards, 13,260 held decisions and 24 chronological weekly election records. The weekly shrink-five recipe scored 231/340 winners, 175/340 spreads and 163/340 totals. The FBS signed sport-component weekly election scored 204/340, 159/340 and 168/340. The historical comparisons include market fallbacks on precisely the rows marked in the downloadable decisions.

[All 220 dispositions](register-through-220.csv) · [All 39 scorecards](register-220-scorecards.csv) · [13,260 selections with their grades](register-220-decisions.csv.gz) · [24 weekly election records](register-220-weekly-locks.csv) · [Frozen receiving specification](register-220-registration.md) · [Archived score replay](projection-registration.md) · [Venue source specification](projection-exchange-registration.md) · [ESPN specification](projection-secondary-registration.md) · [Owner preview specification](projection-composite-registration.md)

The separate, frozen return for NCAA entries 221 and 222 adds the strict linear and histogram forecast pair and the comparison of expectation, median and settlement probability from the same archived NBA distribution. [NBA receiving results for 221 and 222](ncaa-221-222/README.md) · [Timing and source fingerprints of the 232 independently reconstructed prior NBA scores](venue-score-timing-evidence.csv)
