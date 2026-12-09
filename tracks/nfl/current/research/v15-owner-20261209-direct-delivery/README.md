# NFL V15 · verified owner recovery, current picks and complete deadline review

**Season and quote snapshot: December 8, 2026, Pacific. Native release verified December 9, 08:05:39 UTC.** The recovered production run completed **7/7 stages, 63/63 substages and 29,418/29,418 scientific tasks with zero execution failures**. The published board now includes a separately verified refresh of **45 selections for 15 fixtures**, using The Odds API with `bookmakers=kalshi` and standard plus alternate lines. The season review retains **all 193 completed regular-season fixtures**. Winners exceed 70% on the reviewed exact panel; spread and total accuracy remain below the target. [Production receipt](verified-production.json) · [Quote-refresh receipt](current-quote-refresh.json)

[Forecast desk](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/) · [All deadlines and top five](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/all-deadlines.html) · [All 18 weeks](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/weekly-matchups.html) · [Every completed game](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/season-review.html) · [Latest issued picks and clocks](../../upcoming-game-cards/current-issued-picks.csv)

## Season validation on the selected Kalshi contracts

The following results are **held-out game predictions ranked after reviewing the 2026 season**. They establish the best accuracy observed in the registered comparison. They do not establish an independently proven best policy. Each model and its fixed control receives the same games, selected contracts, settlement terms and eligibility rules within a row. No training accuracy appears in this report. [Full scorecard, intervals and exposure labels](validation-scorecard.csv)

| Price evidence | Market | Correct / graded | Accuracy | Matched shorter-payout control | Additional correct for 70% |
|---|---|---:|---:|---:|---:|
| Latest at or before T−15 | Winner | 139/192 | 72.40% | 130/192 | 0 |
| Latest at or before T−15 | Spread | 116/193 | 60.10% | 100/193 | 20 |
| Latest at or before T−15 | Total | 122/193 | 63.21% | 101/193 | 14 |
| Exact T−15 | Winner | 138/191 | 72.25% | 129/191 | 0 |
| Exact T−15 | Spread | 115/192 | 59.90% | 99/192 | 20 |
| Exact T−15 | Total | 122/192 | 63.54% | 101/192 | 13 |
| Certified exact T−15 | Winner | 138/191 | 72.25% | 129/191 | 0 |
| Certified exact T−15 | Spread | 108/178 | 60.67% | 91/178 | 17 |
| Certified exact T−15 | Total | 111/175 | 63.43% | 89/175 | 12 |

The 95% Wilson intervals on the exact panels are **65.51–78.12% for winners, 52.83–66.57% for spreads and 56.53–70.02% for totals**. These intervals describe the fixed graded samples. They are not adjusted for selecting a policy from thousands of settings, and they do not establish independent forward performance. The 70% gap is `max(0, ceil(0.70 × graded) − correct)` on each fixed denominator. [Calculation inputs](validation-scorecard.csv)

All **193 fixtures have verified at-or-before-T−15 prices** across the three markets. The Giants–Washington tie leaves 192 binary team-winner grades. Exact quotes cover 192 fixtures: Dallas–Seattle has a verified earlier quote **4 minutes 24 seconds before T−15**; the next provider clock is **36 seconds after** the deadline. That later observation does not become exact-cutoff evidence. Missing entire-menu proof further reduces the certified spread and total populations. [Every missing row and evidence class](../v15-owner-20261208-weekly-ensembles/deadline-exceptions.csv)

For an identical fixture denominator across all three exact markets, the 191-game panel scores **138 winners, 114 spreads and 121 totals**, against controls **129, 98 and 101**. The separate 165-game panel with certified evidence in all three markets scores **118, 99 and 104**, against **109, 85 and 83**. These common panels are additional comparisons; they do not replace the complete fixture audit or the per-market populations. [Exact common panel](../v15-owner-20261208-weekly-ensembles/README.md) · [Certified common panel](validation-scorecard.csv)

### What observed, exact and certified mean

**Observed at or before T−15** uses the latest admissible paired snapshot no later than scheduled kickoff minus 900 seconds. The bookmaker update must not be later than the snapshot. Earlier usable observations remain labeled with their true age. **Exact T−15** requires evidence of the native state at the precise reference. **Certified exact** additionally proves that the chosen pair is best across the competing native menu. Certification concerns contract selection and evidence coverage; it does not certify model skill. [NFL timing rules](../../../../../protocols/v15/nfl/owner.md) · [Selection contract](../../../../../protocols/v15/target.md)

For spreads and totals, the selector chooses the native pair with the **highest lower gross payout across both opposing purchases**, with no floor or cap. Both sides belong to the same contract. The control takes the shorter-payout side on that selected contract; an exact payout tie selects canonical native NO. Native settlement terms are retained, without introducing sportsbook pushes. Winner contracts retain their separate identity and tie convention. [V15 contract](../../../../../protocols/v15/target.md)

## Five days, one day, one hour and fifteen minutes

The dashboard now exposes **42 market and price populations and 210 top-five rows**, including strict deadlines, on-time-first comparisons and nearest-pregame comparisons. A later pregame price is explicitly marked when one of the latter comparisons permits it. It never fills an exact or strict historical gap. [All deadline coverage](../../upcoming-game-cards/deadline-coverage-current.csv) · [Top five and model inputs](../../upcoming-game-cards/reviewed-top-five.csv)

| Strict deadline | Winner, model / control | Spread, model / control | Total, model / control |
|---|---:|---:|---:|
| Five days | 127 / 122 of 184 | 100 / 81 of 181 | 112 / 95 of 181 |
| One day | 128 / 123 of 185 | 106 / 97 of 185 | 120 / 91 of 185 |
| One hour | 130 / 122 of 185 | 121 / 109 of 191 | 122 / 109 of 191 |
| At or before fifteen minutes | 139 / 130 of 192 | 116 / 100 of 193 | 122 / 101 of 193 |

The latest merged ballot outputs were matched to the published historical ledger by fixture, native contract and quote time. All **7,989 leader decisions** and **39,945 ranked ballots** passed those bindings. The generated pages now agree with the **106/185 strict one-day spread result**, including the individual game ledger. All **2,730 weekly rank rows** were synchronized from those ballots. Original source issue clocks were preserved. [Publication verification](../../upcoming-game-cards/forecast-desk-source-verification.json)

The regular-season schedule contains **272 fixtures: 193 completed and 79 remaining**. All 18 weeks are accessible. The broader inventory preserves 49 preseason fixtures separately, and the 13 postseason format slots remain pending participant identification; they are not invented matchups or graded games. [Official fixture inventory](../../upcoming-game-cards/official-fixtures.csv) · [Postseason slots](../../upcoming-game-cards/postseason-slots.csv)

## Which models make the current picks?

The published winner selections use the **team-residual winner model**. Spread selections use **calibrated Huber/Ridge with its registered decision and fallback policy**. Total selections already use the **reversed Extra Trees policy**. “Primary” means the policy used to make the displayed issue. The dated point-score estimate remains attached to its own original score distribution and issue time. [Current issues](../../upcoming-game-cards/current-issued-picks.csv) · [Model review and fallback audit](../v15-owner-20261208-weekly-ensembles/README.md)

The former **6 / 6 / 11** display referred to **Week 1 totals, each out of 16**: six correct for the weekly selector, six for the fixed shorter-payout control and eleven for the ordinary T−120 score law with 2025 calibration. The ordinary model's full exact-season record is **118/192**. The reversed policy's **122/192** consists of **114/180 direct decisions plus 8/12 fallbacks**. Restoring all twelve archived Week 13 direct forecasts changes that policy replay to **120/192**. The complete fallback rule is therefore part of the reported policy. [Ordinary and reversed model evidence](../v15-owner-20261208-weekly-ensembles/README.md)

The certified-total population has its own reviewed leader at **111/175**. The promoted exact-season total policy scores **110/175** on that same certified cohort. A population-specific high score is not silently substituted for the policy that issued the current picks. [Certified rankings](../../upcoming-game-cards/reviewed-top-five.csv)

## Weekly freezing and independent evidence

The registered runtime weekly policy is preserved as a separate comparison. On the latest observed panels it scores **126/192 winners, 95/193 spreads and 105/193 totals**, against controls **130/192, 100/193 and 101/193**. Its selections use earlier settled games. Earlier studies include different registered weekly electorates, so their results are not merged into this runtime policy. [Verified production](verified-production.json) · [Runtime validation by season and population](../../upcoming-game-cards/current-weekly-frozen-validation.csv)

The promoted season-selected policies still have **zero independently settled exact-cutoff forward grades**. Their current-season nomination retains its exposure even where each game's underlying features and forecasts exclude future information. Genuine earlier-week selection, retrospective season selection and an independently issued forward record answer different questions. [Acceptance rules](../../../../../protocols/v15/acceptance.md)

An independently locked two-season ranking also remains provisional. The recovered **2024 Kalshi panels contain zero verified targets**. In 2025, verified graded targets cover **138/285 winner, 146/285 spread and 131/285 total fixture slots**. Those are coverage counts, not correct-pick totals. The report does not substitute training performance for the missing historical validation. [Historical coverage](verified-production.json)

## What was actually reevaluated

The recovered archive replay checked **36,228 settings across 64 families**: 10,264 winner, 13,908 spread and 12,056 total settings. It reconstructed 144,912 model/control scorecards and checked 724,560 archived fields. The original exact-T−15 decisions matched zero earlier contracts **and clocks** at five days, one day or one hour, so those horizons use their separately reconstructed policies. [Archive replay and clock binding](../v15-owner-20261208-weekly-ensembles/README.md)

The latest ensemble study reused **144 joint-score, 192 market-residual and 45 line-movement settings**. It checked 3,043,809 component decisions, tested 56 ensemble configurations plus a weekly election and produced **2,394 scorecards and 1,008 family-removal comparisons**. No season leader improved. A five-day spread ensemble entered the top five at **99/181**, compared with **100/181 for the incumbent and 81/181 for the control**. It gained 30 calls and lost 31 against the incumbent; the week-bootstrap interval for that difference crosses zero. Negative comparisons remain part of the evidence. [Study, controls and uncertainty](../v15-owner-20261208-weekly-ensembles/README.md) · [Evidence counters](../v15-owner-20261208-weekly-ensembles/evidence.json)

The preceding line-movement comparison produced the **106/185 strict one-day spread leader**, up from 105/185. It gained 22 calls and lost 21 against the prior leader; its earlier-week election scored 97/185. The cross-project review reproduced five FBS adaptations on local NFL targets, and no incoming rule displaced an exact leader. The latest ensemble review read the 240-entry transfer register and found no new external entries beyond that input. The newly verified production receipt separately records **488 estimator fits**; fit counts, repriced decisions, recovered source observations and validation grades remain distinct operations. [One-day and transfer study](../v15-owner-20261208-line-movement/README.md) · [Production accounting](verified-production.json)

## Current pregame board: December 8–15 Pacific

The fresh subscription operation completed at **11:51:11 p.m. Pacific on December 8**. It made 16 wire requests covering 15 provider events, with no transport failures or throttling. The provider reported 70 subscription credits. Standard winner, spread and total markets and alternate spreads/totals were requested. Fourteen fixtures returned usable current Kalshi offers. [Refresh receipt](current-quote-refresh.json)

**Forty-two issues** use quotes from **11:51:05 p.m. Pacific**, issued at **11:51:11 p.m. Pacific**. The three **Chargers–Raiders** selections retain the authenticated **December 7, 1:40:56 p.m. Pacific quote** and **December 8, 1:32:58 p.m. Pacific issue**. Its current provider response contained no usable Kalshi book. Those selections remain explicitly last known, rather than receiving the latest refresh time. [Every current issue](../../upcoming-game-cards/current-issued-picks.csv)

These are **latest available pregame issues**, not claims of exact-T−15 issuance. The refresh did not start an owner main run, change the production completion pointer or schedule a future wait. The quote-refresh receipt is independent of the executable's native qualification status. [Operation boundaries and clocks](current-quote-refresh.json)

## Completed execution and remaining source work

The newest verified production return is `20261209T071753Z-0e7dba5c88`, completed at **11:34:13 p.m. Pacific on December 8**. Verification checked **44,597 returned members** against the manifest. All available scientific tasks finished; the source queue remains resumable. [Verification receipt](verified-production.json)

| Stage | Completed substages |
|---|---:|
| Recover | 3/3 |
| Establish targets | 3/3 |
| Issue previews | 3/3 |
| Recover evidence | 4/4 |
| Grade | 8/8 |
| Check policies | 8/8 |
| Publish | 34/34 |
| **Total** | **63/63** |

The **44 evidence gaps and 631 deferred source jobs are task records**, not 675 missing 2026 games. Among those 675 registered source records, 235 already have an observed grade from verified evidence; 440 still lack the requested observed grade across the source queue. Current 2026 at-or-before-T−15 prices cover all 193 completed fixtures. Earlier seasons and stronger evidence classes retain their own gaps. [Source dispositions](verified-production.json)

The separate strict early-deadline audit has **66 missing price cells**. Searches checked 4,311 stored Odds API receipts, 37,212 checkpoint frames and eight weekly archives without recovering another admissible pair. Sixty-four cells concern contracts open at the target but missing paired-price evidence. Chicago–Green Bay's spread and total markets first opened **26 hours 6 minutes after the five-day target**, accounting for the other two. Missing historical evidence is reported explicitly; it does not cause unrelated research to wait. [Every early-price cell](../v15-owner-20261208-weekly-ensembles/early-market-audit.csv)

## Owner delivery and qualification status

The qualified direct-delivery release is **`4838e957030c`**, with executable SHA-256:

```text
4838e957030cd4198624281f8fb0d0d2cd981c134b7273aafc0ffb5621287f6d
```

**Native cold and warm qualification passed for these exact bytes.** Both runs completed **7/7 stages and 63/63 substages with zero execution failures**, each repricing 579 saved forecasts and replaying 36,228 archived settings. The study outputs and original issue hashes matched across passes. The 70,312,959-byte S3 executable was downloaded independently and matched its full SHA-256. The production completion pointer remained unchanged, and the main run was not launched. [Exact-release qualification and readback](qualification.json)

The owner's private deliverables are `NFL_V15_FULL_OWNER_4838e957030c.pyz`, `run_nfl_4838e957030c.py` and `NFL_V15_4838e957030c_Source.zip`. This public report identifies their filenames and digest; it does not publish the runtime archives, raw licensed feeds, active model recipes or private execution locations. The executable, source archive and guarded launcher are installed and verified in the owner Space. The owner launches the next main run.

The public dashboard was rebuilt from source-bound evidence, including the missing all-deadlines page, the refreshed issued records, synchronized weekly ballots and explicit best-observed/weekly-frozen distinctions. Public display names summarize model families and inputs; exact recipe settings remain in the private evidence. [Source verification](../../upcoming-game-cards/forecast-desk-source-verification.json) · [Publication boundary](../../../../../docs/PUBLICATION_BOUNDARY.md)
