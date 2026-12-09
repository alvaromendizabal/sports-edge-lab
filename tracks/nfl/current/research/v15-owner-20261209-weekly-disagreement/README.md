# NFL V15 · December 9 review, current picks and complete execution progress

**The strict one-day spread leader improved to 114/185 correct (61.62%), from 106/185.** On those same contracts, the fixed shorter-payout control scored 97/185. A separate policy elected using earlier settled weeks scored 112/185 (60.54%). The new comparison tested 24 variants plus one weekly election across all 42 market and price populations. It produced eight new top-five placements and one improved population leader. [Top five](top-five.csv) · [All 1,050 aggregate scorecards](study-scorecards.csv) · [Paired audit](paired-validation.json)

The **December 9–16 Pacific board** now includes 45 selections across all 15 scheduled fixtures. Forty-two selections were issued on the new capture; three Chargers–Raiders selections retain their original clocks. The new verified production run completed before this separate quote refresh. This publication distinguishes the production result, research result, current quotes and qualified executable. [Production](verified-production.json) · [Quote capture](current-quote-refresh.json)

[Forecast desk](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/) · [One-day spread comparison](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/all-deadlines.html?basis=strict&deadline=T-1d&market=spread) · [193-game ledger](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/season-review.html?basis=strict&deadline=T-1d&market=spread) · [All 18 weeks](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/weekly-matchups.html) · [Current issued picks](../../upcoming-game-cards/current-issued-picks.csv)

## New validation: disagreement-calibrated weekly policy

The study uses the existing chronological weekly votes from three model families: joint scores, native market residuals and line movement. It learns from how those families previously disagreed with the fixed shorter-payout control. Each held week uses only eligible earlier settlements for its market. Exact and certified comparisons inherit the strict T−15 fit rather than fitting separately to the smaller evaluation subset. The private registration fixes the finite variants and family-removal comparisons before scoring; the public report uses coarse model-family aliases and stable opaque identifiers. [Registration hash and verification counters](evidence.json) · [Weekly freeze clocks](weekly-freezes.csv) · [Family-removal comparisons](family-ablations.csv)

| Strict one-day spread comparison | Correct / graded | Accuracy | Additional correct for 70% |
|---|---:|---:|---:|
| Best observed new variant | 114/185 | 61.62% | 16 |
| Earlier-week election | 112/185 | 60.54% | 18 |
| Previous population leader | 106/185 | 57.30% | 24 |
| Same-contract shorter-payout control | 97/185 | 52.43% | 33 |

The new leader gains **44 calls and loses 36** against the previous leader: eight net additional correct calls, or **4.32 percentage points**. Against the fixed control, it is uniquely correct on 45 games and uniquely wrong on 28. The leader's 95% Wilson interval is **54.45–68.33%**. The weekly election's interval is **53.35–67.30%**. A separate 10,000-replicate whole-week bootstrap across 13 held weeks gives a **−7.25 to +15.64 percentage-point** interval for the new leader's difference from the prior leader. That interval crosses zero. These are conditional comparisons of the reviewed policies; the intervals do not correct for selecting a winner from the search. [Paired calculation and uncertainty method](paired-validation.json)

The five new strict one-day spread placements occupy that population's top five. Three additional placements enter strict five-day spreads, where the best new result ties the incumbent at **100/181**. The full study preserves its zero and negative results: **1,050 scorecards, 756 family-removal comparisons, 546 weekly freezes, 57,426 feature-clock checks, 468 future-outcome mutation checks and 1,119 exact/certified subset checks**. It reused 39,945 incumbent ranked ballots, made no paid source requests and fitted no new base estimators. Learning the weekly reliability policy is recorded separately from a base-estimator fit. [Complete study counters](evidence.json)

The **114/185 result is the best observed current-season variant**. The **112/185 result is the earlier-week election**. Both retain the component-bank and study-design exposure described in the registration. Neither establishes independently issued forward skill: the new study has **zero independently settled grades**. Source features available before kickoff and a retrospective choice made after seeing season outcomes have separate clocks and separate interpretations. [V15 acceptance contract](../../../../../protocols/v15/acceptance.md)

## Current-season Kalshi validation

All **193 completed regular-season fixtures** remain visible. The latest verified at-or-before-T−15 population has prices on all 193 fixtures; the Giants–Washington tie leaves 192 binary winner grades. Exact quotes cover 192 fixtures. Dallas–Seattle's eligible prior observation is 4 minutes 24 seconds before T−15, and the next observed provider clock is 36 seconds late. The historical exact and certified populations retain their own evidence requirements. [Every fixture and population](fixture-census.csv) · [Every ungraded or missing population row](missing-fixtures.csv)

| Price evidence | Market | Correct / graded | Accuracy | Matched control | Additional correct for 70% |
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

These are validation-game predictions with retrospective season-selection exposure. Each policy and its control use the same eligible games, native contracts, signed terms and settlement rules within a row. Certified coverage establishes the menu-wide contract choice, not predictive skill. The certified-total population's own 111/175 leader is distinct from the current promoted exact-season total policy's 110/175 on that same cohort. The detailed scorecard includes Wilson intervals and identical-control denominators. [Validation scorecard](validation-scorecard.csv) · [All 42 populations](deadline-coverage.csv)

The native spread and total selector independently maximizes the smaller gross payout across the two sides of one contract, without a floor or cap. The shorter-payout control takes the more expensive side of that same contract; an exact payout tie uses native NO. Original observed, exact and certified evidence remains separate. A later pregame comparison cannot fill a strict or exact historical gap. [Selection rules](../../../../../protocols/v15/target.md) · [NFL owner rules](../../../../../protocols/v15/nfl/owner.md)

The runtime weekly policy also retains its own results: **126/192 winners, 95/193 spreads and 105/193 totals** on the observed panels, versus 130/192, 100/193 and 101/193 for its matched controls. It is separate from the new one-day election and the season-selected displayed leaders. [Runtime policy scorecards](../../upcoming-game-cards/current-weekly-frozen-validation.csv)

## The actual current picks and their clocks

There are no fixtures scheduled on December 9 in the verified calendar. All 15 fixtures scheduled from **December 9 through December 16 Pacific** appear in the board. The official full regular-season inventory still contains 272 fixtures, including 193 completed and 79 remaining; postseason slots remain separately identified until participants and times are established. [Official fixture inventory](../../upcoming-game-cards/official-fixtures.csv) · [Postseason slots](../../upcoming-game-cards/postseason-slots.csv)

The bounded quote capture used the existing The Odds API subscription with `bookmakers=kalshi`, requesting winner, spread, total and alternate spread/total markets. It completed at **1:11:36 a.m. Pacific on December 9**, after 16 wire requests covering 15 provider events. Fourteen fixtures returned usable current Kalshi offers. The provider reported 70 credits; there were no transport failures or throttling events. [Quote-refresh receipt](current-quote-refresh.json)

The **42 new selections** use quotes observed at **1:11:11 a.m. Pacific**, and were issued at **1:11:36 a.m. Pacific**. The three **Chargers–Raiders** selections preserve the **December 7, 1:40:56 p.m. Pacific quote** and **December 8, 1:32:58 p.m. Pacific issue**. Their current provider response had no usable Kalshi offers. Their original clocks remain intact, with the new capture check shown separately. [Every issued selection and clock](../../upcoming-game-cards/current-issued-picks.csv)

The current winner issues use team residuals; current spreads use calibrated Huber/Ridge; current totals use reversed Extra Trees. The one-day historical comparison now has the disagreement-calibrated leader shown above. Dated point-score estimates retain their own original score-model issue times. The ordinary 2025-calibrated T−120 total model scored 118/192 exact; the promoted reversed policy's 122/192 includes 114/180 direct decisions and 8/12 fallbacks. The old Week 1 totals display **6 / 6 / 11** counted the weekly selector, fixed control and ordinary reviewed model, each out of 16. [Model roles and fallback evidence](../v15-owner-20261209-direct-delivery/README.md)

## Fifteen newly issued one-day spread previews

The new **114/185 one-day policy now supplies 15 separately issued spread forecasts**, visible beside the current three-market selections on the forecast desk and weekly view. Its selection clock is **December 9, 1:27:26.868093 a.m. Pacific**, and all 15 original issue clocks are **1:27:27.251322 a.m. Pacific**. These are early previews issued before their one-day targets. They are not exact one-day snapshots or independent settled results. [All 15 previews and clocks](../../upcoming-game-cards/one-day-preview-picks.csv) · [First-issue receipt](../../upcoming-game-cards/one-day-preview-receipt.json)

Fourteen forecasts use the authenticated **1:11:11 a.m. Pacific** quotes from the existing capture. The new Chargers–Raiders policy issue uses the earlier **December 7, 1:40:56 p.m. Pacific quote**, available at **1:41:11.385574 p.m. Pacific**. This newly issued policy forecast has its own December 9 issue time; the three current primary Chargers–Raiders picks continue to retain their older December 8 issue clocks. The new model made no additional provider requests. The source and issue clocks remain distinct, and the separate previews do not replace any of the 45 current primary selections. [Preserved primary picks](../../upcoming-game-cards/current-issued-picks.csv)

The selected one-day policy combines the **joint-score and native-market-residual weekly decisions** with earlier-settled reliability of their agreement or disagreement with the same-contract shorter-payout control. It omits the line-movement family. Each forecast retains its training information freeze, earlier eligible settlement count, selection time, issue time and nominal target. Its current independent settled record remains **0**. [Coarse model descriptions and provenance](../../upcoming-game-cards/reviewed-model-details.json)

The top-five view now distinguishes the variants by their input families, smoothing strength and treatment of earlier weeks. The complete model-description catalog covers all **24 fixed variants plus the separate earlier-week election**. Light smoothing responds more to the observed context outcomes; strong smoothing stays closer to earlier control reliability when that context has little evidence. Recent weighting emphasizes nearer earlier weeks, while all-history weighting treats eligible earlier weeks equally. Every fit still excludes held and later settlements. Exact numerical settings and private transforms remain in the owner package.

| Strict one-day spread rank | Correct / graded | Input families | Smoothing and earlier-week weighting |
|---|---:|---|---|
| 1 | 114/185 | Joint score + native market residual | Light smoothing; recent earlier weeks emphasized |
| 2 | 112/185 | Earlier-week election among the 24 variants | Context, smoothing and history weighting follow the variant elected before the held week |
| 3 | 110/185 | Joint score + native market residual | Moderate smoothing; recent earlier weeks emphasized |
| 4 | 110/185 | Joint score + native market residual + line movement | Light smoothing; all eligible earlier weeks weighted equally |
| 5 | 109/185 | Joint score + native market residual + line movement | Light smoothing; recent earlier weeks emphasized |

All five use the same **185 contracts** and **97/185 shorter-payout control**. The table describes observed historical validation and the registered weekly fitting process. Current-season selection exposure remains, including for the promoted fixed variant. [Complete ranked evidence](top-five.csv)

## Completed production and visible progress

The newest verified production return is **`20261209T082658Z-44f441377d`**, completed at **12:43:16 a.m. Pacific on December 9**. Its manifest is `c400a83b388bbd9180d51e2aae5929369d20f03d8b737641b2336fa5446a1e46`. Verification checked all **44,597 members**. The run finished **7/7 stages, 63/63 substages and 29,418/29,418 scientific task records with zero execution failures**. [Verified production receipt](verified-production.json)

The dashboard now exposes all **63 real substage names and completion clocks**, grouped under the seven execution stages. These are records of the completed invocation. The later quote capture and new registered study have their own receipts and are not substituted for the production completion time. [Completed progress history](../../upcoming-game-cards/current-stage-progress.json)

The source register preserves **44 evidence gaps and 631 deferred historical-source records**. These counts are task records, not missing current-season games. They do not indicate an active waiting process. Historical 2024 Kalshi validation remains unpopulated; the 2025 panels remain partial. The two-season proven-best ranking therefore remains provisional. Current at-or-before-T−15 prices cover all 193 completed 2026 fixtures. The strict early-deadline audit separately retains 66 missing paired-price cells. [Source dispositions](verified-production.json) · [Strict early-price audit](early-market-audit.csv)

## Owner executable and execution code

**`ae9796249c1c` is the current independently qualified owner executable.** Native cold and warm qualification each completed **7/7 stages and 64/64 substages with zero execution failures**, verified on **December 9, 1:52:02 AM Pacific**. The study outputs and original issued records matched across both native passes. The production pointer remained unchanged, and no main owner run was launched by this qualification. The complete uploaded executable was independently read back and matched this SHA-256:

```text
ae9796249c1c6fa3dd5900be09063551f74ec98b91012acdfffae740f43502ff
```

The owner Space contains six verified deliverables:

| Delivered file | Purpose |
|---|---|
| `NFL_V15_FULL_OWNER_ae9796249c1c.pyz` | Complete owner executable |
| `run_nfl_ae9796249c1c.py` | SHA-256-guarded launcher |
| `NFL_V15_ae9796249c1c_Source.zip` | Complete execution source |
| `NFL_V15_ae9796249c1c_RUN.md` | Owner run instructions |
| `Validation_Results_ae9796249c1c.zip` | Validation evidence and results |
| `NFL_V15_ae9796249c1c_Receipt.json` | Exact delivery receipt and hashes |

The executable package contains **174 runtime Python modules across 407 members**. The validation-results ZIP contains **579 members**. The owner launches the next main run. These filenames identify the delivered owner files; private execution paths, runtime archives and active recipes remain in owner storage. [Exact native qualification proof](qualification.json)

The new qualification has **64 substages** because the new registered study is incorporated into the owner package. The last completed production remains **`20261209T082658Z-44f441377d`**, with its actual **63/63-substage** history and original completion time. Package qualification does not rewrite production, quote or forecast issue clocks. [Original completed production progress](../../upcoming-game-cards/current-stage-progress.json)

## Publication verification

The renderer bound all **39,945 merged top-five ballots**, including **7,989 leader ballots**, to the previously published fixture, native ticker and quote clock. It synchronized all 42 population summaries, 210 top-five rows and 2,730 weekly rank rows. The strict one-day spread summary, five models, 193-fixture ledger and weekly results now agree on **114/185**. Prior issues were preserved. [Source-binding receipt](../../upcoming-game-cards/forecast-desk-source-verification.json)

The board window uses the actual publication/capture date independently of issue times. Retained issues are identified by their explicit source disposition; a fresh quote with a different timestamp is not mislabeled merely because another fixture has a newer quote. Source publication, website deployment, quote acquisition, scientific validation and native executable qualification remain separately verifiable events. [Publication boundary](../../../../../docs/PUBLICATION_BOUNDARY.md)

The separate preview publication matches all 15 original issue identities and clocks to their authenticated spread contracts. All 45 primary selections remain byte-identical to the preceding publication, as do all 8,106 historical ledger rows. Only descriptive metadata changed in the 210 historical top-five records. The model descriptions cover 24 fixed variants and the separate weekly election. Local source checks verify links, publication scope, syntax and deterministic generation; hosted browser validation is reported separately. [Preview publication review](preview-publication-review.json)
