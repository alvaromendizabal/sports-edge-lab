# V15 reference selector

`selector.py` implements the shared full-game spread and total rule in standard-library Python 3.10+. At the scheduled start minus 900 seconds, rank contracts by the highest lower gross payout, then the highest other payout, then the ascending canonical native ticker. Payouts are exact reciprocals of the two purchase asks per $1 of winning settlement. There is no payout floor or cap. For efficiency, the equivalent ascending key on asks is `(max(yes, no), min(yes, no), ticker)`. Both sides are always on one contract. The shorter-payout control chooses the larger ask and uses native NO on equality.

Call `select(menu, observations)` independently for each competition, fixture and market. The result contains both coverage views and all verified offers in rank order.

| Output | Spread target ID | Total target ID | What can be graded |
| --- | --- | --- | --- |
| Best observed | `V15_T15_SPREAD_MAXIMIN_OBSERVED_R1` | `V15_T15_TOTAL_MAXIMIN_OBSERVED_R1` | Highest pair in the set of verified exact quote pairs with verified native terms. A game with zero such pairs stays visible as missing. |
| Certified market-wide | `V15_T15_SPREAD_MAXIMIN_CERTIFIED_R1` | `V15_T15_TOTAL_MAXIMIN_CERTIFIED_R1` | An exhaustive native menu and proof that every possible rival ranks behind the chosen pair. A competitive missing quote keeps the fixture unresolved. |

Use the competition key alongside the target ID. Supported scopes are NFL, FBS, NBA, NCAAM and NCAAW. Winner-market selection and settlement retain their existing owner identities. Publish the selected tuple, exact offers and prices, coverage state, input provenance and model-independent manifest hash before introducing model choices or outcomes.

## Adapter interface

- Bind one schedule revision known by the cutoff to the fixture. Normalize exchange clocks into timezone-aware instants. `as_of` is the instant covered by the evidence. Acquisition time, original forecast issue time and later historical replay time remain separate in the owner's receipts.
- Supply Kalshi-native full-game contracts active at that instant. Exhaust the relevant catalog partitions and verify listings, lifecycle, terms and amendments. Mark an incomplete roster explicitly. Map representations to the canonical exchange contract ticker. Resolve any YES/NO orientation change before constructing observations.
- Verify the source bytes against their SHA-256 receipts and bind each fact to the native ticker, market and cutoff. A receipt string alone cannot authenticate a book. A raw YES bid can establish the corresponding NO ask using the binary book complement. Enter true purchase offers, including valid offers at boundary prices only when their availability is verified. Preserve representations of unavailable offers as absent or unknown. Amounts must use exact dollar decimals, integers or fractions. Use strings for JSON decimal amounts.
- Normalize the actual terms for each named spread side or the Over and Under at a common total. Preserve the underlying predicate, settlement terms and rule version keyed to the terms digest. The sport owner handles overtime, integer lines, refunds, voids, ties and exceptional settlements according to the native rule. Give the ranker readable, distinct YES/NO labels after that check.
- A `Menu` lists every identified canonical ticker, including entries with a missing price. An `Observation` can carry an exact two-sided offer, certified inclusive bounds covering the instant, a proven absent side, or no price fact. Keep unresolved terms unlabelled. Keep the receipts for all bounds. Opposing or stale records enter the evidence audit. A conflicted ticker is excluded from observed choices and receives a conservative unknown rank for market-wide comparison. A malformed row or scope mismatch raises a validation error. Persist that failure and retain the fixture in the owner ledger.
- Prices do not need to be known for a proven losing rival. The interval comparison uses valid noncrossed binary quotes. Synthetic prices, midpoint substitutions, next-minute trades and post-cutoff prices cannot stand in for the missing book. Re-run on newly authenticated evidence and preserve both manifests.

## Qualification

From this directory, run `python -m unittest -v`. Seven test methods cover the Detroit/Atlanta total, a genuine sub-1.80 weaker payout, ticker and payout tie breaks, target identity, partial menus, conflicting duplicate quotes and terms, clock and scope failure, float rejection and interval safety on a finite price grid.

The NFL retrospective cross-check independently repriced the rankings from the retained official native records for **382 fixture-markets on 191 finals**, using selection-seal SHA-256 `1b2ce61e60f177bc940dc84eef55d72e701a1c786d9ac8274c6dc10b3b2b8c7b`. Both the chosen ticker and exact two asks agreed on 191 observed spreads, 191 observed totals, 177 certified spreads and 174 certified totals. All 14 spread and 17 total unresolved competitor sets also agreed. This is a selector parity test. Each owner's data adapter, as-issued prediction clock, settlement grading, executable startup and durable upload require separate qualification.

[December 6 NFL fixture-level evidence](../../../tracks/nfl/current/research/t15-no-floor-20261206/)
