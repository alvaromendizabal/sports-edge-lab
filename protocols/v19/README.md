# Janus Forecast · V19

**[Copy a short prompt](short-prompts.md)** for one competition. At each cutoff, compare DraftKings and FanDuel training on the same Kalshi or Polymarket US offer. Use replay to feature historical picks and 2025 validation to freeze the independent lineup. Start with verified work and refresh only what changed. The prompts leave production launch with the owner.

[Construct the targets](target-construction.md) · [Site maintenance](site-maintenance.md) · [V18 guide](../v18/README.md)

Start with the game census and price ledger. Rebuild features and fitted states only where the target, source or input changed. For each final, show the top five frozen models against the complete season record and keep their prospective results separate.

Follow the [four-venue model and market-error protocol](venue-models.md). Train DraftKings and FanDuel on their own lines. Compare separate DraftKings and FanDuel fits on both exchanges at every cutoff. Keep the original native-history recipes as controls. Follow the [training comparison](venue-models.md#compare-the-two-sportsbooks). Select Polymarket US models, policies, delegates and cutoffs on **Kalshi 2025 only**. Freeze and test on **Polymarket US 2026 only**. Use each other venue’s own quotes for selection and testing. Keep historical, validation and verified forward boards separate.

**[Kalshi coverage first](kalshi.md).** Follow [target construction](target-construction.md) for every season, venue and game. Freeze winner, spread and total prices and gaps at all nine cutoffs before fitting. Refresh before selection. Keep each approved shift at its actual pregame time and repeat the comparison without shifts. Never select on test data.

Combine sport features with [the actual line and both quoted payouts](line-inputs.md) in every new candidate. Reprice every supported target at its decision time. Test movement, freshness, interactions and earlier out-of-fold market errors on matched questions. Report training gaps separately.

[Season rules](seasons.md) · Train on 2020–21 through 2024–25. Validate on 2025–26 only. Freeze before testing on 2026–27. Football uses the starting year. No refit on validation or test.

Read the [migration guide](migration.md). Preserve each prior edition and its earned results. V19 supersedes all conflicting season weights and launch templates.

[Injury impact](injuries.md) · [Algorithm requirements](algorithms.md) · [Stories](stories.md)

Run the new studies independently for each competition. Account for all 28 requested scikit-learn methods and count at least 25 genuinely distinct qualifying algorithms for each of spread and total. Publish the complete comparison, including blocked work. Preserve approved Stories during every site update.

**Which model has made the most correct calls on the same games, at this decision time, against this market?** V19 answers that question separately for winners, spreads and totals. The owner starts production by default and may explicitly delegate a particular run.

[Five prompts to copy](short-prompts.md) · [Master directive](master.md) · [Evidence and deployment status](status.md) · [Acceptance checks](acceptance.md)

[Build new features](features.md) · [Football](features.md#football-research) · [Basketball](features.md#basketball-research) · [What this model uses](features.md#what-this-model-uses)

## Choose the project

| Competition | Authoritative directive | Short execution prompt | Official website |
| --- | --- | --- | --- |
| NFL | [NFL owner](nfl/owner.md) | [NFL prompt](nfl/run.md) | [nfl.janusforecast.com](https://nfl.janusforecast.com/) |
| FBS | [College football owner](fbs/owner.md) | [FBS prompt](fbs/run.md) | [cfb.janusforecast.com](https://cfb.janusforecast.com/) |
| NBA | [NBA owner](nba/owner.md) | [NBA prompt](nba/run.md) | [nba.janusforecast.com](https://nba.janusforecast.com/) |
| NCAA Division I men | [Men’s owner](ncaam/owner.md) | [Men’s prompt](ncaam/run.md) | [ncaam.janusforecast.com](https://ncaam.janusforecast.com/) |
| NCAA Division I women | [Women’s owner](ncaaw/owner.md) | [Women’s prompt](ncaaw/run.md) | [ncaaw.janusforecast.com](https://ncaaw.janusforecast.com/) |

Paste one short prompt into the corresponding project chat. The links lead to independent owners. NCAA infrastructure can be shared while each study owns its own fixtures, fits, choices, frozen issues, forecasts and publication receipt.

## What the five projects share

[How the All-Pro Panel votes](caucus.md) · [What to test next](exchange.md) · [Candidate catalog](contracts/exchange.csv) · [Complete game coverage](coverage.md) · [Worker and cost rules](execution.md#workers-cost-and-launch)

**Every project sends and receives research.** Use the shared catalog to identify a model, calibration, decision rule, blend or election worth testing. Refit it with local clocks, local identities and local validation season. Record the result even if it fails. An idea from a different sport cannot displace the local leader without its own evidence.

**Every final has a row.** Compare the incumbent, five selectable roles, direct alternatives, market, previous election and all three All-Pro Panel votes on the same question. Show how much of the schedule each comparison covers and where predictions or grades are missing. Preserve the earlier NFL snapshot of 207 finals. PIT–JAX brings the December 16 ledger to 208. Append each subsequent final once at the next authorized refresh.

**Every release keeps its identity.** Use Cutback #53 for all palettes and icons. Porcelain is the default and reset. Meter one elapsed compute estimate per run and keep the applicable guard separate. The procedure is shared. The results, capabilities and deployed editions remain independently verified.

## Shared additions for the next run

Use [V57 storage and recall](storage.md) with the [Game Center correction](dashboard.md#game-center-identity-and-team-history). The scientific edition remains V19. Use [one project layout](storage.md#one-project-layout) below `~/Janus/`. After cleanup, [refresh the latest verified feature data](storage.md#incremental-feature-refresh) before research. Maintain one current entry per feature. Retain fast, local, time-specific views of all generations through shared data and indexes. The [feature access checks](storage.md#local-feature-access) apply before releasing a redundant copy. Start with the oldest eligible closed generations and retain [search coverage](frontier.md#feature-search-coverage) across storage changes. Each short prompt invokes its updated owner guide. The full additions can also be copied from [NFL](nfl/supplement.md), [FBS](fbs/supplement.md), [NBA](nba/supplement.md), [NCAA men](ncaam/supplement.md) or [NCAA women](ncaaw/supplement.md).

## What changes

- **Nine distinct times** cover T−2d, T−1d, T−2h, T−1h, T−45m, T−30m, T−15m, T−10m and T−5m. One selector per time. Three markets give 27 questions per venue and 108 rows per game. The closest historical pregame observation carries its real timestamp. Only information available by the deadline can support an on-time claim.
- **Four venues** cover Kalshi, Polymarket US, DraftKings Sportsbook and FanDuel Sportsbook. Use The Odds API for the regular sportsbooks. Keep native contracts, controls, terms and denominators distinct.
- **Five selectable policies** make their own supported picks. Every game, including future games, remains visible at every time. A preview retains its label until verification. A missed cutoff stays visible.
- **[Accuracy priorities](accuracy-priorities.md)** apply before every update. For each of spreads and totals, track 66.9%, then 70%, then 75%. Track the 75% winner target independently for each venue. Preserve common-row validation, selection exposure, earlier-only weekly decisions and independent forward results. Separate price analysis from model selection.
- **Every authorized research invocation** delivers visual multicore progress, new or resumed research and a verified GitHub and website update. Preserve the last good edition if publication is partial.

## Read by task

| Decision | Source |
| --- | --- |
| Recover authenticated prior work and interpret a V16 result | [Migration](migration.md) · [Opening evidence](status.md) · [V16 file inventory](contracts/v16-sources.json) |
| Select observations, line and side, including alternate strikes | [Markets and timing](markets.md) · [Machine-readable rules](contracts/policy.json) |
| Build the question ledger and repair gaps at every cutoff | [Target construction](target-construction.md) · [Coverage](coverage.md) |
| Rank five on matched rows and verify genuine forward decisions | [Model selection](models.md) |
| Choose delegates, measure abstentions and compare three votes | [All-Pro Panel](caucus.md) · [NFL-specific history](nfl/caucus.md) |
| Register a receiving trial and return the outcome | [Exchange](exchange.md) · [Trial evidence](contracts/transfer-template.csv) |
| Design, falsify and transfer a finite research batch | [Research plan](frontier.md) · [Trial template](contracts/trial-template.csv) |
| Build the week, game, comparison, team and coverage views | [Dashboard and publishing](dashboard.md) |
| Parallelize useful work, monitor the terminal and verify a release | [Execution](execution.md) · [Receipt template](contracts/receipt-template.json) |
| Run offline checks without provider or production access | [Runnable reference](reference/README.md) · [Acceptance](acceptance.md) |

The current [V16 archive](../v16/README.md) remains available for provenance. This release establishes the procedure and executable reference checks. Only a later authenticated sport return establishes new V19 production performance.
