# NFL V17 R236 · Adaptive scoring rules

This supplemental experiment keeps the earlier scientific releases and contests intact. Qualification used temporary files and two local workers. An owner launch is a separate step. No canonical selection, weekly locks, Circa grades, public picks or certified forward decisions change.

## Historical design

We use the same ten registered feature groups and verified annual transforms as R221. The first training inputs include 2020 history, with complete weekly lines from 2021. Training sample sizes for held 2022 through 2026 are 246, 499, 752, 1,006 and 1,260 games. Preprocessing uses training rows exclusively. Missing market levels, absent publication clocks and observations at or after kickoff remove the affected policy from scoring.

For every nonempty subset of the ten groups we compared two forms of nonlinear regression. One fits changes in slope above and below a training median. The other fits thresholds and pairs of neighboring thresholds. Both use 24 standardized random projections and two ridge penalties. The experiment compares uniform weights with 0.68 annual decay, direct scores with market residuals and five chronological origins. The 1,023 combinations yield 81,840 paired margin and total fits plus 80 shuffled controls. Joint solves share 40,960 matrix factorizations.

## Selection and comparison

Each market gets 32,736 ordinary orientation and parameter choices. We use balanced 2024 and 2025 accuracy, Brier loss and stable identity to rank them. New seats require a different subset and at least 5% disagreement with every seated rule on the pooled nonpush validation rows. All 100 seats filled in each of the two market-specific rosters. This is a single supplementary family, separate from the cross-family vote.

The leading five and the no-market alternative enter Gaussian, empirical residual and blended calibration checks in both directions. The empirical calibrator uses only earlier out-of-fold errors. Elections are frozen before loading the 206 current-season finals. We compare popular and reliability-weighted votes, individual seats, shuffled controls, no-market forecasts, historical leaders and separately reported backup policies against identical archived targets.

| Market | Initial comparisons | Late rows excluded | Eligible comparisons |
|---|---:|---:|---:|
| Spread | 6,068 | 321 | 5,747 |
| Total | 6,161 | 321 | 5,840 |

Comparisons repeat games across three sources and ten cutoffs. The historical source covers Kalshi, DraftKings and FanDuel. No historical Polymarket US ladder qualifies. Repeated comparisons do not increase the number of independent games. The 2026 results were already exposed to prior exploratory research, so these comparisons give no signed forward credit.

## Qualification

- Reconstructed 11,587 eligible records and verified exact lines, deadline and observation clocks, original leader grades and controls.
- Completed 1,024 local checkpoint packs. Tested full reuse, corrupted payload rejection and recomputation of one deliberately omitted temporary pack. Replayed four packs byte for byte.
- Verified 72 calibration policies and 6,480 matched comparisons. Recounted the eight aggregate and control methods per panel from their per-game ledger.
- Checked 60 clock combinations against the prior design. Injected a held label, a missing market level and invalid market clocks. Verified protection against future-row influence on other forecasts, market-free ablation and all three direction reversals.
- Simulated CPU admission at 4, 8, 16, 32, 48, 64, 96 and 192 logical CPUs. The limits were 4, 8, 16, 32, 42, 56, 84 and 168 when otherwise idle and unconstrained. Peer reservations reduce the shared limit to 42 total or the lower host capacity. Available memory, actual idle capacity and I/O pressure may reduce each grant further. These are simulated ceilings. Native qualification and the production receipt remain separate.

The production launcher retains the shared cumulative cost estimate and prices the authorized Space at launch. Its cost ceiling is $200 with a safety reserve. Storage and other provider charges are separate. It validates the existing catalog, keeps hot data local, and requires verified private readback of all raw and summary archives. It never starts another cleaner or removes historical evidence.

## Installed release and second check

The installed R236 executable passed its native qualification. A separate readback of the encrypted private copy matched the installed SHA-256. Production remains with the owner. The launch command limits the request to 42 shared workers. Qualification used two workers and tested all 1,024 packs, including the shuffled control.

The cross-environment check matched the elected identities, decisions, matched grades and per-game ledger. Predictions matched after rounding probabilities to six decimal places and score outputs to four. The unrounded validation export had a different digest. The [72 calibration rows](calibration236.csv) and [6,480 matched comparisons](matched236.csv) are from local qualification. The selected, calibrated, popular and weighted policies each beat the original first rank in zero of 60 paired comparisons. These comparisons leave the original leaderboard unchanged.
