## December 1, 2026: R58 main failed; source review remains available

The current [Share cards board](../../docs/ncaa/share-cards.html) contains 3,990 observed games,
3,274 completed games, and 712 matchups in November 30–December 6 Pacific.
The 74 planned source-date/league captures completed. Of the week cards, 709 are
strictly normalized source games and three retain authentic unresolved team
identities. Official NCAA completeness and current model forecasts remain unproved.

`refresh_observed_source.py` updates exact league/native-event observations while
preserving prior source history and every saved forecast, contract and ranking.
`update_verified_capture.py` verifies pinned source/prepare receipts and emits
only the sanitized public projection. It cannot run the owner campaign.
`export_standalone_share_cards.py --output /chosen/path/review.html` compiles the saved
board and adapter into a downloaded HTML with filters and PNG/SVG card controls;
it does not retrieve new data or establish hosted deployment. The owner’s native
post-render bridge remains available in `render_owner_share_cards.py`.

R58 passed its earlier launch preparation, then the actual owner run failed
before scientific work: 0 of 21 planned jobs completed and no new qualified
forecast was produced. A legacy isolation check rejected the new availability
module. The partial return was preserved and verified. A repair candidate has
been built; actual recovery, engineering and exact-command qualification remain
pending. The earlier preparation pass is not proof of main-run success. Earlier
failed attempts and the partial scientific return retain their dated status.

### Training history is longer than the validation period

Retained base-model fits use expanding history: **2015–16 through 2023–24
(nine seasons)** before 2024–25 validation, and **2015–16 through 2024–25
(ten seasons)** before 2025–26 validation. **2026–27 is the test season**;
its outcomes cannot select or optimize the models. A final base-model fit
through the completed 2025–26 season is not implemented in the current board
path. Complete source/feature continuity from **January 1, 2020** remains
unproved, especially for availability and markets. The
[dated training-history review](../../docs/ncaa/TRAINING_HISTORY_20261201.md)
records the aggregate evidence and gaps. This clarification creates no new
fit or forecast and does not change the failed-run status or source cutoff.

### Exact contract terms on future populated cards

The separate [contract-terms publication step](CONTRACT_TERMS_PUBLICATION.md)
joins an existing B171 public projection to its exact B153 native review ledger,
then verifies the referenced terms JSON and official PDF bytes. It displays
period, overtime, postponement, exceptional settlement and source evidence only
after an unambiguous match. All saved probabilities, YES/NO choices, ranks and
forecasts remain unchanged. Missing or ambiguous evidence remains visible.
The current board has zero qualified contract positions; this code change does
not create any or change the frozen research executable.

---

## Complete shared status transport (November 16)

`python3 -m examples.ncaa_review.public_shared_status` reconstructs both dated
public snapshots and materializes each SHA-256-qualified gzip object once under
`docs/ncaa/status_objects/`. The generated `status_objects_manifest.json` maps
all 3,252 snapshot partition references to 1,899 unchanged physical objects.
This removes 101,620,983 duplicate bytes from the deployable Site while retaining
every row and each original population/partition manifest. For static publication,
include this shared directory and index, and omit only the duplicate per-snapshot
`status` directories and the Git source transport containers. Both page routes use
the same objects while validating their own snapshot pins.

## November 16, 2026: current R18 return review

The latest verified execution failed during inference-model identity validation and preserved its partial work. See the [R18 return review](../../docs/ncaa/R18_RETURN_REVIEW.md) for current population, model coverage, provider collection and execution counts. The earlier notes below remain dated historical evidence.

---

<!-- B063R9_STATUS_START -->
## Latest authenticated return: R8 reused data, then failed before science

The November 13 R8 owner attempt ended after 231.707 seconds with
`B051_SCHEDULE_EXACT_FULL_READBACK_REQUIRED`. Its configured project ceiling was
12 CPUs on a 48-vCPU host, but actual peak admission was one CPU. No scientific
worker, target fit, new forecast, new metric score or new market quote completed.

The failed attempt does provide measured engineering evidence: 118 verified
store reads reused 1,396,887,267 local bytes, while two full acquisition GETs
totaled 24,079,252 bytes. These do not include separate return persistence.
The live log captured 55 event records and 26 heartbeats, with a maximum
event timestamp gap of 10.010604 seconds and an acknowledged terminal flush. The
logger's internal cadence clock reports a maximum of 10.010606 seconds. The
captured prefix is bounded; events after capture remain external.

R9 repairs the cache provenance witness, explicit authenticated prior-recovery
admission, native dependency inventory caching and live release identity. Parsed
receipt proofs are reused while every current file is still fully hashed at
every existing recheck boundary. The legacy adoption chain still runs. A local
replay of 112 captured JSON receipt/metadata files measured a 2.389× median
speedup for that subset only; it does not measure the original 181.608-second
owner adoption phase, SageMaker storage, S3 or scientific training.

The prepared source fingerprint and
exact engineering scope are reported in `b063r9.html` and
`B063R9_PUBLIC_STATUS.json`. These checks earn zero sports-fit credit. R9 owner
execution and measured twelve-core scientific throughput remain pending.

Every earlier public game, issue clock, model comparison and market gap remains
preserved. The dated census has 3,457 source records, not certified unique games;
the saved current-season reconstructed replay has 420 men's and 403 women's
games. The latest attempt did not refresh either complete current-season or
upcoming coverage. All seven metric leaders for each league remain visible with
their original November 11 evidence time and selection qualifications.

<!-- B063R9_STATUS_END -->

<!-- B063R8_STATUS_START -->
## Latest actual return: R7 waited 120 seconds without admitting science

All 118 shared decisions were denied by host IO full pressure, while 117 ready
samples measured 45.7175–46.9802 spare CPU cores. The worker reserved no CPUs,
entered no native preflight or scientific work, and produced zero new fits,
forecasts or market comparisons. Existing research remains preserved.

The owner live logger was verified: 33 paired event records, 15 heartbeats and a
maximum monotonic gap of 10.005856 seconds. The captured prefix includes the
acknowledged final flush; events after capture remain external.

R8 separates CPU admission from a bounded aggregate IO lane per owner under
moderate pressure and replaces one-slot grant growth with measured-demand
admission. Severe/unknown IO pressure and CPU, memory, disk and fairness guards
remain enforced. The exact final source/tests are reported in `b063r8.html` and
`B063R8_PUBLIC_STATUS.json`; owner scientific acceptance remains pending.

The update adds a saved seven-metric men's/women's leader table, with its true
November 11 evidence time and retrospective scope. All original/current/rolling
pages, forecasts, provider gaps, shared logging source and other sport evidence
remain preserved. No complete current/upcoming refresh is asserted.

<!-- B063R8_STATUS_END -->

<!-- B063R7_STATUS_START -->
## Latest actual return: R6 stopped at its first shared resource check

The exact R6 worker ended after 1.749 seconds with
`V7_INITIAL_SHARED_LEASE_UNAVAILABLE`: IO full avg10 was 20.14%, and the shared
CPU counter had not yet obtained its second sample. No startup tests, native
preflight, scientific fits, forecasts or new metrics ran. The return was
persisted and verified; all 22 prior target fits and 134 objects remain preserved.
The prior scoped recovery was reverified without a new signal or process kill.

R7 adds bounded fresh admission checks within the original budget and permanent
per-run `LIVE_EXECUTION.log` and `.jsonl`. The shared all-project supervisor and
its four-project local logging evidence are public under
[`runtime/execution`](../../runtime/execution/README.md). Actual R7 owner
execution, twelve-core scientific throughput, full-season refresh and retrofit
of every private deployed runner remain unproved. Logging tests earn no fits.

`b063r7.html` and `B063R7_PUBLIC_STATUS.json` separate actual R6 evidence from
prepared R7 source and local engineering. Every earlier dated page, scientific
population, issue clock and market gap remains preserved.

<!-- B063R7_STATUS_END -->

<!-- B063R6_STATUS_START -->
## Latest actual return: R5 recovery verified, startup fixture failed

The exact R5 return verifies old-owner exit, scoped old-lease release, fresh
canonical ownership, and five independent observations at ten-second intervals.
The next worker stopped before science because one missing-binding test had
three cleanup errors; 115 of 116 unique cases passed. All 22 prior target fits and
134 content objects remain preserved. No new scientific fits, forecasts,
quotes, scores or whole-season coverage are claimed.

`b063r6.html` and `B063R6_PUBLIC_STATUS.json` distinguish actual recovery from
the prepared fixture/startup/cache repair. Earlier dated evidence remains exact.
Public source publication does not establish a deployed website.

<!-- B063R6_STATUS_END -->

<!-- B063R5_STATUS_START -->
## Latest owner result: B063R4 preflight failed

The authenticated latest return reports `PREFLIGHT_FAILED` and **zero new owner fits**. A missing Python process-handle binding stopped recovery before a new worker began. The return does not establish the older owner's shutdown or kernel capabilities, and its referenced recovery diagnostic was absent. All **22 prior target fits and 134 saved content objects** remain preserved.

The [B063R5 operational report](../../docs/ncaa/b063r5.html) separates this failure from the prepared compatibility repair. The [downloadable status JSON](../../docs/ncaa/data/B063R5_PUBLIC_STATUS.json) records exact source fingerprints, unknown environment fields and validation scope. Existing scientific populations, model leaders, game rows, market rows and issue clocks remain intact. The established Python and Chromium review gates test this additive layer and its offline JSON download.
<!-- B063R5_STATUS_END -->

<!-- B063R4_STATUS_START -->
## B063R4 runtime repair and authenticated partial R3 progress — November 13, 2026 UTC

[Inspect the latest incident and progress report](../../docs/ncaa/b063r4.html) or [download the exact status JSON](../../docs/ncaa/data/B063R4_PUBLIC_STATUS.json).

The supplied B063R3 record ends November 12 at **23:34:23 UTC**, without a verified terminal owner return. All **22 prior target fits** were independently authenticated through **134 exact saved content objects**. Preparation performed zero new scientific fits. **167 new + 248 reused = 415 distinct checkpoint contracts**; the 438 checkpoint-close events are not a fitted-model count.

The maximum saved CPU sample was **2.928648 cores**, and 10 parent fit callbacks were reported. Neither figure proves twelve concurrent scientific fits or sustained twelve-core throughput. The partial counters include 147 unchanged chunks totaling **2,454,853,413 bytes** republished under different artifact keys.

The prepared, sealed B063R4 executable repairs checkpoint/monitor lock ordering; provides a separate process that records actual CPU/I/O and stale-stage evidence every 10 seconds; preserves journals before bounded, identity-scoped shutdown; releases only dead authenticated owner leases; imports the authenticated prior fits without new-fit credit; and reuses complete unchanged row payloads. Local engineering verification passed 38 runtime/launch/finalization tests and a separate 47-test resume/row/reporting group. These tests are not new sports experiments or proof of the next owner's utilization. Forced recovery can provide a diagnostic ZIP; an old owner terminal return is not promised.

**B063R4 owner execution remains pending.** No new complete season metrics, original forecast issues, qualified market comparison or rolling-champion promotion is asserted. Prior game rows, original clocks, leaders, failures and model/market evidence remain unchanged. Source publication and website deployment are separate.
<!-- B063R4_STATUS_END -->

## B062 continuation and preserved scientific results — November 11, 2026 UTC

[Read B062 findings](B062_EVIDENCE.md), [inspect the exact status](B062_STATUS.json), or [reconstruct the saved executed notebook and offline interactive report](B062_SAVED_REPORTS.md). The report displays all 3,457 saved source records, separate original replay and issued predictions, exact same-game comparisons, four completed-season scorecards, six preserved selected roles and the fourteen-role extension awaiting owner execution.

The interactive report filters **814 completed-game B003 replay triplets** and **30 matched original-issue triplets** separately. Two original issues with unresolved tip-time changes remain visible and unscored. **1,139 unissued future previews have no public prediction values.** Source inventory and later prediction-reconciliation clocks remain distinct.

B062 repairs the failed pre-archive launch path, a captured concurrent native-import startup hazard, fit preparation latency and large-return delivery. It preserves the strict ancestral resume reader, original predictions and seven older scientific identities. The next owner execution must establish actual shared-resource throughput, new forecasts and any scientific improvement. No B062 owner execution or promotion is claimed here.

The prior [B061 interactive report](B061_EVIDENCE_REPORT.html) and its data exports remain dated preserved evidence. Source publication does not refresh games, prices, models or deployment.

## B061 evidence recovery — November 11, 2026 UTC

[Open the interactive report](B061_EVIDENCE_REPORT.html) for saved current-season frozen-model results, exact-game comparisons with original issues, 2024–25/2025–26 exposed historical leaders, the full observed source census and unresolved coverage. [Read the evidence note](evidence/B060_ACTUAL_B061_PREPARED.md) for qualifications and the actual B060 interruption. Data files under `data/` retain rounded display values; full-precision private predictions determine headline metrics.

The latest preparation does not create a newly issued forecast, qualified promotion or measured AWS speedup. Research-only, non-wagering.

## Actual B058 result and prepared B059 V7 work — November 10, 2026 UTC

**B058 is the latest authenticated owner result.** Its budget-limited return preserves **90 new target fits**, **seven exact B057 frozen-fit reuses**, and **108 other historical fit reuses**. Nine of seventeen stages completed; the frozen research stage deferred and seven stages remained unentered. The measured run lasted **10,816.862 seconds**. No new current-season issue or model promotion is established.

The core frozen queue completed **65 / 6,216 contexts**; the scalar queue completed **25 / 14,544 contexts**. The return contains 209 metric records and 518,828 model/game prediction records. Neither records nor rolling checkpoint counts are distinct games or estimator fits. Of 36 complete scalar paired metric comparisons, 26 have favorable and ten unfavorable point estimates; eight descriptive intervals exclude zero on the favorable side. Two comparisons remain incomplete. These exposed, selected comparisons do not qualify a champion by themselves.

The approximately 0.63–0.67 winner log losses in the new partial tranche belong to home-only and single-feature controls. They do not replace the retained complete-model evaluations. The older men’s current-season reconstruction retains **0.412659 log loss on 329 games**. On a separate **265-game Polymarket international** cohort, its log loss is **0.399023**, versus **0.346741** for the market; accuracy is **82.2642% versus 81.6981%** under the saved half-credit tie convention. This is exposed reconstructed evidence, not originally issued evidence, not a new score through today, and not a Kalshi comparison. No qualified numeric Kalshi comparison has been recovered.

**Prepared B059** adds shared leased process scheduling, whole-project CPU caps, adaptive admissions, exact prior-fit bridging, persistent verified byte reuse, priority current reporting, bounded frozen/scalar tranches, and cooperative checkpoint-and-return handling. The project ceiling is four CPUs on an effective 16-CPU host, eight on 32, twelve on 48 and sixteen on 64, reduced by memory, quotas and competing work. An instance upgrade alone establishes no measured speedup.

Historical comparisons use **2024–25 and 2025–26**. Only qualified metric-specific champions and precommitted champion components advance to bounded rolling reconstruction. **2026–27 outcomes cannot select those historical champions.** Negative results and unresolved candidates remain registered. Historical market-response features require completed earlier games and authentic availability clocks; the target game’s live path never enters its pregame features. A limited transfer of source-pinned March research methods is separate from recreating or promoting the full March champion.

[Full aggregate review](evidence/B058_ACTUAL_B059_PREPARED.md) · [Machine-readable evidence](evidence/B058_ACTUAL_B059_PREPARED.json). Fresh source coverage, complete old-recipe comparisons, actual V7 benchmarks, eligible market-response findings and the B059 owner return remain open. Documentation and fixture tests claim no new predictive gain. Earlier dated records below remain unchanged.

# NCAA evidence review

## Actual B057 result and prepared B058 work — November 10, 2026 UTC

**B057 is the latest authenticated owner result: 9 of 17 stages completed, one failed and seven unentered.** It preserved **7 new target fits and three completed frozen contexts containing 16,787 prediction rows**. It recorded **zero new fresh source game rows, zero new current forecasts and zero promotions**. These operational totals cover NCAA men and women; they are not per-league physical-game totals. Recorded wall time was **3,227.064 seconds**, with attributable AWS cost and the remaining whole-study ETA unknown.

Frozen research stopped at a fitted-estimator feature-width validation error. The preserved fits and predictions remain recoverable. This failure does not establish a feature's predictive value or a connection/platform root cause. The full candidate comparison, metric-specific champion selection and selected-champion rolling work remain incomplete.

The owner fixture suite recorded **3,030 passed, one skipped, zero failed and zero errors**. Two Jupyter cells executed in the actual owner environment. Engineering validation is distinct from model performance. The [full aggregate review](evidence/B057_ACTUAL_B058_PREPARED.md) and [JSON export](evidence/B057_ACTUAL_B058_PREPARED.json) keep new fits, reuse, frozen predictions, source freshness and current issues separate.

The latest schedule display records **11,821 provider-native identifiers**, with 1,460 date-query dispositions: 234 valid, 480 empty, 730 halted and 16 ambiguous. The canonical refresh produced **zero new source-game rows and zero new current feature rows**; 2,498 prior canonical identities retain their older clocks. The latest injury inventory has 1,320 observations and zero bound observations, and ranking support has zero qualified editions. Display IDs, source identities, feature rows and physical games are separate denominators.

### Prepared B058 engineering

B058 adds early synthetic native-model serialization checks, exact prior-fit recovery, bounded scalar research, partial-result reporting and explicit deferred-family gates. It registers standalone, additive and removal investigations of **202 inherited scalar candidates**, preserving every negative or unavailable feature for other combinations and future research. It claims **zero newly engineered features** and no owner-executed model gain. Fixed blend and error-correlation diagnostics reuse existing predictions.

The frozen historical comparison uses **2024–25 and 2025–26**. Only qualified metric-specific champions and precommitted selected ensemble components advance to expensive rolling retraining. **2026–27 outcomes do not select champions.** Original forecasts, reconstructed forecasts and genuine rolling issues keep their own identities and clocks.

A targeted frozen/memory/interaction regression passed **54 cases**; a later focused frontier/native-family-gate run passed **16 cases**. The runs overlap and must not be added. These local synthetic checks are separate from final package review and from an actual B058 owner result. No new current forecast is credited to this documentation update.

The earlier [B056 aggregate review](evidence/B056_ACTUAL_B057_PREPARED.md) remains unchanged, including its unfavorable retrospective comparison against Polymarket international. Fresh acquisition, complete coverage, complete historical recipe recovery, qualified provider cohorts, distributional metrics and successor owner execution remain open. Publication does not refresh data or execute research.

<details>
<summary>Dated B056 actual result, B057 preparation and earlier records</summary>

## Actual B056 result and prepared B057 work — November 10, 2026 UTC

**B056 is the latest authenticated owner result: 9 of 17 stages completed, one failed and seven unentered.** It preserved **132 new target fits, 54 calibration fits and 36 empirical-residual fits across 330 newly committed contracts**, plus separately counted reused work. Its status is `FAILED_PARTIAL_WORK_PRESERVED`; recorded wall time is **6,081.551 seconds**. Attributable cost and a complete successor ETA remain unknown.

Frozen-research recipe registration requested ranking columns that were absent from the model frame, while ranking support correctly reported zero qualified editions and zero admitted ranking features. This schema failure prevented completion of the V5 research comparison. It is not evidence that a fitted ranking model performed poorly.

**40 new baseline issued target/recipe rows covered two men's source events**: 16 winner, 12 margin and 12 total rows. These are distinct from **zero new V5 issues, zero completed V5 candidate ablations and zero promotions**. V5 champion selection, selected-champion rolling and market-residual results remain incomplete. The materialized feature bank is not credited as evaluated model improvement.

| Current B056 evidence population | Count and qualification |
|---|---|
| Source and feature coverage | 2,498 source identities; 2,427 feature rows; 1,911 eligible, 516 rejected and 71 source events without a feature row |
| Official reconciliation | 2,511 official records; 1,564 exactly reconciled source identities; 934 source identities without qualified official binding |
| Latest full-season display index | **14,319 provider-native identifiers**, not a complete unique physical-game denominator |
| Retained older display snapshot | **23,603 provider-native identifiers in B052**, preserved with its original scope; no direct physical-game change is inferred |
| Qualified provider metrics | Saved men's winner comparison for Polymarket international; no qualified numeric DraftKings/Kalshi comparison rows; Polymarket US unacquired |

Complete season coverage, admitted ranking inputs, all-provider common cohorts, qualified line-conditioned distributions and older family/calibration studies remain open. The [full aggregate review](evidence/B056_ACTUAL_B057_PREPARED.md) retains a matched 265-game retrospective comparison where the original frozen control has **higher log loss and Brier score than Polymarket international**. It also separates new work, reuse, source gaps, owner fixture checks and the limits of return completion evidence. The [JSON export](evidence/B056_ACTUAL_B057_PREPARED.json) contains the exact aggregate values and qualifications.

### Prepared B057 engineering

B057 addresses early named-schema validation and exact checkpoint recovery, adds an explicit historical-research inventory, and prepares registered **R02 training-memory comparisons, separate interaction/synergy studies, bounded dispatch and resumable task accounting**. Negative feature results remain available for other models, complementary features, seasons and research generations. Historical preservation does not mean every old configuration has been translated or reevaluated.

Efficient frozen research selects metric-specific champions on **2024–25 and 2025–26**. **Only qualified champions and precommitted champion-ensemble components advance to costly rolling fitting.** Current **2026–27 outcomes do not select or promote champions**. Original frozen forecasts, historical reconstructions and genuinely issued rolling forecasts remain separate.

This is prepared engineering under local validation, **not a completed B057 owner result**. Final package review resolves 3,029 passing cases and one cgroup-related skip; a separate native-kernel case remains unverified locally. One external review-harness error was resolved by an unpatched targeted rerun, with the original receipt preserved. No new owner fits, forecasts or predictive gains are credited to this documentation update. A source update and a hosted deployment remain separate deliverables.

Earlier sections below retain their original dates and claims. The latest actual result is the B056 evidence above.

<details>
<summary>Dated B056 preparation, B055 actual result and earlier records</summary>

## Prepared B056 policy — November 10, 2026 UTC

The next methodology separates **frozen completed-season research** from **per-game rolling execution of the selected metric champions**. It retains all **10 registered model families and 26 target heads** in the research comparison on **2024–25 and 2025–26**, with fixed evaluation rules and separate men’s/women’s populations. Registration does not establish backend availability, a successful fit or a model win.

| Champion role | Selection objective |
|---|---|
| Winner accuracy | Maximize accuracy on the eligible completed-season evaluation cohort |
| Winner log loss | Minimize log loss |
| Winner Brier | Minimize Brier score |
| Point-margin MAE | Minimize margin mean absolute error |
| Point-margin RMSE | Minimize margin root mean squared error |
| Total-points MAE | Minimize total mean absolute error |
| Total-points RMSE | Minimize total root mean squared error |

**Only qualified native champions and the selected, precommitted components of a champion ensemble receive current rolling fits.** The entire registered research grid is not retrained for every current game. The selected configurations use all eligible information available strictly before each game, with the original source, completion, availability and calibration gates intact. **No 2026–27 outcome-based model selection or promotion is permitted.** A missing or unqualified champion stays an explicit gap.

Current-season historical rolling reconstructions are implemented for the selected native/component recipes and remain separate from original frozen predictions, numeric unissued references and genuine future issues. Reconstruction never creates an earlier forecast-issue timestamp. Existing forecasts and earlier negative feature findings remain preserved.

The prepared V5 feature bank contains **202 scalar interaction/nonlinear candidates across 44 state columns**, organized into **seven groups with 44 group-ablation plans**. The **202 individual scalar ablations are registered and pending**. These are engineering and study-plan counts, not completed owner ablations or demonstrated gains. The historical configuration registry remains incomplete; not every earlier model variant has been recovered or retested. AP/Coaches still has **zero admitted ranking features**.

### One PYZ to upload

Upload the **final PYZ**, then copy the **matching one-line command from its handoff or chat**. A command TXT upload is **not required**. The plain Python command checks the delivered bytes and SHA-256 before ZIP imports, then runs the sealed gate. An optional saved TXT is only a convenience. Use the command supplied for that exact final release; this public viewer does not run owner research.

These changes remain prepared implementation. Final-package test outcomes, actual owner execution, feature admission and model improvements require their own evidence. The actual B055 counts below remain the latest owner result displayed here. See the [NCAA policy and evidence model card](MODEL_CARD.md). The execution-review JSON projection and its strict local reader are unchanged.

## Latest actual owner result and bounded execution review — November 9, 2026 UTC

**B055 committed new rolling work and then deferred for shared-resource headroom.** Its recorded status is `RESOURCE_DEFERRED_PARTIAL_WORK_PRESERVED`, with inner `AdmissionDeferred` / `WITHIN_STAGE_RESOURCE_HEADROOM_UNAVAILABLE`. The stage ledger records **9 completed, one failed wrapper stage and seven unentered out of 17**. The inner resource disposition and the wrapper outcome remain separate. Recorded owner wall time is **71,209.031 seconds**; whole-run remaining time and attributable cost are unknown. No platform root cause or measured speedup is inferred.

### Work that the authenticated ledger actually records

| Evidence population | Recorded count and meaning |
|---|---|
| New physical fits | **2,583**: 2,514 target, 45 scalar and 24 empirical fits. |
| Rolling target-fit subset | **2,413** of the 2,514 target fits. |
| Rolling prediction commits with zero new physical fits | **26,122**, kept separate from the physical-fit count. |
| Committed typed contracts | **28,798**; contracts are not a second physical-fit total. |
| Compact checkpoint inventory | 29,015 distinct contracts / 28,995 latest roles, with 20 overwrites. Full remote closure remains mandatory when a checkpoint is used. |
| Owner rolling report | **18 new issued forecasts**, **5,949 reconstructed rows**, **6,093 numeric unissued reference rows**, and **4,032 source-only blocked rows**. These populations are not unique physical games. |
| Promotions | **0**. Work counts do not establish a new model improvement. |

B055 is the latest partial owner work. B053, B046 and the earlier source clocks, issue journals, scientific baselines and unfavorable comparisons remain dated evidence. Partial reconstruction does not repair a missed original issue time or certify every game in a physical season.

Open **`B055_V4_PRIVATE_REVIEW.json`** in the [private rolling-review picker](https://alvaro-ncaa-research-review.alv-mendizabal.chatgpt.site/private-report/index.html#v4-review). The existing reader accepts the actual B055 summary, including its 18 metric populations and seven declared streams. A manifest is not a loaded stream: select the exact referenced gzip part to check physical bytes, logical bytes, hashes, order and row counts. All parts remain required at actual use. The retained `B053_CURRENT_DASHBOARD_DATA.json` is a separate pre-study checkpoint; the B052 schedule and eligibility exports retain their own dates and denominators.

### B056 progress reports the admitted batch

The additive [execution-review panel](https://alvaro-ncaa-research-review.alv-mendizabal.chatgpt.site/private-report/index.html#execution-review) accepts a separately supplied **`B056_EXECUTION_REVIEW.json`**. It validates `completed + remaining = admitted ≤ registered`; completed disposition counts must also reconcile. A completed disposition can record new work, reuse, a source block, an unavailable dependency or a failure. The registered research universe is displayed separately and never used as an automatic whole-project ETA or a physical-fit count.

New target fits, reused fit accesses, new prediction records, reused prediction accesses, immutable issues and promotions have separate counters. Measured wall time, process CPU, peak RSS and the peak's scope are displayed independently. The initial schema keeps both cost and ETA explicitly unknown and requires an ETA reason. Empty or missing evidence never becomes “zero work” or “100% complete.”

Prepared files, local fixtures and owner-runtime declarations retain visible evidence labels. A loaded file hash and internally consistent counts do not independently authenticate an owner run. The inspector does not fetch remote parts, fit models or create forecasts. Invalid replacements preserve the previous valid view; clearing this panel leaves the rolling review and other imports intact. Source recipes and cloud paths are not rendered by the execution panel.

### AP, other rankings and the March Madness transfer

The March Madness repository remains at reviewed revision [`e3c943daf49b968ac5251347297494a7462e47f7`](https://github.com/alvaromendizabal/march-machine-learning-mania-2026/commit/e3c943daf49b968ac5251347297494a7462e47f7), with no newer open work found during this review. That establishes the transfer reference, not completion of the transfer.

**Actual B055 ranking support remains missing.** It retains four AP/Coaches catalog entries, **zero qualified editions, zero native ranking rows, zero team-mapping records and zero newly admitted ranking features**. Its 118,886 retained ranking-transform rows are all null; these are transform rows, not unique physical-season games. Both current ranking requests returned HTTP 200 and retained exact raw-body pins. The existing parser rejected both at `NATIVE_RANKING_LEAGUE_ID_AND_SLUG_UNPROVED`, before interpreting editions; the source-authorization contract was also absent. The isolated B056 reader now accepts the observed native ID, UID and exact reference-path shape without rewriting the raw response or inferring a missing slug. Local replay of both exact B055 bodies yields **four candidate editions and 100 edition-scoped native team mappings**. The old rejection is reproduced, original capture clocks remain unchanged, publication times remain null and downstream validation still blocks all four editions on missing source authorization. This is actual-input parser validation, with zero new provider calls, admitted ranking features, owner fits or forecasts. No missing rank is filled with an invented number. Source authorization, exact team mapping, publication or explicit capture-bound availability, and game-specific cutoff checks remain required before modeling.

Reusable March transforms and a transfer crosswalk are implemented preparation. They do not prove that every March feature has been acquired, fitted, ablated or shown to improve the current NCAA models. The pending ranking acquisition and paired scientific studies remain explicit. The current public review makes no new all-family improvement, complete-season, common-provider-cohort or qualified line-conditioned probability claim.

All earlier text below is preserved as dated evidence. It does not supersede the latest actual result or a later, separately registered methodology.

<details>
<summary>Dated B054 check, B055 viewer preparation and earlier evidence</summary>

## Latest owner check and refresh review — November 8, 2026 UTC

**B054 ran and stopped at its required package checks before research began.** All **17 research stages were unentered**: zero completed and zero numbered stages failed, alongside the run-level `FAILED_PARTIAL_WORK_PRESERVED` result. The owner checks recorded **2,314 passed, one failed, one optional skip and zero errors out of 2,316 cases**. The failed assertion concerned rejection of a file changed while being read. This operational check does not establish a model loss or a platform root cause.

The typed scientific ledger was **not initialized**, while the return reports **zero new owner fits**. Those are separate facts; an absent ledger is not presented as an empty ledger. No new research source acquisition, forecast, evaluated improvement or champion promotion is credited. Diagnostic-return persistence remains separate from research acquisition. The recorded owner wall time is **270.817 seconds**. Literal external terminal lines were not supplied.

**B053 remains the latest admitted partial scientific work**, and B046 retains its historical baseline and champion lineage. The actual B053 game report, original issue archive, source clocks, missing coverage and unfavorable comparisons remain available unchanged. B054 did not produce a completed V4 study file.

### Open the evidence that actually exists

- In the [private NCAA viewer](https://alvaro-ncaa-research-review.alv-mendizabal.chatgpt.site/private-report/index.html), select **`B053_CURRENT_DASHBOARD_DATA.json`** in the main report picker for the latest admitted game/model checkpoint.
- The separate **`B052_FULL_SEASON_SCHEDULE_COMPACT.json`** and **`B052_CURRENT_ELIGIBILITY_LEDGER.json`** retain their own dates and independent denominators. The schedule contains **23,603 provider-native 2026–27 IDs**, with **2,520 null exact tip times**, 39 ambiguous date responses and 110 rejected records. These are not unique physical-season game counts.
- When an actual B055 owner return provides **`B055_V4_PRIVATE_REVIEW.json`**, open it in the rolling-review picker. The earlier B054 review schema remains supported. A local test file or prepared executable provides no owner result.
- Select the exact named gzip part to inspect its rows. Compressed/decoded hashes, byte counts and row counts are checked locally. A rejected replacement preserves the previous valid view. Reloading clears imports; selecting the saved files restores them.

### Refresh coverage is inspectable separately from forecasts

The B055 review contract adds a dated refresh manifest. It keeps source-event keys, target contexts and per-recipe execution records separate, with an explicit reason and next action for every supplied plan row. The browser displays the plan's declared clock and never advances a state using its own clock.

| Recorded plan state | What it represents |
|---|---|
| Model / feature / issue refresh due | Separate pending actions; a plan does not claim a newly committed fit or forecast. |
| Early outlook | Outside the registered refresh window; no eligible issue is implied. |
| Current, owner classified | A supplied current-state classification whose original fit/source/issue proof remains required. |
| Decision window missed | A retained missed context; a later reconstruction cannot repair the original issue time. |
| Source blocked / no registered recipe | Specific recoverable or unresolved evidence requirements, preserved in each row. |
| Terminal event | A supplied terminal disposition, separate from an evaluated forecast outcome. |

Use the state, league, target and source-ID/reason filters on a loaded refresh-plan part. **Export loaded refresh rows** saves the exact selected rows and file pins with an explicit one-part scope. Plan totals must conserve both state and target counts. The execution-audit stream keeps its own denominator. Loading one part does not certify the full stream, every scheduled game, or complete near-term forecast coverage.

### Expected home and away scores

The separate **Expected scores** view reads the owner's matched margin/total pairs. Both heads must share the registered model context, ordered source game, forecast origin, cutoff, horizon and admitted source/training evidence. Each displayed record retains both original target prediction IDs. Supplied fractional means are displayed without integer rounding or missing-head substitution.

Missing companion heads, incoherent negative-score pairs, unsupported selector pairings and non-numeric/source-only inputs remain distinct dispositions. Matched pair counts, individual head contexts and emitted disposition rows have separate denominators. These derived means do not create a new score model, fit, immutable issue, joint integer score distribution or qualified line-conditioned probability. No champion or prospective performance claim follows from the view.

The four evaluation tracks remain **original frozen issues, historical rolling reconstruction, genuine future rolling issues, and model/market/source references**. Source-only rows cannot become numerical model metrics. Current-season outcomes cannot select or promote a model. AP/Coaches and other ranking systems still need authorized, correctly mapped and time-qualified source evidence; a witnessed capture may support later games under its explicit future-only bound without inventing publication time or historical availability.

This publication is an inspection surface. Owner execution, admitted features, physical fits, real issues, scored predictions and promotion remain separately evidenced. Complete physical-season coverage, all-provider common cohorts, qualified line-conditioned probabilities and the registered calibration/paired-study gaps remain unresolved until admitted owner evidence closes them. Private active recipes, raw inputs, weights, execution archives and cloud identifiers stay outside the public repository.

<details>
<summary>Dated B053 result and B054 viewer preparation</summary>

## Current B053 result and V4 review — November 8, 2026 UTC

**The latest authenticated owner execution is B053, with real partial scientific work: 9/16 stages completed, one failed wrapper stage and six stages not entered.** The injury-study work recorded an inner `AdmissionDeferred` disposition; that is separate from the enclosing stage failure. New committed work comprises **145 target fits, 45 scalar fits and 24 empirical fits across 360 new contracts**. The **108 reused historical target fits**, **13 reused native fits** and **seven reused scalar fits** remain separate categories. The receipt's **557 roles and 577 contracts** are not a fit total. No champion promotion or model-improvement claim follows from these counts.

The retained B046 baseline, original issues and dated cohorts remain unchanged. B053's current dashboard is a partial pre-study checkpoint, not proof of complete season coverage or a completed V4 study. All earlier preparation and failure reports below remain dated records.

Open the [private NCAA viewer](https://alvaro-ncaa-research-review.alv-mendizabal.chatgpt.site/private-report/index.html) and choose **`B053_CURRENT_DASHBOARD_DATA.json`** in the main report picker for the current owner checkpoint. The existing schedule and eligibility pickers remain independent. The new **V4 rolling-model review** accepts the separate **`B054_V4_PRIVATE_REVIEW.json`** only when an actual owner return supplies it; a prepared package or an invented test file provides no owner result.

| V4 evidence track | What the viewer preserves |
|---|---|
| Original frozen issues | Original record identity and issue/availability proof; no rewriting by a later reconstruction. |
| Historical rolling reconstruction | Earlier-data selection and per-game model evidence, explicitly development-exposed and not as issued. |
| Genuinely future rolling issues | Actual fit, cutoff, issue and immutable-record proof; absent records remain absent. |
| Model, market and source references | Observations and comparison support, excluded from numeric model metric populations. |

The V4 panel keeps each supplied metric population's league, season, target, selector, horizon and sample count. It displays accuracy, natural-log loss, Brier, MAE, RMSE, signed bias and calibration error where supplied. Exact referenced game/fit parts must be selected separately; the browser verifies both compressed and decoded bytes and hashes before rendering a bounded part. Loading one part does not certify every referenced part or the whole physical season.

AP, other ranking systems and the March project transfer remain explicitly source-qualified work. The private transfer inventory separates reused mechanisms, new implementations, proposed candidates and source-blocked inputs. A ranking row needs the correct league, season, team mapping, source authorization and publication/original-availability proof before a game cutoff. An unranked AP team does not receive an invented last-place rank. Men's and women's NET remain separate, with no invented preseason NET. No transfer inventory or implementation test is evidence that every March feature was fitted or improved these models.

**No 2026–27 outcome-based feature/model selection or promotion is permitted.** Missing forecasts, source clocks, ranking admission, provider coverage, qualified line-result distributions and the older calibration/paired-study gaps remain explicit until admitted owner work closes them. Private execution packages, active feature recipes and raw sources remain outside this public repository.

### Load the current and retained evidence

1. Load `B053_CURRENT_DASHBOARD_DATA.json` in the main report picker. Use **Season table**, **Show all loaded games**, the season/gender/model controls and complete pagination. Its supplied predictions and source-only rows retain their original identities, clocks and missing-capability reasons.
2. Load the retained `B052_FULL_SEASON_SCHEDULE_COMPACT.json` in **Full-season schedule observations**. All **23,603 provider-native IDs relate to 2026–27 only**. Its **2,520 null tip times**, 39 ambiguous date responses and 110 rejected records remain unresolved; provider IDs do not certify unique physical games.
3. Load `B052_CURRENT_ELIGIBILITY_LEDGER.json`, the delivered copy of member `B047R1_current_eligibility_ledger.json`, in **Why a source game has no current forecast**. Its dated **1,793 identities / 1,322 gate passes / 445 rejected feature rows / 26 missing rows** do not become B053 or V4 prediction counts.
4. To inspect the older science, replace the main report with `B046_PRIVATE_DASHBOARD_DATA.json` and its exact matching `B047R1_PRIVATE_IDENTITY_OVERLAY.json`. The **47,130 rows / 2,445 display groups** remain that baseline's population. Do not attach that identity overlay to a different main report.
5. When the actual B054 owner return provides `B054_V4_PRIVATE_REVIEW.json`, select it in **V4 rolling-model review**. Choose a supplied metric population or select a named evidence stream and its pinned local gzip part. Empty populations, unloaded references, failed imports and missing predictions are different states. A rejected replacement preserves the previous valid view.

The viewer performs local file inspection only. It makes no provider request, starts no training, uploads no selected file and changes no audience. The V4 panel can be cleared independently of the main report, schedule and eligibility views. Reloading the page clears in-memory imports; select the files again to restore the views.

### Selection, ranking and comparison requirements

Rolling study windows use verified season calendars and completed earlier seasons. Two-season, three-season, expanding and recency-weighted selectors require their own chronological membership and training-only preprocessing, tuning, calibration and ensemble evidence. Calendar reconstruction supplies formal season boundaries; it does not prove original possession of any game label, ranking or source record. A current season's results cannot select the recipe evaluated on that season.

The March transfer audit retains old negative findings and treats a source catalog as an inventory, not an executed feature bank. Pinned existing ranking bytes may be checked without granting historical availability or a team-ID mapping. AP native editions, AP rows delivered through an ordinal archive and other systems keep distinct product identities. Missing authorization, edition clocks or exact team mapping blocks numeric admission. The [AP describes its weekly ranking points](https://www.ap.org/media-center/press-releases/2023/ap-to-release-first-all-time-college-basketball-ranking/); the [NCAA explains NET's December start, absence of preseason inputs and different men's/women's algorithms](https://www.ncaa.org/news/march-basketball/media-center-how-do-net-rankings-work-in-ncaa-tournament-selection/). Neither description supplies the historical input records required for a model.

The retained registry still accounts for logistic regression, linear/ridge regression, Extra Trees, histogram gradient boosting, XGBoost, LightGBM, CatBoost, PyTorch, TensorFlow, ensembles, blends and calibration. Installed dependencies, a registered candidate, a committed fit, an eligible forecast, a matched evaluation and a promoted champion are distinct states. The V4 file displays the owner report's typed counts and remaining support gaps; it does not infer model execution from a family label or a stream's row count.

Winner/probability comparisons require matched outcomes and natural-log loss, Brier, accuracy and calibration support. Point margin and total require MAE, RMSE and bias; supported uncertainty distributions need their own diagnostics. Cover/push/loss requires the exact signed line, provider/product, time, settlement/overtime rules and admitted purged empirical evidence or an integer distribution retaining push mass. No winner-to-cover substitution is allowed. DraftKings, Kalshi and Polymarket cohorts remain separate, including US/international products, with no claim of complete provider or three-season coverage.

Known missing references fail explicitly. They do not authorize cache-miss replacement, provider retries or refits. Source HTTP, object retrieval, verified cache, replay, original availability, fixtures and actual owner science retain separate receipts. Resource measurement must precede concurrency choices on the current owner instance; a prior measurement does not establish present resources, whole-history cost or the next-run ETA. The earlier dated B052 wall time and worker count remain recorded below.

### Public validation scope

The added checks use invented files to verify four-track separation, cohort qualifications, null preservation, strict JSON, bounded gzip decoding, exact compressed/logical pins and failure preservation. Real Chromium checks exercise desktop/mobile imports, filters, pagination and literal text rendering. These are engineering checks, not owner fits, evaluations or scientific improvement. The actual owner file is validated privately and is never committed as a public fixture.

</details>

<details>
<summary>Dated B053 recovery instructions — before the actual B053 owner return</summary>

## B053 recovery and current dashboard use — November 8, 2026 UTC

**B053 is prepared and tested; its next authenticated owner run is still required.** The latest actual owner result is B052: **5/16 stages completed, zero recorded failed stages and 11 not entered**, with `B048_SUMMARY_EXCEEDS_REPORT_PART_BOUND` between stages 05 and 05b. B053 repairs bounded coverage-report serialization while preserving the model calculations, eligibility decisions, scientific identities and stage order. **B046 remains scientific authority at 9/16.** No B053 fit, forecast, paired gain or promotion is credited.

### Restore the views after a disconnected session

Open the [NCAA report viewer](https://alvaro-ncaa-research-review.alv-mendizabal.chatgpt.site/private-report/index.html). Imported files live in the browser tab; reloading or clearing removes the in-memory view. A reopened page therefore requires the files to be selected again.

1. Under **Choose your NCAA dashboard JSON file**, load `B052_SOURCE_SNAPSHOT_DASHBOARD_DATA.json` to inspect the current source snapshot. Select **Season table**, then **Show all loaded games**. The table exposes the supplied winner/probability, margin, total and line-result fields with their availability states.
2. Under **Full-season schedule observations**, load the actual owner-produced `B052_FULL_SEASON_SCHEDULE_COMPACT.json` identified below by its `48a05041…` pin. Select **Show all schedule records**, then use the gender, provider, exact-date and search controls or page through every loaded record. **Missing exact tip time** exposes records excluded by exact-date filters.
3. Under **Why a source game has no current forecast**, load `B052_CURRENT_ELIGIBILITY_LEDGER.json`, the delivered copy of the actual B052 member `B047R1_current_eligibility_ledger.json`. Select **Show every loaded eligibility row** to inspect every source identity; narrow by the recorded gate state or failure reason only when investigating a particular gap.
4. To inspect retained scientific results, replace the main report with `B046_PRIVATE_DASHBOARD_DATA.json` and select its matching `B047R1_PRIVATE_IDENTITY_OVERLAY.json`. The schedule and eligibility panels remain independent. Do not attach that older identity overlay to the source-only main report.
5. Continue computation with the authenticated private B053 package and its matching delivered command file. Use the final private instructions, preserve every terminal and retrieval receipt separately, and return the actual owner archive. The public viewer is an inspection surface; selecting files does not run training. Execution handoffs and their private storage locations remain outside this repository's [publication boundary](../../docs/PUBLICATION_BOUNDARY.md).

### What each input accounts for

| Selected input | Retained population | Remaining coverage boundary |
|---|---|---|
| Actual B052 schedule compact | **23,603 provider-native IDs for 2026–27 only** | **2,520 null exact tip times**, 39 ambiguous date responses and 110 rejected records. Provider IDs are not unique physical games; complete physical-season coverage is unproved. |
| Current source-only main report | **2,446 source game rows**, 1,113 numeric-final rows and 58 missing event clocks | **Zero supplied winner, margin or total predictions.** Loading these rows cannot fill a missing model issue. |
| `B052_CURRENT_ELIGIBILITY_LEDGER.json` (original member `B047R1_current_eligibility_ledger.json`) | **1,793 source identities:** 1,322 input-gate passes, 445 rejected feature rows and 26 missing feature rows | A gate pass is not an admitted forecast, fit or matched provider comparison. The old 447 unretained historical reasons remain a separate gap. |
| Retained scientific baseline with its matching overlay | **47,130 game/model rows / 2,445 display groups** | **Zero supplied per-game rolling winner records and zero qualified cover/push/loss groups.** Original dates, cohorts and metrics remain unchanged. |

The requested two historical seasons and current season still need separate, matched data and evaluation coverage. The 23,603 schedule IDs establish neither three-season modeling coverage nor cross-provider uniqueness. Showing every loaded row resolves hidden filters and pagination; it cannot establish that an absent source game or forecast exists.

### Remaining modeling and evaluation work

| Requested output | Required evidence and metrics |
|---|---|
| Winner and win probability | Accuracy, natural-log loss, Brier, calibration/reliability and supported AUC/uncertainty on exact matched games, horizons and information sets. Every comparison retains its membership count. |
| Point margin, score centers and total points | MAE, RMSE and signed bias on matching completed outcomes, plus supported interval/distribution diagnostics. Point centers do not establish line-conditioned probabilities. |
| Cover, push and loss | Exact signed line, provider/product, issue and availability times, settlement and overtime rules, with admitted purged empirical out-of-fold evidence or an integer margin distribution that preserves push mass. |
| DraftKings, Kalshi and Polymarket comparisons | Separate provider cohorts and a proved common cohort, preserving US/international products, availability clocks, refusals and rights limits. Complete three-provider coverage is not established. |
| Every-team, every-game rolling models | Chronological per-game membership, earlier completed-game and source availability, fitted-artifact identity, issue time, prediction and later outcome. Dated recovery never gains earlier availability or prospective issue credit. |

The unchanged registry retains **10 base families, 26 heads and five study arms**: sklearn logistic and linear/ridge regression, Extra Trees, histogram gradient boosting, XGBoost, LightGBM, CatBoost, PyTorch and TensorFlow classification/regression candidates, plus all retained ensembles, blends and calibrations. Registration, installed dependencies, executed fits, evaluated predictions and promotion remain distinct. The final private package audit records **1,927/1,927 local tests**; optional XGBoost, LightGBM, CatBoost, PyTorch and TensorFlow were absent in that assistant fixture environment, so no optional owner fit is inferred.

Basketball, injury/availability and market-feature expansions require their original clocks, identities and matched ablation evidence. **52 priority calibration contexts and the all-family paired monthly studies remain open.** The retained 162-game men's market cohort still favors Polymarket International on log loss and Brier. **No 2026–27 outcome-based selection or promotion is permitted.** The detailed dated provider, model, injury and cohort findings below retain their original scope.

Known missing references must fail explicitly; they do not authorize provider retries, cache-miss substitution or refitting. Resource-aware execution must measure the current instance and shared limits before choosing concurrency. The dated B052 owner wall time was **748.452 seconds** with **six fit workers**. Current live owner state, next-run ETA and attributable cost remain unmeasured; the assistant's local package tests establish no owner speedup. Generic browser CI and source publication checks do not establish the layout of the actual private files in a browser.

The sections below preserve earlier findings as dated evidence. The current actual execution status is B052, while the prepared next continuation is B053.


</details>

## Actual B052 owner return and per-game eligibility — November 8, 2026 UTC

Authenticated run **20261108T063651Z_d7a6c2ff** preserved **5/16 completed stages, zero recorded failed stages and 11 not entered**. The run-level result is **FAILED_PARTIAL_WORK_PRESERVED**: it stopped between stage 05 and stage 05b while serializing the coverage summary, with `B048_SUMMARY_EXCEEDS_REPORT_PART_BOUND`. The recorded wall time is **748.452 seconds**. This identifies a bounded report-writing failure, without attributing a hardware or connection cause. The physical ledger verifies **zero newly committed target, scalar, empirical or unclassified model artifacts** and **108 reused historical target fits**; uncommitted estimation is not asserted. No new forecast or scientific improvement is credited.

The actual owner-produced **B052_FULL_SEASON_SCHEDULE_COMPACT.json** now contains all **23,603 provider-native records** in **4,744,902 bytes**, SHA-256 `48a0504151d2993195f2ced268f256895ad1d5cc5affda27587c84f28ff5f766`. Its underlying B051 index, source version and original clocks are unchanged. Expanded canonical display: **51,300,443 bytes**, SHA-256 `c7a70ac520b7993120daa2ead0dccc6ef4ac456434543e3e0a46b8e3c207782e`. Source-index logical content: **51,286,695 bytes**, SHA-256 `b7948455cc9d8336b66c45229b6a7486cba2be9c7991cbfd4b68bddeaa280d93`. The earlier assistant projection and its `3902194e…` physical pin remain dated evidence below. **2,520 exact tip times remain null**. All 1,460 date slots have dispositions, but 39 ambiguous responses and 110 rejected records still prevent certification of a complete physical season. Source IDs, physical games and model-evaluation cohorts remain different populations.

The main report picker also accepts **B052_SOURCE_SNAPSHOT_DASHBOARD_DATA.json**, an unchanged delivery copy of the actual owner member `reports/initial_current_coverage/B037_DASHBOARD_DATA.json`: **10,923,449 bytes**, SHA-256 `48ee10338c5259bcac077683be4f42fab897c6a913b8010bc2e4d0ead154d821`. The exact importer validates and loads **2,446 source game rows**, **zero supplied winner/margin/total predictions**, **1,113 numeric-final source rows** and **58 missing event clocks**. This source-only snapshot replaces the selected main report; it does not combine with the older 47,130-row scientific baseline or its overlay. The schedule and eligibility views remain independent.

Open the [private NCAA viewer](https://alvaro-ncaa-research-review.alv-mendizabal.chatgpt.site/private-report/index.html#eligibility-review) and select **B047R1_current_eligibility_ledger.json** from this owner return to inspect every current gate reason. Its exact file pin is **1,694,450 bytes**, SHA-256 `37ca6772f442e23d9c4c4469534d0cf70f4802524aed482b73cf83a5e91ef964`. The local importer verifies schema, exact identities, count conservation, overlapping reasons and observable gate decisions. It retains null clocks, computes the selected file hash and distinguishes this authenticated B052 pin from an unrecognized local file. Files stay in the tab; the public Site does not contain these private records.

| Gender | Source identities | Input gate passed | Feature row rejected | No feature row |
|---|---:|---:|---:|---:|
| Men | 896 | 649 | 226 | 21 |
| Women | 897 | 673 | 219 | 5 |
| Both | 1,793 | 1,322 | 445 | 26 |

**A gate pass is not a forecast, admitted model issue or eligible provider comparison.** The 1,767 feature rows retain **932 null outcome-availability clocks**. Overlapping reasons account for 439 away-history failures, nine home-history failures, 26 missing feature rows, 17 source-status failures and nine unconfirmed source tip times. The viewer shows every reason, raw gate input and recorded parser reason, with gender/status/reason filters, exact-ID search and complete pagination. It does not borrow forecasts or infer aliases. The old **447 historical per-game rejection reasons were not retained**; the new 445 rejected feature rows do not replace or reconstruct them.

B046 remains scientific authority at 9/16. The **47,130-row baseline / 2,445 display groups**, **1,923 immutable issues**, **zero supplied per-game rolling winner records**, **zero qualified cover/push/loss groups**, 52 priority-calibration contexts and all-family paired-study gap remain unchanged. The new schedule and eligibility views neither expand model denominators nor fill unsupported probabilities. Current-season outcomes cannot select or promote models. Literal owner/worker/bootstrap/source-preflight/source-retrieval/RETURN/shell-exit lines were not supplied with this return; recorded completion and return-readback receipts remain separate evidence.


## Dated assistant compact schedule file — before the B052 owner return

Load **B052_FULL_SEASON_SCHEDULE_COMPACT.json** in the [private NCAA viewer](https://alvaro-ncaa-research-review.alv-mendizabal.chatgpt.site/private-report/index.html). The current private delivery preserves all **23,603 provider-native records** from the authenticated B051 index. Its **4,744,935 bytes** have SHA-256 `3902194e3cde3321380270c4d742b6f895554b98938df56ec367af48c29b6407`. The expanded canonical display JSON is **51,300,443 bytes**, SHA-256 `c7a70ac520b7993120daa2ead0dccc6ef4ac456434543e3e0a46b8e3c207782e`; the exact viewer functions loaded every record and an independent Node stream verified that digest.

The underlying source-index logical bytes remain **51,286,695**, SHA-256 `b7948455cc9d8336b66c45229b6a7486cba2be9c7991cbfd4b68bddeaa280d93`. This is a rebuilt, independently validated review projection of owner **20261108T015946Z_d34f8020**, with the index's original source version and clocks. It adds no owner execution, forecast or model improvement. **2,520 exact tip times remain null**, and the 39 ambiguous date responses / 110 rejected source records still prevent a complete-season claim. Provider-native IDs remain separate from physical games and model evaluation cohorts.

The earlier pre-interruption projection pins are retained below as dated audit evidence. Its physical file became unavailable with the workspace loss, so no direct byte comparison or exact explanation of the difference between those two projection variants is claimed. Use the current `3902194e…` file pin above for this delivery. The older **47,130-row baseline and its matching identity overlay** remain separate inputs; importing the schedule does not change their forecasts, metrics or denominators.

The [Site publication receipt](https://alvaro-ncaa-research-review.alv-mendizabal.chatgpt.site/publication.json) identifies the published source and preserves earlier releases. GitHub source validation and Site deployment retain separate receipts. Actual private-file validation is through the exact Node viewer contract; actual private browser layout is not claimed.

<details>
<summary>Dated publication interruption — recorded before recovery</summary>

## Publication availability — November 8, 2026 UTC

This repository contains the compact importer and its tested generic viewer. The existing public Site was last rechecked at **2026-11-08T03:06:46Z** and remains on **version 23**, before this importer was deployed. The private compact artifact was produced and validated locally, but its delivery is pending. No new Site deployment or working private download is claimed by this source update. The authenticated B051 findings below remain valid independently of publication availability.

</details>

## Actual B051 owner return — authenticated November 8, 2026 UTC

**Source refresh completed, including the full-season collection plan. Model restoration then stopped at an exact implementation-identity guard.** Authenticated owner run **20261108T015946Z_d34f8020** recorded **FAILED_PARTIAL_WORK_PRESERVED**: **1/16 stages completed**, `01_authenticate_and_restore_parent` failed, and the remaining 14 stages were not entered. The recorded error is `B035_REUSE_SCIENTIFIC_IMPLEMENTATION_CHANGED:b032_resume.py`. This is an identified compatibility failure, without a new hardware, operating-system or connection-cause claim.

The owner-produced schedule report accounts for **1,460/1,460 provider/gender/date slots** across the full-season query interval. It records **458 validated responses, 963 empty responses and 39 ambiguous responses**, with **110 rejected source records** and **23,603 provider-native IDs** in the retained index. An index ID is not a verified cross-provider physical game. Empty and ambiguous responses do not prove that a date has no games. The collector retains `full_season_complete=false` and `complete_official_denominator=false`.

The original owner display export is **REFERENCE_ONLY_DISPLAY_BYTE_BOUND**: **23,603 records expected and zero included**, because the complete index exceeded its unchanged 25 MiB display-file bound. Its report and exact source-index references are preserved. Loading that reference-only file does not load 23,603 games. No new forecast is joined to schedule-only records, and the older 47,130-row baseline / 2,445 display groups retain their separate denominators.

<details>
<summary>Pre-interruption projection audit — retained earlier variant</summary>

The prepared private **B052_FULL_SEASON_SCHEDULE_COMPACT.json** makes all **23,603 retained index records** loadable in the existing private viewer. Its **4,744,935 bytes** have SHA-256 `13580d79b75255fee79bd66524a7f3aa93640f28eee34406bc93d24228869ea2`. This is a lossless review-derived projection of the authenticated B051 owner index, not a new owner execution. The exact viewer contract loaded every row in a private Node audit. An independent streamed reconstruction matched the **51,300,443-byte** canonical expanded JSON and SHA-256 `f50f68e8b45c9c5ee75329aca3ab9d7b0baf31a7e3c69a19d9b4a19fda880996`, without joining one large canonical string. A real private browser layout is not claimed.

The loaded source populations remain **ESPN men 6,010; ESPN women 5,772; NCAA official men 6,049; NCAA official women 5,772**. Exactly **2,520 records retain null exact tip times**; query dates do not replace them. The loaded index reports zero identity-change flags, which does not resolve the separate 39 ambiguous date responses, 110 rejected source records or older cross-provider identity gaps. Every schedule-only forecast field remains null with its retained reason. The baseline, identity overlay, metrics and model denominators are unchanged.

</details>

| Evidence layer | Authenticated B051 observation |
|---|---|
| Physical outer ZIP | 17,447,175 bytes; SHA-256 `507cea7ee679c64fc44211770770fe48dbc91896c319fecfc54acdb47fdb9eb7` |
| Nested owner return | 17,546,374 bytes; SHA-256 `0c1801e4070992b32771cd6c92128be4ab8013c0e13901222dee173bef9e1e90` |
| Executed source | 12,276,860 bytes; SHA-256 `00a1540ac2766c30089e4a8cc1d856bcbf7d699ae4706aa32f06a08d2706ee73` |
| ZIP and manifest closure | 4 outer / 178 nested / 478 source members; safe unique explicit regular names, CRCs, exact active B051/runtime b051 manifest |
| Owner fixture gate | 1,686 passed / 1 optional Linux pidfd skip / 0 failures / 0 errors; fixtures are not scientific fits |
| Initialized physical fit ledger | 0 newly committed target / scalar / empirical / unclassified model artifacts; uncommitted estimation is not asserted zero |
| Recorded completion | 2026-11-08T02:31:06.721488+00:00; owner wall time 1,880.066 seconds |
| Final-return readback receipt | Nested full bytes verified at 2026-11-08T02:31:07.845135+00:00 |
| Literal terminal evidence | Current RETURN, worker-terminal, bootstrap-terminal, source-preflight, source-retrieval and observed shell-exit lines not supplied |

**B046 remains the scientific partial authority at 9/16.** No new owner fit, per-game rolling forecast, cover/push/loss probability, injury/path gain or scientific improvement is credited to B051. The older baseline still supplies zero per-game rolling winner records and zero qualified cover groups. The 52-context priority-calibration gap and all-family paired monthly study gap remain open. Registered model families, dependencies, admitted physical fits, forecasts and evaluated gains remain separate states. Current 2026–27 outcomes cannot select or promote a model. B052 is implementation preparation until authenticated owner work establishes otherwise.

The earlier B050, B049, B048, B047R1 and scientific sections below are retained as dated evidence. Later source capture does not replace their original availability clocks, provider populations, physical fit totals or immutable issues.

## B052 compact schedule viewer and dated capability ledger

The optional schedule importer now also accepts `sel.ncaa.b052.schedule_display.compact.v1`. This lossless column-and-dictionary representation reconstructs the unchanged `sel.ncaa.b050.schedule_display.v1` records, preserving every original source identity, clock, reference, null prediction and eligibility reason. It retains the **25 MiB physical input limit**, the **100,000 source-ID bound** and the **800,000,000-byte decoded object bound**. The browser processes bounded JSON tokens instead of constructing one large canonical string. Duplicate columns, overlapping constants, invalid dictionary indices, duplicate identities, mismatched owner/source/reference bindings, missing fields, nonfinite numbers and forecast-bearing schedule records are rejected before replacing a valid view.

An owner-generated projection may reuse an earlier authenticated index. Its metadata and provenance retain the **source-index owner**, while the separate projection receipt identifies the owner execution that generated the projection. Those two owner identities are not assumed to be the same.

A compact projection derived during review is labeled **assistant-derived from an authenticated owner index**, with the original run and source version retained. It is not a newly executed owner run. The browser computes the selected compact file's physical SHA-256 and enforces the decoded schedule contracts. The separately declared decoded canonical digest remains generator evidence; the browser does not claim to reverify that digest or fetch the referenced private raw bodies. A failed import leaves the prior schedule, baseline and overlay intact. All records can be reached through pagination, provider/gender/date filters and the reset control.

| Capability | Current evidence and remaining requirement |
|---|---|
| Current-season source inventory | B051 retained 23,603 provider-native IDs; exact loaded-row counts remain visible. The 39 ambiguous date responses, 110 rejected records and unproved physical denominator prevent a complete-season claim. |
| Winner, win probability, margin and total | Existing baseline values retain their authored model and information clocks. B051 adds no prediction; parent-model restoration stopped before the scientific stages. |
| Per-game rolling winner forecasts | The retained baseline supplies zero such records. Complete pregame memberships, source availability and admitted fit/forecast receipts are required. |
| Cover, push and loss probabilities | Zero qualified baseline groups. Exact line/provider/product/time/rules and a qualified integer distribution or purged empirical out-of-fold evidence remain required. |
| DraftKings, Kalshi and Polymarket comparisons | Original provider products, cohorts and clocks remain separate. New source observations do not enlarge a paired forecast denominator; Polymarket US and international remain distinct. |
| Model families and target heads | Ten registered base families / 26 heads, with existing ensembles and five study arms. B051 commits zero new physical model artifacts. Dependency, admission, fitting, evaluation and promotion states are separate. |
| Calibration, basketball, path and injury gains | The 52 priority calibration contexts and all-family paired monthly analysis remain open. No new current-season selection or improvement is credited. |

The compact decoder's tests use invented records. Hosted browser validation exercises actual file selection, physical hashing, bounded pagination and baseline preservation at desktop/mobile widths. Actual private-file validation is reported separately in the delivery; it does not imply that a private browser layout was observed.

## Actual B050 return — authenticated November 8, 2026 UTC

The actual owner run **20261107T235154Z_0a962d1c** recorded **FAILED_PARTIAL_WORK_PRESERVED** with **0/16 completed stages**. `04_latest_source_refresh` failed after preserving acquired source work; the other 15 stages were not entered. The run passed its owner fixture gate: **1,578 passed, 1 skipped, zero failures and zero errors** across 1,579 planned cases. The earlier local 1,579/1,579 suite remains dated preparation evidence, not an owner scientific result.

The failure is identified by the authenticated source, exact traceback and published acquisition-reference receipt: `B050_SCHEDULE_REFERENCE_SCHEMA_OR_BOUND`. The acquisition report is **113,330,820 bytes**, while the schedule reader admits references no larger than **50,331,648 bytes (48 MiB)**. Source acquisition and bounded observation queues were preserved, but the full-season collector did not initialize. **No authenticated full-season schedule report or display export was produced by this return.** Do not load an invented or prepared replacement into the optional schedule panel. This identifies an input-bound defect; it does not establish an instance, operating-system or ChatGPT connection cause.

### Separate evidence layers

| Layer | Authenticated result |
|---|---|
| Physical uploaded outer return | 14,648,993 bytes; SHA-256 `048fc2149f4fb90a3b3e62146cce04486ec9667fbe4c6e6422f60e86c7c68d3d` |
| Nested owner return | 14,667,509 bytes; SHA-256 `5a1dd316af310187d060e4dc87f81d2a54cfed91148d2f9b08973a10bd798ab7` |
| Embedded executable source | 12,070,577 bytes; SHA-256 `7cbd06145e51a12859ef6f9796874e24ecd2f559f5996f0dedb008a8ec675dd8` |
| Archive and release authentication | 4 outer, 151 nested and 459 source members; safe unique explicit regular names, all CRCs, exact manifest closure, active B050/runtime b050 |
| Recorded owner completion | `FAILED_PARTIAL_WORK_PRESERVED`; 0 completed, 1 failed and 15 unentered stages |
| Physical model accounting | Initialized and verified ledger: zero newly committed target, scalar and empirical fits, zero unclassified committed model artifacts, and zero verified committed contracts |
| Separate literal terminal receipts | Worker terminal, bootstrap terminal, source preflight and observed shell exit not supplied with this attachment; archive completion receipts do not replace them |

The zero physical counts apply to verified commits. Unconfirmed or uncommitted estimation is not asserted to be zero. Acquisition progress units, newly captured provider HTTP, fresh storage reads, verified cache and historical replay also remain separate. Current order books, later retrievals, metadata and failed calls create no earlier availability or historical forecasting credit.

**B046 remains the last scientific partial authority at 9/16.** Its 4,033 target, 701 scalar and 24 empirical physical fits across 4,851 contracts remain dated evidence. The unchanged baseline retains 47,130 rows, 2,808 source IDs and 2,445 separately grouped displays, 363 archived identity links, 649 remaining official-source gaps, 1,923 immutable issues, zero supplied per-game rolling winner records and zero qualified cover/push/loss groups. Preserved source versions, original forecasts, native reconstructions, training and availability clocks, and historical model/provider cohorts are not replaced by the new acquisition queues.

The **52-context priority-calibration gap** and **all-family paired monthly study gap** remain open. Ten registered families and 26 target heads describe implemented capability; B050 supplies no new admitted owner family fit, rolling output, injury/path gain or model superiority. Current 2026–27 outcomes remain ineligible for selecting or promoting a model. B051 is successor preparation until authenticated owner work proves otherwise; software checks and fixture fits cannot establish scientific improvement.

The current dashboard prepends this actual B050 status and keeps earlier startup/owner evidence below with dated labels. Its optional schedule importer remains available for a future authenticated export. Every existing baseline value, metric population, source clock and missing-capability reason remains intact. The sections below preserve the earlier preparation and owner-return history in its original dated scope.

## B050 optional full-season schedule viewer

The separate **Full-season schedule observations** panel accepts `B050_FULL_SEASON_SCHEDULE_DATA.json` from an owner return when that export is supplied. It works independently of the retained baseline dashboard and its identity overlay. No owner execution, newly captured schedule or model result is implied by preparing this viewer.

The panel preserves provider-native records from ESPN and the NCAA official source, with separate provider and gender counts, exact-event-date filters, missing-tip-time counts, source conflicts, original source clocks and raw-reference details. It does not join records across providers or count two provider observations as two distinct official games. Missing event times remain null; a source query date or an unverified reported time does not replace an exact tipoff. Every schedule-only forecast field remains null with its supplied reason.

The import verifies the selected file's physical byte count and SHA-256, its schema, declared counts, provider-native identities, reference bindings and null-forecast safeguards. Files are limited to 25 MiB and 100,000 provider-native IDs; rows are paginated. A reference-only export shows the retained index's expected population and the explicit byte/index-limit reason, with zero loaded records. It never renders unloaded rows as an empty or complete season. Supplied proof flags are retained as claims from the file; the browser does not retrieve or independently authenticate their referenced raw bodies.

Schedule filters, clearing and import failures leave baseline arrays, the optional identity overlay, model forecasts and scientific metric populations unchanged. The local page performs no uploads or provider requests. Generic Node and hosted Chromium fixtures cover provider separation, time/null semantics, source conflicts, reference-only states, physical-file hashing, stale-load rejection and unchanged baseline content. These are software checks, not scientific results or an observation of the actual private browser layout.

## B050 dashboard preparation — November 7, 2026 UTC

### Latest reported startup attempt

The owner supplied terminal text for a B049 attempt showing `SyntaxError: source code cannot contain null bytes` at the leading `PK` archive bytes, followed by the literal `OBSERVED_SHELL_EXIT=1`. No B049 program `RETURN_STATUS`, `RETURN_BYTES`, `RETURN_SHA256`, `RETURN_ZIP`, or owner-terminal line accompanies that attempt. The bytes on the owner's machine have not been authenticated. A validated prepared archive does not establish that those same bytes reached the owner machine, and this startup failure does not establish a completed program run or new scientific work.

The authenticated B048 return described below remains the latest physical owner return in the retained handoff; it stopped at the fixture gate, before scientific stage entry, at 0/16. B046 remains the latest retained scientific partial execution at 9/16. Preserve the program's recorded state, worker terminal, observed shell exit, and scientific stage completion as separate fields. New local tests and dashboard changes add no owner fits, provider calls, issued forecasts, or season-completeness credit.

### Viewer changes in this preparation

The private report viewer now includes an **Original vs per-game rolling** comparison. Each cell retains one supplied forecast row's winner, home probability, score centers, margin, total, cover/push/away-cover candidate when supplied, model identity, and pregame cutoff. Original frozen records, reconstructed originals, and per-game rolling reconstructions occupy separate columns. An absent arm stays visibly absent; weekly and latest-available reconstructions remain available in the detailed game view. The viewer does not select a champion or assemble targets from different forecast rows.

The coverage queue displays the filtered population alongside the full loaded population, the number of games hidden by filters, and loaded versus preserved game/model rows. **Show all loaded games** clears all game-membership filters. Each capability card opens the corresponding missing-capability queue. The rolling-winner count now respects the selected stream and recipe, fixing cross-model count credit. This is a supplied-record count; it does not independently authenticate a fitted artifact, complete pregame training membership, or full official-season coverage.

**Export filtered game inventory** downloads the exact visible game membership, selected row identities, per-target presence, and recovery actions as JSON. The export records the loaded report pin and preserves the full identity-overlay denominator separately from the filtered source-game count. It does not create a paired evaluation cohort or recompute metrics.

For the delivered retained evidence, first choose `B046_PRIVATE_DASHBOARD_DATA.json`, then choose `B047R1_PRIVATE_IDENTITY_OVERLAY.json` in the overlay section. **Show all loaded games** recovers the unfiltered source inventory; the identity-overlay panel reports the separately grouped inventory. These files retain their original dates.

Selecting a ZIP/PYZ archive, invalid UTF-8, or incomplete JSON now produces a specific correction in the report loader. Parsing and validation happen before replacing the current report. No network request or browser persistence is introduced; the existing `connect-src 'none'` policy remains in force. Public delivery remains generic viewer code and sanitized evidence. Private source rows and active forecast values remain in the owner's selected files.

The preserved 47,130 game/model rows, exact identity overlay, historical metrics, provider clocks, source classifications, unresolved gaps, and retained versions remain separate evidence. Displaying every loaded source game or overlay group does not certify the complete current season, all three provider histories, qualified cover probabilities, or completed rolling research. Every missing output still requires its exact input, eligibility, fitted-artifact, and evaluation proof.

## B048 season workspace — dated review

### Actual B048 return authenticated — November 7, 2026 UTC

B048 was owner-executed and recorded **FAILED_PARTIAL_WORK_PRESERVED** at its fresh-package fixture gate, before scientific stage entry: **0/16 stages completed**, all 16 unreached. The owner summary records **zero new owner fits**. No new forecast, provider coverage, model improvement or complete-season certification is credited.

The actual owner suite recorded **1,456 parent cases: 1,454 passed, 1 skipped and one errored case**. That single unsuccessful case emitted **one error event and one failure event** across its subtests; these are not two separate failed cases. The regression concerns mutation detection in the predecessor-worker liveness guard. The earlier local **1,456/1,456 passed** result remains dated preparation evidence, separately from this failed owner attempt.

Independent physical inspection verifies **4 outer members, 99 nested owner-return members and 434 embedded-source members**: safe casefold-unique explicit regular-file names, every CRC and exact active-manifest closure. The **12,404,420-byte** outer has SHA-256 `3bbe21fe4e3a618fe121026ab9dd3ccbf58e0e4417348ec45fd3aa5c460c00bc`; its embedded source exactly matches the prepared B048 package. The retained final-return full-readback receipt agrees with the enclosed bytes. This confirms the returned diagnostic artifact, not scientific execution or current remote availability. Separate literal **worker-terminal and observed shell-exit receipts remain unobserved**.

### Dated physical B047R1 return — authenticated November 7, 2026 UTC

Independent inspection of the uploaded return now verifies **4 outer members, 105 nested owner-return members and 416 embedded-source members**: safe casefold-unique explicit regular-file names, every CRC and exact active-manifest closure. The **12,088,538-byte** physical outer has SHA-256 `39f09317dbecae94440100922743fc1f380d5ee8b1bd9a533eab6d5b94ca1cd3`. Its nested return exactly matches the previously verified cloud bytes. The physical-attachment comparison is complete.

B047R1 was owner-executed and recorded **FAILED_PARTIAL_WORK_PRESERVED** before scientific stage entry: **0/16 stages completed**, **zero newly committed target/scalar/empirical fits or contract objects**, and **zero reuses**. All 16 stages are unreached. The owner fixtures recorded **1,368 passed / 1 skipped / 0 failures / 0 errors**, separately from the earlier prepared **1,369/1,369** result. The retained durable-return record agrees with the enclosed bytes; separate literal **worker-terminal and observed shell-exit receipts remain unobserved**. Physical authentication supplies no new forecast, provider coverage, model improvement or complete-season certification.

The NCAA workspace now starts with the complete **supplied source-game inventory**, using the NFL dashboard's season-to-game navigation pattern. The [private local viewer](https://alvaro-ncaa-research-review.alv-mendizabal.chatgpt.site/private-report/index.html) exposes winner, home win probability, projected home/away scores, point margin, total and line-conditioned cover/push/loss in one table. Model/version and evidence clocks stay attached. A fixed display order is used when all models are selected; it does not rank on current outcomes.

Use the season, reporting window, gender, stream, model version, completion and missing-capability filters. Open **Detailed games** for every supplied forecast version. The recovery queue explains missing model rows, exact source identity, margin/total outputs, per-game refits, spread contracts and numeric finals. A completed flag cannot manufacture a final score. Source versions and unmatched official candidates remain visible; the official physical-game universe is not certified.

### Authenticated B046 evidence

| Population | Actual evidence | Interpretation |
|---|---:|---|
| Workflow | 9 / 16 completed | Injury research resource-deferred; durable final partial return |
| Physical committed target / scalar / empirical fits | 4,033 / 701 / 24 | Returned ledger and original owner readback independently reconciled |
| Commit objects | 4,851 | Contract objects, not the sum of fit types |
| Durable pre-study target / game-model / display rows | 85,466 / 47,127 / 47,130 | Three unresolved source candidates remain separate |
| Independently reconciled metric panels / checks | 1,499 / 4,699 | 1,496 model panels plus three provider panels; zero mismatches |
| Immutable source-journal rows | 1,923 | B046 source 1,032; B045 source 552; B042 source 339 |
| B046 baseline / later journal-only rows | 1,002 / 30 | Later issues do not rewrite the earlier report |
| Exact source bindings restored | 1,793 | Read-only identity repair, original source clocks unchanged |
| Explicit spread comparison contexts | 43,032 | All unavailable under retained evidence requirements; zero qualified cover probabilities or ATS records |

The source acquisition completed November 6, 2026 at 3:55 pm PST. The baseline is November 6 at 4:31 pm PST; the recorded partial-run completion is November 6 at 6:08 pm PST. Separate literal terminal and observed shell-exit lines were not supplied. Owner wall time is 9,306.169 seconds; owner CPU is 8,674.881 seconds; owner high-water RSS is 16,714,358,784 bytes. The simultaneous process-tree peak and exact cloud cost are not established. New committed fits do not by themselves demonstrate injury gains or justify promotion. This review did not freshly import the complete model chain.

### Comparison and metric coverage

The private report displays authored season and week panels with eligible games, forecast rows, accuracy, log loss, Brier, MAE, RMSE, bias, AUC, calibration and all supplied intervals. Provider panels preserve their exact pairwise or explicitly shared membership. Different denominators cannot be ranked as though they were the same games. Empty, absent, unresolved and unqualified data remain distinct.

The latest men’s reconstructed T−60 Polymarket international cohort contains 162 matched games: original model accuracy 82.7160%, log loss 0.3836569104, Brier 0.1227721846; provider accuracy 82.4074%, log loss 0.3353426605, Brier 0.1069854198. Thirteen directional disagreements split 7/6; one provider probability is exactly 0.5. This supports a narrow descriptive comparison, not general probability superiority. The older 161/129/122-game versions remain dated. Polymarket US stays separate and unacquired. Kalshi retains its prior 429 stop. DraftKings current paid-feed credentials were not configured. No missing provider data is presented as complete coverage.

### Model and feature research

Requested families have explicit implementation, dependency and evidence states: sklearn logistic regression; linear and ridge regression; Extra Trees classifiers and regressors; histogram gradient boosting; XGBoost, LightGBM and CatBoost classifiers/regressors; PyTorch and TensorFlow classification/regression; fixed ensembles/blends; chronological calibration and residual-distribution candidates. Implemented code, installed dependencies, an admitted job, a committed fit, an evaluated model and a promoted champion are separate states. The prepared B047R1 registry contains **10 base estimator families and 26 target heads**; fixed ensembles, blends and calibration are separate candidates. B047 remains a dated prepared source version. B047R1 and B048 were subsequently owner-executed on November 7, 2026 UTC and failed before scientific stage entry, with no new scientific results credited. At that dated checkpoint, the B048 owner fixture failure was the latest execution result; the actual B052 return above supersedes its operational status. Local implementation tests do not establish a new committed fit or improved NCAA result.

New frontier outputs keep historical monthly development, per-game rolling reconstruction and latest available previews separate. Existing weekly streams retain their original labels. Earlier-completed game histories, home/away windows, EWM/shrinkage, basketball form, availability versions and genuine in-play paths require original availability before each target cutoff. Current 2026–27 outcomes cannot select families, weights, blends, calibrators or promotions. The two historical seasons remain development-exposed.

Cover probability is conditioned on an exact provider line, event, ordered home/away teams, gender, horizon and full-game product rules. It is distinct from winner probability and from a descriptive ATS win–loss–push record. A validated integer margin distribution or admitted out-of-fold evidence must retain discrete push mass. Missing line/distribution proof is a recovery requirement, never an invented percentage.

### Bounded private artifacts

The viewer accepts the existing report schemas and their bounded local record parts. A separate **Frontier and spread research** area accepts `sel.ncaa.b047.frontier.v1` summaries and B047 or retained B046 gzip JSONL manifests. Choose a stream and its exact pinned part. The browser checks safe unique names, compressed byte count and SHA256, bounded decoded size and declared row count. Only the loaded part receives display credit; this UI does not claim full-root logical closure from a partial view. A failed part leaves the prior valid rows intact. Empty manifests and unloaded parts are distinct.

The optional **Source identity links** panel loads `sel.ncaa.b047r1.identity_overlay.v1` against the exact baseline file byte count and SHA256. It validates row/source counts and direct, same-league, one-to-one links; duplicate, conflicting, chained and cyclic mappings are rejected. The table shows original source IDs alongside their linked existing records and preserves all original game/model rows, numbers, clocks, issue classes and metric populations. Group counts describe the supplied links, without certifying the entire official schedule. A failed overlay leaves the current valid report and overlay intact.

No imported report is uploaded or persisted by the page. Public pages contain only aggregate results and invented examples. Actual per-game data, source feeds, recipes, weights, cloud locations and individuals stay private. Other sports and the existing audience are unchanged.

### Dated evidence below

The following sections preserve earlier research scope and implementation history. Their release labels and clocks remain authoritative; later recovery does not rewrite earlier fit, issue or coverage totals. The older 60,906-row/two-file dashboard assertion remains `UNRESOLVED_OLDER_DASHBOARD_ASSERTION`.

#### Preserved cloud-only audit — November 7, 2026 UTC, before physical inspection

The following unchanged audit paragraph records the earlier evidence boundary; the physical comparison above supersedes its pending attachment status.

An independently verified B047R1 cloud archive records **FAILED_PARTIAL_WORK_PRESERVED** at a pre-stage predecessor guard: **0/16 scientific stages**, **zero new target/scalar/empirical fits or committed contract objects**, and **zero reuses**. The owner fixtures recorded **1,368 passed / 1 skipped / 0 failures**; the prepared **1,369/1,369** result remains dated implementation evidence. The worker summary records **52.8182 seconds**, separately from shell duration. Cloud archive and embedded-source member, CRC and manifest closure passed. The physical uploaded outer ZIP remains unread, and literal worker-terminal and observed shell-exit closure remain unverified. This cloud audit does not complete attachment or terminal authentication. Earlier preparation statements below remain dated source versions.

#### Preserved preparation status — November 7, 2026 UTC, before the owner return

At that earlier prepared handoff, the status was: “B047 and B047R1 owner execution remain pending.” The later B047R1 failure above supplies the observed execution outcome.


[Project](../../README.md) · [Men's track](../../tracks/ncaam/README.md) · [Women's track](../../tracks/ncaaw/README.md) · [Publication boundary](../../docs/PUBLICATION_BOUNDARY.md)

This example makes the **evaluation contract** executable without credentials, data subscriptions or a machine-learning environment. It also generates the college basketball review pages from committed, sanitized aggregate evidence. The invented demonstration and the real historical aggregates remain separate: the example does not reproduce the private models or claim a prospective performance record.

## Preserved review — November 6, 2026 UTC · B045 partial return; B046 prepared at that time

The actual B045 attachment records **9 of 16 completed scientific stages**.
The paired injury stage exhausted its bounded resource-admission wait after
**1,527.42 seconds**. The wrapper then recorded **child exit −9 without the
worker's normal terminal return** and a return that was **not persisted**.
The signal does not establish why the process stopped; an out-of-memory cause
is not proved. An external owner-terminal or shell-exit line is not supplied.

Complete new-fit counts remain **unknown pending a full durable producer audit**
in this public snapshot. Latest role counts and checkpoint contract counts are
not physical fitting attempts. Unknown work must not become zero work. The
attached execution evidence is a one-megabyte log tail; earlier fixture totals,
full-run CPU/wall totals and the final owner peak are not established here.
The last rounded observations show 19.26 GiB owner RSS and 5.05 GiB available
memory. They are observations, not a diagnosis or a resource reservation.

A separately authenticated B045 baseline has **87,003 target rows and 47,940
browser display rows**, as of 2026-11-06 21:23:19 UTC. Independent arithmetic
now reconciles **1,223 metric panels / 4,147 checks, with zero mismatches**.
The previous 1,220 model panels (417 season / 803 weekly) and 4,132 checks remain
preserved; the extension adds three provider panels and 15 checks. Calibration
slopes/intercepts were not independently refitted.

The **255 returned immutable journal objects examined** contain **552 distinct
verified B045-source issues across eight games**. All 549 B045 prospective rows
in the dated baseline exactly match original journal predictions, identities
and clocks. Three additional journal-only rows remain separate; the baseline is
not rewritten. The **339 B042 issues across five games remain unchanged**.
Every admitted issue passes the original validator, contains no outcome fields,
and has an original server timestamp interval ending by its target cutoff.
The audit conservatively uses server LastModified plus one second as that
interval's exclusive upper bound; new retrieval time supplies no old availability.
This is source-version evidence: the journal has no owner run IDs, and the
supplied listing does not independently prove complete remote inventory. The
read-only audit creates no new issues and proves neither model-input closure,
forecast accuracy nor reliability on future games. Both genders are included in these aggregate counts.

B043 retains scientific authority for the dated panels below: **101 target /
45 scalar / 24 empirical fits**, 84,195 pre-study target rows, 46,529 display
rows and 944 independently checked metric panels. B042's 339 issues across five
games retain their original identity. B044's **182 full storage GETs** remain
B044 work. The older assertion of 60,906 dashboard rows in two files remains
`UNRESOLVED_OLDER_DASHBOARD_ASSERTION`; adding counts from different source
versions cannot establish it.

**At that earlier handoff, B046 was prepared and had not been owner-executed.** It targets bounded recovery memory and
explicit spread/ATS reporting. No new injury improvement, path-study gain,
current-season model promotion or validated deployment result is established.
The earlier B044/B045 prepared description below is retained as a dated version.

### Cover probability and a team's ATS record

A home spread is the number added to the home-minus-away final margin. If home
is −3.5, it must win by more than 3.5 to cover. An exact integer line can push.
A valid margin distribution produces three probabilities: cover, push and loss.
A point margin or a game's winner probability does not supply that distribution.
An away cover exchanges home cover and home loss while preserving the push mass.

A historical ATS record counts earlier eligible wins, losses and pushes against
one explicit line policy. Its win rate uses wins / (wins + losses); the report
also shows pushes, eligible games and excluded observations. That descriptive
rate is not the next game's cover probability. Historical ATS features can only
use earlier completed games whose results and supported line versions were known
before the target cutoff. Later retrieval does not become earlier availability.
Provider, US/international product, gender, horizon, home/away orientation,
evidence tier and overtime settlement stay separate.

The public `spread_ats.py` example uses invented inputs, exact rational masses
and exact decimal spreads. A fixed 75% home win probability yields 55% cover at
−3.5; at −3 it gives 55% cover, 20% push and 25% loss. Its separate invented ATS
record is 2–1–1: 66.67% across three decisions and four settled games, with one
unknown-clock record excluded. Those numbers describe only the invented fixture.
Tests reject late or missing clocks, incompatible identities and settlement,
invalid probability mass and conflicting game versions. No real NCAA spread
probability champion, real ATS result or validated prospective forecast performance is published by the example.

Run `python examples/ncaa_review/spread_ats.py` from the repository root. The
interactive pages embed the exact executable output and let a reviewer change
the quoted line. The example runs locally without external requests.

## Preserved review — November 6, 2026 UTC · B044 returned; B045 prepared at that time

The actual B044 owner completed **0 of 16 scientific stages**. Its first source
refresh rejected an unsupported predecessor at the producer-to-consumer handoff,
before new provider acquisition or model work. It committed **zero new target,
scalar, empirical or injury fits and zero new forecasts**. The run stopped after
143.28 seconds; delivery of its return was independently verified. Separate
component checks passing did not establish that this real handoff was compatible.

Before that rejection, bounded storage readback verified the preserved B043
snapshot: **90 chunks, 723,492 observations and 1,504,058,360 logical bytes**,
using **182 new full storage GETs**. These are storage reads of earlier evidence,
not new provider requests, cache hits, new forecasts or proof of earlier
availability. Original source clocks and size limits remain unchanged.

**B045 is prepared, not executed.** It targets the acquisition handoff and adds
an exact producer-consumer preflight while retaining B043-first scientific
lineage. No owner completion, all-version injury retest, path gain or
validated deployment result follows from this preparation. The dated B043 research below,
including the 129-game and older 122-game comparisons, remains unchanged.

The [invented handoff example](handoff.py) demonstrates why two independently
passing components can still fail together. A reviewed, complete registration
binds project, release, run, source digest, artifact prefix, wire format and
content pins; a mixture of individually valid fields is rejected before work.
It includes no private source identity, cloud location, provider record or model.

## Preserved review — November 6, 2026 UTC · B043 returned; B044 prepared at that time

The actual B043 owner completed **9 of 16 scientific stages**, committed
**101 new target estimators, 45 scalar calibrators and 24 empirical residual
fits**, and preserved its baseline report before an injury-checkpoint failure.
It ran for **56.60 minutes**; 1,089 fixture cases passed with one optional skip.
Historical reuse remains separate: 108 historical targets, plus 12 native
targets and six native scalar calibrators. Current outcomes select no champion.

The failure was a legitimate unknown prediction-row result clock reaching strict
checkpoint JSON as `NaT`. B044 prepares a narrow missing-clock normalization to
JSON null. Training still requires released labels, and no date is invented.
The earlier exact-reduction repair passed the actual B043 owner. Injury ablation
and market-path gains remain unavailable; historical archive, in-game acquisition
and the chronological path study were not reached.

### What survived before the failure

The durable pre-study report contains **84,195 target rows**: 69,600 current,
10,440 native, 3,816 original frozen and 339 inherited issue rows. Its checkpoint
has 46,525 game/model rows; four unresolved display rows make **46,529 browser
rows**. Independent arithmetic checked **944 model metric panels with zero
mismatches**. These are model/version counts, not distinct physical games.

B043 issued **zero new qualifying forecasts**. The earlier 339 B042 issue rows
across five games preserve their original bytes and clocks, with no admitted
settled issue outcome at this cutoff. Original frozen inference covers 1,272
games and receives no earlier issue credit. All 296 previously scored original
games retain exactly the same predictions and results; the scored cohort's
growth to 329 games changes its aggregate population without improving weights.

### New dated provider comparison; prior history retained

The pre-study report at **November 6, 02:46:42 UTC** (November 5, 6:46 p.m.
Pacific) supplies a new **129-game men's Polymarket international** T−60 cohort.
The fixed original model and the provider are evaluated on identical games:

| Metric | Original reconstruction | Polymarket international |
|---|---:|---:|
| Log loss | 0.344407 | 0.321226 |
| Brier | 0.106121 | 0.100567 |
| Winner accuracy | 86.0465% | 82.1705% |
| AUC | 0.821101 | 0.848853 |

Nine directional disagreements split seven model-right and two provider-right.
Higher pick accuracy coexists with worse probability losses and ranking. No
paired uncertainty interval is supplied and no validated predictive advantage is established.
The separate hypothetical panels retain zero qualified settled records and establish no prospective forecast performance.
There is no admitted women's provider cohort, Kalshi/DraftKings paired cohort
or all-three-provider common cohort. **The earlier dated 122-game panel remains
unchanged on the dashboard and in the aggregate export.**

### Capture and research limits

Source acquisition ended **November 6, 02:14:03 UTC** (November 5, 6:14 p.m.
Pacific); model inputs use 02:21:58 UTC. The retained inventory now has
**723,492 observations**: 561,323 Kalshi, 161,903 Polymarket international and
266 DraftKings. The 12,491-observation increase is entirely international
Polymarket; it does not establish complete in-game paths. Polymarket US remains
separate and unacquired. Actual new source dispatches were 3,146; 2,456 exact
historical requests were reused. Kalshi made zero actual new requests under its
preserved 429. No paid source request or known credit charge occurred.

There are still **2,818 source/candidate identities**, including 1,022 unmatched
official candidates and 44 conflicts. Only **829 records have both numeric final
scores**; a separate 830 completed-status count includes one record with missing
scores. This week contains 1,479 candidates and 826 supplied finals; next week
has 1,218 candidates and 68 missing exact times. These are not an authenticated
complete Division I denominator. The 1,320 injury observations have unchanged
semantic content: 39 recaptures change acquisition identity, not the injury
facts. All historical injury content versions remain unverified.

The observed source-stage time fell 69.13%, but request plans and provider stops
also changed. It is not an isolated caching benchmark or a completed end-to-end
speedup result. B044 runtime, cost and scientific gains remain unmeasured.
The nested B043 return SHA-256 is
`277a05131c48629231bf7919101ee1a8a4a10b35269193f5a611a405525bc0ee`.
Only aggregate evidence and generic contracts are public. Private records,
recipes, model weights and runtime handoffs remain excluded.

## Preserved review — November 6, 2026 UTC · B042 returned; B043 prepared

B042 completed **9 of 15 scientific stages** before the injury base-verification
stage failed. It committed **102 new target estimators, 46 scalar calibrations
and 24 empirical residual fits** across the two leagues in **92.61 minutes**.
It reused 108 historical target fits and 12 native target fits plus six native
scalar calibrations; those are separate from new work. The fixture gate passed
1,029 cases with one optional integration skip and no errors.

Current source acquisition, original-model inference, chronological monitoring
and native replay completed. The injury verifier used a floating-point reduction
that differed in its last bits from the historical producer. B043 prepares a
repair that reproduces the producer exactly and retains the equality check.
The injury study committed no challenger fits. Final issue reconciliation and
scorecards were among the five later stages that did not start.

Independent recovery authenticated **339 existing B042 issue rows across five
games**: 132 rows / two men's games and 207 rows / three women's games. Recovery
preserved their original bytes and issue clocks and created **zero new issues
or model fits**. These target/stream rows repeat games; they are not 339 distinct
games or qualified outcome evaluations. The original frozen reconstruction covers 1,312 games /
3,936 target rows and receives zero original as-issued credit. The current
monitor and native replay contain 71,260 and 10,689 target rows respectively.
**New B042 paired scores and a new model winner remain unavailable.** Earlier
historical selections and the preserved current comparison keep their exact
values and cohorts.

### Updated capture, with explicit denominators

Source acquisition completed **November 6, 00:25:57 UTC** (November 5, 4:25 p.m.
Pacific). The retained display inventory contains **711,001 observations**:
561,323 Kalshi, 149,412 Polymarket international and 266 DraftKings. The increase
of 153,264 over B040 is a retained-observation increase, not newly requested
quotes, independent games or complete historical source coverage. Polymarket US remains
separately unacquired. The latest source quote and acquisition clocks remain
separate; publishing this review refreshes neither.

The visible inventory has **2,818 source/candidate records and 755 reported
finals**, while the ESPN source separately contains **1,792 game versions and
491 finals**. The official inventory has 1,797 accepted contest records, 775
exact matches, 1,022 unmatched official candidates, 44 conflicts and four rejected
records/date failures. These populations can overlap or duplicate one another;
complete physical-game coverage remains unverified. CBBD remains paused after
HTTP 429. Retained provider refusals and uncertain transport results are not
cleared by a new release. The Odds API found no configured runtime credential
and made zero new calls or credit charges.

### Injury evidence and prepared market-path research

There are **1,320 injury observations**, 643 men and 677 women: 1,306 bound and
14 unresolved. Seventy-four have a supported source-availability upper bound
(12 exact publication clocks and 62 date bounds). The other 1,246 lack one:
1,244 recovered image observations and two current PDF observations. **All
1,320 historical snapshot versions remain unverified.** More observations do
not establish complete injury coverage or a measured injury effect.

B043 prepares a separate market-path extraction, path-clock validation and
chronological paired study. Actual in-game observations and timestamp-supported
game-state windows are required. The B042 retained observation count does not
establish that support: its history collection ended at tip. No successor
owner execution, new B043 issue, injury improvement or market-path gain is
claimed. Original, rolling and issued tracks keep their separate semantics.

The actual nested B042 return SHA-256 is
`1550fbe4c1a1bd459e7117121444928c3be002c02fbb5fd37c7c79fc7362d618`.
The [men's aggregate evidence](../../tracks/ncaam/evidence.json) and
[women's aggregate evidence](../../tracks/ncaaw/evidence.json) provide stage
counts, source freshness, missing results and the preserved prior history.

### Preserved B041 and B040 evidence

B041 stopped during predecessor setup before any of its 15 scientific stages.
Its 982 passing fixtures and one optional skip produced no source requests,
imports, fits or forecasts. The independent-source progress repair preserves
the backward-counter guard. B040's dated inventory remains in history with
557,737 observations, 2,816 source/candidate records and 738 reported finals.
The new capture does not revise those earlier snapshots.

## Run the example

Python 3.11 or newer; standard library only:

```sh
python examples/ncaa_review/contracts.py --demo
python examples/ncaa_review/admission.py
python examples/ncaa_review/progress.py
python -m unittest discover -s examples/ncaa_review -p 'test_*.py' -v
python examples/ncaa_review/build_dashboard.py --check
```

The demo creates deterministic invented history, fits a three-intercept baseline at a chronological origin, and scores completed invented events separately by league, target and provider. Its result includes missing comparisons and both winning and losing directional disagreements. All calculations are synthetic. The example sends **zero external requests** and establishes no real NCAA forecast performance.

The browser check exercises generated pages in real Chromium at desktop and mobile widths, every objective/window selector, all clock scenarios and keyboard navigation. It rejects JavaScript errors, unexpected external requests and page overflow. CI uses its separately pinned Playwright installation:

```sh
PLAYWRIGHT_MODULE_DIR=/path/to/playwright \
  node examples/ncaa_review/test_dashboard_browser.cjs
```

## What the real historical evidence says

The latest accepted historical population covers 2024–25 and 2025–26: **11,507 men's games** and **10,901 women's games**. These are represented games in an exact shared prediction cohort, not a claim of all official games. The models were selected after those seasons had been evaluated. The resulting scores are **development-exposed retrospective evidence**, not an untouched final test or prospectively issued performance.

| Objective | Men's pooled selection | Women's pooled selection |
|---|---:|---:|
| Minimum natural log loss | 0.523274 | 0.454618 |
| Minimum Brier score | 0.177371 | 0.151127 |
| Maximum winner accuracy | 72.35% | 77.01% |
| Minimum margin MAE, points | 9.075180 | 9.686569 |
| Minimum margin RMSE, points | 11.551616 | 12.273463 |
| Minimum total MAE, points | 13.336419 | 12.643371 |
| Minimum total RMSE, points | 16.941556 | 16.011293 |

Each row may select a different model. The women's log-loss and Brier selections are almost numerically identical but remain distinct. Public IDs identify the reported selections without disclosing exact private recipes. When the page switches seasons it keeps the same pooled-selected model; it does not select a different seasonal winner. The sanitized source tables are [men's evidence](../../tracks/ncaam/evidence.json) and [women's evidence](../../tracks/ncaaw/evidence.json).

Historical feature availability uses a declared 24-hour release assumption, which is weaker than independently proven historical publication. The one-hour evaluation horizon does not erase that limitation. Newly obtained information must never be moved backward to an earlier prediction cutoff.

### Probability and point error use different measurements

Winner comparisons use natural-log loss with the same clipping constant (`1e-15`), Brier score on the unmodified probability, and accuracy awarding half credit at probability `0.5`. Ties make no directional pick. Calibration bias is mean predicted probability minus observed frequency. The ten-bin reliability plot exposes bin support; ECE is the support-weighted absolute bin error, and ROC AUC uses average ranks for ties. ECE can hide differences within bins, while AUC does not measure probability calibration.

Margin means home points minus away points. Totals include both teams and overtime. MAE measures average absolute error; RMSE penalizes large misses more strongly; signed bias is predicted minus actual points. A margin-direction tie receives half credit. Total-point forecasts alone cannot establish over/under accuracy: the line, push rule and decision are required. A point forecast does not provide a calibrated spread-cover probability.

### The uncertainty is descriptive

The probability and accuracy selections are compared on exactly matching events, ordered teams, prediction clocks and outcomes. The report resamples whole local-calendar weeks **within each season**, with replacement, 2,000 times using a fixed seed. It sums game losses in each resample and divides by that resample's game count. It does not give each week equal weight regardless of its number of games.

| Probability selection minus accuracy selection | Men | Women |
|---|---:|---:|
| Log-loss difference | −0.005184 | −0.002887 |
| Descriptive 95% interval | [−0.006486, −0.003840] | [−0.005578, −0.000172] |
| Accuracy difference, percentage points | −0.0695 | −0.3257 |
| Descriptive 95% interval, percentage points | [−0.4308, +0.2912] | [−0.7948, +0.0640] |

The probability selections have lower historical proper-score losses. Both accuracy-difference intervals cross zero. These are selection-exposed intervals with no adjustment for the model search; they do not establish future superiority. Resampling weeks also does not eliminate dependence that persists across weeks or seasons. The private per-game inputs are not published, so the public aggregate tables allow inspection of these conclusions, not an independent reconstruction of the bootstrap.

## Preserved B037 market inventory and separate update clocks

The preserved B037 owner attempt failed during source consolidation and committed zero new model fits. Its preserved market array received a complete physical byte/hash readback: **477,340 observations**, consisting of **429,428 Kalshi**, **47,880 Polymarket international**, and **32 DraftKings** records. These are observed source rows, not unique games or qualified comparison pairs. B038's bounded preflight correctly deferred while B037 still owned the canonical lock; it did not run a new research workflow. B036's completed retrospective results above remain preserved. No new model-performance claim follows from recovery or public publication.

The private viewer now distinguishes the **captured observation inventory** declared in the report from the **observation rows loaded in this tab**. A compact report can carry all game rows and their selected quote references while the full timeline remains in bounded private objects. An empty inline array therefore displays its declared archive count and its missing local rows explicitly. The same distinction applies to unclassified source points. It never turns absent data into a zero-coverage claim.

A separate panel shows the season label/end year, report generation time, report observation time, data acquisition completion, last successful refresh, last attempted refresh and its status. Missing timestamps say unavailable. The 2027 season end year never becomes a 2027 update timestamp. Quote and forecast issue clocks remain attached to each record.

“Latest supported pre-tip” means the observation's supported source time precedes the exact start. It may have been recovered after the game. Where exact game, source quote and acquisition clocks are all supplied, the viewer separately shows whether capture occurred before tip; otherwise capture-before-tip remains unverified. T−120 and T−60 references disclose whether actual capture preceded that reference. These display diagnostics cannot change a model value, qualified pair, original issue, selection or recorded forecast evaluation.

The optional **local bounded-file inspector** accepts one index part up to 16 MiB and one data chunk up to 32 MiB. It verifies physical bytes and SHA-256 against the imported manifest/index, checks order and record-count closure for the selected index part, and displays one validated data chunk at a time. Imported values use text-only DOM construction. A wrong hash, wrong count, missing part or malformed file preserves the last valid view. The page explicitly states that unselected chunks, metadata objects and the full logical archive were not verified in the browser. It never requests a cloud URL, uploads a file, persists data or grants model eligibility. The entire archive is not assembled in browser memory.

An optional **next-week** selector becomes usable when the report supplies exact next-week event membership. Existing report and metric week cohorts keep their established Eastern calendar definition; the expanded acquisition plan's Pacific current/next-week schedule scope is separately disclosed. The viewer does not recompute either membership from dates.

The additional browser checks use invented sparse inventories, deliberately different season/update clocks, a retrospectively recovered source quote, an on-time capture, exact bounded index/data hashes, corrupt data, an unknown index, unclassified observations and clear/reset behavior at desktop and mobile widths. Runtime fixture passes and viewer checks remain separate from owner science, new provider capture, complete coverage and validated forecast performance.

## Preserved B036 evidence and private report viewer

The last completed workflow evidence, B036, completed all 12 stages with explicit coverage gaps: 65 new native reconstruction target fits, 35 scalar calibrations and 108 verified/reused historical targets. These counts are distinct. Its 536 passing fixtures and one optional skip are software evidence; its 8,100 native target prediction rows are retrospective reconstructions, not original or prospective issues. Current original-runtime and selected-monitor gates remained unresolved.

The public pages now expose fresh sanitized aggregate counts and a [browser-only private report viewer](../../docs/ncaa/private-report/index.html). Its source is [private_report.html.tmpl](private_report.html.tmpl). Users choose their private `sports-edge-lab.private.game-report.v1` JSON; the page uses `FileReader` and text-only DOM construction. It has no upload, network, analytics or browser-persistence path. Its content security policy rejects connection requests. No private sample data is embedded or committed.

The captured-price selector provides four separate references: **price supported by T−120**, **price supported by T−60**, **latest supported pre-tip**, and **latest observed**. Each value keeps its source quote, acquisition, support-end and history-resolution clocks. A later recovery can be visible without becoming an earlier model input. The latest observed value may be after tip or settlement; the latest supported pre-tip value is source-specific and does not establish a universal final pre-tip reference. The recorded strict T−60 model comparison uses the separately exported `provider_target_prediction` and status for each selected forecast stream. Changing a captured-price reference never changes that pair, a forecast, a selection or a recorded evaluation result. Identical captured observations can be displayed once across streams, while differing supplied source versions remain visible. Missing horizon values do not fall back to a later quote or a different stream's qualified pair.

An optional unclassified-source section retains native values and clocks separately when source semantics may include settlement, including ambiguous zero-resolution points. These records have their own supplied count and bounded 25-row paging, and cannot fill a captured pre-tip price, forecast, paired comparison or validated forecast result. Older files without this inventory say **not supplied**, rather than asserting that no such observations exist.

An optional report-only horizon section shows the supplied T−120, T−60 and latest pre-tip paired populations, with the model and provider metrics side by side. Each population retains its explicit league, season, target, stream, evidence mode and membership digest. The later quote is compared with the fixed earlier model; this is neither a new fit nor validation of prospectively issued forecasts. Older reports without this section show **not evaluated**, with no invented zero or inferred result. These viewer capabilities do not establish completion of a newer owner run or replace the last authenticated B036 evidence above.

The optional three-provider comparison section gives **Kalshi, Polymarket and DraftKings equal visibility**. Season and weekly selectors expose each provider's paired population and the supplied common-game population separately. Model and provider log loss, Brier, accuracy, calibration, AUC and supported point-error metrics retain their original definitions, paired N and membership digest. The viewer does not pool recipes, overlapping weeks, leagues, streams or evidence modes, or compute missing metrics. A common-game comparison requires source metadata naming exactly the active three providers; legacy all-six-provider records remain in separate lineage. Unverified or incomplete common populations cannot establish a three-way ranking.

Each population keeps both supplied directional-disagreement counts: model right/provider wrong and provider right/model wrong. The exact supplied disagreement inventory has bounded paging and retains predictions, correctness, probability difference, cutoff, quote and acquisition clocks. It is a separate source table: selecting common metrics does not invent common membership for its records. Missing tables say **not supplied**; present empty tables say **supplied empty**. No rows under a filter means none in that supplied inventory, without asserting complete game or quote coverage. Unlabeled Polymarket products stay unverified, international and US are not combined, binary thresholds remain distinct from point forecasts, and paired scores alone do not establish future forecast performance. Original raw CSV fields and source byte/hash pins remain available in details.

The viewer groups source records within each explicit league. It preserves missing-model games under every forecast-stream selection, uses exact exported window memberships, shows reconstructed and original-as-issued roles separately, and exposes all clocks and flags in details. A separate market tab retains unbound observations. It does not reinterpret binary threshold prices as point totals, infer quote availability, or manufacture an original forecast issue. The file-size limit is 64 MiB; schema and row inventories are validated before replacing an existing report. Invalid input leaves the existing report intact, and imported strings cannot create HTML elements.

Browser checks use invented records to exercise file import, pagination, exact windows, missing-stream retention, malicious-looking text, unresolved identities, invalid-file handling and clearing. Those tests do not publish or claim to validate private science. All inherited aggregate models and failure history remain unchanged.

## Preserved B033 current-season status and provider scope

The following paragraphs describe the earlier B033 snapshot. They remain historical evidence; the earlier B036 completed workflow remains preserved.

The latest B033 owner return completed parent restoration, historical feature construction and its registered study: **108 newly committed target-estimator fits across both leagues, 54 per league**. It then failed when current-source refresh selected a shared summary belonging to another project. Admission took **69.1 minutes**; scientific wall time was **21.6 minutes**, including **19.7 minutes** for the study. The **371 passing fixture tests** took 10.1 seconds and remain separate from model fits. The attempt produced no fresh current-game or provider corpus or current issues. A full independent readback verified the returned bytes. The historical headline selections above are preserved; this partial run does not establish a new current-season performance record.

The earlier B032 attempt stopped at parent-data restoration with zero completed science. Its original failure, 250 passing fixtures and later durability verification remain in the JSON history. Neither an overall failed status nor a later readback erases valid committed work or manufactures additional scientific credit.

The retained current inventory is dated **November 2, 2026, 4:48 p.m. Pacific**: 437 men’s candidate records with 13 observed finals, and 419 women’s candidate records with 51 observed finals. The public pages show those counts and their age. They are not a reconciled official season denominator. The refresh failed before resolving missing phase, opponent-division, exact-time and potential duplicate cases.

The active comparison scope is **Kalshi, Polymarket and DraftKings**. Missing current-season paired coverage, log loss and prospective forecast performance remain `null`/unavailable. Neither a high winner accuracy nor a low historical log loss establishes validated prospective superiority. The public example compares model and reference on the exact same provider-specific population, preserving target, horizon, ordered teams, settlement, quote availability and outcome-release clocks. It deliberately refuses to merge evaluation tracks or substitute one provider's population for another's.

Quote display has its own evidence contract. A missing model forecast must not hide an otherwise bound observation. Latest captured pre-tip, latest observed, and eligible-at-forecast-cutoff prices remain separate, with actual acquisition clocks. A quote recovered later cannot create an earlier issue or establish prospective forecast performance. Polymarket international and US are separate products; US coverage remains unacquired and unverified. The current attempt did not refresh either product.

Frozen-original evaluation, rolling reconstruction, and genuinely issued prospective forecasts remain separate. A reconstruction can use an auditable historical information set; it cannot claim an earlier issuance time. A real prospective issue must be created with the model and features already available, within the declared one-to-two-hour horizon. Retraining on more released data can help or harm; it must earn its result in a separately reported chronological evaluation.

## A concrete boundary failure and its regression test

The failed owner code entered a streaming-body context manager and then called a wrapper-specific iterator on the returned object. That context manager returned the raw HTTP reader. The earlier test double inherited a stream whose context manager returned itself, so it did not represent the production interface boundary.

`verified_read` demonstrates a portable correction: retain the actual wrapper, call its ordinary bounded `read`, verify the complete byte count and SHA-256, and close that wrapper in `finally`. A regression double deliberately returns a *different* object from `__enter__`; the test proves that readback no longer depends on the context return value. Separate negative tests reject truncated, oversized and corrupt content and verify closure after failure. This public test exercises the failure class; it is not evidence that the replacement owner workload has already run successfully.

## Resource admission with a bounded diagnostic

[admission.py](admission.py) demonstrates a resource policy with **invented counters, process identities, memory sizes and worker demands**. It does not inspect this computer, modify a production lock or start an owner workload. The demonstration is a policy contract with injected sampler, lock and clock adapters; its successful admission is software evidence, not a completed scientific stage.

CPU headroom comes from the change in an aggregate busy-CPU counter divided by the sampling interval and subtracted from the capacity of that same scope. Available memory is a separate measured input. After explicit reserves, the policy selects the largest whole worker count allowed by both resources and the requested worker limit. An unrelated process existing is not a veto. Missing aggregate measurements remain unavailable and cause a measured deferral, not an assumed idle machine.

The process-tree diagnostic follows children and grandchildren using stable process identities that include start tokens. It does not confuse a reused PID with the original process. Aggregate counters include child work even when a child has exited between snapshots. The tree's CPU total is **not subtracted a second time**, and summed resident memory is not subtracted from available memory. Partial or invalid optional process detail stays explicit without overriding valid aggregate measurements.

The injected lock adapter represents the **existing canonical project lock**. Acquisition must be nonblocking, and release must accept only the caller's own acquired token. Resource waiting does not hold that lock. Once admitted, the context holds it until the protected work exits, including an exception. A busy project lock still prevents a second owner from starting. The policy has no operation for removing a lock, changing its identity, terminating another workload or substituting a second lock.

Waiting has an explicit positive budget measured by a monotonic clock. Each sampler call receives the remaining budget; each pause is clipped to it. The deadline is checked again after sampling and acquisition, so a result arriving at or after the deadline cannot authorize a start. Exhaustion yields one diagnostic containing sampled capacity, attempted worker counts, deferral reasons and elapsed waiting time. A token acquired too late is released before that diagnostic is yielded. Broken or nonadvancing clocks produce a diagnostic instead of an endless polling loop.

Actual adapters must honor their timeouts, sample the same resource scope as the workload, and account for applicable CPU affinity/quotas and memory limits. This loop cannot interrupt arbitrary blocking adapter code. Resource readings are a snapshot, not a reservation against future activity; production demand and reserves need workload measurements and ongoing supervision. The toy sizes and budgets in this example are not production recommendations.

Admission changes **when computation may start**, not which information a forecast may use. Original forecasts remain frozen; rolling models still need eligible training labels and inputs at each historical origin. The example makes no new source, fit, forecast, coverage or model-performance claim and changes none of the committed historical evidence or generated dashboards.

## Progress counts and empirical time estimates

[progress.py](progress.py) is an independently written, dependency-free contract using invented units and clocks. The dashboard embeds the exact JSON generated by its eight deterministic scenarios, so the interaction does not maintain a second estimation implementation. It is a demonstration, not a live connection to the owner workload.

A progress observation separates **newly committed**, **reused** and **failed-attempt** counters. Completed units are newly committed plus reused units. Failed attempts do not increase completion. A known total permits a fraction and a remaining count; an unknown pagination denominator remains unknown. Finishing all units still requires explicit phase finalization before a phase is declared complete.

An estimate requires two positive completion intervals from the current worker configuration. It uses up to six recent intervals, including idle time between commits. Restored units reduce remaining work without entering the measured new-work rate. A worker-count change resets the pace window. An extended gap since a new commit invalidates the estimate; a late restored checkpoint cannot revive stale throughput. Failed or cancelled phases keep their progress and return an unavailable ETA.

The displayed range multiplies remaining units by the fastest and slowest observed per-unit paces. It is **not a confidence interval or a completion guarantee**. Heterogeneous tasks, future contention, source pagination and later stages can change the duration. Phase elapsed time and total wall time are independent; the example does not use time spent in admission as a fit-rate measurement. It offers no host sampler, scheduler, resource reservation or process-control API.

Meaningful tests reject mixed phases, backward counters, zero or backward clock intervals, over-completion, nonfinite readings and unjustified completion status. Other tests verify restored-work accounting, idle-time inclusion, worker changes, stale estimates and finalization. The real browser check exercises all eight scenarios at desktop and mobile widths alongside the actual aggregate execution and coverage panels.

### Independent inputs keep independent progress

`QueueIdentity` combines the operation with the exact input content digest.
`estimate_queues` keeps each queue's observations, denominator and ETA history
separate even when operation names repeat. The invented source A completes 3/3;
source B independently reaches 1/5. Their counts are not a model-fit total.
Duplicate identities, mismatched operation names and a backward counter within
either queue remain errors. This example does not access production sources or
change the existing completion/ETA rules.

## Validate the joined handoff before work

Run `python examples/ncaa_review/handoff.py --demo`. The current producer passes
its own fixture and the older consumer passes its own earlier fixture. Joining
the current producer to that consumer is still blocked. The action callback is
not invoked until the actual producer output and the actual consumer agree.

The reviewed registry is the example's trust anchor. Each complete registration
binds project, release, run, source SHA-256, canonical artifact prefix, wire
version, artifact kind and exact content byte/hash pins. The code never relabels
an unsupported release to fit a consumer, permits a wildcard prefix, or mixes
fields from two valid registrations. Rehashing a changed payload cannot promote
it into the reviewed registry. Conflicting registrations have no last writer.

The tests use invented bytes and identities. They reject unknown lineages,
cross-project substitution, mixed source/run/prefix tuples, prefix traversal,
format changes, same-length payload tampering, forged rehashed receipts and
conflicting registry records before any action begins. Exact accepted handoffs
invoke the action once with the validated immutable bytes. This public example
assumes an authenticated registry; it does not authenticate a real archive,
execute private models, reproduce private scientific work or prove B045 success.

## Review map

| File | What can be inspected |
|---|---|
| [handoff.py](handoff.py) and [test_handoff.py](test_handoff.py) | Joined producer-consumer preflight, exact provenance tuples, independently pinned bytes and side-effect exclusion on rejection |
| [contracts.py](contracts.py) | Information clocks, exact identity pairing, separate metrics, invented baseline, synthetic outcome calculations and stream verification |
| [test_contracts.py](test_contracts.py) | Future-outcome poisoning, equal-boundary exclusion, reordered identities, missing coverage, mixed-track rejection, stream-interface failures |
| [admission.py](admission.py) and [test_admission.py](test_admission.py) | Aggregate resource headroom, child accounting, canonical lock ownership, bounded waits, late-result rejection and explicit diagnostics using invented fixtures |
| [progress.py](progress.py) and [test_progress.py](test_progress.py) | Committed-versus-reused counters, known and unknown totals, phase clocks, empirical pace windows, worker changes and explicit unavailable estimates |
| [test_evidence.py](test_evidence.py) | Cohort closure, metric aggregation, calibration support, fixed selections, missing-value preservation and deterministic page generation |
| [build_dashboard.py](build_dashboard.py) | Deterministic, dependency-free rendering from aggregate JSON |
| [test_dashboard_browser.cjs](test_dashboard_browser.cjs) | Real desktop/mobile browser events, accessibility hooks, keyboard controls and offline rendering |

The accepted historical and failed current owner-return digests are included in the public evidence JSON. Raw provider records, private object locations, complete prediction archives, execution handoffs, exact active features and model parameters remain outside this publication. Nothing here changes the repository's existing rights or publication policy.

## Portable validation and honest outcomes

Run `python examples/ncaa_review/preflight.py` for four invented scenarios. A missing optional runtime function is an observation; a required operation still remains blocked. Check completion, successful execution, failures, unexpected errors and skips have separate counts. A skipped integration never becomes a passing test or a model fit. Duplicate check identities and unobserved capabilities fail before any check is invoked. Exception classes are retained without disclosing messages or private tracebacks.

The preserved B035 owner evidence records its actual preflight failure and zero scientific stages; the earlier B036 workflow completion is shown separately. B033's earlier valid historical study remains separately visible. Neither the invented checks nor a later preserved diagnostic establish fresh game coverage or scientific success.



## B039 evidence and bounded private-report recovery

The authenticated B039 NCAA owner completed ten stages and real model work, then failed while publishing dense weekly HTML. Its committed CSVs and model artifacts remain preserved. The updated track pages show the actual 156 target / 48 scalar / 60 empirical fits, separate reuses, measured resources, partial inventory and remaining coverage gaps. Historical selected panels are unchanged.

The browser-only private viewer accepts both the earlier flat format and a normalized format with shared, disjoint contexts. It resolves fields lazily, preserves zero and false, rejects invalid references or overlapping fields, and keeps declared total versus loaded part counts separate. A bounded index can load one local part only after its exact byte count and SHA-256 match. This generic transport contract does not supply private forecasts or change recorded model evaluation results. Public tests use invented rows only.

Latest observed, latest supported pre-tip, latest actually captured before tip, and supported T−120/T−60 choices retain separate clocks. The public page uploads nothing, makes no provider calls, and grants no earlier forecast or forecast eligibility. Unresolved official source records remain inspectable without inventing teams or start times.

## B040 current acquisition and checkpoint recovery

The later B040 owner completed six of 13 workflow stages, retained 557,737 market
observations, reused 108 historical target results and reconstructed or previewed
1,323 source games with the frozen original engine. It failed during checkpoint
address resolution before any new fits. These are observed source records, not a
reconciled official game denominator. Earlier valid B039 results remain visible
as separate historical work; publication does not make the next owner run complete.

## Injury reporting and information time

The [availability-time example](injury_time.py) uses invented records to separate
what can be displayed from what was available at a forecast's information boundary.
A report recovered later can support a labeled retrospective study while keeping
its actual acquisition time. Missing injury coverage never means a healthy roster.
Two-hour, one-hour and latest-pregame forecasts are distinct versions; a later report
cannot rewrite an earlier issue. These rules do not prevent display, retrospective
research or publication of generic engineering.

A useful injury study compares learned challengers and matching no-injury controls
on identical chronological populations, reports uncertainty and failed experiments,
and preserves the originals. Current-season outcomes do not choose a promoted model.
The B041 owner never reached the injury study; no performance gain is claimed here.


### All supplied availability observations

The private report viewer includes a separate, paged availability table for every
supplied named-player observation, including unresolved identities and unknown
publication clocks. League, status, source-clock and player/team/source filters
operate on these source records independently of model and market filters. Exact
repeated copies are grouped, while conflicting versions remain visible and cannot
inherit an eligibility label from a shared observation ID. A separate paged panel
retains source coverage gaps. Missing reports never establish healthy rosters.

The game-specific pregame views still use only their supplied eligibility audits.
An explicit latest-field map can select an appended display version while preserving
every earlier cell. An explicitly missing or malformed latest value is shown as
unavailable; it does not silently revert to an older view. Source rows do not enter
forecast inputs or change earlier issues, selection or recorded evaluation results. Source links accept
plain public HTTP(S) URLs only; credentials, signed links and private cloud object
links are not rendered. All report rendering remains in the browser tab with no
network or persistence path. Browser fixtures use invented records only.

</details>

</details>

</details>



## B063R3 continuation: authenticated B063R2 failure reconciled

The latest actual owner return is B063R2 (`20261112T195139Z_e9783dcb`). Its 3,766 fixture cases passed, 11 were skipped, and compatibility validation then stopped the run before any committed scientific fit or verified runtime reuse. The run spent 615.04 seconds in fixture validation and 993.80 seconds overall. Peak measured CPU usage of 11.44 cores included engineering probes; the scientific-worker peak was zero. These are execution diagnostics, not scientific throughput. B063R3 remains prepared pending its own authenticated owner execution.

The complete existing current-season game census, original forecasts, saved 164 candidate-season metrics, 28 season leaders, 14 pooled leaders, 14 current replay leaders, and both disjoint original-issue monitoring cohorts remain preserved byte-for-byte outside the additive status banner. Saved source cutoffs still govern coverage; no new schedule, model fit, market quote, original issue or promotion was created by this review. The public execution JSON retains the previous B063R1 actual return separately.

Checks: `python examples/ncaa_review/b063r2_dashboard.py --check`; `python -m unittest discover -s examples/ncaa_review -p test_b063r2_dashboard.py`; `python examples/ncaa_review/test_b063r2_dashboard_browser.py`. No shared publication scope, infrastructure, workflow, or other-sport files change.
