# NFL Week 13 validation and Week 14 picks

The registered team correction scored **138/192 (71.88%)** on 2026 winner decisions when its settings were chosen before each week using only earlier settlements. Kalshi’s shorter-payout side scored **130/192 (67.71%)** on those same contracts. The model corrects the market probability using how each team performed relative to its earlier prices. It includes eligible 2025 settlements, shrinks small team samples toward zero and freezes before each held week. All 192 graded 2026 winners had signed team orientations.

## Validation through Seattle–Dallas

| Market | Saved weekly incumbent | Matched Kalshi | Best observed model | Best model on certified contracts | Kalshi on certified contracts | Additional correct for 70% on observed |
|---|---:|---:|---:|---:|---:|---:|
| Winner | 126/192 | 130/192 | **139/192 · 72.40%** | 138/191 · 72.25% | 129/191 | 0 |
| Spread | 95/193 | 100/193 | **116/193 · 60.10%** | 108/178 · 60.67% | 91/178 | 20 |
| Total | 105/193 | 101/193 | **112/193 · 58.03%** | 101/175 · 57.71% | 89/175 | 24 |

The best observed column selects a setting after reviewing its held-season score. Across the registered team corrections, the prespecified primary winner was 131/192, the earlier-week selector 138/192 and the best reviewed setting 139/192. The weekly winner’s Wilson 95% interval is 65.13–77.76%. The week-resampled 95% interval for its accuracy difference from the matched control is +0.51 to +8.90 percentage points. Its certified result was 137/191 (71.73%). The season had been studied before these registrations and independent forward evidence for the new model starts with the published Week 14 issues. The best-performing model remains unproven.

For spreads, the calibrated saved Huber/Ridge opinion with an alternate-curve fallback improved the previous best by two correct decisions. The spread selector that chose among those settings using earlier settlements scored 104/193, including 96/178 certified. The totals leader was the held-week probability calibration at penalty 16. Every headline uses one target per game in its market, a fixed shorter-payout comparator on the same ticker and no payout floor or cap.

[Validation scoreboard](validation-scoreboard.csv) · [Winner, spread and total team correction scores](team-residual-scores.csv) · [All 47,520 archived-policy scorecards](confidence-settings.csv.gz) · [Earlier weekly stack](../v15-weekly-expert-aggregation-20261207/)

## Coverage and source clocks

The 2026 denominator covers 193 finals, 579 game-markets, and 578 binary decisions. The NY Giants–Washington winner tied. Of 578 graded decisions, 575 use native quotes verified exactly at T−15 and three use earlier verified pairs accepted by the at-or-before rule. The spread and total families were each graded on every 2026 final. Native market-wide certification establishes the best payout pair across the market. It covers 178 graded spreads and 175 graded totals. Its scope differs from the evidence required to prove one forecasting model best.

Across the 2024–26 census, 993/2,289 completed game-markets have a graded price pair, with 792 exact native, 200 earlier paid-provider grades and one earlier native winner. The 1,296 ungraded rows comprise 855 in 2024, 440 in 2025 and one 2026 tie. A missing historical match retains its fixture, source disposition and any observed clocks. The full 2026 regular-season schedule contains 272 fixtures. Postseason slots become identified as official participants and kickoffs are published.

[Every registered historical game-market and original clocks](all-registered-game-markets.csv) · [Every ungraded game-market](every-ungraded-game-market.csv) · [2026 fixture census](all-2026-fixtures.csv)

## Pregame commitments

The owner cards show all 48 named picks for December 7–14 Pacific. Three are preserved issues for Seattle’s 36–10 win over Dallas. The 45 remaining picks cover all 15 upcoming games. At 9:47:19 p.m. Pacific on December 7, the newly validated weekly team model independently issued 45 challenger picks on the same 15 future fixtures. The 28 fresh two-sided quotes and 17 retained signed pairs have separate, original timestamps and source digests. The challenger records preserve the quote, preceding board issue, model freeze and actual new issue. Future results enter a historical-cutoff score only if both the contract and its cutoff qualification match.

[Owner dashboard and weekly cards](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/) · [All 45 challenger picks and timestamps](week14-challenger-issues.csv) · [Sealed issue receipt](week14-issue-receipt.json)

## Execution

Download the self-contained validation executable and run it with standard Python 3.9 or later. It verifies the bundled input digest, recomputes all 27 winner policies week by week, reprices the registered spread leader and scores the saved weekly-calibrated totals probabilities. It prints 993/993 quote checks, 13 weekly counters and the six scorecards. The owner launcher also runs acquisition, live boards and the broader research suite.

```bash
printf '%s  %s\n' 0614f1c42d196dbed0addb0f7be13e426786bdd7c8894247bf3cd4699156974a nfl_v15_validation.pyz | sha256sum -c - && python3 nfl_v15_validation.pyz
```

[Download validation executable](nfl_v15_validation.pyz) · [Readable execution code](portable_main.py) · [Current owner command and qualification](../../../../../protocols/v15/nfl/owner.md)

The two new registrations evaluated 23,760 saved-opinion settings, 81 market-specific team correction settings and a separate adaptive selector in each market. Original forecast fits were reused. The independent audit matched 18,428 exported pick rows to their tickers and quote clocks, checked all 47,520 saved-policy cohort scorecards, and recounted 180 summaries. Inverting all 42 Week 13 outcomes preserved 17,306 prespecified or earlier-frozen decisions and all 78 published freeze records.

[Original confidence registration](registration.md) · [Team correction registration](team-residual-registration.md) · [Independent verification](independent-audit.json) · [Team calibration code](team_residual.py) · [Saved-forecast replay code](source_confidence.py) · [Clock-inversion test](verify_replay.py)
