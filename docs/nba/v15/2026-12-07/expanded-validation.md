# Expanded validation on sealed NBA contracts

The latest additional NFL score-tail receiver achieved 195/336 observed spreads and 151/257 proven spreads. The cross-family majority selection reached 168/336 observed spreads and 184/336 observed totals. [NFL score-tail results](nfl-tail.md) · [Earlier-season family selections](global-historical-validation.md)

All comparisons use the V15 target selected at exactly 15 minutes before scheduled tip. Each spread and total maximizes the smaller gross purchase payout, without a price floor or cap. Current-season maxima are selection-exposed. Model development, historical ranking and future issue records use separate ledgers.

## Earlier receiving-group comparison

| Population | Highest newly tested method | Correct | Matched Kalshi | Direct / fallback | Model-only / market-only |
|---|---|---:|---:|---:|---:|
| Winner | Raw saved-model agreement | 222/336 | 223/336 | 282 / 54 | 15 / 16 |
| Spread, best observed | Native neighboring strikes | 191/336 | 182/336 | 336 / 0 | 28 / 19 |
| Spread, proven best | Native neighboring strikes | 147/257 | 146/257 | 257 / 0 | 18 / 17 |
| Total, best observed | Equal-weight native line and neighboring-strike forecast | 184/336 | 189/336 | 331 / 5 | 6 / 11 |
| Total, proven best | Raw saved-model agreement | 140/248 | 138/248 | 187 / 61 | 42 / 40 |

The earlier weekly logit remains at 227/336 winners. On observed totals the earlier weekly switch chose Kalshi's side on all 336 games, scoring 189. At a fixed 336 games, 70% requires 236 correct. The 191-correct spread is 45 short. The native-neighbor total is 52 short and the market is 47 short. All intervals and missing-input counts are in the linked scorecards.

## Native neighboring strikes

The model reads the nearest usable lower and higher strikes in the actual T−15 menu and uses prior NBA integer-score frequencies to interpolate their implied YES shares at the selected strike. One variant uses the interpolated forecast alone, and another averages it with the selected native contract. We verified 2,137/2,137 historical 2025–26 observed spread and total menus against the pinned archive. On 2025–26 observed spreads the neighbor-only method scored 553/1,071 against 561/1,071, with 812 direct decisions. The half-price observed total scored 578/1,066 against 581/1,066, with 827 direct. The current observed spread advantage was nine calls. Its paired game-date 95% interval ran from −0.9 to +6.1 percentage points. [Registration](native-neighbors-registration.json) · [Historical source proof](native-neighbors-history-proof.json) · [All scores and direct coverage](native-neighbors-validation.csv) · [Held picks](native-neighbors-held-picks.csv.gz)

## Saved-model agreement and probability pools

The NFL agreement rule changes Kalshi’s side when two eligible NBA forecasts agree. The panel also evaluated equal-weight probability blends, raw and calibrated versions, and isolated disagreements across the four eligible NBA distributions per target. It produced 123,720 decisions on 264 populated comparisons, with 96 additional planned cells reporting zero rows. The prior-season choice selected the market for winners and for one-season spread/total nominees. [Registered candidates and pair construction](pair-policy-registration.json) · [All 360 planned scores](pair-policy-validation.csv) · [Frozen historical choices](pair-policy-historical-choices.csv) · [Held picks](pair-policy-held-picks.csv.gz)

## Eight-game empirical team total

The NCAA men's original module and the NBA receiver agreed on **1,848/1,848** primary picks and direct/fallback classifications. All 1,743 direct probabilities matched to the six decimals emitted by the donor code. Each team's last eight known game totals shrink toward the league probability at that strike, with a minimum of 24 earlier league games. The donor's five-game shrinkage scored 178/336 observed totals and 133/248 certified. The two- and ten-game sensitivities scored 174 and 181 observed totals. The 181-correct variant had scored 521/1,066 on 2025–26 compared with 581 market wins. All three variants produced 5,544 decisions across the six season/target cohorts, with zero fitted weights and zero original forward grades. [Registration](empirical-tail-registration.json) · [Original donor parity proof](empirical-tail-parity.json) · [All 18 planned scores](empirical-tail-validation.csv) · [Held picks](empirical-tail-held-picks.csv.gz)

## FBS weekly selection and NCAA women's score shrinkage

The four-way FBS adaptation ranks four NBA policies using outcomes settled before 00:00 UTC each Monday. It compares the market, a last-ten point estimate, the last-ten two-point gate and the neighboring-strike rule. Across 157 weekly freezes it made 3,691 decisions. Current observed spread and total results were 184/336 and 189/336, against 182/336 and 189/336. The proven lines were 144/257 spreads and 138/248 totals, against 146/257 and 138/248. [Registration](four-way-registration.json) · [All seasons and targets](four-way-validation.csv) · [Every held-week selection](four-way-freezes.csv)

The women’s NCAA code shrinks each team’s cumulative scored and allowed points toward its league average. The original scoring routines ran on NBA results after a verified settlement and a conservative two-day availability allowance. NBA targets had no timestamped venue flag, so the donor’s unknown-venue rule supplied zero home adjustment. On 336 observed contracts, the two-, five- and ten-game strengths respectively scored 184, 182 and 185 spreads against Kalshi’s 182. They scored 172, 176 and 171 totals against Kalshi’s 189. Each used 322 direct projections and 14 market fallbacks. The donor’s direct-only results and their missing inputs are published separately. All 12 tasks reproduced the 22,146 decisions byte-for-byte on warm replay. [Registration](womens-score-shrink-registration.json) · [Original-function parity](womens-score-shrink-parity.json) · [All 72 planned scorecards](womens-score-shrink-validation.csv)

## Transfer ledger and archive coverage

The 2:41 p.m. production receipt read all 70 shared entries. It matched 42 NBA receiving decision mechanisms, twelve target audits, two repricing operations, seven partial analogues, three donor-specific designs, two procedures lacking required inputs, and one implementation wrapper. One newer FBS receipt was pending when the executable ran. Its exact row, registration, result and common NCAA parents have since been verified. FBS and NBA independently tested the women’s score shrinkage settings, producing separate football and basketball grades. The subsequent full NFL-tail replay updated three prior NFL rows from related procedures to NBA-tested mechanisms. The updated review now distinguishes 45 locally tested mechanisms from four remaining partial analogues, plus the separately matched common-parent FBS receipt. [Latest outcome of each of the 70 input rows](current-donor-dispositions.csv) · [Current disposition counts](current-donor-review.json). The 70-row intake includes the five NBA registrations and two FBS returns added since the preceding owner. [Sealed production intake](production-donor-intake.json) · [All 70 as read](production-donor-intake.csv) · [Independently reconciled FBS entries](post-intake-donor-dispositions.jsonl) · [Inventory counts and boundaries](catalog-summary.json) · [All 63 dispositions](donor-dispositions.jsonl) · [Normalized origin and receiver registry](registry-normalized.jsonl) · [All tracked paths at the snapshot](historical-path-inventory.csv)

In the held-pick tables, each policy column encodes YES or NO as y or n. D identifies a direct policy decision, F identifies the declared fallback, and a blank means that policy does not apply to that row. Every table retains the market control and native result for the same contract.

## Later FBS registrations

Two FBS records followed the 70-row production intake and the NBA score-tail entry. The NBA receiver tested the new direct-only FBS family voting rule on 92,790 archived choices. Raw-family unanimity reached **198/336 observed totals** against **189/336** for Kalshi, with 91 direct and 245 fallback calls. The second FBS record uses bowl and playoff scoring histories and a football incumbent. The registered regular-season NBA target has no matching postseason cohort. All 73 incoming entries now have individual dispositions. [Direct-family votes and scores](direct-family-vote.md) · [Current donor inventory](current-donor-review.json) · [Six previously partial or missing methods and their exact input gaps](remaining-donor-inputs.json)

## Remaining transfer inputs

Six registrations received a source-level review of their target and input clocks. The four partial and two missing-input dispositions remain. The original football model probabilities shared zero NBA games, tickers or target seals. [Row-by-row inputs and source hashes](remaining-donor-inputs.json)
