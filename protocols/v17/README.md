# Janus Forecast · V17

**Which model has made the most correct calls on the same games, at this decision time, against this market?** V17 answers that question separately for winners, spreads and totals. The owner starts the scientific production runs.

[Five prompts to copy](short-prompts.md) · [Master directive](master.md) · [Evidence and deployment status](status.md) · [Acceptance checks](acceptance.md)

## Choose the project

| Competition | Authoritative directive | Short execution prompt | Official website |
| --- | --- | --- | --- |
| NFL | [NFL owner](nfl/owner.md) | [NFL prompt](nfl/run.md) | [nfl.janusforecast.com](https://nfl.janusforecast.com/) |
| FBS | [College football owner](fbs/owner.md) | [FBS prompt](fbs/run.md) | [cfb.janusforecast.com](https://cfb.janusforecast.com/) |
| NBA | [NBA owner](nba/owner.md) | [NBA prompt](nba/run.md) | [nba.janusforecast.com](https://nba.janusforecast.com/) |
| NCAA Division I men | [Men’s owner](ncaam/owner.md) | [Men’s prompt](ncaam/run.md) | [ncaam.janusforecast.com](https://ncaam.janusforecast.com/) |
| NCAA Division I women | [Women’s owner](ncaaw/owner.md) | [Women’s prompt](ncaaw/run.md) | [ncaaw.janusforecast.com](https://ncaaw.janusforecast.com/) |

Paste one short prompt into the corresponding project chat. The links lead to independent owners. NCAA infrastructure can be shared while each study owns its own fixtures, fits, choices, frozen issues, forecasts and publication receipt.

## Shared additions for the next run

Use [V57 storage and recall](storage.md) with the [Game Center correction](dashboard.md#game-center-identity-and-team-history). The scientific edition remains V17. Use [one project layout](storage.md#one-project-layout) below `~/Janus/`. After cleanup, [refresh the latest verified feature data](storage.md#incremental-feature-refresh) before research. Maintain one current entry per feature. Retain fast, local, time-specific views of all generations through shared data and indexes. The [feature access checks](storage.md#local-feature-access) apply before releasing a redundant copy. Start with the oldest eligible closed generations and retain [search coverage](frontier.md#feature-search-coverage) across storage changes. Each short prompt invokes its updated owner guide. The full additions can also be copied from [NFL](nfl/supplement.md), [FBS](fbs/supplement.md), [NBA](nba/supplement.md), [NCAA men](ncaam/supplement.md) or [NCAA women](ncaaw/supplement.md).

## What changes

- **Ten distinct times** cover T−5d, T−2d, T−1d, T−2h, T−1h, T−45m, T−30m, T−15m, T−10m and T−5m. One selector per time. The closest historical pregame observation carries its real timestamp. Only information available by the deadline can support an on-time claim.
- **Four venues** cover Kalshi, Polymarket US, DraftKings Sportsbook and FanDuel Sportsbook. Use The Odds API for the regular sportsbooks. Keep native contracts, controls, terms and denominators distinct.
- **Five selectable policies** make their own supported picks. Every game, including future games, remains visible at every time. A preview retains its label until verification. A missed cutoff stays visible.
- **[Accuracy priorities](accuracy-priorities.md)** apply before every update. Spreads and totals each target 66.9% first, then 70%. Keep winner scores separate from milestones. Preserve common-row validation, selection exposure, earlier-only weekly decisions and independent forward results. Separate price analysis from model selection.
- **Every invocation** delivers visual multicore progress, new or resumed research and a verified GitHub and website update. Preserve the last good edition if publication is partial.

## Read by task

| Decision | Source |
| --- | --- |
| Recover authenticated prior work and interpret a V16 result | [Migration](migration.md) · [Opening evidence](status.md) · [V16 file inventory](contracts/v16-sources.json) |
| Select observations, line and side, including alternate strikes | [Markets and timing](markets.md) · [Machine-readable rules](contracts/policy.json) |
| Reconcile schedules and repair one-hour and five-day gaps | [Coverage](coverage.md) |
| Rank five on matched rows and verify genuine forward decisions | [Model selection](models.md) |
| Design, falsify and transfer a finite research batch | [Research plan](frontier.md) · [Trial template](contracts/trial-template.csv) |
| Build the week, game, comparison, team and coverage views | [Dashboard and publishing](dashboard.md) |
| Parallelize useful work, monitor the terminal and verify a release | [Execution](execution.md) · [Receipt template](contracts/receipt-template.json) |
| Run offline checks without provider or production access | [Runnable reference](reference/README.md) · [Acceptance](acceptance.md) |

The current [V16 archive](../v16/README.md) remains available for provenance. This release establishes the procedure and executable reference checks. Only a later authenticated sport return establishes new V17 production performance.
