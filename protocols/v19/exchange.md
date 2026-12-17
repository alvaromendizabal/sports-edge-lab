# What the five sports can learn from each other

Follow the [four-venue model and market-error protocol](venue-models.md). Train DraftKings and FanDuel on their own lines. Compare separate DraftKings and FanDuel fits on both exchanges at every cutoff. Keep the original native-history recipes as controls. Follow the [training comparison](venue-models.md#compare-the-two-sportsbooks). Select Polymarket US models, policies, delegates and cutoffs on **Kalshi 2025 only**. Freeze and test on **Polymarket US 2026 only**. Use each other venue’s own quotes for selection and testing. Keep historical, validation and verified forward boards separate.

[Season rules](seasons.md) · Train on 2020–21 through 2024–25. Validate on 2025–26 only. Freeze before testing on 2026–27. Football uses the starting year. No refit on validation or test.

Rebuild each [target](target-construction.md) with the receiving competition’s schedule, decision clocks, both payouts and settlement. Preserve the original evidence with its date and source. Transfer the idea and re-evaluate it on local sport and price inputs.

The [reviewed catalog](contracts/exchange.csv) contains ten proposals. Each sport contributes two ideas and receives two. **None of these new transfers has been trained, approved or promoted.** A source result explains why a question is worth asking. The receiving sport must answer it on its own games.

[Record a transfer](contracts/transfer-template.csv) · [Register the local experiment](contracts/trial-template.csv) · [All-Pro Panel rules](caucus.md) · [Selection and evidence](models.md)

## Reviewed evidence through December 14, 2026

These are dated observations. Keep each sample, market and method separate. The links pin the public files used in this review.

| Source | What happened | What to test elsewhere |
|---|---|---|
| NFL · [R248, Dec 14](https://github.com/alvaromendizabal/sports-edge-lab/blob/1ade55c80fa9385e686a47d47a835be13b3f9e35/docs/nfl/v17/round-248.md) | On [reconstructed Kalshi lines](https://github.com/alvaromendizabal/sports-edge-lab/blob/1ade55c80fa9385e686a47d47a835be13b3f9e35/docs/nfl/v17/r248-repriced.md), popular voting got 104/207 spreads at one hour and 96/207 totals at five minutes. The controls got 110 and 104. Each vote used 15 fallbacks. | Compare family errors and turnout. The round’s total validation also fell from 61.16% to 61.00%. Isolate its new dispersion estimate. |
| FBS · [V193, Dec 11](https://github.com/alvaromendizabal/sports-edge-lab/blob/1ade55c80fa9385e686a47d47a835be13b3f9e35/docs/fbs/v16/research/2026-12-11-v193-review-3798a92322f6/README.md) and [V194, Dec 12](https://github.com/alvaromendizabal/sports-edge-lab/blob/1ade55c80fa9385e686a47d47a835be13b3f9e35/docs/fbs/v17/status/v194-recovery-20261212.json) | V193 tested 48 joint policies. The later secondary validation restored 257 cold starts among 1,853 fixtures with no positive multiplicity-adjusted finding. | Separate shared score variation from a better fallback. Report recovered coverage separately from changed decisions. |
| NBA · [R1, Dec 12](https://github.com/alvaromendizabal/sports-edge-lab/blob/1ade55c80fa9385e686a47d47a835be13b3f9e35/docs/nba/v17/release.json) | On the [Kalshi by-deadline board](https://github.com/alvaromendizabal/sports-edge-lab/blob/1ade55c80fa9385e686a47d47a835be13b3f9e35/docs/nba/v17/data.json.gz), calibration C25543 got 201/355 spreads at one hour versus 185. Boosted trees 026EE9 got 215/355 totals at 15 minutes with 245 fallbacks. Both adjusted p-values were 1. | Refit local calibration and test a missing-input reserve. These provisional replays earned zero independent grades. |
| NCAA men · [V15 transfer 225, Dec 8](https://github.com/alvaromendizabal/sports-edge-lab/blob/1ade55c80fa9385e686a47d47a835be13b3f9e35/docs/ncaa/v15/research/2026-12-08-reviewed-225-transfer/README.md) | On 1,605 observed totals, reversed Extra Trees points got 883 right versus 885 ordinary and 900 incumbent. The inverse probability rule made only five direct calls. | Retain this negative transfer. Separate point direction, local calibration and control fallback when reconsidering it. |
| NCAA women · [R003, Dec 12](https://github.com/alvaromendizabal/sports-edge-lab/blob/1ade55c80fa9385e686a47d47a835be13b3f9e35/docs/ncaaw/v17/manifest.json) | In the one-hour native Kalshi replay with 2,099 finals, W-5B6940CC got 209/363 totals versus 187. W-9A58A737 got 131/225 spreads versus 129 with 165 fallbacks. | Test a score-model blend and sparse-program estimates independently. Those season-selected results have no certified grades. |

For the NBA table, select `venue_leaderboards.kalshi.available_at_decision` in the decoded catalog. For women, filter `panels` to source version `V17-739452935fb6`, `native_binary`, `available_at_decision` and `T1H`. The same manifest contains an earlier cohort. An unchanged alias does not bind the game list.

## Next studies by receiving project

Each ID fixes one question on a native Kalshi contract available by its cutoff. The catalog specifies the source, local candidate, calibration, policy, ablation, negative control and rejection condition. These proposed changes are hypotheses. The cited source may have used a different method.

| Receiver | First comparison | Second comparison |
|---|---|---|
| [NFL](nfl/owner.md) | X19-NFL-01 · Recalibrate one-hour spread probabilities using earlier weekly forecasts. | X19-NFL-02 · Compare five-minute total direction and residual calibration at the weekly lock. Preserve Circa. |
| [FBS](fbs/owner.md) | X19-FBS-01 · Compare equal-family voting with headcount on one-hour spreads. | X19-FBS-02 · Test ordinary and reversed Extra Trees totals at one hour. |
| [NBA](nba/owner.md) | X19-NBA-01 · Compare conditional and pooled dispersion for five-minute totals. | X19-NBA-02 · Compare an equal score-model and classifier blend against both members at one hour. |
| [NCAA men](ncaam/owner.md) | X19-NCAAM-01 · Compare a national prior with the one-hour total fallback on cold starts. | X19-NCAAM-02 · Test conference pooling on one-hour spreads and hold out entire programs. |
| [NCAA women](ncaaw/owner.md) | X19-NCAAW-01 · Compare paired and independent team scores on one-hour spreads. | X19-NCAAW-02 · Test a roster-independent reserve for 15-minute totals when lineups arrive late. |

## What each owner does on every return

1. **Read changes.** Check the [earlier transfer ledger](../v15/transfer-ledger.jsonl), the catalog and every project’s new result records since the last verified checkpoint. Reconcile corrections and unsuccessful attempts. Save the reviewed commit and per-project receipt hashes. Missing evidence leaves the prior checkpoint in force.
2. **Share a finding.** Record the public model alias, family, broad inputs, calibration, policy, blend or panel rule, benchmark and prior exposure. Include failed controls, direct and fallback counts, coverage limits and a next receiver. Mark unavailable fields unknown. Send no private recipes, feature values, licensed observations, fitted objects, votes tied to private identities or credentials.
3. **Choose locally.** The receiving owner checks sport rules, eligibility, source rights, roster and injury clocks, season membership, market identity and settlement. Record a decision on each incoming item. Reuse an identical verified local result. A changed definition receives a new trial ID and parent. One owner never launches a different sport.
4. **Freeze before grading.** After [storage and feature refresh](storage.md), seal the private [trial registry](contracts/trial-template.csv). Include the exact local algorithm and comparator IDs, ablation, negative control, seeds, folds, manifests, family of tests, finite search and budget, stopping rule, planned forward review and minimum support. Timestamp and hash the registration before viewing receiver outcomes. Record earlier data exposure honestly.
5. **Test and return.** Apply G1 below. Publish one sanitized transfer history with the receiving release, including failures and gaps. Include the next owner’s question and trial ID when proposing a follow-up. Advance the checkpoint only after readback verifies the published records and the private receipts.

## G1 · Local evidence required for adoption

- **Chronology.** Train each receiving sport exclusively on season starts 2020 through 2024 with earlier-only inner folds. Select on 2025, freeze and test on 2026. Purge simultaneous and overlapping outcomes. Preserve all weekly locks, publication clocks and exposure flags. No reuse of fitted cross-sport parameters.
- **Matched test.** Compare the unchanged local incumbent, fixed market control, challenger and ablation on identical sealed rows. Retain the ordinary side beside each reversal and each component beside a blend. Keep both NCAA divisions independent. Mark unsupported contracts, pending outcomes, ties and pushes separately. Missing inputs may use only a registered fallback on a known target. An incomplete policy stays unranked.
- **Decision.** Rank by 2025 validation accuracy only. Require a strict gain over both baselines and the catalog’s trial-specific checks before nominating a challenger. Show within-season counts, paired wins and losses, 95% block intervals, adjustment for the registered search, calibration and direct-only sensitivities. A winning placebo or future-information breach blocks nomination pending audit. Insufficient support or unavailable native evidence leaves the test provisional or blocked.
- **Independent review.** Keep current-season replays separate. Only a frozen challenger with verified, immutable, on-time issues can earn forward evidence. At the preregistered review require a strict matched gain over both baselines, the declared support and uncertainty checks, and independent verification before owner approval. A tie keeps the incumbent. A positive historical result alone never changes production.

## Where to look on the next run

At the verified GitHub revision, start from the [catalog](contracts/exchange.csv). For each of the five project keys in [policy.json](contracts/policy.json), read the latest release evidence and any published `docs/<project>/v19/exchange/index.csv`. Use the GitHub edition path from policy, including `docs/fbs/v19/` for college football. If an index is not yet present, use the pinned source report and mark the index pending. Never infer that an absent result passed, failed or scored zero.

On future returns, the receiving owner publishes its own approved aggregate event rows in `exchange/<edition>/events.csv` inside that edition path. Index entries use `edition,event_id,target_trial_id,relative_path,sha256,published_utc`. Verify each digest before importing a change, only follow paths inside that project and do not import private payloads. Preserve historic editions. Each owner records the last verified event per source in its private run receipt. Consume each source revision once and link any repeated local trial to its existing evidence. A policy revision never changes earlier selections.

## Write back the result

Copy the [event template](contracts/transfer-template.csv) into the receiving project’s own dated return. Its sample row is a design example with no result. Keep immutable event files grouped by project and run. Publish an index of new events with each return. Merge concurrent updates by event ID. Quarantine conflicting content under one ID. Append corrections with `previous_event_id` and preserve the prior record.

Use a separate event for each season, evidence phase and comparator. Set `phase` to `design`, `registration`, `held`, `current`, `forward` or `review`. Link the trial ID, registration and cohort hashes, exposure, model version, comparison cells and public report. Leave unobserved counts blank. Zero means a verified count. Compare rates before rounding within each separate phase. Write each comparator’s four correctness cells so their sum equals graded and the difference in correct calls equals candidate-only minus comparator-only.

| Disposition | Required follow-up |
|---|---|
| `proposed`, `registered`, `deferred` or `reused` | Identify the pending decision, frozen manifest, scheduling reason or matching earlier receipt. |
| `blocked` or `failed` | Identify the missing proof, failed control or error. Record the repair and rerun scope. Never fill an unknown score with zero. |
| `negative` or `neutral` | Preserve the matched losses or tie and failed hypothesis. Avoid retrying the same fingerprint. |
| `positive` | Identify which local criterion passed and which independent review remains. Keep production unchanged. |
| `approved` or `rejected` | Record the owner decision, independent review evidence and effective version. Preserve prior locks and receipts. |

[Search coverage and negative controls](frontier.md) · [Market identity](markets.md) · [Publication checks](dashboard.md)
