# Reproducing the three reviewed NBA decisions

All 1,020 historical decisions were independently checked against the signed season selections using the December 8 1:31 p.m. Pacific production manifest `eb61befc840b5f5fe15be5075ac8190ececbd8fea3696b5a8fa0fa058afd7b7f`. Each row has an NBA game ID, selected market, binary direction, original quote time and a grade for the same Kalshi control. The archive checks use recorded forecast eligibility and market-specific fallbacks.

| Reviewed market policy | Historical directions reproduced | Correct | Paired Kalshi | Input route |
|---|---:|---:|---:|---|
| Winner, paired NBA scores | 340/340 | 237/340 | 226/340 | 152 directly priced score distributions and 188 paired-market fallbacks |
| Spread, empirical team-margin tail blended equally with the market | 340/340 | 196/340 | 185/340 | 340 direct team history and paired-price blends |
| Total, rest-only XGBoost with the original alternate-menu fallback | 340/340 | 204/340 | 195/340 | 110 dated numerical XGBoost outputs, 227 earlier-season-scaled alternate-menu votes, 3 paired-price votes |

## Winner input clocks and the 50% case

For each held fixture we evaluated the actual issuing score-law calculation on the team scores available immediately before its historical decision clock. A venue-only pass reproduced the 152 direct-source assignments but missed one direction. We recovered three independent official NBA schedule captures from the verified release, hashed the original payloads, matched both final team scores, and used each HTTP retrieval time. The corrected replay agrees on **all 340 sides**, including all 152 direct decisions, all 188 fallbacks, and the 237-correct total. No held fixture supplies its own team-score input.

| Actual acquisition UTC | Original schedule SHA-256 |
|---|---|
| 2026-12-05 01:06:34 | `ee22a6643d406821ca6f7770fcf28d9a9cd0e52338623dbef306297958289d9b` |
| 2026-12-05 04:37:00.682297 | `8d1990d47b3b2a3d3f45e72c48758ff5bbbbdcd2fe6aeb29314249fe1ae9894f` |
| 2026-12-07 02:07:14.771441 | `14c766bb9754e6a7ea1b1803475d443e2a853b287fe219c60a977ae57024d2d3` |

Milwaukee at Utah on December 6, game `0022601206`, is the only direct exact 50% forecast in the 340-game set. Utah was the YES side and the Kalshi favorite. The original paired-score rule picks YES only above one half. It takes canonical NO at one half and picked Milwaukee on this contract. An unpriced matchup at 50% has no signed contract orientation. [All original winner, spread and total source comparisons](../2026-12-08-fbs-return/score-source-decisions.csv)

## Spread and total input clocks

For spreads, the NBA sports component is a full empirical distribution. We reconstructed both teams’ score samples from the last eight eligible games for each club and the 272-game league sample, using the prior five-game weight. Its winning mass at the handicap matched the original tail probability on every fixture. The independently rebuilt equal blend with normalized paired asks reconstructed all 340 historical spread directions. The source-only tail scored 190/340. The associated point means, last input times, weekly freeze times and source hashes are reported for every game. [All 340 source score pairs](receiving-223-225/spread-source-team-points.csv)

For totals, the original T−60 rest-only XGBoost head is `5042b77c10461ce89330c84cf9cb43125c34c926d068d6b8da92bbcac94c7478`. Its saved numerical point, valid feature row, fixture time and computation/issue clocks determine eligibility. If missing, the model uses its validated native alternate-strike curve mixed equally with the selected pair; a missing curve uses the paired-price favorite. We independently reconstructed the archived head and fallback vote for each contract and verified all 340 season directions. Expanding numerical eligibility to retrospectively reconstructed values from the same head produced 190/340. Each setting has its own validation record. [Recorded and reconstructed source availability](receiving-223-225/scorecards.csv) · [Per-game directions and input branches](reviewed-game-decisions.csv.gz)

These are retrospective validations of the issue rule. Current-season outcomes were visible in the decision to select these three policies. New dated issues and future results are recorded separately. No model has proven future predictive superiority.
[Exact rational model probabilities on all 340 winner contracts](winner-probabilities.csv) · [Source-clock and checksum receipt](winner-replay-receipt.json)
