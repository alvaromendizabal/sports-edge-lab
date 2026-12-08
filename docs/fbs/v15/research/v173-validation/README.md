# FBS validation and coverage for December 7, 2026

The census covers 949 FBS-involved games and postseason slots, including opponents from the FCS. Of the 901 finals, ten were conference championship games. The 48 remaining fixtures comprise Army–Navy, 36 bowls outside the playoff and 11 playoff games. Seven playoff games await one or both participants. All ten conference finals have graded winner, spread and total decisions on both the exact and subscription panels.

| Evidence and market | Completed | Fixed model correct | Best observed correct / graded | Wrong | Kalshi correct / graded | Missing | Accuracy | Wilson 95% interval | More correct for 70% on graded games |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Observed incl. retained native · winner | 901 | 644 | 680/874 | 194 | 677/874 | 27 | 77.80% | 74.93–80.43% | 0 |
| Observed incl. retained native · spread | 901 | 447 | 488/899 | 411 | 460/899 | 2 | 54.28% | 51.01–57.51% | 142 |
| Observed incl. retained native · total | 901 | 426 | 479/900 | 421 | 446/900 | 1 | 53.22% | 49.96–56.46% | 151 |
| Verified exact T−15 · winner | 901 | 587 | 623/816 | 193 | 620/816 | 85 | 76.35% | 73.31–79.14% | 0 |
| Verified exact T−15 · spread | 901 | 330 | 359/658 | 299 | 331/658 | 243 | 54.56% | 50.74–58.33% | 102 |
| Verified exact T−15 · total | 901 | 284 | 336/606 | 270 | 300/606 | 295 | 55.45% | 51.47–59.36% | 89 |
| The Odds API Kalshi only · winner | 901 | 559 | 583/765 | 182 | 578/765 | 136 | 76.21% | 73.07–79.09% | 0 |
| The Odds API Kalshi only · spread | 901 | 312 | 340/630 | 290 | 330/630 | 271 | 53.97% | 50.06–57.82% | 101 |
| The Odds API Kalshi only · total | 901 | 364 | 415/765 | 350 | 383/765 | 136 | 54.25% | 50.71–57.75% | 121 |

Every row compares the model with the shorter-payout Kalshi side on the same fixtures and contract definition. For winners the subscription offers separately identified outright contracts on the two teams. Each price source defines its own spread and total. The 95% intervals describe one observed hit rate and carry no adjustment for comparing many challengers.

The established winner model graded 670/901 finals. The full-season observed leader graded 704/901 (78.14%), with 678/874 on its broad matched subset. The market had no comparable two-sided price for 27 of the 901 finals in that broader panel. The 680/874 result ranks challengers on the matched subset.

No unique future-best model has been established. On the broad panel the NFL-transfer policy chosen from 2025 results scored 673/874 winners, 442/899 spreads and 431/900 totals. Kalshi scored 677/874, 460/899 and 446/900 on those games. Retrospective maxima and preselected results are reported separately. Fallbacks can use the market side where a saved football input is missing; the source study lists direct and fallback counts per policy.

[Every fixture](fixtures.csv) · [Every missing broad comparator](missing-observed-matches.csv) · [Every missing exact winner](missing-exact-winners.csv) · [Every missing exact line and competing ticker](missing-exact-lines.csv) · [Every subscription-only gap](subscription-only-missing.csv) · [Ten conference finals, 30 decisions](conference-finals.csv) · [Download the matched scorecards](matched-scorecards.csv)

## Which result held up after earlier-season selection?

The NCAA transfer rule chosen on 2025 data used recent team scoring results. It scored 475/899 spreads against Kalshi’s 460/899. The rule supplied a direct model decision on 402 games and used the registered fallback on 497. On the certified exact panel the preselected rule scored 338/658 against 331/658. Its preselected total and winner counterparts scored 435/900 and 673/874 on the broad panel, against Kalshi’s 446/900 and 677/874. This season provides one held comparison and does not establish a unique future leader.

Four new winner recipes tied at 623/816 on exact pairs, three more correct than Kalshi. The highest broad results tied at 680/874, also three ahead of Kalshi. Each of the four used an archived model vote on 41 fixtures. For the rest they used the shorter-payout side or an estimate from neighboring market prices. The NFL rule selected before 2026 scored 616/816 against 620/816. On exact spreads the exposed new leader supplied 575 direct decisions and used the fallback 83 times.

[College basketball transfer registration and replay](../v173-ncaa-menu-tail/) · [Expanded winner comparison and route counts](../v173-nfl-receiving/winner-routes.md)

## What the new work changed

Three newly registered NFL methods tested historical team-price errors, disagreement and confidence between saved forecasts, and paired score errors. The receiving study used 57 saved sources per market and paired score errors from 322 earlier FBS games. The primary replay independently reproduced 25,570 study scorecards and 16,571,966 decisions across earlier and 2026 validation panels. The expanded exact winner audit covers 1,282,752 additional held decisions on 816 games. Existing base forecasts were reused. The men's and women's basketball receiving study added six rules for comparing adjacent native lines and using the tails of earlier team scores, plus three football-specific checks of the available scores. It produced 93,330 decisions and 144 scorecards while retaining the exact data requirements for each test. Binary contract settlements and official results yielded 203 games with a unique numerical scoring margin and total. Broader football score evidence was evaluated separately. Earlier FBS studies tested original feature removal and selection, football score distributions, calibration, blending, voting, postseason adaptations and 1,485 historical spread policies.

On all 901 finals, 70% requires 631 correct in each market. Across the retained archive, new NFL policies and the six NCAA rules and their three football alternatives, the exact spread leader has 359/658 and at most 602/901 even with 243 more wins. The exact total leader has 336/606. A forced loss on an unresolved fixture limits that portfolio to 630/901 even if every other outstanding contract succeeds. The newly tested NCAA methods peaked at 340/658 exact spreads and 303/606 exact totals.

[New NFL study, counts, fallbacks and intervals](../v173-nfl-receiving/README.md) · [Previous calibration and ablation tests](../v172-frozen-football/README.md) · [Whole-season proof for the previous archive](../v172-coverage/bounds/README.md) · [Project transfer ledger](../../../../../protocols/v15/transfer-ledger.jsonl)

## What was missing from the previous release

The V172 production run completed 28/28 substages and published on GitHub. Its main results display omitted the expanded exact-price winner panel. Some landing pages still drew picks from older native issue columns when a subscription issue existed. V173 restores the 816-game winner panel, identifies each missing game and uses the subscription issue and quote times in the current views.

The additional six-hour subscription search completed 19,637/19,637 event checks across 271 named games and 516 missing market rows. It recovered zero new pairs. The target replay checked 2,703 fixture-market rows from the subscription archive. It reproduced every signed contract selection on all 2,160 priced rows. Both observed and exact sources independently selected Utah −1.5 / Texas Tech +1.5 in the Big 12 final. Utah won 34–33 and Texas Tech +1.5 settled as the winning side.

[Source receipts, game-by-game gaps and Utah witness](../v173-quote-and-contract-proof/README.md) · [V172 verified production publication](https://github.com/alvaromendizabal/sports-edge-lab/commit/5fc9897a0121ceb8c937c7f192d7725049256241)

## Upcoming games through December 14, Pacific time

Navy at Army is the only scheduled game this window. Kickoff is Saturday, December 12 at noon Pacific. At the 10:29:36 p.m. December 7 refresh the latest two-sided subscription picks were Navy (50.9%), Army +1.5 (51.2%) and Over 36.5 (83.8%). The quote timestamp for all three was December 7 at 12:15:58 p.m. Pacific. The owner issued them at 5:03:02.456310 p.m. Pacific. Across all 41 named fixtures there are 41 quoted winners, five quoted spreads and one quoted total, plus a frozen football score projection for every named game.

[Eight-day board with quote and issue times](../../forward/week.md) · [Every upcoming projection, missing market and source check](../v173-upcoming-sources/README.md)

## Recovery lineage

An independent storage read reconstructed and hashed 47 files in V156 production, 70 in V158 qualification, 70 in V158 production and 227 in the V172 production return. V157’s original missing-auxiliary failure and the stage and progress records remain preserved. V158’s recovery covers all 2,681 auxiliary task slots. The run that supplied V173 started at 10:22:23 p.m. Pacific on December 7 and finished at 10:24:10 p.m.

[Manifests and preserved failure receipts](recovery-lineage.json)
