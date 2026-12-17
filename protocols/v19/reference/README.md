# V19 offline checks

These examples are pure Python 3.11+ except for the optional JavaScript host test. They use invented fixtures and no subscription, production credentials or owner state. Run from the repository root.

```sh
python3 -B -m unittest discover -s protocols/v19/reference -p 'test_*.py' -v
python3 -B protocols/v19/reference/progress.py --cores 4
node protocols/v19/reference/test_host.cjs
```

The [policy](../contracts/policy.json) defines nine cutoffs from T−2d through T−5m. Follow [target construction](../target-construction.md) and the [source matrix](../venue-models.md). Each fixture contributes 27 base questions at each of four venues, or 108 in all. The [V16 inventory](../contracts/v16-sources.json) pins the original source at a specific Git revision. If later archival files move, compare the pinned revision before altering any manifest.

## Season evidence

[season_split.py](season_split.py) checks the official season by its start year, postseason included. Use verified schedule and settlement boundaries for each project. Train only on 2020 through 2024. Fit each 2022, 2023 and 2024 out-of-fold prediction using strictly earlier seasons starting in 2020. Keep preprocessing, calibration, stacking and other learned state inside training. Missing clocked 2020 inputs leave the procedure partial even when all scores exist.

Train DraftKings and FanDuel on their respective sportsbook histories. Add eligible native Kalshi history to DraftKings for Kalshi models and eligible native Polymarket US history to FanDuel for US models. Compare both single-book fits for both exchanges under the [training rules](../venue-models.md#compare-the-two-sportsbooks). Rank validation candidates on 2025 only. For Polymarket US select exclusively on Kalshi 2025 and test exclusively on Polymarket US 2026. Other venues validate and test on their own prices. Label the basis of each record.

Require an immutable lock of every listed component before the first 2026 cutoff claimed as a forward test. Supply a digest of an explicit unused declaration for an inapplicable component. No validation or test refit is allowed. The training end records the last information used, distinct from execution time. Independent custody must prove the real lock time. Previously inspected games remain exposed. See the [negative cases](test_season_split.py) and [forward receipt](test_forward.py).

## Five-project checks

- [test_site_maintenance.py](test_site_maintenance.py) checks the [maintenance guide](../site-maintenance.md), five owner prompts and public naming rules. Live layout, current picks and release parity require separate checks against the actual site.

- [price_features.py](price_features.py) builds two-sided numeric inputs from a single authenticated question. See [the line and price rules](../line-inputs.md) and [invented pairs](test_price_features.py). Check the training schema and the actual inference inputs separately. An eligible quote alone does not prove a fitted model used it. Verify sport features, the contract, the signed line where applicable and both payouts together in each new candidate.
- [test_kalshi_coverage.py](test_kalshi_coverage.py) verifies the [coverage directive](../kalshi.md), prompt placement and expected panel counts on synthetic IDs. Live coverage requires independent receipts.
- [test_janus.py](test_janus.py) exercises [janus.py](janus.py) with invented observations. Use `price_sources` and `check_source` for the primary recipes. For the separate pooled study, `pooled_weights` gives one unit per game across the available books within a market and cutoff. Retain the original book for each offer. Seal each normalized question or gap with `target_sha256` after the adapter authenticates the source.
- [game_ledger.py](game_ledger.py) audits every expected panel against an independent list of official IDs. Pass separate ledgers for each method and timing basis. Include gaps and additional contracts even when a whole panel is unavailable. Feed only already authenticated targets and native settlements. Use `paired_counts` on audited rows sharing the same target and panel. The tests cover missing, duplicate, substituted and ungraded rows.
- [election.py](election.py) selects distinct eligible delegates from the assigned 2025 validation source alone and computes three votes. For Polymarket US pass `validation_source="kalshi"`. Supply the registered identities and authenticated, clock-checked decisions. Keep an unsupported question separate from an empty election. See [invented examples](test_election.py) and the [election procedure](../caucus.md).
- [test_exchange.py](test_exchange.py) checks project routing, anchored evidence, the design template and the prompt pack against the [policy contract](../contracts/policy.json). The [trial catalog](../contracts/exchange.csv) lists proposals requiring independent local evaluation.
- [test_progress.py](test_progress.py) tests qualified solo and shared capacity, price verification, elapsed-time estimates and enforcement of the default guard. The preferred NFL example admits at most 63 single-thread workers plus a supervisor on an exclusive qualified `ml.c7i.16xlarge`. Its example rate is $3.427/hour. Test the larger host separately. The shared ceiling is 42 worker threads across owners. Verify the actual grant, owner limits and live price under [execution rules](../execution.md#workers-cost-and-launch). Never use a demo as a lease or invoice.

Run these checks inside the complete repository so relative links and the historical source inventory can be verified. Synthetic tests certify the reference behavior only. Each installed sport release needs its own authorization, evidence and checks.

## Integrate these components

- [janus.py](janus.py) expands the fixture grid and selects two-sided prices. Use `clocks` to separate `decision` (exact or latest eligible earlier) from `closest` and `later_pregame`. Inspect true offsets and time to start. A nearby later observation cannot enter the original decision. The adapter verifies side identity, lifecycle, settlement, publication time, source, schedule and feature evidence before use. Use independently verified receipts to check issue timing. Score matched binary questions and select up to five distinct validation side vectors on the assigned source.
- [progress.py](progress.py) checks worker limits and reconciles counters. The demonstration hashes twelve invented inputs on at most four processes. Combine the display with the [existing parent supervisor](../../../runtime/execution/README.md) for startup, child streaming, pressure and 10–15 second heartbeats. The demo never starts a model or connects to a feed.
- [pick_panel.py](pick_panel.py) renders an offline game comparison from a **pre-approved display export**. [The test fixture](test_janus.py) exercises all 108 venue and question cells with five different display roles in each, or 540 ballots. It is a component for an individual matchup. Follow the [dashboard specification](../dashboard.md) for season navigation, live boards, coverage and release.
- [college-host.js](college-host.js) selects the correct initial division on the two college addresses and respects a deliberate valid division deep link. It mirrors the published routing logic. [Host regression](test_host.cjs)

### Render a demonstration

```sh
cd protocols/v19/reference
python3 -B -c 'from test_janus import example, render; print(render(example()))' > /tmp/janus-example.html
```

For an approved fixture, run `python3 -B pick_panel.py game.json game.html`. The input has `competition`, `edition`, timezone-aware `scheduled_start`, `home` and `away` objects with name, abbreviation, official hex color and optional approved PNG base64. Supply a display-only `models` directory with unique ID, alias, family and allowed feature groups.

Address a cell as `venues[venue][market][cutoff]`. Include the display contract, actual quote time, age, coverage and model ballots. Each ballot has its own model ID, positive unique rank, pick or explicit missing reason, actual issue/replay time, display state and optional probability, price and validation record. A record binds `correct`, `finals`, `graded`, `control_correct`, `cohort` and `validation_source`. Use the full official final count for the headline and compare the model and control on identical graded questions. Validate the full row hash upstream. A missing venue or time keeps a visible gap.

The renderer includes every **supplied** ballot. Create public exports with the independent field and role allowlist first. Never pass a private ballot directory into a public build. The [release checklist](../acceptance.md) also requires independent verification on the actual sport package, desktop, phone and published site.

## Independent forward reconciliation

Run `python3 -B verify_forward.py originals.json settlements.json` against separately authenticated private exports. Each file is a mapping keyed by the same unambiguous row ID, including the policy. See [the invented receipt example](test_forward.py) and [read-only verifier](verify_forward.py). Use one active schedule revision per question and send separate original versions through separate audits.

The verifier checks issue hashes, an independently supplied target and policy, schedule and input clocks, actual delivery, duplicate rows, settlement identity and role separation. It recomputes binary comparisons per panel and tracks pending and excluded rows. It cannot authenticate a signature by trusting a JSON flag. Before use, validate signatures and custody against independent immutable stores, reconstruct the native control and settlement, and reconcile expected fixture coverage separately. Compare the resulting digest and counts with the producer's export. Any discrepancy requires investigation.

## Injury and algorithm validation

See the [injury model](../injuries.md) and the [algorithm ledger](../algorithms.md) for worked checks. The [Stories release](../stories.md) has separate editorial and offline checks. Synthetic tests validate the procedure only. Use verified held-season results to report performance.
