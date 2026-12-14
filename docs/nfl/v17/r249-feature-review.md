## Features, prices and R250 weekly validation

Open [Features](https://nfl.janusforecast.com/#tab=latest&uview=features) to choose a market, model list and rank. [Top five](https://nfl.janusforecast.com/#tab=latest&uview=picks) shows the five eligible R249 models for each supported line. The [offline edition](Janus-NFL-V17.html) includes both views, the rankings and the six caucus tests.

### December 14 preview update

The latest observations came in at 1:36 p.m. Pacific. The 16 games have 99 supported questions. These include DraftKings and FanDuel on every game and three native Kalshi markets on Pittsburgh at Jacksonville. Exchange listings from a provider alone do not qualify as native questions. Each direct model can be inspected at ten deadlines. A shared quote can serve several previews. That does not establish that it was available at each earlier deadline.

Two DraftKings spreads moved. Jacksonville changed from −6 to −5.5 and Philadelphia from +10.5 to +11.5. The same five models kept their sides on both games. For Monday the elected spread delegates split 1–1. One totals delegate voted Over 37.5. Both votes had very low turnout. All 648 weekly locks, flex history, Circa and the 207 historical finals remain intact. The update adds zero signed forward grades.

[Monday prices](r251-monday.json) · [Monday ballots](r251-votes.json) · [Week 15 previews](r251-week15.json) · [Week 15 by deadline](r251-week15.csv.gz)

### Reading a feature summary

“Features used” lists the input groups associated with the selected model. The decision line describes its calibration or rule, including a reversal where applicable. A forecast can use team profiles derived from historical lines without taking a current weekly line as an input. The displayed market still supplies the threshold for the question. A market fallback means that the named model supplied no direct pick. Some older records provide only partial information. Missing information stays unverified.

The [input summaries](model-inputs.json) cover 313 named profiles plus 24 weekly R250 candidates. All 15 current preview profiles have verified group and decision records. The elected models require weekly market inputs in 798 of 800 spread seats and 799 of 800 total seats. Seats can remain silent when those data are missing. At one hour the [input audit](r248-form.md) found 192 of 207 games ready for all nine nonmarket groups, and 179 ready for all ten. The team matrix dates to November 24 Pacific. December 13 form and newer market quotes are shown separately.

The R249 score models use team results, some measures of opponent strength, and combinations of team profiles. Certain policies learn from past forecast errors. No dedicated weather, injury, coaching, play or drive efficiency, external ratings or direct common-opponent comparison is verified for these score models.

### Which results are comparable?

Within each row the competitors answered the same 207 questions. The smaller deadline sample excludes late prices or calculations. Across rows the lines and selection methods can differ. The published ranks used 2026 results in selection. The target of 75% requires at least 156 correct on 207 games.

| Original question | Published model | All 207 | By deadline | Market | Best of six new votes |
|---|---|---:|---:|---:|---|
| Kalshi spread, 1 hour | #1 Kernel ridge | 129 | 124/194 | 111 | Learned blend 113 |
| Kalshi spread, 45 minutes | #2 Same kernel ridge | 131 | 128/196 | 113 | Specialist 109 |
| Kalshi total, 5 minutes | #1 Reversed ridge | 135 | 130/198 | 104 | Contrarian 122 |
| DraftKings total, 15 minutes | #1 Reversed random forest | 138 | 133/198 | 107 | Contrarian 123 |

The [30 full original spread and total panels](r249-full-panels.csv) are a subset of the 101 fully graded panels across all markets and timing rules. Blank cells identify incomplete model records. Repeated lines and deadlines are correlated.

### Weekly training

The [R250 weekly report](r250-weekly.md) covers 656,000 verified annual fits. Compared with the previous weekly leaders, the spread score fell from 59.27% to 58.89% and the total rose from 59.55% to 60.78%. Those scores give equal weight to 2024 and 2025, the seasons used to select the models. No transfer candidate cleared its adjusted test. R249 remains the latest complete comparison on 207 finals.
