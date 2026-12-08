# NCAA Division I basketball · December 7, 2026

The 8:29 p.m. Pacific issue contains every December 7–14 fixture. The season ledgers cover **6,087 men’s games and 5,786 women’s games**, including **2,014 and 1,962 finals**. Each dated board displays the last available pregame side and its original issue clock, or the specific missing market.

| Division | Eight-day issue | Announced season | Latest signed owner scorecard |
|---|---|---|---|
| Men | [319 games with quote and issue times](ncaam/picks-with-times.md) | [6,087 fixtures](ncaam/fixtures.csv.gz) | [Men’s owner results](../owner-runs/ncaam/latest/README.md) |
| Women | [279 games with quote and issue times](ncaaw/picks-with-times.md) | [5,786 fixtures](ncaaw/fixtures.csv.gz) | [Women’s owner results](../owner-runs/ncaaw/latest/README.md) |

Among 299 upcoming men’s games, 87 winners, 30 spreads and 43 totals carry prices. The 261 upcoming women’s games have 68 priced winners, two priced spreads and three priced totals. The Odds API returned zero current Kalshi women’s events. Prior priced decisions retain their quote and issue clocks. Every remaining upcoming winner has an original unpriced forecast. The refresh obtained 109 new men’s prices at 8:27:05 p.m. Pacific and issued the sides at 8:29:31. [Refresh receipt](pregame-refresh-dec07-2026.json) · [Changed quotes and original issues](pregame-refresh-dec07-2026.csv)

## Current-season matched validation

The lower of the two executable payouts determined the selected spread or total. There was no floor or cap. Certified rows have market-wide selection proof at T−15. Best-observed rows include the certified subset and other games with a verified pair at T−15. Kalshi takes the shorter payout on the identical contract. An official winner can have a verified settlement and lack the paired control needed for the head-to-head comparison.

| Division | Market | T−15 evidence | Graded targets / finals | Leader correct / matched | Kalshi correct / matched | Accuracy | Model only / Kalshi only | More for 70% |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Men | Winner | Verified | 1,548/2,014 | 591/818 | 586/818 | 72.2% | 8 / 3 | 0 |
| Men | Spread | Certified | 198/2,014 | 112/198 | 100/198 | 56.6% | 33 / 21 | 27 |
| Men | Spread | Best observed | 1,189/2,014 | 693/1,189 | 671/1,189 | 58.3% | 68 / 46 | 140 |
| Men | Total | Certified | 189/2,014 | 108/189 | 99/189 | 57.1% | 49 / 40 | 25 |
| Men | Total | Best observed | 1,206/2,014 | 687/1,206 | 680/1,206 | 57.0% | 133 / 126 | 158 |
| Women | Winner | Verified | 1,559/1,962 | 160/196 | 156/196 | 81.6% | 4 / 0 | 0 |
| Women | Spread | Certified | 102/1,962 | 60/102 | 55/102 | 58.8% | 10 / 5 | 12 |
| Women | Spread | Best observed | 374/1,962 | 248/374 | 248/374 | 66.3% | 0 / 0 | 14 |
| Women | Total | Certified | 71/1,962 | 43/71 | 40/71 | 60.6% | 5 / 2 | 7 |
| Women | Total | Best observed | 377/1,962 | 259/377 | 254/377 | 68.7% | 12 / 7 | 5 |

The winner leaders supplied 64 direct men’s decisions and 43 direct women’s decisions. The other matched winner calls used the registered fallback. The NFL alternate-line transfer raised men’s spreads to **112/198 certified** and **693/1,189 best observed**. Each figure is a retrospective 2026–27 validation result. The independent two-prior-season champion remains unproven. [Historical validation and controls](../research/2026-12-07-regular-season/README.md)

The men’s earlier provider tier contains 3,763 priced contracts across 6,042 completed game–markets. The women’s tier contains 625 across 5,886. In the newest final, Oklahoma beat Alabama State 86–45. The last available provider snapshot was 4 minutes 24 seconds before T−15. The saved forecast and Kalshi both picked Oklahoma and both missed Over 133.5. That snapshot offered no paired spread. [Latest final and clocks](later-finals-dec07-2026.csv) · [Earlier provider targets for men](ncaam/provider-scorecard.md) · [Earlier provider targets for women](ncaaw/provider-scorecard.md)

[Shared owner launch](launch.md) · [Saved models, features and the prior archive audit](../research/2026-12-07-night/README.md)
