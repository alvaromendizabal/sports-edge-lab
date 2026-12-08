# NFL V15 validation through the December 7 Dallas–Seattle final

All 193 completed 2026 NFL games have a graded spread and total. The Giants–Washington tie leaves 192 graded winners. Three Dallas–Seattle prices precede the cutoff. The other 575 binary grades have native quotes verified at exactly T−15. The full 272-game regular-season census includes the 79 games still scheduled. Playoff matchups await official participants.

The independent menu replay ranked 5,770 two-sided strikes from 8,514 catalog entries across 191 fixtures. All 382 selected spread and total contracts matched the signed ledger. Competing quotes remained unresolved on 14 spreads and 17 totals in this dated subpanel. [Replayed menus and 45 unresolved rival tickers](native-menu-audit/)

## Exact-T−15 results

| 2026 policy | Correct / graded | Matched shorter-payout Kalshi | 95% Wilson interval | Model-only / Kalshi-only wins |
|---|---:|---:|---:|---:|
| Earlier-week NFL winner selector | 137/191 (71.73%) | 129/191 | 64.96–77.64% | 9 / 1 |
| Retrospective winner setting | 138/191 (72.25%) | 129/191 | 65.51–78.12% | 11 / 2 |
| Earlier-week archive spread selector | 103/192 (53.65%) | 99/192 | 46.59–60.56% | 22 / 18 |
| Retrospective Huber/Ridge spread setting | 115/192 (59.90%) | 99/192 | 52.83–66.57% | 45 / 29 |
| Earlier-week probability stack for totals, primary penalty 16 | 111/192 (57.81%) | 101/192 | 50.74–64.58% | 48 / 38 |
| Newly replayed Pacific Monday native-only winner selector | 136/191 (71.20%) | 129/191 | 64.41–77.16% | 8 / 1 |

The 70% target requires 135 correct picks on 192 games. The reviewed spread leader needs 20 more correct picks and the ordinary total needs 24. The separately registered totals reversal reached 122/192 in retrospective selection and 106/192 when chosen from earlier weeks. The reversal was suggested after examining 2026 outcomes. Independent forward grading covers six earlier policy calls on the same three Dallas–Seattle contracts, all with earlier quotes. The division of independent calls was 3/3 for the saved score distribution, 1/3 for the frozen leader, and 2/3 for Kalshi. No model has proven-best status.

## Observed and certified scorecards

| Market | Best ordinary observed model | Observed control | Market-wide certified model | Certified control |
|---|---:|---:|---:|---:|
| Winner | 139/192 | 130/192 | 138/191 | 129/191 |
| Spread | 116/193 | 100/193 | 108/178 | 91/178 |
| Total | 112/193 | 101/193 | 101/175 | 89/175 |

The original earlier-week winner selector was 138/192 on all observed quotes. The Pacific Monday receiver was 137/192. It applied 27 existing presets at 14 Monday locks using only native winner histories with a hashed settlement and known team orientations. One hundred thirty-eight 2025 native winners were available for earlier history. The donor's additional native-training restriction and the NFL week-lock convention have distinct receiving results. The football season had already been reviewed before the new registration. No original live issue exists for this receiver. The certified columns identify market selection scope.

## New spread and total test

A single registered correction, frozen on Pacific Mondays, scored 105/192 on exact spreads against 99/192 for Kalshi, and 94/192 on exact totals against 101/192. The spread correction added two correct picks over the earlier-week archive selector. The total correction lost seven against the control. The receiver has zero independently issued games. [All contracts, prior settlements, and held decisions](line-transfer/README.md)

## What has been re-evaluated

The archived program covers 880 original settings, 160 inverted diagnostics, eight estimator families and 193 feature ablations. This review reran the saved validation code and rechecked the FBS three-model team-score and schedule ablations across 132 scorecards and 1,716 weekly count records. The NBA paired-playoff and FBS prior-season receiver checks matched 117 scorecards to 7,514 signed NFL decisions and 39 prior-settlement freezes. The separate gamebook and inverse-totals audit reconciled 47,286 signed decisions, 690 scorecards, 110,880 setting-comparison rows and 130 weekly freezes. Trial counts across these families overlap. See audit-summary.json for the joint alternate-line score-law verification.

The shared register used for this review has 165 records. Some report incoming NFL evidence, some repeat methods tested in a different league, and others describe market coverage. The inventory preserves the original 85-entry review and supplies a disposition for later records. The review found no exact NFL receipt for every historical configuration. Examples requiring a matching NFL test include the NCAA/FBS three-witness team-score-tail rule and the prior-cohort alternate-curve selector. Those donor percentages contribute zero NFL grades.

A separate frozen NFL model trained only on 2024 scored 84/138 winners, 74/146 spreads and 69/131 totals in 2025. Its matched controls were 94, 77 and 67. Across 2024–26, 993/2,289 game-markets have binary grades. Missing historical prices affect 855 markets in 2024 and 440 in 2025. The remaining ungraded row is the 2026 winner tie. The named exception ledger also lists partially certified contracts and earlier provider observations with their clocks and available evidence hashes.

## Reproduce

The owner’s private chat download, `nfl-v15-validation-review.zip`, contains the input projections and executable source. Extract it in an empty directory and use Python 3.9 or newer. The linked [signed-input replay](https://github.com/alvaromendizabal/sports-edge-lab/tree/main/tracks/nfl/current/research/v15-source-confidence-20261207) also reproduces the original three-market scorecards.

```bash
python3 replay_validation.py --output checked
```

The command verifies its embedded signed-pair scorecard executable before using it. It recounts the 2026 leaders and matched controls, replays the donor winner correction, and rebuilds exact and certified scores, weekly locks, row-level decisions and exceptions. The executable requires no API calls or credentials. Original archive forecast and side times have separate columns. Blank policy issue clocks identify historical replays. The receiver uses the signed team-oriented winner pair and normalized YES probability. The exact subset and broader at-or-before cohort preserve the owner's original targets.

[Source release](https://github.com/alvaromendizabal/sports-edge-lab/tree/main/tracks/nfl/current/research/v15-release-7178b26c80e7) · [Historical validation inputs](https://github.com/alvaromendizabal/sports-edge-lab/tree/main/tracks/nfl/current/research/v15-source-confidence-20261207) · [Gamebook and inverse totals](https://github.com/alvaromendizabal/sports-edge-lab/tree/main/tracks/nfl/current/research/v15-gamebook-profiles-20261207) · [Cross-sport register](https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v15/transfer-ledger.jsonl)
