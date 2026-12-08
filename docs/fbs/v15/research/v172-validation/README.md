# FBS held-game validation for the December 7, 2026 owner handoff

The verified V171 production return includes 901 completed FBS-involved games. The current football schedule includes 41 named future fixtures and seven playoff slots awaiting participants. The complete census retains FCS opponents, conference finals, bowls and the playoff. Each row below compares the model with the Kalshi favorite on the same games and contracts. The winner accuracy on all 901 games appears separately.

| Source and timing | Market | Fixed correct / graded | Best observed correct / graded | Kalshi correct / graded | Missing comparator or exact line |
|---|---|---:|---:|---:|---:|
| Latest eligible subscription observation plus retained native evidence | Winner | 644/874 | 680/874 | 677/874 | 27 |
| Latest eligible subscription observation plus retained native evidence | Spread | 447/899 | 485/899 | 460/899 | 2 |
| Latest eligible subscription observation plus retained native evidence | Total | 426/900 | 478/900 | 446/900 | 1 |
| Verified exact T−15 opposing winner prices | Winner | 587/816 | 621/816 | 620/816 | 85 |
| Verified exact T−15, all native strikes accounted for | Spread | 330/658 | 355/658 | 331/658 | 243 |
| Verified exact T−15, all native strikes accounted for | Total | 284/606 | 336/606 | 300/606 | 295 |
| The Odds API, Kalshi book only, nearest searched snapshot in the registered validation ledger | Winner | 559/765 | 583/765 | 578/765 | 136 |
| The Odds API, same source | Spread | 312/630 | 339/630 | 330/630 | 271 |
| The Odds API, same source | Total | 364/765 | 412/765 | 383/765 | 136 |

The fixed winner model picked 670/901 correctly across every final. The highest full-cohort winner model scored 704/901 and 678/874 on its matched subset. A different challenger scored 680/874 when ranked on the matched subset. The exact winner study includes 8,079 comparable policy cards on 816 games. It added 36 games with a verified opposing-team contract to the primary 780. Its highest result came from football’s native calibration policy.

[All 949 fixtures](fixtures.csv) · [Every missing observed control](missing-observed-matches.csv) · [Missing exact winners](missing-exact-winners.csv) · [Missing exact lines and rivals](missing-exact-lines.csv) · [Expanded exact winner scorecards](exact-winner-cards.csv.gz) · [Subscription-only model names and counts](subscription-only-scorecards.json) · [Every subscription-only omission](subscription-only-missing.csv)

## What changed

The new FBS test applied 227 challengers to 57 archived settings from 17 families. It tested feature removals and selection, earlier-season calibration, NCAA and NBA alternate-line and team-price rules, ensembles, and blends. It made 2,576 earlier-outcome calibration fits and reused the original football model fits. An independent grade reproduced 1,967,182 held decisions across 2,497 2026 scorecards, alongside 386,808 earlier rolling validation decisions. Thirteen late NFL rolling-error and probability policies were also recovered and scored.

The new observed spread leader scored 485/899, one additional correct pick. It alone was right on 177 games and Kalshi alone was right on 152. The unadjusted paired p-value was 0.186 before accounting for the number of challengers. The single choice frozen using 2025 evidence scored 669/874 winners, 442/899 spreads and 449/900 totals on the broad matched panels. Kalshi scored 677, 460 and 446 respectively. No method has established a unique best model for future games.

[3,632 new matched scorecards and registration](../v172-frozen-football/README.md) · [Shared transfer ledger](../../../../../protocols/v15/transfer-ledger.jsonl) · [Prior registered archive coverage](../v166-validation/README.md)

## What missing quotes can still change

For each game the spread and total selectors maximize the smaller gross purchase payout across the two opposing sides, over every eligible native strike without a floor or cap. An older snapshot supports the observed panel. Exact certification requires both valid sides at T−15 and evidence ruling out any strike that could beat the selected pair. There are 239 spread and 286 total games with rivals or menu completeness unresolved, and four spread and nine total games without an exact pair. The remaining observed gaps are Houston Christian at North Texas and Samford at UAB for spread, and North Dakota State at Sacramento State for total, plus the 27 winner controls listed above.

Across all 901 completed games the 70% target requires 631 correct in each market. More exact price evidence alone can take the current frozen spread portfolio to at most 598/901 and the total portfolio to at most 630/901. New forecasting methods can produce different results. Conditional upper bounds for missing contracts are excluded from reported accuracy.

[Whole-season proof and every fixture bound](../v172-coverage/bounds/README.md) · [Eight-day picks with issue and quote clocks](../../forward/week.md) · [Every forward source gap](../v172-upcoming-sources/README.md) · [Forward line and payout replay](../v172-upcoming-line-replay/README.md)

## Subscription checks completed after the initial handoff table

All 27 games missing from the broad winner comparison matched subscription event IDs. Across 54,636 individual event/time queries, 48,409 responses contained no Kalshi winner outcomes and 6,227 returned HTTP 404. The search incurred zero reported credits and added zero eligible pairs. Across the other 516 subscription-only winner, spread and total gaps, a separate seven-offset search and the retained batch responses also yielded zero new price pairs. The scorecards above therefore retain their original denominators.

[Every missing winner and its search window](../v172-coverage/winner-history/winner-history.md) · [Other completed-game subscription searches](../v172-earlier-subscription/README.md) · [Guarded launch](launch.md) · [Qualification, all stage counts and V156–V158 recovery](release-progress.md)
