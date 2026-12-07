# Expanded validation on sealed NBA contracts

All comparisons use the V15 target selected at exactly 15 minutes before scheduled tip. Each spread and total maximizes the smaller gross purchase payout, without a price floor or cap. Current-season maxima are selection-exposed. Model development, historical ranking and future issue records use separate ledgers.

## How the new results compare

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

## Transfer ledger and archive coverage

The 1:57 p.m. production receipt identified 63 registered rows shared by all sports. Thirty have locally evaluated NBA receiving decision mechanisms, twelve describe native target-source audits, two cover repricing operations, thirteen have partial local analogues, three depend on donor-specific sporting definitions, two lack necessary NBA inputs and one records implementation of a previously counted donor study. One method can appear in more than one donor return. Each row below records its source hash, identifying information, exact local mapping, scope and evidence. The three newly published NBA receiving records are separate from that 63-row intake. The archive inventory lists 883 tracked NBA paths at the production commit, with their immutable blob identities. [Inventory counts and boundaries](catalog-summary.json) · [All 63 dispositions](donor-dispositions.jsonl) · [Normalized origin and receiver registry](registry-normalized.jsonl) · [All tracked paths at the snapshot](historical-path-inventory.csv)

In the held-pick tables, each policy column encodes YES or NO as y or n. D identifies a direct policy decision, F identifies the declared fallback, and a blank means that policy does not apply to that row. Every table retains the market control and native result for the same contract.
