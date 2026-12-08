# December 8 NCAA validation of the NFL weekly price-residual policies

Two registered winner settings reached **592/818 (72.4%)** for men on verified native markets. Kalshi had 586/818. The model alone got 11 right and Kalshi alone got five right. These settings used a team adjustment on 206 games and the Kalshi fallback on 612. Their 95% Wilson interval is 69.2–75.3%. Choosing a setting only from earlier settled weeks gave **587/818**. Among women, the weekly winner policy tied Kalshi at **156/196**. The higher result was selected after reviewing 2026–27 outcomes. Neither division has a newly proven champion.

The two NFL donor records, 166 and 167, appeared on December 8. Their NCAA methods were registered on GitHub before this replay. The study used all 9,054 matched rows from the existing 16 evidence populations. It adds **124 rows of model-validation results spanning 75,069 decisions**, bringing the comparison inventory to **15,700**. The men’s leader gained one correct winner. The fixed women’s total policy tied the existing certified leader but lost 13 calls against Kalshi on the wider exact-cutoff sample. No spread or total leader exceeded 70%.

| Division | Market | Certified policy / Kalshi | Best-observed exact policy / Kalshi | Earlier-provider policy / Kalshi |
|---|---|---|---|---|
| Men | Spread | 96 / 100 of 198 | 636 / 671 of 1,189 | 581 / 620 of 1,128 |
| Men | Total | 99 / 99 of 189 | 666 / 680 of 1,206 | 692 / 710 of 1,359 |
| Women | Spread | 54 / 55 of 102 | 241 / 248 of 374 | 87 / 90 of 153 |
| Women | Total | 44 / 40 of 71 | 241 / 254 of 377 | 150 / 147 of 263 |

The fixed line policy has one setting per market. Each division learned from its own evidence. At each Monday midnight in Los Angeles, the calculation admitted only preceding weeks’ native outcomes with a matching dated settlement digest and priced contract. The men’s extract supplied 97 winner, 1,158 spread and 1,158 total settlement witnesses across all weeks. The women’s extract supplied 28, 341 and 341. The bounded previous-season semifinal extract supplied a quote digest and a settlement clock but no settlement-response digest. Its six market rows are listed in the prior-evidence gaps. Both divisions retain all missing historical targets in their season ledgers. All 54 held contract rows in the final week gave the same decisions after reversing that week’s outcome labels. The formulas were replayed without new base fits or original policy issues.

[Comparison leaders, controls, 70% gaps and coverage across all 16 populations](matched-leaders.csv) · [Every tied leading record and its direct/fallback counts](all-leader-ties.csv) · [All 124 new scorecards and Wilson intervals](scorecards.csv) · [Prior and current native-witness gaps](source-gaps.csv.gz) · [Weekly locks](weekly-freezes.csv) · [Held decisions, terms and clocks](held-replay.csv.gz) · [Original missing target ledger](../../current/paired-validation-dec07/missing-games.csv.gz)

The public decision file groups calls by game, selected contract and evidence type. For a winner row, the first 27 positions follow the donor’s ordered presets and the last position is the weekly selector. A spread or total row has one position. One chooses the positive side, zero the negative. The corresponding direct bits identify calls to the team adjustment. Past source issue times belong to the underlying market and forecast records. The new policy has zero independently issued grades.

[Registration before grading](https://github.com/alvaromendizabal/sports-edge-lab/blob/4dfb7e43636b9b6eec5fe7114efcbb3957213a88/docs/ncaa/v15/research/2026-12-08-native-monday/registration.json) · [NFL winner study](https://github.com/alvaromendizabal/sports-edge-lab/tree/main/tracks/nfl/current/research/v15-validation-20261208) · [NFL line study](https://github.com/alvaromendizabal/sports-edge-lab/tree/main/tracks/nfl/current/research/v15-validation-20261208/line-transfer) · [Input and output digests](verification.json)

To reproduce from a checkout, run `python docs/ncaa/v15/research/2026-12-08-native-monday/reproduce.py . /tmp/ncaa-dec8-verification` at the repository root. The command checks all eight input hashes, recomputes each call and fallback, inverts held-week outcomes, then verifies every materialized decision against the signed published comparisons.
