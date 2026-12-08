# Repricing registered NCAA forecasts on the latest signed returns

The latest signed returns add 19 settled, matched earlier-provider contracts, 14 men’s and five women’s. The exact-T−15 paired populations have the same games and contracts. Every additional provider row is tied to the selected line, original source bytes, retrieval time, quote update and latest eligible provider snapshot. Eighteen supplied an eligible alternate-line curve and one used the registered fallback. The new earlier prices supply 9,054 total matched observations across eight evidence classes per division. The season census includes 22,762 named missing observations.

The two competition files contain 544 scorecards for the 34 alternate-line and archive policies and 307,836 corresponding decisions. The 128 scorecards for the eight historical tournament and earlier-score policies cover 72,432 decisions. All methods reuse the original component forecasts, earlier recaps and registered fallbacks. Both market sides use the highest lower payout on the exact same held contract. The 19 new historical observations belong to the earlier provider tier. The tested selector is retrospective.

| Study | Men | Women |
|---|---|---|
| Alternate lines and archive opinions | [Scorecards](ncaam-scorecards.csv) · [decisions and clocks](ncaam-decisions.csv.gz) | [Scorecards](ncaaw-scorecards.csv) · [decisions and clocks](ncaaw-decisions.csv.gz) |
| Prior tournament and earlier-score policies | [Scorecards](ncaam-prior-scorecards.csv) · [decisions and inputs](ncaam-prior-decisions.csv.gz) | [Scorecards](ncaaw-prior-scorecards.csv) · [decisions and inputs](ncaaw-prior-decisions.csv.gz) |

[The 19 additions, side orientations and source hashes](new-curves.csv) · [Component registration and code](../2026-12-07-alternate-lines/README.md) · [Selection in the preceding season](../2026-12-07-prior-cohort-selectors/README.md) · [Current leaders and every missing observation](../../current/paired-validation-dec07/README.md)

The bitmaps in each curve decision follow the candidate order in [the study metadata](study.json). A positive bit selects the row’s positive outcome. Route C is a direct curve vote, A an archived opinion, and F the shorter-payout control. [Original bitmap verification](../2026-12-07-alternate-lines/check_scorecards.py)
