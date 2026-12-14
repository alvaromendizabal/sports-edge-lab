# Janus Forecast · NFL 2026 · V17
<!-- STORIES START -->
## Stories

[Read Stories](https://nfl.janusforecast.com/#tab=stories) · [Publishing guide](../../../tools/nfl/stories/PUBLISHING.md) · [Catalog](stories/catalog.json)

4 stories, 4 editions and 27 graphics. This editorial edition was prepared on 2026-12-14. It made no changes to forecasts or grades. The original edition dates and market observations are separate from publication. Use Offline in the live header to download the full single-file collection with the original PNGs. The static companion includes compact copies for local reading.

<!-- STORIES END -->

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

## R249 results and methods

# NFL R249 · The same 207 games, six new votes

The published leaders got **129/207 spreads (62.32%)** at one hour and **135/207 totals (65.22%)** at five minutes in the original Kalshi replay. That leaves 27 and 21 more correct calls to reach 156/207, the first whole count at or above 75%. On the original questions available by the deadline their records were **124/194** and **130/198**. Thirteen spread and nine total questions missed the requested deadline.

The published models were selected using 2026 results. We selected R249’s representatives on 2024 and 2025 weekly validation. The six new vote designs include ideas prompted by R248 errors on these same games. This is an exploratory comparison. No new signed grade qualified. The original weekly selections, flex versions and Circa keep their own records.

[Game desk](https://nfl.janusforecast.com/) · [Offline edition](Janus-NFL-V17.html) · [Six votes](r249-six.md) · [Prior review](round-248.md)

## Original lines

**Spreads.** Learned ranked first among the six with 113/207. When Learned and the published pick disagreed, the vote was right 41 times and the published pick 57 times. The 95% interval for the accuracy difference from a weekly bootstrap spans -13.79 to -1.51 percentage points. The learned blend tied the top weekly validation representative. The two split 18 disagreements evenly.

**Totals.** Contrarian ranked first among the six with 122/207. When Contrarian and the published pick disagreed, the vote was right 27 times and the published pick 40 times. The 95% interval for the accuracy difference from a weekly bootstrap spans -11.82 to -0.98 percentage points. The contrarian rule changed 104 popular picks, gaining 66 correct calls and losing 38. Its net gain of 28 over popular voting did not survive adjustment for 156 reported contrasts. The 90% threshold came from inspecting the previous replay.

The first five individual rows follow weekly validation order within R249. The first name is the spread model and the second the total model when they differ. Each full score uses the named control on an empty or tied vote and on an unavailable representative. Direct counts omit those substitutions. The public record does not establish the original model’s fallback status on all 13 added games.

| Method | Spread | Direct spread | Total | Direct total |
|---|---:|---:|---:|---:|
| Published leader | 129/207 (62.32%) | 116/180 | 135/207 (65.22%) | 122/180 |
| Market benchmark | 111/207 (53.62%) | — | 104/207 (50.24%) | — |
| R248 popular vote | 104/207 (50.24%) | 95/192 | 96/207 (46.38%) | 89/192 |
| Rank 1 · TensorFlow / RandomForest | 113/207 (54.59%) | 100/179 | 90/207 (43.48%) | 76/179 |
| Rank 2 · PyTorch / XGBoost | 97/207 (46.86%) | 84/179 | 95/207 (45.89%) | 81/179 |
| Rank 3 · LightGBM / TensorFlow | 107/207 (51.69%) | 94/179 | 92/207 (44.44%) | 78/179 |
| Rank 4 · RandomForest / PyTorch | 97/207 (46.86%) | 84/179 | 95/207 (45.89%) | 81/179 |
| Rank 5 · ExtraTrees | 107/207 (51.69%) | 94/179 | 94/207 (45.41%) | 80/179 |
| Popular vote | 103/207 (49.76%) | 93/189 | 94/207 (45.41%) | 87/192 |
| Equal families | 102/207 (49.28%) | 90/186 | 94/207 (45.41%) | 86/191 |
| Validation points | 102/207 (49.28%) | 93/190 | 93/207 (44.93%) | 86/192 |
| Elite | 102/207 (49.28%) | 89/179 | 93/207 (44.93%) | 79/179 |
| Diversity | 110/207 (53.14%) | 97/179 | 92/207 (44.44%) | 78/179 |
| Dynamic | 107/207 (51.69%) | 94/179 | 93/207 (44.93%) | 79/179 |
| Specialist | 109/207 (52.66%) | 96/179 | 96/207 (46.38%) | 82/179 |
| Contrarian | 103/207 (49.76%) | 93/189 | 122/207 (58.94%) | 115/192 |
| Learned | 113/207 (54.59%) | 100/179 | 92/207 (44.44%) | 78/179 |

The final six entries use stronger individual records, different historical error patterns, annual updates, side-specific expertise, reversal of extreme consensus or a learned combination. The [paired test results](r249-six-paired.csv) compare them on identical questions including disagreement counts, week-level uncertainty and adjustments for multiple comparisons. We retain negative results. A high vote share alone cannot qualify a probability or a new default.

[Family participation](r249-caucus.md) · [Game decisions](r249-six-games.csv) · [Original 194 and next 13](r249-six-first.csv) · [Weekly validation order](r249-validation.csv) · [Rankings](r249-original-rank.csv.gz) · [All original games](r249-original.csv.gz)

## Price and timing checks

The original by-deadline column requires an eligible archived question. The recovered column uses a separate reconstruction with an observation by the deadline. Repricing can change the line or eligible forecasts. The original published leader stays on its own line. Neither view proves that R249 issued a pick before kickoff.

| Method | Spread by deadline | Spread recovered | Total by deadline | Total recovered |
|---|---:|---:|---:|---:|
| Market benchmark | 106/194 (54.64%) | 110/207 (53.14%) | 98/198 (49.49%) | 104/207 (50.24%) |
| Popular vote | 97/194 (50.00%) | 103/207 (49.76%) | 89/198 (44.95%) | 94/207 (45.41%) |
| Elite | 97/194 (50.00%) | 101/207 (48.79%) | 87/198 (43.94%) | 93/207 (44.93%) |
| Diversity | 105/194 (54.12%) | 109/207 (52.66%) | 86/198 (43.43%) | 92/207 (44.44%) |
| Dynamic | 102/194 (52.58%) | 106/207 (51.21%) | 87/198 (43.94%) | 93/207 (44.93%) |
| Specialist | 104/194 (53.61%) | 108/207 (52.17%) | 90/198 (45.45%) | 96/207 (46.38%) |
| Contrarian | 97/194 (50.00%) | 103/207 (49.76%) | 117/198 (59.09%) | 122/207 (58.94%) |
| Learned | 108/194 (55.67%) | 112/207 (54.11%) | 86/198 (43.43%) | 92/207 (44.44%) |

All four venues and ten cutoffs retain each of the 207 finals, including gaps. In the recovered comparison, 31 of 160 deadline panels had a grade on every game. Across panels 19,879 rows had a grade and 13,241 did not. These are repeated market questions on the same fixtures. We never pool them into a single accuracy rate. The nearest pregame view can include late observations.

[Original coverage](r249-original-coverage.csv) · [Recovered coverage](r249-repriced-coverage.csv) · [Recovered rankings](r249-repriced-rank.csv.gz) · [Recovered games](r249-repriced.csv.gz) · [Forward availability](r249-remaining.md)

## Upcoming games

The [Week 15 vote audit](r249-week15-votes.md) covered 90 questions at DraftKings and FanDuel. Only two spread delegates and one total delegate per question had eligible inputs. Eight spread votes tied. Those gaps stay open. The [switchable previews](r249-week15.json) use individual models with their own eligibility checks. A timestamped preview earns no signed credit by the passage of time.

## What the refit changed

R249 estimated line levels and dispersion using randomized regression trees on earlier games. Estimated prices contribute model features. Only eligible observed lines can supply settlement questions. Across eight primary families we completed all 131,200 new groups, including 256 shuffled controls excluded from selection. Each group ran five annual fits, for 656,000 fits. Each family tested 1,023 nonempty feature combinations at 16 settings, then eight decision rules.

We also examined 352 blends and 9,364 groups from 102 supplemental methods, of which 157 groups reused verified results. The supplemental study counted 412,269 new requests plus 11,587 restored requests. A fitted model can serve multiple requests. The additional methods and blends have no separate voting seats.

| Weekly market and round | 2024 | 2025 | Equal-year accuracy |
|---|---:|---:|---:|
| Spread · R244 record | 149/250 | 154/251 | 60.48% |
| Spread · R248 TensorFlow | 144/250 | 158/251 | 60.27% |
| Spread · R249 TensorFlow | 136/250 | 161/251 | 59.27% |
| Total · R246 record | 151/248 | 159/254 | 61.74% |
| Total · R248 Random Forest | 161/248 | 145/254 | 61.00% |
| Total · R249 Random Forest | 146/248 | 153/254 | 59.55% |

Both R249 leaders improved in 2025 but lost more in 2024. The [year-by-year audit](r249-weekly-change.csv) shows every paired win and loss against R248, with exact two-sided paired tests and Holm corrections for 108 reported contrasts. These descriptive comparisons reuse model-selection seasons. They do not adjust for the larger training search or dependence within weeks.

We compared each feature group against an otherwise identical model without that group. Opponent estimates gave the largest average spread change (+0.144 percentage points). Scoring features led for totals (+0.169), while adding weekly market features reduced total accuracy by 0.203 points on average. The 15,697,920 comparisons share observations, so these changes need confirmation on independent games.

[All eight families](r249-weekly.csv) · [Feature comparisons](r249-ablations.csv) · [V17 controls](https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v17/nfl/owner.md)

## What carries over from the other projects

The [shared catalog](https://github.com/alvaromendizabal/sports-edge-lab/blob/9c3b0ac364b0fca7c699ab54180f7c283f113b32/protocols/v17/contracts/exchange.csv) and the five project reports informed two NFL tests. NBA’s [calibration study](https://github.com/alvaromendizabal/sports-edge-lab/blob/9c3b0ac364b0fca7c699ab54180f7c283f113b32/docs/nba/v17/status.json) motivates one-hour spread calibration. The [college men’s transfer review](https://github.com/alvaromendizabal/sports-edge-lab/blob/9c3b0ac364b0fca7c699ab54180f7c283f113b32/docs/ncaa/v15/research/2026-12-08-reviewed-225-transfer/README.md) found only five direct probability decisions and motivates a separate five-minute NFL residual test. The planned R250 weekly screens refit on NFL history. Both venue-specific comparisons still need their own timing evidence.

The [FBS cold-start review](https://github.com/alvaromendizabal/sports-edge-lab/blob/9c3b0ac364b0fca7c699ab54180f7c283f113b32/docs/fbs/v17/status/v194-recovery-20261212.json) restored 257 of 1,853 cases without a positive multiplicity-adjusted result. The [college women’s edition](https://github.com/alvaromendizabal/sports-edge-lab/blob/9c3b0ac364b0fca7c699ab54180f7c283f113b32/docs/ncaaw/v17/edition.json) also illustrates why a season count and the number of supported market questions must appear separately. For future receiving projects, check whether each vote changes decisions on the same rows and report losses as well as wins. No cross-sport fit or outcome entered the NFL election.

[Exchange index](exchange/index.csv) · [Deferred native tests](exchange/r249/events.csv)

## Previous review · R248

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

## Previous review · R247

# NFL · R247 and 207 completed games

On matched Kalshi questions, published season leaders scored **124 of 194 spreads (63.92%)** at one hour and **130 of 198 totals (65.66%)** at five minutes. The gaps to 75% on those fixed samples are 22 and 19 correct calls. The season results helped identify these leaders. This replay adds zero independently signed forward grades.

## What changed

| Round | Best spread validation to date | Best total validation to date | Main test |
|---|---:|---:|---|
| R243 | 59.48% | 59.58% | Voting across eight families |
| R244 | 60.48% | 59.58% | First four feature combinations per subset |
| R245 | 60.48% | 60.95% | Twelve more combinations and weekly line exclusions |
| R246 | 60.48% | 61.74% | Grouped features and extreme scores |
| R247 | 60.48% | 61.74% | Estimating unavailable weekly lines from earlier inputs |

R247 finished 131,200 training groups covering 656,000 annual fits, including shuffled controls. It finished 9,364 supplemental groups across 102 methods, 423,856 requests and 352 blends. Neither market improved its best equally weighted 2024 and 2025 result. We retained the R244 spread result of 149/250 and 154/251 and the R246 total result of 151/248 and 159/254. The 2026 outcomes were held out of that selection.

[Validation and matched results](r247-comparison.md) · [Changes by method](r247-effect.md) · [Error review](r247-diagnosis.md) · [Input dates](r246-feature-age.md) · [Support](r247-support.md)

## Why the votes differ

The [caucus](https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v17/nfl/caucus.md) elects up to 100 distinct representatives per family using earlier weekly validation. Popular voting counts delegates, equal voting counts families, and weighted voting uses validation performance. Many delegates share inputs. A large majority can make the same error. The published season leaders were chosen by a different criterion and on a different sample.

All 800 seats voted on 179 games in each market. Even there, the popular vote got 90 spreads and 77 totals right, against 115 and 121 for the published leaders. Thirteen games had partial participation and 15 had none. In the all-finals replay the popular vote scored 104/207 spreads and 91/207 totals. That includes the market fallback in the absence of a decision. The published leaders won disagreements 54 to 29 and 85 to 41. We kept the votes available for comparison without promoting them.

[Explore all 207 games](r247-207.md) · [Ballots](r247-caucus.md) · [All lines and picks](r247-207.csv) · [Timing exceptions](r247-207-gaps.csv) · [Provider coverage](r247-provider.md)

## Prices and previews

The full replay includes 13 spread questions with late quotes and calculations and nine totals with late calculations. The on-time comparison excludes these. Historical recovery cannot turn a newly calculated pick into a signed pregame decision. Weekly locks and Circa stayed fixed.

For Monday, 414 of 500 original slots have a call. Of those, 287 are early previews and 127 are after their requested cutoff. FanDuel moved Jacksonville from −6.5 to −5.5. The original slate has no call on the changed question. The new model comparisons and [Week 15](r247-week15.md) are unsigned. [Week 15 turnout](r247-week15-votes.md) shows when a unanimous count comes from very few eligible voters. The latest price clock does not refresh a model's underlying football features.

## Recovery checks

We recovered [exchange quotes](r247-native.md) for the 13 new one-hour spreads and 13 five-minute totals. Three spreads would have used a different strike under the selection rule. [Repricing those games](r247-reprice.md) changed individual vote counts but none of the three caucus decisions. The original records stay intact.

In the [weekly input test](r247-conditional.md), historical sportsbook inputs let all 800 delegates vote on 192 games instead of 179. The popular vote reached 106/207 spreads with DraftKings and 105/207 with FanDuel. It reached 93/207 totals with either. Requiring inputs under 24 hours old erased the one net improvement on the original on-time totals. These tests are exploratory.

R248 launched on December 14. It tests estimates from 48 similar earlier observations, alternative feature combinations and removals, and models that can run without current weekly prices. The records here include completed rounds through R247 only.

## Previous review · R246

## Week 14 and Week 15 · R246 results

[Open the game center](https://nfl.janusforecast.com/#tab=sunday) · [Matched tests](r246-comparison.md) · [Ballots](r246-caucus.md) · [Week 15](r246-week15.md) · [Offline edition](Janus-NFL-V17.html)

**The published 2026 Kalshi replays held at 124/194 on spreads and 130/198 on totals.** R246 improved earlier weekly totals validation. We kept the published leaders after checking all new methods against the same lines. These records include season selection. There are zero independently signed grades.

| Question | By deadline | Market control | First count at 75% | Gap | All 207 finals including late calls |
| --- | --- | --- | --- | --- | --- |
| Spread one hour before kickoff | 124/194 · 63.92% | 106/194 | 146/194 | 22 | 129/207 |
| Total five minutes before kickoff | 130/198 · 65.66% | 98/198 | 149/198 | 19 | 135/207 |

The gap counts decisions that would have to change on that fixed set. On the original 194 total questions, the record is 128/194. Four additional timely decisions added two wins. The 648 locked election records and the separate Circa five remain intact.

### What changed between rounds

| Round | What we tested | Best weekly spread validation to date | Best weekly total validation to date |
| --- | --- | --- | --- |
| [R243](round-243.md) | A diverse vote with up to 100 models per family | 59.48% | 59.58% |
| [R244](r244-challenge.md) | The first four configurations per feature subset | 60.48% | 59.58% |
| [R245](round-245.md) | The other twelve configurations and models that can work without a weekly line | 60.48% | 60.95% |
| [R246](r246-validation.csv) | A new way to combine correlated inputs and limit the influence of extreme scores | 60.48% | 61.74% |

Selection weighted 2024 and 2025 equally, with 2026 outcomes hidden. The spread leader from R244 scored 149/250 and 154/251. The new totals leader scored 151/248 and 159/254, two more correct in each season than its predecessor. The paired totals comparison was 101 wins against 97 losses on disagreements. This small difference is uncertain. [Paired validation](r246-validation-pairs.csv)

R246 ran 656,000 annual fits across eight model families, including shuffled checks. Each family tested all 1,023 nonempty subsets of ten feature groups. The analysis checked 352 matched blends and 15,697,920 comparisons that added or removed a group while holding the other choices fixed. Multiple tests of the same fixture draw on the same outcome. [Feature results](r246-effect.md) · [Coverage](r246-coverage.csv)

The [error review](r246-diagnosis.md) found a tendency to favor home teams and Overs. Where it could calculate directly, the R246 spread leader chose home 120 times in 179 games and 79 home teams covered. Its totals counterpart chose Over 112 times and 94 games went Over. These are diagnostics on selected games. A new method must improve on a fresh comparison before promotion. R247 tests price estimates learned from earlier seasons and a broader classifier and regression search. It launched at 10:00 a.m. Pacific on December 14. No R247 result is included here.

### Monday night · Pittsburgh at Jacksonville

The updated Kalshi observation at 9:58 a.m. Pacific left Jacksonville −6.5 and 37.5 unchanged. The [Monday ledger](pregame-prices.csv) contains 464 calls across 500 original positions. There are 35 DraftKings line mismatches and one Kalshi abstention. Eight provider price pairs changed. No call switched at the same line. Only 322 positions are early previews. The remaining 142 were calculated after their target time. No new call qualifies as a signed issue.

The first direct spread model takes Pittsburgh +6.5 and the other four take Jacksonville −6.5. All five take Over 37.5. The original five show Under. Only 12 of 800 spread delegates and two of 800 total delegates could vote. The R246 caucus remains exploratory. [Direct calls](r246-direct.json) · [Vote coverage](r246-vote-coverage.csv) · [Agreement study](r246-support.md)

The latest weekly model snapshot dates to November 24 Pacific. Each team played twice afterward. [Current form](r246-current-form.md) includes those games separately through December 13. A fresh price does not update the underlying form. [Input clock review](r246-feature-age.md) · [Original pick review](r246-input-check.csv)

### The next 15 games

The four-source review found 177 of 180 Week 15 price pairs in the next seven days. San Francisco at Los Angeles Chargers lacks three Kalshi pairs. The two sportsbooks provide 90 questions and 450 direct selections. Ten views of one early quote still count as a single observation. Exchange pairs without verified native identity remain price-only. All ten cutoffs are selectable. [Deadline ledger](r246-week15.csv.gz)

## Previous review · R245

## Week 14 · R245 direct picks and caucus

[Open the NFL dashboard](https://nfl.janusforecast.com/#tab=sunday) · [Compare all models](r245-comparison.md) · [Inspect the vote](r245-caucus.md) · [Review input gaps](r245-input-check.md) · [Download the offline edition](Janus-NFL-V17.html)

**The published 2026 Kalshi records held at 124/194 spreads and 130/198 totals.** Neither the new representatives nor the caucus beat those leaders on matched questions. The 2024–25 validation leader improved on totals by 1.36 percentage points. Spread validation held steady.

| Market | Published replay | Needed for 75% on those games | Validation 2024 | Validation 2025 | Equal-year mean |
| --- | --- | --- | --- | --- | --- |
| Spread · one hour | 124/194 · 63.92% | 146/194 · 22 more | 149/250 | 154/251 | 60.48% |
| Total · five minutes | 130/198 · 65.66% | 149/198 · 19 more | 149/248 | 157/254 | 60.95% |

Published replay ranks used 2026 outcomes. Earlier validation ranks used only 2024 and 2025 on the weekly lines. The same two seasons selected those leaders, so their scores may overstate future performance. Neither market reached 66.9%, 70% or 75% on these comparisons. No signed forward result qualified.

### Pittsburgh at Jacksonville · Monday preview

The Kalshi screen was checked Sunday at 10:58 p.m. Pacific. Direct models use the November 24 weekly snapshot and the quoted strike. All five direct models favor Jacksonville, Jacksonville −6.5 and Over 37.5. These unsigned previews have limited support. The weekly market block was missing for this game.

| Kalshi | Original five | R245 direct picks | Family vote | Eligible delegates |
| --- | --- | --- | --- | --- |
| Spread | Jacksonville −6.5 | Jacksonville −6.5 | 4–0 | 37/800 |
| Total | Under 37.5 | Over 37.5 | 5–0 | 33/800 |
| Winner | Jacksonville | Jacksonville | 4–0 | 41/800 |

Use **Direct picks** to compare the five best validation families that exclude weekly market inputs. **Full rankings** shows the unrestricted leaders, all on market fallback for Monday. The original five remain in the game desk. Two of those five spread models and none of the five total models avoided the missing weekly price inputs. The [sensitivity check](r245-market-sensitivity.md) found that substituting the market control on affected historical questions would reduce each published record by one correct call. This diagnostic leaves original picks, all 648 weekly lock rows and the separate Circa entry intact.

The [price ledger](pregame-prices.csv) has 464 of 500 original positions, including 322 early previews and 142 later observations. There are 35 missing DraftKings positions and one Kalshi abstention. Three of 12 provider price pairs changed. No lines or comparable picks changed. Polymarket US lacks the native evidence needed for a matched replay. Later pregame observations remain separate from by-deadline results.

### Search and coverage

R245 completed 492,000 new annual fits. Combined with R244, the eight families covered 130,944 ordinary configurations and 256 shuffled controls over five annual origins. Each family tested 1,023 feature subsets, four estimator settings, both target designs and both recency weights. Eight policies were evaluated per market. Earlier folds supplied calibration. The [roster](r245-seats.csv) has 100 distinct representatives per family and market. Family members had to differ on at least 5% of their validation calls.

The study evaluated 12,000 matched model comparisons and 1,200 vote comparisons. Of 1,200 comparisons with the previous vote, 465 improved, 413 tied and 322 declined. None of those gains survived correction for multiple testing. Repeated comparisons share games and do not create new independent results.

[All current previews](r245-preview.csv) · [Coverage by deadline](r245-coverage.csv) · [Weekly availability](r245-input-clocks.md) · [Validation counts](r245-validation.csv) · [Ballot coverage](r245-ballot-coverage.csv) · [Week 14 cards](r245-card-votes.csv) · [Previous election](round-243.md)

## Previous review · R243

## Week 14 · R243 caucus and R244 spread results

[Open the game center](https://nfl.janusforecast.com/#tab=sunday) · [Compare models](r243-comparison.md) · [Review the caucus](r243-caucus.md) · [Check prices](pregame-prices.csv) · [Download the offline edition](Janus-NFL-V17.html)

Both validation leaders improved. Each season has half the weight. The 2026 columns compare calls on identical, on-time Kalshi questions through 207 finals. They include market fallbacks where inputs were missing. The published leaders are season-selected replays. The new selections used 2024 and 2025 outcomes only. Neither market reached 66.9% or 70% on these featured comparisons.

| Market | Prior validation | New validation | Change | Prior leader in 2026 | New leader in 2026 | Published in 2026 | Equal | Weighted | Popular |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Spread · 1 hour | RandomForest 58.49% | PyTorch 59.48% | +0.99 pp | 98/194 | 98/194 | 124/194 | 106/194 | 105/194 | 107/194 |
| Total · 5 minutes | PyTorch 59.13% | RandomForest 59.58% | +0.45 pp | 94/198 | 87/198 | 130/198 | 87/198 | 86/198 | 90/198 |

The first 194 games and the expanded on-time comparisons differ. The published spread replay remains 124/194. Totals moved from 128/194 to 130/198 as four more games qualified. Neither record includes independent forward grades. Later calculations and observations appear in a separate view. The 648 earlier weekly records and Circa sheet stay fixed.

### R244 · Latest spread result

The next 164,000 annual fits improved spread validation to **60.48%**. XGBoost scored 149/250 in 2024 and 154/251 in 2025. It did not displace the published model on any of 120 matched historical comparisons. The best total remained **59.58%**, with 152/248 in 2024 and 147/254 in 2025. R244 covered four of 16 configurations per feature subset. The [spread review](r244-challenge.md) stays separate from the R243 vote. The new spread model lacks the weekly inputs for a direct Pittsburgh–Jacksonville call.

### Pittsburgh at Jacksonville · Monday previews

| Kalshi | First by validation | Equal families | Weighted points | Popular vote | Eligible delegates |
| --- | --- | --- | --- | --- | ---: |
| Spread · 1 hour | PIT +6.5 (market fallback) | JAX -6.5 (6–1) | JAX -6.5 (7,519–1,259) | JAX -6.5 (34–22) | 56/800 |
| Total · 5 minutes | Over 37.5 (market fallback) | Over 37.5 (6–0) | Over 37.5 (7,579–0) | Over 37.5 (34–0) | 34/800 |
| Winner · 5 minutes | JAX (market fallback) | JAX (3–0) | JAX (3,728–0) | JAX (31–0) | 31/800 |

The published Kalshi top five favor Jacksonville −6.5 and Under 37.5. The R243 vote favors Jacksonville −6.5 and Over 37.5. All five R243 validation representatives fell back to the market because their weekly inputs were incomplete. Only 56 of 800 spread delegates and 34 of 800 total delegates could vote. The counts measure support for a side. Model agreement does not estimate the chance of winning. These are unsigned previews. The Kalshi quote was checked at 9:42 p.m. Pacific on December 13. Updating prices leaves the dates of the weekly model inputs unchanged. The [ranked forecast log](r243-preview.csv) identifies stale or missing inputs and market fallbacks. The earlier five ranked picks remain accessible for comparison.

### Coverage

R243 completed 600,760 annual fits in 120,152 batches with no failed batches. The combined search with Q241 and Q242 covered all 130,944 ordinary settings across eight families. It used all 1,023 nonempty combinations of ten feature groups for each family, four estimator settings, two target styles and two recency choices. The 48 additional control batches were excluded from voting. This covers the specified grid. Further model families and feature designs remain open.

Inspect five representatives and all three voting methods across ten cutoffs on Kalshi, DraftKings and FanDuel. The earlier Monday coverage is 464 of 500 positions, with 322 on time, 142 late, 35 missing DraftKings positions and one confidence abstention. Polymarket US has a current price check only. The new model comparison requires matched historical data.

[Validation counts](r243-validation.csv) · [Matched results](r243-paired.csv) · [Voting records](r243-caucus.csv) · [Caucus versus Q242](r243-versus-q242.csv) · [Week 14 comparison cards](r243-card-votes.csv) · [Delegate roster](r243-seats.csv)

## Previous review at 9:33 PM Pacific

## Week 14 · Sunday night update

[Open the dashboard](https://nfl.janusforecast.com/#tab=sunday) · [Saved prices](pregame-prices.csv) · [Buffalo at Green Bay](sunday-final.md) · [New validation](suite242-validation.csv) · [Forecast history](q242-paired.md) · [Caucus comparison](caucus242.md) · [New delegates](q242-caucus.md)

The first-ranked Kalshi replays remain **124 of 194 spreads at one hour** and **128 of 194 totals at five minutes**. All 1,200 comparisons kept the existing first rank. The new family representatives supplied 420 more direct calls. The studies use historical games and establish no independent improvement. Weekly elections and Circa remain frozen.

The dashboard now includes Buffalo 40, Green Bay 37. All five featured spread models missed. All five totals models were correct. The spread was calculated after its one-hour cutoff. The switch from Green Bay to Buffalo in the family vote happened after kickoff. The [saved ledger](sunday-final.csv) keeps both ballot versions. The expanded game replay and the earlier 194- and 206-game studies have different populations.

Monday’s Kalshi picks at the featured cutoffs are Jacksonville −6.5, Under 37.5 and Jacksonville to win. The family vote picked Over. DraftKings moved to Jacksonville −6. The [smaller comparison](q242-preview.csv) changes sides across the half point. Three of eight families had usable total inputs. The newest model inputs in this test date to November 25. All Monday calls are unsigned previews. See [previous prices](monday-2020.csv) for the earlier line.

The two nonlinear sweeps now cover all 1,023 combinations at least once, with 10,824 of 130,944 settings completed before controls. The remaining settings are staged. The [design](q242-methods.md) explains the earlier-only fitting windows, exclusions and calibration. No 2026 outcome entered the selection. We did not promote a model or modify a prior pick on the strength of these results.

## What the updated replay covers

On 207 finals, the fixed Kalshi spread leader had **129/207 (62.32%)** at one hour and the fixed totals leader had **135/207 (65.22%)** at five minutes. Both include late observations. Of 13 new games, zero spreads and four totals met the featured deadline. The result of the game does not establish the time a model call was available.

The separate [price audit](q242-coverage.csv) covers 45,600 potential questions across 285 schedule entries, two markets, four venues, ten cutoffs and two timing rules. It finds 13,622 pairs by the deadline and 13,660 closest pregame pairs, including 3,749 later quotes. Some pairings are still pending or refunded. The missing 18,318 include unsupported Polymarket US history, future games and unassigned times. The audit uses the dated price archive. Monday’s live sheet is separate.

The new caucus filled 100 seats per family and market from 43,296 candidate rules per market. It excluded close duplicates within each family. It beat the original first rank in zero of 360 matched trials. Missing data still affects turnout. Only one delegate qualified for Cincinnati on the FOX card.

[All 207 matched rankings](matched-207.csv) · [Cohorts and tests](matched-207.json) · [Night game comparisons](q242-extension.md) · [Earlier 206-game rankings](matched-ranks.csv)

We checked all 100 five-model rankings twice. The deadline comparison covers 18,836 matched game questions, and the inclusive one covers 19,756. Including late previews changes which model ranks first in 40 panels. None of the 800 paired tests showed a difference after adjustment for multiple comparisons.

## Previous review at 8:20 PM Pacific

## December 13 · Model suite and corrected Week 14 ballots

[Week 14](https://nfl.janusforecast.com/#tab=sunday) · [Game desk](https://nfl.janusforecast.com/#tab=desk) · [Top five](https://nfl.janusforecast.com/#tab=records) · [Coverage](season-census.md) · [Offline edition](https://nfl.janusforecast.com/Janus-NFL-V17.html)

### What changed on the five-pick cards?

Janus’s five ranked spreads finished **3–2** and J-Mac’s five sides finished **2–3**. The earlier comparison admitted 365 delegates per covered game that lacked weekly market inputs. After checking the values and presence flags, 287 qualified. On Indianapolis at Philadelphia, 150 delegates picked the Colts and 137 picked the Eagles. Philadelphia won the family vote 7–6 with one tie and led in validation points. The Colts covered.

The [corrected replay](week14-cards.md) went 3–2 by popular vote and 2–3 under both equal-family and validation weighting. All three went 1–3 on the four comparable FOX games. None qualified for Cincinnati. These corrections preserve the original card grades, 648 earlier weekly elections and the independent Circa ledger. The earlier [cards](week14-cards-v240.csv) and [ballots](week14-ballots-v240.csv) remain available for comparison.

### Eight model families

The [nonlinear qualification](q241-methods.md) completed all 2,824 planned checkpoints with no failures. Eight families each tested 22 of 1,023 feature subsets. The sweep completed 14,080 ordinary annual fits, 40 shuffled controls and 48 ensemble comparisons. The [validation table](suite-validation.csv) gives both annual counts and their equally weighted average. The separate [family audit](family-coverage.md) lists the older full searches and remaining work.

The new [matched replay](q241-paired.md) includes [960 comparisons](q241-paired.csv) across all ten cutoffs, three venues and two timing rules. None beat the corresponding published leader. Of 184,440 historical decisions, 154,224 had direct predictions and 30,216 required the market control. These are repeated questions about the same games.

### Ten deadlines

The [matched replay](quorum-methods.md) tested 74,100 game, market, venue and timing combinations before filtering, including closest and by-deadline observations. The earlier five-model majority held at 128/194 spreads at one hour and 132/194 totals at five minutes. On a separate five-minute spread panel the direct vote scored 136/194, or 135/194 after refitting and checking inputs. On five-minute totals the stricter direct rule scored 131/194. All 194 decisions were calculated retrospectively. No gain survived correction for all 2,545 comparisons. No independent threshold is claimed.

### Monday night

At 8:18–8:19 PM Pacific we checked Pittsburgh at Jacksonville. The 8:20 PM preview has all 100 leaders and 499 of 500 slots. One provider price changed from the [8 PM archive](monday-2000.csv). Polymarket US moved Jacksonville −6.5 from 2.06 to 2.04. No main line or supported pick changed. At the featured cutoffs all five models chose Jacksonville, Jacksonville −6.5 and Under 37.5. The earlier family vote chose Over 37.5. Of the supported slots, 350 are early and 149 missed their deadline. No preview earned independent credit. The Buffalo at Green Bay pregame snapshot remains frozen.

## Previous review at 6:46 PM Pacific

[Monday Game desk](https://nfl.janusforecast.com/#tab=desk&week=REG-14&game=2026_14_PIT_JAX&source=kalshi&market=total&cutoff=T5M&basis=causal&design=native&record=0) · [Compare five models](https://nfl.janusforecast.com/#tab=records&track=matched&source=kalshi&market=spread&cutoff=T45M&basis=causal&design=native) · [Family votes](vote-methods.md) · [Season coverage](season-census.md) · [Porcelain](https://nfl.janusforecast.com/?theme=porcelain)

At 6:45 PM Pacific on December 13 we rechecked Pittsburgh at Jacksonville with Kalshi, Polymarket US, DraftKings and FanDuel. Two of the twelve main price pairs changed from the [6:11 PM preview](monday-1811.csv). The lines and supported model picks held. The 6:46 PM calculation has 100 of 100 leaders and 499 of 500 model slots. The fifth opposing-team YES winner policy at T−1d has no eligible call. Of the 499 available slots, 350 are early previews and 149 were calculated after their cutoff. The earlier one-day snapshot and Sunday night pregame record are preserved. The latest quotes do not change the model input dates.

**Spread and total records.** On the original 194 Kalshi games, R217 retained by R218 got 124 spreads right at T−1h versus 106 for the control and 128 totals right at T−5m versus 96. Each included 180 direct and 14 fallback calls. The expanded timing check gives 124/194 spreads with 12 late rows excluded and 129/197 totals with nine late rows excluded. These are season-selected replays. No result established 70% or 75% for either market.

[New three-model comparison](landmark-methods.md) · [Matched research](https://nfl.janusforecast.com/#tab=records&track=research&source=kalshi&market=spread&cutoff=T1H&basis=causal&design=native) · [Week 14 locked records](week14-aggregate.json)

The extended blend included 11,587 eligible comparisons. It trailed the original leader on all 60 panels. We kept the original choices. The five private Week 14 Circa forecasts graded 2–3 with no pushes on the original lines, worth 2.0/5. No entry was submitted. We verified 648 weekly elections. The archive contains no original weekly decisions for the 12 additional Sunday finals.


The 206 completed games include the nine Sunday morning and three afternoon finals. Matched rankings require all five policies on the same eligible games. The default matched view drops late calculations. A separate inclusive view shows how they affect the comparison. The original ratings, weekly locks and Circa decisions remain intact. Across 800 paired comparisons, no change passed adjustment for repeated tests. There are no independently verified V17 grades.

We compared equal, popular and validation-weighted votes with a fourth method that discounts families with similar past votes. Removing a single family never produced a qualifying improvement. The latest [supplemental study](qualification236.md) has passed qualification. Its separate production run remains with the owner.

[Monday preview changes](pregame-prices.csv) · [Observation times](pregame-check.json) · [Matched grades](matched-ranks.csv) · [Calculation details](matched-ranks.json) · [All fixtures and cutoffs](season-census.csv.gz) · [Offline edition](Janus-NFL-V17.html)

The NFL dashboard uses [Cutback #53](Janus-53-Cutback.svg) throughout. Porcelain is the default. All 186 palettes remain available, and team marks keep their official colors.

## Earlier editions



[Week 14](https://nfl.janusforecast.com/#tab=sunday) · [Game desk](https://nfl.janusforecast.com/#tab=desk) · [Porcelain](https://nfl.janusforecast.com/?theme=porcelain) · [Offline edition](Janus-NFL-V17.html)

## Pittsburgh at Jacksonville · Pregame research

[Monday Game desk](https://nfl.janusforecast.com/#tab=desk&week=REG-14&game=2026_14_PIT_JAX&source=kalshi&market=total&cutoff=T5M&basis=causal&design=native&record=0) · [Saved projection](monday-snapshot.json) · [508 historical errors](monday-errors.csv)

The unsigned comparison holds the December 13 Kalshi snapshot fixed. The team model projected a 5.2-point Jacksonville margin and 42.5 total points. Median absolute errors in earlier-week replays were 7.9 and 8.5 points respectively. Both are larger than the distance from the archived line. The 12 settings are correlated. The record was checked after the one-day cutoff and has no independent grade. Keep any subsequent refresh separate.

## December 13 · Updated research and input audit

[Research](https://nfl.janusforecast.com/#tab=records&track=research&market=total&source=kalshi&cutoff=T5M&basis=causal&design=native) · [Scoring methods and data](research-methods.md) · [Correction log](market-gate.csv) · [Timing audit](deadline-audit.csv)

We retained the ranked picks across 60 spread and total comparisons. Neither the earlier-season selection nor the weekly adaptive vote beat the existing leader on matching games. The [full replay search](grid-methods.md) found apparent improvements in seven spread and four total comparisons after the results were known. None survived the search adjustment.

The [corrected caucus](corrected-caucus-panels.csv) excludes delegates that depend on unavailable market inputs. We preserved the original night previews and all contest records. The Buffalo–Green Bay change is a post-kickoff audit only. For Monday, the desk shows a separate team estimate from 206 completed games. The five original model cards now separate feature dates from quote dates. No new signed grades were added.

## Previous release history

## Week 14 · Results and night games

[Janus NFL](https://nfl.janusforecast.com/) · [Sunday results](https://nfl.janusforecast.com/#tab=sunday) · [Matched tests](https://nfl.janusforecast.com/#tab=records&track=tests&market=total&source=kalshi&cutoff=T5M&basis=causal&design=native)

The December 13 replay includes the nine morning and three afternoon finals, for 206 completed games this season. We regraded each saved pregame call at its original strike. The 500 model records include 5,611 of 6,000 Sunday calls, with 1,491 of 1,500 available in the afternoon. Late previews remain separate from deadline results. The archive preserves the original rankings, weekly locks and Circa decisions. Season replay includes results used in exploratory comparisons and carries no new forward credit.

[Model records](week14-model-accuracy.csv) · [Team records](week14-team-records.csv.gz) · [Sunday calls](week14-replay-slots.csv.gz) · [17,600 challenger comparisons](challenger-tests.csv) · [Chronological validation](challenger-validation.csv)

For Buffalo at Green Bay and Pittsburgh at Jacksonville, the desk compares main quotes from Kalshi, DraftKings, FanDuel and Polymarket US. The three established ladders have 997 of 1,000 model slots at ten cutoffs. All 300 spreads and 300 totals are available. Polymarket has no comparable historical Sunday ladder. Preview timestamps and the original deadline determine which calls can count as on time.

R218 completed 65,480 jobs across all 1,023 feature sets and five annual origins. We verified 327,400 fits with zero failures. The original leaderboard stayed intact. The separate 206-game review graded 4,255,680 policy and panel combinations. These comparisons reuse games across models, markets and cutoffs. The R219 and R220 benchmarks compare models, calibrated probabilities, blends and policies on matched games. Canonical selection weights 2024 and 2025 equally. The 2026 season is reserved for retrospective testing.

The expanded review verified all 58,480 checkpoints. Across five annual origins we checked that compatible estimators received the same fold-specific feature values before label filtering. Each fold uses earlier training rows for imputation, clipping and standardization. Binary models exclude pushes and ties. Weekly and lagged methods retain their required inputs. We recovered 539 neural network batches by extending the solver budget to 15,000 iterations at the same tolerance. The longest of 6,300 verified solves took 4,819 iterations.

## Model caucus

[Open the caucus](https://nfl.janusforecast.com/#tab=records&track=caucus&market=total&source=kalshi&cutoff=T5M&basis=causal&design=native) · [Delegates and weights](caucus-roster.csv) · [Matched comparisons](caucus-panels.csv)

This research snapshot compares three voting methods alongside the ranked forecasts. The five official ranks, weekly locks and Circa decisions remain unchanged. No caucus row receives signed forward credit.

| Market | Families | Delegates | Families with points | Common rows | Common by cutoff |
| --- | ---: | ---: | ---: | ---: | ---: |
| Spread | 18 | 1,767 | 18 | 4,984 | 4,718 |
| Total | 18 | 1,767 | 18 | 5,980 | 5,693 |
| Winner | 18 | 1,767 | 18 | 7,394 | 7,015 |

Each family can send up to 100 delegates per market. Selection ranks 2024 and 2025 accuracy with equal annual weight and uses lower Brier loss to break ties. A delegate needs a distinct feature combination and at least 5% disagreement with every previous delegate in its family on matched validation games. Families with fewer distinct candidates retain fewer seats. The 2026 outcomes play no part in selection or weighting.

The popular vote counts delegates directly. The equal vote gives every participating family one vote. The weighted vote uses the weaker of each family’s two annual median records after adding 50 wins and 50 losses to every delegate record. Only the margin above 50% earns weight. A family receives at most 2,000 of 10,000 points. Family ties and missing votes leave the associated points unused. The display divides by points cast, so a participating share can exceed 20%. A zero-weight family remains eligible in the equal vote. The selection years also determine weights, so validation may overstate performance. Agreement measures votes and carries no win probability.

The 19,876 historical rows repeat 206 finals across sources, markets and cutoffs. Each common comparison requires an available grade for all three votes, the fixed leader and the control on the same line. The by-cutoff column excludes late replays. Tied votes and missing inputs stay ungraded. The 260 night preview rows reuse the latest pregame lines across the ten ranking cutoffs. Polymarket US has preview rows only. The game desk shows the observation time and deadline separately.

## Earlier release notes

## R218 first batch · December 13, 1:14 PM Pacific

The first R218 review retained every R217 rank. The matched 2026 replay still shows **124/194 Kalshi spreads at T−1h** and **128/194 Kalshi totals at T−5m**. The 194 games, controls, settlement rules and observation clocks are unchanged. These are season-selected replays. The review added no independent issues and collected no new prices. [Week 14](https://nfl.janusforecast.com/#tab=sunday) and [Game desk](https://nfl.janusforecast.com/#tab=desk) retain the 12:36 PM Pacific pregame update.

Training reached the time limit after 16,931 of 65,480 jobs. The first batch completed 84,655 fits across five chronological origins with up to 168 workers. It covered 272 of 1,023 designated feature combinations. Eight shuffled-label controls were excluded from selection. The remaining 48,549 jobs were deferred and zero jobs failed. Any later batch needs its own evidence.

### Historical selection and matched replay

Selection used each method’s two annual rates with equal weight. The 2026 outcomes played no part in historical selection. The table gives the top historical method for each market using archived weekly lines, with pushes excluded.

| Market | 2024 correct / graded | 2025 correct / graded |
| --- | ---: | ---: |
| Spread | 144/250 | 133/251 |
| Total | 115/248 | 153/254 |
| Winner | 188/254 | 166/253 |

The historical screen selected 64 methods for each market before replay. Reversed total methods flipped only direct decisions. The 16,640 added comparisons used the same targets and controls as the existing replays. The remaining coverage gaps include Polymarket US contract evidence, player availability, weather vintages and postseason inputs.

All 1,000 ranked positions in the [five-model table](top-five.csv) remain unchanged across 200 supported comparisons. The 60 unsupported comparisons have no verified Polymarket US contract. All 224,130 model calls and 189,710 graded calls match the prior edition. The [team records](team-records.csv.gz), 648 earlier weekly elections and independent Circa record are preserved.

The board export lacked two closing characters. The review copy restores only those characters. All 260 panels match their separately saved records. The original archive is unchanged.

[Coverage](https://nfl.janusforecast.com/#tab=coverage) · [Edition manifest](manifest.json) · [Preserved R217 edition](https://github.com/alvaromendizabal/sports-edge-lab/tree/b16f7d9892a9f82bf58fffe6929b5249f1483049/docs/nfl/v17)

## R217 · December 13, 11:46 AM Pacific

R217 kept all 200 first-place models. Nine of 1,000 ranked positions changed across four comparisons. Each ranking uses the same games, lines and settlement rules for each contender and its control. The [five-model table](top-five.csv) lists every supported comparison. The [matched results](matched.csv) include disagreement counts, uncertainty, fallbacks and the original and reversed totals.

| Kalshi by deadline | Model | Control | Direct | Fallback |
| --- | ---: | ---: | ---: | ---: |
| Spread at one hour | 124/194 | 106/194 | 180 | 14 |
| Total at five minutes | 128/194 | 96/194 | 180 | 14 |

These leaders were selected after reviewing 2026 outcomes. They are retrospective. All 648 weekly elections stayed frozen. The separate Week 14 Circa record has five picks with one win and four pending at the saved results cutoff. No contest entries were submitted. None of the 508 legacy records checked qualified for a signed V17 forward grade.

### Week 14 preview timestamps

The December 13 archive review at 11:46 AM Pacific used market evidence through December 11 at 11:39 PM Pacific. A separate pregame refresh at 12:36 PM Pacific updated the Chargers–Raiders, Giants–Seahawks and Rams–49ers matchups. The prices reflect observations from 12:29 to 12:34 PM Pacific. The other 11 games retain their earlier pregame snapshots.

The three afternoon games have 1,491 verified calls in 1,500 slots across ten cutoffs. Nine slots lack an exact match. Across all 14 games, the board now has 6,556 of 7,000 calls, up from 6,541 in the earlier R217 view. The other 444 slots remain unavailable. Repeated models and games appear at multiple cutoffs. The five-minute Chiefs–Bengals Kalshi total remains 49.5 on all five cards. Calculations after a deadline cannot earn on-time credit.

### Coverage by deadline

Each source has 5,820 potential decisions across 194 finals, ten cutoffs and three markets. The table counts only the primary winner, spread and total questions. The opposing-team YES comparison and closest-observation replay have separate denominators.

| Source | Paired | Graded | Missing or ungraded |
| --- | ---: | ---: | ---: |
| Kalshi | 5,257 | 5,250 | 570 |
| DraftKings | 5,817 | 5,744 | 76 |
| FanDuel | 5,814 | 5,772 | 48 |
| Polymarket US | 0 | 0 | 5,820 |

Polymarket US lacks verified contract and settlement evidence. All 60 affected panels remain unavailable. At five days, Kalshi had 17 eligible native winner decisions and 182 each for spreads and totals. Later observations remain in the closest replay. No four-source comparison qualified on identical contracts.

### Team history and appearance

[Team records](team-records.csv.gz) cover 32 clubs, 217 model IDs and 36,480 team records, including earlier comparisons. Thirty rows lack eligible grades. Each season record separates sides, direct decisions and fallbacks. Select a team or model to see individual games and exclusions.

The palette icon opens all 186 themes. Reset restores the blue Cutback #53 mark on Porcelain. Current team logos identify modern, white and classic colors.

[Validation and coverage](validation.md) · [Panel register](study-register.jsonl) · [Prior edition](https://github.com/alvaromendizabal/sports-edge-lab/tree/3951a0baf1f4fbe8a775f73ecd7c870271f17ec5/docs/nfl/v17)

---

## R216 archive

The Week 14 board compares repriced previews for 14 games using observations through 10:02 AM Pacific. Each game uses a pregame observation. Game desk retains the earlier lines and calculation times for comparison. The 6,564 available calls across 7,000 model slots include repeated lines across cutoffs. The remaining 436 slots lack verified calls. This display update leaves the historical rankings, weekly locks, Circa and forward grades unchanged.

## December 12 Pacific

This edition uses market observations through December 11 at 11:39 PM Pacific. The December 12 model run generated the board at 9:35 PM Pacific. The new run used 39,000 verified jobs and completed the other 13,773. Each job used five historical origins. The search had no failures or deferrals. All 260 panels were processed. Sixty Polymarket US panels still lack verified native coverage. No V17 issue has a forward grade.

### Nine Sunday previews

The [December 13 schedule](https://amp.nfl.com/news/week-14-schedule-change) contains 13 games. The screen compares the two-hour DraftKings previews with a separate [line snapshot](https://sportsfbi.com/nfl/odds) from 9:40 PM Pacific on December 12. A separate line check does not refresh any input. Of 26 spreads and totals, 21 lines matched and 16 had five direct calls with at least four supporting the leader. The ordered list uses agreement, support across the last seven cutoffs, quoted payout and game ID. Only the first pick per game qualifies. The page shows the first nine of ten qualifying games. Shared observations and related models make these votes correlated. They do not estimate the probability of winning.

### Matched review

The original 194 Kalshi questions kept their signed lines, kickoff times, deadlines and observations. One-hour spread calls improved from 121 to 124, gaining 42 and losing 39. Five-minute totals improved from 126 to 128, gaining 24 and losing 22. Each leader had 180 direct decisions and 14 fallbacks. These are season-selected replays. Historical validation, the 648 original weekly elections, Circa and independently signed results remain separate.

### Team records and themes

The [team ledger](team-records.csv.gz) has 36,480 records for 32 teams, 215 model IDs, 1,140 ranked selections and 429,540 team observations. Thirty records have no eligible grades at the five-day Kalshi native winner setting. This includes Baltimore, Indianapolis and the Jets. The main interface shows the reason when a grade is unavailable.

The palette icon opens all 186 themes. Reset restores the blue Cutback #53 mark on Porcelain. Current team logos identify modern, white and classic colors.

---

## Archived notes for the preceding edition

The notes below describe the earlier comparison. All relative links to current downloads open the current edition.


## Team records · December 12

[Open the Rams’ team record](https://nfl.janusforecast.com/#tab=records&track=teams&team=LA&market=total&source=kalshi&cutoff=T5M&basis=causal&model=NFL-V16-T-ef334436e6) or [download all 36,480 records](team-records.csv.gz). The [offline edition](Janus-NFL-V17.html) includes the same interactive ledgers.

Select a team and one of the five ranked models to see all 17 assigned games. Break down winner and spread calls by picks for and against the team, or totals by Over and Under. The ledger shows direct calls, fallbacks, control decisions, ties, pushes and missing calls. The comparison table lists all 32 clubs for that model. The Rams example shows 8 correct in 12 graded totals, including 3 of 5 Overs and 5 of 7 Unders. Its [Week 10 matchup](https://nfl.janusforecast.com/#tab=desk&game=2026_10_LA_ARI&week=REG-10&source=kalshi&market=total&cutoff=T5M&basis=causal&design=native) shows only the nine results available before that pick.

The download covers 200 supported V17 panels and 28 V16 comparisons. Each panel fixes a market, source, product, cutoff and timing rule. The 1,140 ranked selections use 189 distinct model IDs. Each graded call counts once for each participant, so 214,915 graded calls yield 429,830 team observations. A game can recur across models and panels. Accuracy uses graded calls only. Side frequency uses all calls on completed games.

All 272 assigned matchups appear, including 194 finals. The remaining 13 postseason slots have no assigned clubs yet. On five-day Kalshi native winners, Baltimore, Indianapolis and the Jets lacked qualifying calls for all 12 finals under the by-deadline rule and in the V16 comparison. Those 30 records show exclusions and no accuracy. The season review is retrospective. Pregame history, weekly locks, Circa and independently issued forecasts remain separate.

## Cutback #53

The [original vector](Janus-53-Cutback.svg) follows each theme in the header, theme picker, favicon and home-screen icon. Black Gold uses #111113 and #F5C66D. The 50 existing palette choices retain saved preferences. The New filter adds eight light and eight dark choices.

## December 12 preview and weekly review

The interface was updated 2026-12-12T15:54:22-08:00 Pacific (2026-12-12T23:54:22+00:00). The original forecast snapshot ends at 06:22:50 UTC on December 12. All historical calls, ranks, weekly freezes, Circa records, issued picks and confidence lists remain tied to their original evidence. No grade changed.

The [updated sportsbook previews](https://nfl.janusforecast.com/#tab=desk&week=REG-15&game=2026_15_SF_LAC&source=draftkings&market=winner&cutoff=T5D&basis=causal) use observations between 07:31:36 and 07:31:59 UTC on December 12. We verified the feed through 11:39 pm Pacific on December 11 (2026-12-12T07:39:00.024963Z). The calculation completed at 1:41 pm Pacific on December 12 (2026-12-12T21:41:47.492632+00:00). Across 30 scheduled games, DraftKings and FanDuel each supplied 1,563 refreshed rows. All 15,630 model picks, lines, controls and direct or fallback designations remained the same. We kept 144 earlier rows where the new calculation missed the cutoff. Another six lacked an exact match to the original fitted model or forecast. No preview earned forward credit.

Of 23,034 historical sportsbook rows graded in both snapshots, 2,939 had identical targets. Other rows changed timing, prices, lines or source evidence. Eight rows gained grades and 37 lost them. Those revisions remain under review. These counts repeat games across markets, cutoffs and timing rules.

[Compare all five](https://nfl.janusforecast.com/#tab=desk&week=REG-10&game=2026_10_LA_ARI&source=kalshi&market=total&cutoff=T5M&basis=causal) under **All ten cutoffs**. Choose any call to open its own policy and cutoff. [Weekly locks](https://nfl.janusforecast.com/#tab=records&track=weekly&market=spread&source=kalshi&basis=legacy&cutoff=T15M) now show all 648 elections across 36 series, including 144 archived rows at the earlier and exact 15-minute observations. The 6,548 graded decisions reconcile to their matched controls, with 5,817 direct calls and 731 fallbacks. These are retrospective comparisons. None earned independent issue credit.

[Team history](https://nfl.janusforecast.com/#tab=desk&week=REG-12&game=2026_12_DEN_PIT&source=kalshi&market=spread&cutoff=T5D&basis=causal) now withholds scores until after the latest linked exchange settlement for each of 194 finals, rounded up to the minute. Pittsburgh at Philadelphia had already started when Denver at Pittsburgh reached five days before kickoff. Its final was still unavailable and is excluded. This conservative proxy does not establish the official publication time of a score. Eight kickoffs differ from the saved original schedule. Both dates are visible in Coverage.

The forecast comparison still covers 200 of 260 panels. No new coverage is claimed for the 60 unresolved Polymarket US panels. All preview lists retain their actual calculation or issue times. The original 50 color combinations and all team marks remain available.

## Bounded historical qualification

[Review the rankings](https://nfl.janusforecast.com/#tab=records&track=historic&market=winner) · [All 72 comparisons and five year weights](held-qualification.csv) · [Study summaries](held-qualification.jsonl)

In 2024 and 2025, the leading winner challenger got one more game right than the leader of the earlier 127-method study. Spread and total challengers finished behind their earlier leaders. The fixed comparison uses market logistic regression. Counts pool the games in both seasons. The ranking gives each season equal weight by default.

| Market | Evaluations | Prior leader | Fixed control | Challenger leader | 2024 | 2025 | Weighted accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|
| Winner | 18 | 349/507 | 348/507 | 350/507 | 185/254 | 165/253 | 69.026% |
| Spread | 18 | 269/501 | 260/501 | 263/501 | 136/250 | 127/251 | 52.499% |
| Total | 36 | 282/502 | 234/502 | 280/502 | 144/248 | 136/254 | 55.804% |

The totals comparison includes both directions. Those rows share the same games. Earlier results were known before testing. No gain over the fixed control passed the Holm adjustment at 5%. These diagnostics use historical scores and weekly thresholds without verified venue or cutoff timestamps. They have no effect on the 2026 picks, weekly locks, Circa or forward record.

**Spread remains under review.** A shuffled control scored 266/501 against 263/501 for the leading challenger. Across 36 weeks the control led in 17, trailed in 15 and tied in four. The two-sided sign test gave p = 0.860. Reordering rows in six runs and changing the held labels in six checks produced no changes to predictions or fitted states. These checks cannot establish when the original lines and settlement data became available.

## Winner replay and historical model comparison

Open the [V16 winner replay](https://nfl.janusforecast.com/#tab=desk&week=REG-10&game=2026_10_LA_ARI&source=kalshi&market=winner&cutoff=T15M&basis=legacy&design=native&review=NFL-V16-W-LEGACY-T15) or use **V16 winner** on any matchup. The switch selects only **NFL-V16-W-LEGACY-T15** with the original Kalshi native market, 15 minutes before kickoff. Its season-selected replay scored **140/193** against **131/193** for the matched control, with 192 direct calls and one fallback. This full-period record includes model selection. It is separate from each team's earlier games, weekly locks and verified forward issues.

[Compare 127 methods](https://nfl.janusforecast.com/#tab=records&track=historic&market=winner) in each market or [download all five weighting choices](held-127.csv). The 48 new configurations test recent form over four, eight and sixteen games, prior-season results, opponent strength, variability, calibration and combinations of models. The 288 historical fits use the installed SageMaker release. Local histogram boosting scores differed, so this table uses the verified SageMaker results for all 48 new configurations. The strongest new spread model, a 16-game Random Forest, tied the previous correct count. The previous leader remains slightly ahead when each year gets equal weight. The table counts correct calls across both seasons and gives each season half the weight when computing accuracy.

| Market | Best of the previous 79 | Best new configuration |
|---|---|---|
| Winner | Market information (349/507, 68.829%) | Trend / Residual CDF (329/507, 64.894%) |
| Spread | Nonlinear form logistic (269/501, 53.696%) | 16 games / Random Forest (269/501, 53.690%) |
| Total | Lagged count model (282/502, 56.169%) | Trend / Random Forest (272/502, 54.181%) |

The comparison uses the same 507 winners, 501 spreads and 502 totals for each method. Weekly lines lack verified venue and cutoff stamps. The 72,480 additional historical calls count one call per method per eligible game and market. The rankings include model selection. The 2026 replay, 648 weekly locks, Circa selections and independent record retain their prior evidence. All 52 published weekly summaries have matched controls.

## 2026 replay through December 11 at 10:22 pm Pacific

[Open the Game Center](https://nfl.janusforecast.com/) · [Offline edition](Janus-NFL-V17.html) · [Matched comparisons](matched.csv) · [All five choices](top-five.csv) · [87 estimators](sklearn-models.csv)

The original replay uses observations through December 11 at 10:22:50 pm Pacific, December 12 at 06:22:50 UTC. The board was generated 34 seconds later. The 285 fixture slots include 194 finals with one tie and 91 future slots including 13 playoff placeholders. Each game appears at ten times before kickoff for all four sources and three questions. The 34,200 cells expand into 260 comparisons across two time rules and a second Kalshi Winner design.

The 48 new configurations improved the leading count on 52 Spread and 23 Total comparisons. None displaced a historical leader on the 2024–25 equal-season comparison. The season replay includes model selection and repeated games at different times. It has no independent V17 forward grades. The price feed refreshed 3,276 preview observations across 30 games and 32 prices changed. Rechecking all earlier matched decisions found no changes to their predictions.

### Available by the decision time

At five minutes before kickoff the leading Kalshi Spread replay moved from 114 to 118 correct with 194 direct calls. Total remained at 126 correct with 192 direct calls and two fallbacks. At one hour the higher Spread count relies heavily on the fixed control. The following comparisons show the difference. A missing quote remains outside the graded denominator.

| Source | Market | Before kickoff | Correct / graded | Control | Direct | Fallback |
|---|---|---|---|---|---|---|
| DraftKings | Spread | 15m | 115/188 | 88 | 188 | 0 |
| DraftKings | Spread | 1h | 115/188 | 89 | 188 | 0 |
| DraftKings | Spread | 5d | 118/188 | 90 | 188 | 0 |
| DraftKings | Spread | 5m | 115/188 | 89 | 188 | 0 |
| DraftKings | Total | 15m | 118/194 | 102 | 191 | 3 |
| DraftKings | Total | 1h | 118/194 | 97 | 191 | 3 |
| DraftKings | Total | 5d | 115/194 | 111 | 16 | 178 |
| DraftKings | Total | 5m | 118/194 | 95 | 191 | 3 |
| DraftKings | Winner | 15m | 133/193 | 130 | 177 | 16 |
| DraftKings | Winner | 1h | 133/193 | 130 | 177 | 16 |
| DraftKings | Winner | 5d | 129/193 | 127 | 16 | 177 |
| DraftKings | Winner | 5m | 133/193 | 130 | 177 | 16 |
| FanDuel | Spread | 15m | 118/191 | 95 | 191 | 0 |
| FanDuel | Spread | 1h | 118/191 | 95 | 191 | 0 |
| FanDuel | Spread | 5d | 118/189 | 89 | 189 | 0 |
| FanDuel | Spread | 5m | 117/192 | 98 | 192 | 0 |
| FanDuel | Total | 15m | 117/194 | 104 | 194 | 0 |
| FanDuel | Total | 1h | 117/194 | 104 | 194 | 0 |
| FanDuel | Total | 5d | 114/194 | 97 | 191 | 3 |
| FanDuel | Total | 5m | 117/194 | 107 | 194 | 0 |
| FanDuel | Winner | 15m | 133/193 | 131 | 177 | 16 |
| FanDuel | Winner | 1h | 133/193 | 131 | 177 | 16 |
| FanDuel | Winner | 5d | 129/193 | 128 | 16 | 177 |
| FanDuel | Winner | 5m | 133/193 | 130 | 177 | 16 |
| Kalshi | Spread | 15m | 117/194 | 100 | 194 | 0 |
| Kalshi | Spread | 1h | 121/194 | 106 | 18 | 176 |
| Kalshi | Spread | 5d | 112/182 | 83 | 182 | 0 |
| Kalshi | Spread | 5m | 118/194 | 109 | 194 | 0 |
| Kalshi | Total | 15m | 122/194 | 101 | 194 | 0 |
| Kalshi | Total | 1h | 122/194 | 106 | 179 | 15 |
| Kalshi | Total | 5d | 106/182 | 96 | 182 | 0 |
| Kalshi | Total | 5m | 126/194 | 96 | 192 | 2 |
| Kalshi | Winner | 15m | 136/193 | 131 | 193 | 0 |
| Kalshi | Winner | 1h | 126/179 | 120 | 179 | 0 |
| Kalshi | Winner | 5d | 12/17 | 10 | 3 | 14 |
| Kalshi | Winner | 5m | 136/193 | 131 | 193 | 0 |
| Polymarket US | Spread | 15m | Unavailable | — | — | — |
| Polymarket US | Spread | 1h | Unavailable | — | — | — |
| Polymarket US | Spread | 5d | Unavailable | — | — | — |
| Polymarket US | Spread | 5m | Unavailable | — | — | — |
| Polymarket US | Total | 15m | Unavailable | — | — | — |
| Polymarket US | Total | 1h | Unavailable | — | — | — |
| Polymarket US | Total | 5d | Unavailable | — | — | — |
| Polymarket US | Total | 5m | Unavailable | — | — | — |
| Polymarket US | Winner | 15m | Unavailable | — | — | — |
| Polymarket US | Winner | 1h | Unavailable | — | — | — |
| Polymarket US | Winner | 5d | Unavailable | — | — | — |
| Polymarket US | Winner | 5m | Unavailable | — | — | — |

## Evidence and coverage

The 200 supported panels have five distinct choices each. Sixty Polymarket US panels still need native contract and settlement evidence. Prices alone do not certify a market. Earlier and nearest quotes are separate. All 52 published weekly summaries now show the matched control. The 648 election rows, original issue times and five Circa selections retain their original identities. Circa uses its own deadline, actual lines and one half of a point for a push. The public view omits private contest entries.

The current comparison ran 383,380 policy evaluations. That count includes repeated policies and equivalent choices. The five roles are distinct by their full graded side vectors. Accuracy comes first, then Brier where comparable, then stable model identity. Team history uses the model version and same market, source, cutoff and track. Games still in progress at the relevant observation and the selected game are excluded. A fallback uses the stated market control only for a known question.

All 32 team marks match the approved registry. Two palettes have direct club-guide references, and 30 still await that additional check.
