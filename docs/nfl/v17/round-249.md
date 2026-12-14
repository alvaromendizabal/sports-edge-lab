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
