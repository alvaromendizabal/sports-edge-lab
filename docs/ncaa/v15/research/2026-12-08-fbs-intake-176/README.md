# NCAA validation through shared register entry 176

The latest signed returns contain 2,014 completed men’s games and 1,963 completed women’s games. The two new FBS entries returned methods originating in basketball or previously tested here. Replaying them reproduced all **48 NCAA prior-phase scorecards** and **124 NCAA Monday scorecards** on exactly the same games, contracts, controls and outcomes. These 172 checks are already part of the 15,716 complete comparisons across 16 original populations.

| Division | Market | Verified native winner or best observed at exact T−15, model / Kalshi | Market-wide certified at exact T−15, model / Kalshi |
|---|---|---|---|
| Men | Winner | 592 / 586 of 818 | Winner uses its existing verified identity |
| Men | Spread | 693 / 671 of 1,189 | 113 / 100 of 198 |
| Men | Total | 688 / 680 of 1,206 | 108 / 99 of 189 |
| Women | Winner | 160 / 156 of 196 | Winner uses its existing verified identity |
| Women | Spread | 251 / 248 of 374 | 61 / 55 of 102 |
| Women | Total | 259 / 254 of 377 | 44 / 40 of 71 |

Each cell reports the best model after current-season review. Women’s observed totals are five more correct calls from 70% on their 377 graded contracts. The strongest men’s exact winner used 206 direct decisions and 612 market fallbacks. Its earlier-week choice reached 587/818. Complete coverage and a two-prior-season winner for all three markets remain unproved. The identified spread and total series had no eligible 2024–25 target. The two new studies add zero original issues or base fits. The separate original-issue records for 38 December 7 finals contain 104 decisions, with 90 priced comparisons at their original issue times.

[All prior leaders, controls and missing counts](../2026-12-08-nba-weekly-selector/matched-leaders.csv) · [Missing records for every original population](../../current/paired-validation-dec07/missing-games.csv.gz) · [Published original-issue scorecards](../../current/as-issued-scorecards-dec07-2230.csv) · [Historical product coverage](../../current/historical.md)

## One matched contract per completed fixture and market

The FBS study reported an additional combined-source comparison. We reproduced that reporting approach separately in each NCAA division. Each fixture uses its verified native cutoff contract when supplied, then its paired provider observation at or before cutoff when native evidence is missing. Each chosen row carries the evidence class, original quote clock, provider snapshot if applicable and settlement. This diagnostic cannot certify an earlier price as exact T−15. It adds 78 scorecards in six separate populations, with 62,913 policy decisions covering 5,205 unique fixture–market records. The 6,726 other fixture–market slots have a specific gap for each source.

| Division | Market | Exact native | Additional provider | Matched / finals | Weekly winner selector or fixed spread/total policy | Kalshi |
|---|---|---:|---:|---:|---:|---:|
| Men | Winner | 818 | 461 | 1,279/2,014 | 944 | 944 |
| Men | Spread | 1,189 | 189 | 1,378/2,014 | 741 | 774 |
| Men | Total | 1,206 | 215 | 1,421/2,014 | 769 | 789 |
| Women | Winner | 196 | 84 | 280/1,963 | 229 | 229 |
| Women | Spread | 374 | 23 | 397/1,963 | 252 | 261 |
| Women | Total | 377 | 73 | 450/1,963 | 278 | 295 |

Inside this limited set of transferred policies, reviewed fixed winner settings reached 947/1,279 for men and 230/280 for women. On each of the four combined spread and total sets, the highest score among these policies tied the market using a previously selected market fallback. The full historical candidate inventory has its own 16 original evidence populations.

[78 mixed-source scorecards and uncertainty](scorecards.csv) · [Every held decision and its clocks](held-targets.csv.gz) · [Every missing fixture and both source gaps](missing.csv.gz)

## Did the prior season’s results exist when a selector needed them?

We checked all 564 regular-season and tournament game–market records used for the 2025–26 choices. For 365, the earlier dated official recap establishes that the result was available before the corresponding phase deadline. The other 199 have no dated official result in this named evidence set. The provider selection extract does not carry the native settlement-response clock. An official score time supports availability of the sporting result under the recorded terms.

Requiring a dated score changed two of 18 historical choices. Both were men’s spread rules (regular season alone and equal regular/tournament weight), and both chose the same half-fixed-market curve. Repricing that saved component once on each of three cohorts gave **101/198** certified spreads versus 100 for Kalshi and 102 for the old choice, **673/1,189** observed exact spreads versus 671 for Kalshi and 669 for the old choice, and **613/1,128** earlier-provider spreads versus 620 for Kalshi and 601 for the old choice. The prior-source restriction improved two comparisons over the old rule. Only the two exact cohorts beat their paired Kalshi controls, and neither approached 70%.

[All 564 historical selection inputs and missing clock evidence](historical-outcome-clocks.csv.gz) · [18 original versus clock-witnessed choices](prior-selection-check.csv) · [Three held-season sensitivity checks and intervals](dated-prior-spread-sensitivity.csv) · [2,515 held sensitivity decisions](dated-prior-spread-decisions.csv.gz)

The immutable intake was [register snapshot through 176](https://github.com/alvaromendizabal/sports-edge-lab/blob/28c5cbf65a60328aecfb3f557d6306784a9d926a/protocols/v15/transfer-ledger.jsonl). Entries 169 and 174 were FBS learners. Entries 170–173 and 175–176 were the NCAA receipts for the already completed NFL and NBA transfers. [FBS phase test](../../../../fbs/v15/research/2026-12-08-phase-validation/phase-study.md) · [FBS Monday test](../../../../fbs/v15/research/2026-12-08-phase-validation/weekly-nfl/README.md) · [NCAA pregrade registration](registration.json) · [Historical sensitivity registered before its held-season replay](prior-sensitivity-registration.json)

Run `python replay.py /path/to/checkout /tmp/ncaa-176` followed by `python sensitivity.py /path/to/checkout /tmp/ncaa-176` from this study directory. The two receipts list the exact source and output hashes. [Primary receipt](verification.json) · [Historical sensitivity receipt](prior-sensitivity-verification.json)
