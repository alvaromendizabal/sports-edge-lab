# Historical Kalshi subscription coverage for 30 open game-markets

The previous native-plus-subscription comparison had 27 missing winner prices, two missing spreads and one missing total across 901 finals. Each missing fixture was looked up through The Odds API with the Kalshi bookmaker. The search requested the cutoff snapshot and earlier observations through seven days before it. Each spread and total lookup included its standard and alternate lines. It used 860 subscription credits.

| Historical source check | Successful HTTP responses | Fixture comparisons | New priced pairs |
|---|---:|---:|---:|
| First pass across 30 missing game-markets | 421 | 529 | 0 |
| Explicit event recheck for 11 winners previously queried together | 233 | 233 | 0 |

The independent raw recount found 520 first-pass fixture snapshots that named the correct event and returned no Kalshi bookmaker. Nine fixture IDs were absent from the corresponding multi-game responses. The 233 successful explicit event checks all named the intended game and returned no Kalshi bookmaker, market or outcome. There were zero target-game outcomes to discard during native contract mapping. Twenty unsuccessful lookups returned HTTP 404, all at seven days before the relevant cutoff. The additional event checks used zero credits.

These findings apply to the subscription dates and routes checked. A prior native archive may contain prices for a game absent from these provider responses. Any pair found in that archive keeps its own source, quote time and evidence classification. The exact-T−15 counts are reported separately from earlier observations.

[Every tested game, market, time range and response disposition](missing-games.csv) · [Requested time offsets, source hashes and API totals](verification.json)
