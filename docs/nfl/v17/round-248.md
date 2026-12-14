# NFL · R248 results across 207 finals

The published Kalshi models still lead these comparisons. On questions available by the deadline they got **124/194 spreads (63.92%)** at one hour and **130/198 totals (65.66%)** at five minutes. These models were selected with the benefit of season results. The tests below replay those games and add zero independently signed forward grades.

[Game desk](https://nfl.janusforecast.com/#tab=sunday) · [Compare ten cutoffs](https://nfl.janusforecast.com/r248-grid.html) · [Paired results](r248-207.md) · [Game and line ledger](r248-207.csv) · [Late questions](r248-207-gaps.csv)

## What the last six rounds changed

| Round | Best spread validation to date | Best total validation to date | Main test |
|---|---:|---:|---|
| R243 | 59.48% | 59.58% | Voting across eight families |
| R244 | 60.48% | 59.58% | Four combinations per feature subset |
| R245 | 60.48% | 60.95% | Twelve more combinations and weekly line exclusions |
| R246 | 60.48% | 61.74% | Grouped features and extreme scores |
| R247 | 60.48% | 61.74% | Estimating unavailable weekly lines |
| R248 | 60.48% | 61.74% | Using 48 similar earlier observations to estimate prices and dispersion |

We give equal weight to weekly validation results from 2024 and 2025 and keep 2026 outcomes out of this selection. R248's best spread model improved from R247's 58.89% to 60.27% (TensorFlow, 144/250 and 158/251). Its best total fell from 61.16% to 61.00% (Random Forest, 161/248 and 145/254). The previous validation leaders remain R244 for spreads (149/250 and 154/251) and R246 for totals (151/248 and 159/254).

The verified R248 catalog includes 131,200 groups over five annual origins, or 656,000 fits. Of the groups, 126,016 were new and 5,184 were reused. We also reviewed 352 blends and 9,364 supplemental groups across 102 methods. Some calculations reuse the same game. Only distinct matched games count toward the accuracy target.

[Validation](r248-comparison.md) · [Changes by method](r248-effect.md) · [Error review](r248-diagnosis.md) · [Score history and input timing](r248-form.md) · [Feature support](r248-support.md)

## How the caucus performed

| Kalshi replay | Published leader | R248 validation leader | Popular vote | Equal families | Validation weighted |
|---|---:|---:|---:|---:|---:|
| Spread at one hour, all finals | 129/207 | 94/207 | 104/207 | 104/207 | 104/207 |
| Total at five minutes, all finals | 135/207 | 93/207 | 96/207 | 95/207 | 95/207 |
| Spread by deadline | 124/194 | 89/194 | 98/194 | 98/194 | 97/194 |
| Total by deadline | 130/198 | 87/198 | 91/198 | 90/198 | 90/198 |

The broader replay includes 13 late spreads and nine late totals. On 207 games the published leaders needed 27 and 21 more correct calls respectively to reach 156/207. On the timely samples they needed 22 and 19 more. The original deadlines stay fixed even when an earlier price can be recovered later.

The caucus selects up to 100 distinct delegates per family in each market. Popular voting counts each delegate. Equal voting counts each family majority once. Weighted voting gives stronger validation records more influence while limiting each family's share. The 102 supplemental methods and blend variations compete separately. They do not each get their own family. The popular vote held at 104 spreads and gained five totals versus R247 on 207 questions. It still lost more disagreements with the published leader than it won.

On 179 games with all 800 voting, the caucus scored 89 spreads and 83 totals against the leaders' 115 and 121. In those 179 games it picked the home team to cover 107 times, but the home team covered only 79 times. It picked Over 130 times, but only 94 games went Over. Of the other 28 games, 13 had only 12 spread and one total vote. Fifteen had no vote. The full replay uses the fixed market control on a tie or an empty vote and reports direct votes separately. Upcoming games leave those votes open. Vote share measures agreement and cannot be interpreted as the chance of winning.

[Election rules](https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v17/nfl/caucus.md) · [Voting records](r248-caucus.md) · [Turnout](r248-turnout.csv) · [Input gaps](r248-input-gaps.csv) · [Deadline coverage](r248-grid-coverage.csv) · [Earlier Kalshi prices](r248-gap.md)

## Restored price coverage

The [separate reconstruction](r248-repriced.md) uses recovered pregame quotes with frozen R248 rules. It includes all 207 at both target cutoffs. The popular vote still scored 104 spreads and 96 totals. The original published picks cannot be moved to a different strike. Across 160 venue, market and cutoff combinations, 31 have all 207 grades with prices by the deadline. We show the missing rows for every other combination. The nearest pregame comparison has 40 complete combinations and includes later prices. The [coverage ledger](r248-repriced-coverage.csv) lists the exclusions. Price-only provider panels have no grades.

## Upcoming games

The December 14 price refresh through 11:53 AM Pacific covers Pittsburgh at Jacksonville and 15 games in the next week. The Monday archive keeps 364 of 500 original model slots on unchanged lines. The new ranking separates five direct picks from five full-ranking slots that may rely on a control. The Week 15 provider feed covers 177/180 pairs. San Francisco at Los Angeles Chargers lacks all three Kalshi provider pairs. Weekly locks, flex versions and Circa remain unchanged. These previews have no signed grades.

[Monday prices](pregame-prices.csv) · [Current models](r248-preview.csv) · [Week 15](r248-week15.md) · [Week 15 votes](r248-week15-votes.md) · [Later schedule](r248-remaining.md) · [Offline game desk](Janus-NFL-V17.html)
