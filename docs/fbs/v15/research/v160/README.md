# FBS held-week validation of six score-based policies

For 2026, the 42-day probability pool picked 694 of 901 winners in the verified December 6 Pacific return, reaching 77.0%. On the 780 games with two native purchase asks, it picked 581 winners and the shorter-payout Kalshi side picked 591. The spread and total tests clustered around 50%.

Every displayed accuracy comes from held-out games. All six methods were registered before this comparison. Their design followed inspection of earlier 2026 studies, so choosing the best of six here is selection-exposed. Football season labels include postseason as played.

## Best of the six on each 2026 population

The matched column gives model and market correct on the same fixtures. Discordances count model-only and market-only correct calls. The last interval gives model minus market in percentage points from 1,000 paired weekly resamples.

| Market / evidence | Policy | Correct / graded | Accuracy (Wilson 95%) | Direct / fallback | Matched model / market (n) | Model only / market only | Paired 95% (pp) | Additional correct for 70% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| winner / established | past42day_pool | 694/901 | 77.0% (74.2%–79.7%) | 883/18 | 581/591 (780) | 19/29 | -2.9 to +0.1 | 0 |
| spread / certified | points8_opponent | 309/621 | 49.8% (45.8%–53.7%) | 538/83 | 309/315 (621) | 136/142 | -5.7 to +3.3 | 126 |
| spread / observed | past42day_pool | 456/897 | 50.8% (47.6%–54.1%) | 897/0 | 456/458 (897) | 217/219 | -2.2 to +2.1 | 172 |
| total / certified | points8 | 277/558 | 49.6% (45.5%–53.8%) | 490/68 | 277/270 (558) | 113/106 | -2.8 to +4.9 | 114 |
| total / observed | points8 | 448/892 | 50.2% (46.9%–53.5%) | 766/126 | 448/444 (892) | 176/172 | -2.5 to +3.4 | 177 |

Certified spread and total rows establish the maximum lower payout across the native menu. Observed rows can include games with unresolved competing offers. The same fixture can appear in both summaries. Outright scoring requires verified native settlement. Its market comparison additionally requires paired asks.

## All six validation comparisons

| Policy | 2025 win | 2025 certified spread | 2025 certified total | 2026 win | 2026 certified spread | 2026 certified total | 2026 observed spread | 2026 observed total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| team8 | 443/606 | 117/227 | 83/196 | 614/901 | 300/621 | 262/558 | 439/897 | 416/892 |
| team8_half_ask | 455/606 | 118/227 | 87/196 | 684/901 | 301/621 | 263/558 | 438/897 | 418/892 |
| points8 | 429/606 | 117/227 | 100/196 | 605/901 | 300/621 | 277/558 | 436/897 | 448/892 |
| points8_opponent | 431/606 | 114/227 | 101/196 | 630/901 | 309/621 | 268/558 | 440/897 | 430/892 |
| past_expanding_pool | 464/606 | 121/227 | 91/196 | 685/901 | 304/621 | 255/558 | 443/897 | 411/892 |
| past42day_pool | 464/606 | 120/227 | 93/196 | 694/901 | 307/621 | 255/558 | 456/897 | 410/892 |
| ridge2020_local160 | 460/606 | 122/227 | 99/196 | 670/901 | 314/621 | 257/558 | 446/897 | 422/892 |
| shorter_gross_ask_payout | 371/505 | 118/227 | 108/196 | 591/780 | 315/621 | 270/558 | 458/897 | 444/892 |

The 2024 native denominator is zero in all five comparisons. The primary 50/50 annual result and 40/60, 30/70, 20/80 and 10/90 sensitivities are unavailable. The historical choice remains provisional.

## What each method tested

- Team8 estimates scoring tails from eight prior games per team, five pseudo-games of shrinkage and up to 272 league scores. It adapts a basketball-to-NFL sparse-score experiment to FBS.
- Team8 half ask averages that tail and the normalized two-sided ask probability.
- Points8 models each offense and opposing defense from up to eight games in 365 days, shrunken to the league baseline. Earlier scoring variation supplies the margin and total distributions. Most historical venue indicators are missing, so those fixtures receive zero home adjustment.
- Points8 opponent adds four opponent-adjustment passes. This moved 2026 certified spreads from 300 to 309 correct and certified totals from 277 to 268.
- The expanding and 42-day pools weight the saved football distribution, team scoring tails, opponent-adjusted points and normalized native asks by their strictly earlier Brier losses on common settled rows. The 42-day arm limits the history. Both freeze before each held week.

An earlier score enters after a timestamped native settlement agrees with its recorded official result and a seven-day maturity lag elapses. The exact first archival publication time of every final box score is unavailable. The resulting statistics describe retrospective chronological replay. When direct inputs are missing, the registered fallback uses the higher native paired ask, then native NO for equal asks. Unpriced outright fallback uses the home side. These six trials test scoring, opponent adjustment and market blends. The play-level pace, quarterback, availability, returning-production and weather ablations remain open.

## Chronological checks

Predictions were sealed before the settlement join for 36 weeks. The audit checked 45,168 prediction clocks and reproduced 11,292 incumbent and control rows. Cold and warm outputs matched byte for byte. A counterfactual replay changed 70 fixture scores and 158 settlements in the week of 2026-11-16. All 42,280 decisions through that held week stayed identical. Once the altered history became eligible, 94 subsequent sides changed.

## Forward issue

The registered Team8 law was frozen December 6 Pacific. Its early Army–Navy preview selected Army outright, Army +1.5 and Over 38.5. The exact probability masses allow repricing the eventual native T−15 selection. This forward challenger has zero settled calls at publication.

[Matched scorecards](V160_VALIDATION_SCORECARDS.csv) · [Transfer outcomes](V160_TRANSFER.json) · [Chronology tests](V160_QUALIFICATION.json) · [Target coverage](V160_TARGET_COVERAGE.json) · [Forward forecast](V160_FORWARD_FREEZE.json)

The CSVs below give one row per selected target and policy. Blank grades identify an unsettled target or an unavailable comparator.

[2025 winner](2025-winner-validation.csv.gz) · [2025 spread](2025-spread-validation.csv.gz) · [2025 total](2025-total-validation.csv.gz)

[2026 winner](2026-winner-validation.csv.gz) · [2026 spread](2026-spread-validation.csv.gz) · [2026 total](2026-total-validation.csv.gz)


[Four supplemental paired football-feature tests](football-features.md) · [Held-week validation implementation](v160_science.py) · [Forward repricing implementation](v160_forward.py)

[Archived play efficiency and time-issued availability validation](archived-features.md)

[Trained, sport-only, market and hybrid leaderboards](policy-leaderboard.md) · [Native coverage recovery and The Odds API clock checks](native/README.md) · [Texas Tech–Utah selection and settlement](selected-pair-proof.md) · [Guarded owner qualification](owner-qualification.md)
