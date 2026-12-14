# NFL 2026 • How much did waiting and voting change the picks?

**The original rankings stand.** On the first 194 Kalshi finals the archived first ranks scored 124 spreads at one hour and 128 totals at five minutes. The five-slot majority scored 128 and 132 on those same panels. No new rule beat that majority at either reference deadline. The five were selected with 2026 results visible. This study provides no independent grades.

## Five minutes before kickoff

| Kalshi replay | First rank | Market | Five-slot majority | Direct votes only | Direct after input checks | Refit after input checks |
|---|---:|---:|---:|---:|---:|---:|
| Spread, 194 games | 121 | 109 | 132 | 136 | 136 | 135 |
| Total, 194 games | 128 | 96 | 132 | 132 | 131 | 131 |

The provisional spread result of **136/194** came from a separate five-minute panel. Four calls changed in weeks 3, 6, 10 and 11. All four improved on the majority. The fixed market control decided three games with no direct votes. Against the market the vote alone got 60 right and the market alone got 33 right. Quotes were zero to 600 seconds earlier than the deadline. All 194 calculations were retrospective.

The descriptive Wilson interval spans 63.32% to 76.10%. Four gains and zero losses give a two-sided paired p of .125. Within-week label shuffling with selection held fixed gives an exact one-sided p of .054 for that gain. The 2,000-draw estimate in the CSV is .050. No improvement survived Holm correction across 2,545 tests. Reusing the R240 refit changed 16 direct-vote decisions and scored 134 before the stricter input check. A separate family deletion tied 136 but fell to 124 on refit. These results do not establish a 70% forecast rate.

The twelve newer Sunday finals were kept separate. Only three had all five graded spread calls calculated by five minutes. The majority and the tied family deletion both scored 1/3 there, giving 133/197 and 137/197 respectively. Those records lack a complete direct versus fallback flag, so the direct-only score stays at 194 games.

## What changed with the clock?

| Native panel | Paired by deadline | Closest pairs | Later among closest | Same contract, graded | Majority by deadline → closest |
|---|---:|---:|---:|---:|---:|
| Spread, five days | 182 | 194 | 17 | 181 | 111 → 111 |
| Total, five days | 182 | 194 | 17 | 182 | 118 → 119 |
| Spread, one hour | 194 | 194 | 78 | 191 | 126 → 126 |
| Total, one hour | 194 | 194 | 71 | 193 | 125 → 120 |

Five-day winner pairs numbered 17 by deadline and 194 closest. One-hour winner pairs numbered 180 and 194. Closest uses one pregame observation and prefers earlier on ties. Positive offsets receive no deadline credit. Five-day spread and total gaps were all later-only.

Between one hour and five minutes only 71 spread and 68 total contracts stayed identical. Spread majorities moved from 54 to 47 correct and totals from 43 to 46. Rosters also changed. Holding only common spread identities with direct votes at both times left 61 games and 45 correct at either time. No identity overlapped on those total panels. A timing advantage cannot be isolated there.

## Audit scope and definitions

The archived December 12 price snapshot covers 285 fixtures, 34,200 primary questions plus 2,850 opposing-team YES supplements on each basis. We verified schedule revisions, deadlines, offer seals, earlier and later neighbors, native settlement or sportsbook grade, all five role identities and their counts. The by-deadline archive had 22,116 pairs, 18,676 graded final rows, 6,412 missing final pairs and 132 nonbinary or unresolved grades. Closest had 22,710 pairs and 19,266 grades. Of 19,400 closest final pairs, 6,622 arrived late. Rows reuse games. No Polymarket US settlement was verified.

The 224,130 role calls reuse archived predictions at their original prices. The majority includes every original fallback. Four- and five-vote rules use the control when short. Direct-only removes fallback votes. A tied or empty final vote uses the control. Equal-family assigns one vote per family and skips internal ties. Omission numbers are local to the panel. The 545 deletions remove a model family including its settings, calibrations and reversals. They do not represent the larger delegate caucus.

The input sensitivity checks archived levels, availability flags and publication clocks for the NFL215 roles. A missing check leaves the strict score blank for mixed runtimes. At five minutes, one spread and five total direct calls failed the input check. Other columns preserve the original ballot. Quote timing alone cannot establish an on-time issue. No lock, Circa vote, model rank or forward record changed.

[Five ranks and coverage](quorum-panels.csv) · [Matched tests](quorum-tests.csv) · [Timing and common identities](quorum-timing.csv) · [Input and refit checks](quorum-inputs.csv)

Each paired test compares the named rule with the majority. Intervals use 2,000 week resamples. Shuffle p values permute home-cover or over outcomes within week on native spreads and totals. Neither reruns season selection. The timing table separates 130 basis comparisons from 1,170 horizon comparisons. Empty cells denote unavailable evidence. Registration SHA-256 is `54a093570bb379ded3c4eb8ea6c3ea4c72b529f2389203f4a37584474099f7d6`.
