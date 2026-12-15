# Janus Forecast · V18

Apply the [four-venue model and market-error protocol](venue-models.md) to new studies. For Polymarket US only, validate and select on FanDuel’s 2025–26 quotes alone. Freeze the choices and test on 2026–27 Polymarket US contracts alone. Use each other venue’s own quotes in both phases. Compare sport-only, market and error-corrected models. Preserve historical, validation and verified forward boards separately.

**[Kalshi coverage first](kalshi.md).** Before training or selection, recover winner, spread and total prices for every game at all ten cutoffs in 2025–26 validation and 2026–27 testing. Archive both ledgers and report gaps separately. Keep all four venues. Never select on test data.

[Use the actual line and both quoted payouts as model inputs](line-inputs.md) in training and at inference. Reprice every supported target at its cutoff. Test price-free, line-only, paired-price, movement and interaction variants chronologically. Report gaps in historical training prices separately.

[Season rules](seasons.md) · Train on 2020–21 through 2024–25. Validate on 2025–26 only. Freeze before testing on 2026–27. Football uses the starting year. No refit on validation or test.

Read the [migration guide](migration.md). Preserve each prior edition and its earned results. V18 supersedes all conflicting season weights and launch templates.

[Injury impact](injuries.md) · [Algorithm requirements](algorithms.md) · [Stories](stories.md)

Run the new studies independently for each competition. Account for all 28 requested scikit-learn methods and count at least 25 genuinely distinct qualifying algorithms. Publish the complete comparison, including blocked work. Preserve approved Stories during every site update.

**Which model has made the most correct calls on the same games, at this decision time, against this market?** V18 answers that question separately for winners, spreads and totals. The owner starts production by default and may explicitly delegate a particular run.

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

[How the caucus votes](caucus.md) · [What to test next](exchange.md) · [Candidate catalog](contracts/exchange.csv) · [Complete game coverage](coverage.md) · [Worker and cost rules](execution.md#workers-cost-and-launch)

**Every project sends and receives research.** Use the shared catalog to identify a model, calibration, decision rule, blend or election worth testing. Refit it with local clocks, local identities and local validation season. Record the result even if it fails. An idea from a different sport cannot displace the local leader without its own evidence.

**Every final has a row.** Compare the incumbent, five selectable roles, direct alternatives, market, previous election and all three caucuses on the same question. Show how much of the schedule each comparison covers and where predictions or grades are missing. Results on 207 NFL games belong to the NFL snapshot alone.

**Every release keeps its identity.** Use Cutback #53 for all palettes and icons. Porcelain is the default and reset. Meter one elapsed compute estimate per run and keep the $200 guard separate. The procedure is shared. The results, capabilities and deployed editions remain independently verified.

## Shared additions for the next run

Use [V57 storage and recall](storage.md) with the [Game Center correction](dashboard.md#game-center-identity-and-team-history). The scientific edition remains V18. Use [one project layout](storage.md#one-project-layout) below `~/Janus/`. After cleanup, [refresh the latest verified feature data](storage.md#incremental-feature-refresh) before research. Maintain one current entry per feature. Retain fast, local, time-specific views of all generations through shared data and indexes. The [feature access checks](storage.md#local-feature-access) apply before releasing a redundant copy. Start with the oldest eligible closed generations and retain [search coverage](frontier.md#feature-search-coverage) across storage changes. Each short prompt invokes its updated owner guide. The full additions can also be copied from [NFL](nfl/supplement.md), [FBS](fbs/supplement.md), [NBA](nba/supplement.md), [NCAA men](ncaam/supplement.md) or [NCAA women](ncaaw/supplement.md).

## What changes

- **Ten distinct times** cover T−5d, T−2d, T−1d, T−2h, T−1h, T−45m, T−30m, T−15m, T−10m and T−5m. One selector per time. The closest historical pregame observation carries its real timestamp. Only information available by the deadline can support an on-time claim.
- **Four venues** cover Kalshi, Polymarket US, DraftKings Sportsbook and FanDuel Sportsbook. Use The Odds API for the regular sportsbooks. Keep native contracts, controls, terms and denominators distinct.
- **Five selectable policies** make their own supported picks. Every game, including future games, remains visible at every time. A preview retains its label until verification. A missed cutoff stays visible.
- **[Accuracy priorities](accuracy-priorities.md)** apply before every update. For each of spreads and totals, track 66.9%, then 70%, then 75%. Track the 75% winner target independently for each venue. Preserve common-row validation, selection exposure, earlier-only weekly decisions and independent forward results. Separate price analysis from model selection.
- **Every invocation** delivers visual multicore progress, new or resumed research and a verified GitHub and website update. Preserve the last good edition if publication is partial.

## Read by task

| Decision | Source |
| --- | --- |
| Recover authenticated prior work and interpret a V16 result | [Migration](migration.md) · [Opening evidence](status.md) · [V16 file inventory](contracts/v16-sources.json) |
| Select observations, line and side, including alternate strikes | [Markets and timing](markets.md) · [Machine-readable rules](contracts/policy.json) |
| Reconcile schedules and repair one-hour and five-day gaps | [Coverage](coverage.md) |
| Rank five on matched rows and verify genuine forward decisions | [Model selection](models.md) |
| Choose delegates, measure abstentions and compare three votes | [Caucus](caucus.md) · [NFL-specific history](nfl/caucus.md) |
| Register a receiving trial and return the outcome | [Exchange](exchange.md) · [Trial evidence](contracts/transfer-template.csv) |
| Design, falsify and transfer a finite research batch | [Research plan](frontier.md) · [Trial template](contracts/trial-template.csv) |
| Build the week, game, comparison, team and coverage views | [Dashboard and publishing](dashboard.md) |
| Parallelize useful work, monitor the terminal and verify a release | [Execution](execution.md) · [Receipt template](contracts/receipt-template.json) |
| Run offline checks without provider or production access | [Runnable reference](reference/README.md) · [Acceptance](acceptance.md) |

The current [V16 archive](../v16/README.md) remains available for provenance. This release establishes the procedure and executable reference checks. Only a later authenticated sport return establishes new V18 production performance.
