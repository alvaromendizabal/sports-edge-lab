# Janus Forecast · NFL 2026

## Winner replay and historical model comparison

Open the [V16 winner replay](https://nfl.janusforecast.com/#tab=desk&week=REG-10&game=2026_10_LA_ARI&source=kalshi&market=winner&cutoff=T15M&basis=legacy&design=native&review=NFL-V16-W-LEGACY-T15) or use **V16 winner** on any matchup. The switch selects only **NFL-V16-W-LEGACY-T15** with the original Kalshi native market, 15 minutes before kickoff. Its season-selected replay scored **140/193** against **131/193** for the matched control, with 192 direct calls and one fallback. This full-period record includes model selection. It is separate from each team's earlier games, weekly locks and verified forward issues.

[Compare 127 methods](https://nfl.janusforecast.com/#tab=records&track=historic&market=winner) in each market or [download all five weighting choices](held-127.csv). The 48 new configurations test recent form over four, eight and sixteen games, prior-season results, opponent strength, variability, calibration and combinations of models. The 288 historical fits use the installed SageMaker release. Local histogram boosting scores differed, so this table uses the verified SageMaker results for all 48 new configurations. The strongest new spread model, a 16-game Random Forest, tied the previous correct count. The previous leader remains slightly ahead when each year gets equal weight. The table counts correct calls across both seasons and gives each season half the weight when computing accuracy.

| Market | Best of the previous 79 | Best new configuration |
|---|---|---|
| Winner | Market information (349/507, 68.829%) | Trend / Residual CDF (329/507, 64.894%) |
| Spread | Nonlinear form logistic (269/501, 53.696%) | 16 games / Random Forest (269/501, 53.690%) |
| Total | Lagged count model (282/502, 56.169%) | Trend / Random Forest (272/502, 54.181%) |

The comparison uses the same 507 winners, 501 spreads and 502 totals for each method. Weekly lines lack verified venue and cutoff stamps. The 72,480 additional historical calls count one call per method per eligible game and market. The rankings include model selection. The 2026 replay, 648 weekly locks, Circa selections and independent record retain their prior evidence. Where an earlier-only weekly comparison lacks its matched control, the board identifies the gap.

[Weekly picks](https://nfl.janusforecast.com/) · [Download the offline board](https://github.com/alvaromendizabal/sports-edge-lab/raw/refs/heads/main/docs/nfl/v17/Janus-NFL-V17.html) · [Previous edition](https://nfl.janusforecast.com/v16.html)

**V17 R1** covers all 285 schedule slots. The 194 finals include one tie. The other 91 slots include 13 postseason games. The latest source collection ended on December 11, 2026 at 9:30:59 pm Pacific (05:30:59 UTC on December 12). The board was generated at 9:31:29 pm Pacific (05:31:29 UTC on December 12). Individual quotes, calculations, calls and source revisions keep their own times.

Choose the week, game, source, market and cutoff. Select a model to isolate its vote, compare two or restore all five. A model keeps its own identity across questions. A missing companion call stays blank. The two confidence lists rank games, while the model controls compare five different policies on one game. An upcoming call is a preview until an original issue can be verified.

## December 11 Game Center update

Black Gold uses gold koi (#F5C66D) on near-black (#111113). All 50 themes use their own accent and background for the header and tab icon. Reset returns to Black Gold. The Apple touch icon follows the same palette. The source WebP, club marks and team colors are unchanged. The offline edition uses the same rules. Open [the Week 10 Rams total](https://nfl.janusforecast.com/#tab=desk&week=REG-10&game=2026_10_LA_ARI&source=kalshi&market=total&cutoff=T5M&basis=causal&design=native&th=NFL-V16-T-ef334436e6&club=LA&side=all&route=2026_10_LA_ARI~kalshi~native~total~T5M~causal) and choose either team. The history shows each policy’s own earlier calls at the displayed cutoff. Results without a publication clock are labeled as retrospective. Weekly decisions and historical validation have separate records. An unpublished history or missing companion is unavailable.

The Rams’ respective market leaders at five minutes were 6/9 for Winner (5/8 for, 1/1 against), 8/9 for Spread (5/6 for, 3/3 against) and 5/9 for Total (2/4 Over, 3/5 Under) before this fixture. The Over 48.5 at Washington lost 20–13. The selected game and subsequent games do not contribute. A market switch changes the policy.

The 9:30 pm replay covered 74,100 targets. We used 2 new responses and 185 saved responses. Since the 7:53 pm update, 3,276 preview observations across 30 games changed, including 80 gross payout changes. The lines and graded inputs stayed the same. Fifteen workers completed 260 comparisons in 9.445 seconds using 135.185 CPU seconds. Across markets, times and scoring rules, 1,343 displayed preview choices changed when the model lineup changed.

[Team marks and colors](team-assets.json) cover 544 named team slots. All 32 identities matched the NFL directory. The two ESPN colors per team match the retained registry. Philadelphia’s first-party guide overrides its digital green with #004851. Thirty teams still lack full first-party hexadecimal confirmation. Twenty-six playoff team slots await opponents.

[Eight additional forest variants](forest-study.md) expanded the [previous comparison](held-73.csv) to 73 per market. All 12,080 forest predictions reproduced. The [79-method study](held-79.csv) added six more methods. At equal yearly weights, nonlinear form logistic and the lagged count model both got 269/501 spreads right. Nonlinear form gained six in 2024 and lost six in 2025. The years have 250 and 251 graded spreads, so the yearly average narrowly favors nonlinear form. Tests cover the served and offline programs in a JavaScript harness, including storage denial, all ten cutoffs and all 1,000 supported model switches. The JavaScript tests cover the software. Visual checks on the live site are separate.

## V17 season replay by cutoff

These are **season-selected replays** of prices available at the decision. Each row compares the leader with the fixed shorter-payout control on the same games. The figures in parentheses give the direct and fallback counts. Kalshi winner here uses both sides of one contract.

| Cutoff | Winner vs control | Spread vs control | Total vs control |
| --- | --- | --- | --- |
| Five days | 12 vs 10 of 17 (3 + 14) | 104 vs 83 of 182 (182 + 0) | 105 vs 96 of 182 (182 + 0) |
| One hour | 126 vs 120 of 179 (179 + 0) | 121 vs 106 of 194 (18 + 176) | 122 vs 106 of 194 (179 + 15) |
| Fifteen minutes | [V17 at 15 min](https://nfl.janusforecast.com/#tab=records&source=kalshi&market=winner&cutoff=T15M&basis=causal&design=native&track=season) | 114 vs 100 of 194 (194 + 0) | 122 vs 101 of 194 (194 + 0) |
| Five minutes | [V17 at 5 min](https://nfl.janusforecast.com/#tab=records&source=kalshi&market=winner&cutoff=T5M&basis=causal&design=native&track=season) | 114 vs 109 of 194 (144 + 50) | 126 vs 96 of 194 (192 + 2) |

### The five-minute record

[Compare the two totals leaders](https://nfl.janusforecast.com/#tab=desk&week=REG-10&game=2026_10_LA_ARI&source=kalshi&market=total&cutoff=T5M&basis=causal&design=native). Both scored **126/194 (64.95%)** with different picks. Rank one used 192 direct forecasts and two fallbacks. Rank two used 194 direct forecasts. Their picks and fallback flags match the two archived V16 records on all 194 games. Equivalent policies share one ranking slot, so the displayed identifiers can change. The top reversal changed 125 of the original policy’s calls, lifting its score from 95 to 126. The strongest ordinary total scored 107.

An earlier V17 check rejected every forecast tied to a rescheduled game. Comparing the original inputs restored the unchanged forecasts, including the correct unders for Pittsburgh at Philadelphia (37.5) and Jacksonville at the Giants (44.5). The Las Vegas at San Francisco over (51.5) kept its side. These three calls explain the move from 189 direct picks and 124 correct to 192 direct and 126 correct. The prices, deadlines and graded games stayed fixed. Forecasts with changed inputs remain excluded from direct use.

The five-minute winner reached 70.5% of binary finals. Its 95% Wilson interval spans 63.7% to 76.5%. Spread and total needed 22 and 10 more correct calls to reach 70%. Earlier-only weekly choices scored 130/193, 101/194 and 108/194 on this edition’s five-minute targets.

The strongest spread on all 194 finals was **121/194 at one hour**. Only 18 picks came directly from the model. The other 176 used its fallback rule. The earlier-only weekly spread ballot scored 100/194 against 106/194 for the fixed control. A season-selected record cannot establish an advantage on future games.

### Verified 2026 comparisons at 9:30 pm Pacific

The [65-policy validation](held-comparison.md) uses equal weights for 2024 and 2025. Gaussian naive Bayes led the original 21 direct classifiers on totals at 53.98%. Bayesian ridge reached 55.55% as a score regressor. Neither displaced the 56.17% lagged count model. The historical weekly lines have no verified venue attribution.

The last verified production run made 243 classifier fits and reused 156 regression fits. Six weekly models accounted for 54 of the fits across three markets and three annual training windows. The other 189 fits retrained 21 existing classifier families. XGBoost, LightGBM, CatBoost, PyTorch, TensorFlow, Histogram Gradient Boosting, Random Forest and Extra Trees remain in the suite.

The new weekly models changed 177 of the 1,000 top-five slots across 36 Winner comparisons on DraftKings or FanDuel. The leader changed in 33 of these comparisons. In 27 the score tied the previous leader. In the other six, nonlinear weekly logistic regression went one better, scoring 133 of 193. All six improvements came from the same ballot on the same games. They represent one result repeated under multiple definitions. No Spread or Total leader improved. The Kalshi top five, original weekly elections and Circa selections stayed intact. The new weekly models use the matched control on previews where the required weekly inputs are missing.

The two five-minute Extra Trees leaders disagreed only twice. In Week 10, the first ballot used a fallback over 32.5 for the Rams at Arizona. The second took the under. The over was correct. In Week 12, the first used a fallback under 41.5 for New England at the Chargers. The second took the over and was correct. Both leaders therefore finished with the same record. At one hour, the spread leader was right on 14 of 18 direct calls and 107 of 176 fallback calls.

[All 260 comparisons](matched.csv) · [Five distinct roles per supported panel](top-five.csv) · [39 estimators across the modeling suite](sklearn-models.csv) · [Validation design](validation.md) · [Coverage exceptions](exceptions.csv.gz) · [Study results](study-register.jsonl) · [File hashes](manifest.json)

## Coverage and issue history

- Five-day same-contract winners had 177 later-only observations. At one hour, 14 were later only and one was a tie. The five-day point markets each lack 12 timely pairs. The closest historical comparison permits later pregame prices and breaks equal distances toward the earlier one. It grades 193 winners, 194 spreads and 194 totals at each cutoff. At five days 189, 17 and 17 of those respective grades use later observations. The separate opposing-team YES design cannot fill the single-contract winner gaps.
- Reconciliation of three provider event clocks added 240 sportsbook observations without shifting official deadlines. Regular DraftKings and FanDuel each paired all 194 finals at five days and one hour. Book results are score-derived with pushes excluded. The Polymarket US contract and settlement evidence remains incomplete. Its 60 comparisons are unavailable, and no four-venue claim is possible. The archive remains incomplete and executable size and fees are unverified.
- The 648 frozen weekly elections and 6,548 original decision rows remain separate. Of 508 legacy records reviewed, 472 settled references all concerned Minnesota at New England. All 465 with an identified policy reproduced. Seven lacked a selected policy. No independent V17 issue or grade exists. Circa Week 14 has five frozen selections, one win and four pending. A push earns half a point. No contest entry was submitted.

## How to read the files

The two evidence bases share the 34,200 primary source cells. Opposing-team YES supplies one extra winner design. The 260 panels span both bases and all ten cutoffs. In the downloads, causal means available by the cutoff and closest means nearest pregame. Each unavailable row in the exception file retains its reason and any known neighboring clocks. Blank values mean unavailable. The graded cohort hash binds the selected question, observation and rules. The 370,900 evaluations count policies across panels, including repeated policies and equivalent ballots. The first five distinct side vectors on each supported panel appear in rank order. Accuracy breaks first, then Brier when comparable across the whole tie group, then stable order.

The matched file reports the unrestricted leader, strongest ordinary policy and strongest new or restored challenger. The Wilson and paired week-block intervals are descriptive after selection. No current-season contrast cleared the conservative full-search correction. The public version omits raw quotes, private model probabilities and recipes. This is a partial evidence release. The original issue history, selection-exposed replays and historical validation answer separate questions.

### V16 matched sides

The archived model cards now show the matched market side for all 5,012 graded game entries across 28 panels. These entries cover the same games at different cutoffs and with different market definitions. Each comparison uses the original game, market, source, contract design, cutoff and observation. The 15-minute review uses the preferred series. The V16 target clock and replay quote clock differ by 10.37 seconds on 41 Winner entries. Those entries share the same observation and deadline. The display retains the replay clock.

All 25,060 model picks reconcile with the original model IDs, signed lines or totals where applicable, and final scores. Each control grade matches its earlier weekly ledger. All 140 policy records reconcile, including the 140/193 Winner replay. The reconstruction changes no picks, results, ranks, lock times or forward records.
