# V18 offline checks

These examples are pure Python 3.11+ except for the optional JavaScript host test. They use invented fixtures and no subscription, production credentials or owner state. Run from the repository root.

```sh
python3 -B -m unittest discover -s protocols/v18/reference -p 'test_*.py' -v
python3 -B protocols/v18/reference/progress.py --cores 4
node protocols/v18/reference/test_host.cjs
```

The [policy](../contracts/policy.json) drives all ten horizons. The [V16 inventory](../contracts/v16-sources.json) pins the original source at a specific Git revision. If later archival files move, compare the pinned revision before altering any manifest.

## Season evidence

[season_split.py](season_split.py) checks the official season by its start year, postseason included. Use verified schedule and settlement boundaries for each project. Train only on 2020 through 2024. Fit each 2022, 2023 and 2024 out-of-fold prediction using strictly earlier seasons starting in 2020. Keep preprocessing, calibration, stacking and other learned state inside training. Missing clocked 2020 inputs leave the procedure partial even when all scores exist.

Rank frozen candidates on 2025 only. Require an immutable lock of every listed component before the first 2026 test cutoff. Supply a digest of an explicit unused declaration for an inapplicable component. No validation or test refit is allowed. The training end records the last information used, distinct from execution time. Independent custody must prove the real lock time. Previously inspected games remain exposed. See the [negative cases](test_season_split.py) and [forward receipt](test_forward.py).

## Five-project checks

- [price_features.py](price_features.py) builds two-sided numeric inputs from a single authenticated question. See [the line and price rules](../line-inputs.md) and [invented pairs](test_price_features.py). Check the training schema and the actual inference inputs separately. An eligible quote alone does not prove a fitted model used it.
- [test_kalshi_coverage.py](test_kalshi_coverage.py) verifies the [coverage directive](../kalshi.md), prompt placement and expected panel counts on synthetic IDs. Live coverage requires independent receipts.

- [game_ledger.py](game_ledger.py) audits every expected panel against an independent list of official IDs. Pass separate ledgers for each method and timing basis. Include gaps and additional contracts even when a whole panel is unavailable. Feed only already authenticated targets and native settlements. Use `paired_counts` on audited rows sharing the same target and panel. The tests cover missing, duplicate, substituted and ungraded rows.
- [election.py](election.py) selects distinct eligible delegates from the local 2025 validation season alone and computes three votes. Supply the registered identities and authenticated, clock-checked decisions. Keep an unsupported question separate from an empty election. See [invented examples](test_election.py) and the [election procedure](../caucus.md).
- [test_exchange.py](test_exchange.py) checks project routing, anchored evidence, the design template and the prompt pack against the [policy contract](../contracts/policy.json). The [trial catalog](../contracts/exchange.csv) lists proposals, not promotions.
- [test_progress.py](test_progress.py) tests qualified solo and shared capacity, price verification, elapsed-time estimates and guard enforcement. The input grant and rate must come from the actual host. Never use a demo as a lease or invoice.

Run these checks inside the complete repository so relative links and the historical source inventory can be verified. Synthetic tests certify the reference behavior only. Each installed sport release needs its own authorization, evidence and checks.

## Integrate these components

- [janus.py](janus.py) expands the source-specific fixture grid, selects nearest and deadline observations, selects two-sided prices, checks issue timing, scores matched binary questions and returns up to five distinct side vectors. Input observations must be reconciled to one source, full-game question, revision and design. The adapter verifies side identity, lifecycle, settlement, publication time, authorized source, schedule and feature evidence. A prediction’s state is computed from independently verified receipts. The functions cannot authenticate raw vendor data by themselves.
- [progress.py](progress.py) checks worker limits and reconciles counters. The demonstration hashes twelve invented inputs on at most four processes. Combine the display with the [existing parent supervisor](../../../runtime/execution/README.md) for startup, child streaming, pressure and 10–15 second heartbeats. The demo never starts a model or connects to a feed.
- [pick_panel.py](pick_panel.py) renders an offline game comparison from a **pre-approved display export**. [The test fixture](test_janus.py) exercises all 120 venue and question cells with five different display roles. It is a component for an individual matchup. Follow the [dashboard specification](../dashboard.md) for season navigation, live boards, coverage and release.
- [college-host.js](college-host.js) selects the correct initial division on the two college addresses and respects a deliberate valid division deep link. It mirrors the published routing logic. [Host regression](test_host.cjs)

### Render a demonstration

```sh
cd protocols/v18/reference
python3 -B -c 'from test_janus import example, render; print(render(example()))' > /tmp/janus-example.html
```

For an approved fixture, run `python3 -B pick_panel.py game.json game.html`. The input has `competition`, `edition`, timezone-aware `scheduled_start`, `home` and `away` objects with name, abbreviation, official hex color and optional approved PNG base64. Supply a display-only `models` directory with unique ID, alias, family and allowed feature groups.

Address a cell as `venues[venue][market][cutoff]`. Include the display contract, actual quote time, age, coverage and model ballots. Each ballot has its own model ID, positive unique rank, pick or explicit missing reason, actual issue/replay time, display state and optional probability, price and validation record. A record binds correct, graded, control_correct and cohort. Validate the full row hash upstream. A missing venue or time keeps a visible gap.

The renderer includes every **supplied** ballot. Create public exports with the independent field and role allowlist first. Never pass a private ballot directory into a public build. The [release checklist](../acceptance.md) also requires independent verification on the actual sport package, desktop, phone and published site.

## Independent forward reconciliation

Run `python3 -B verify_forward.py originals.json settlements.json` against separately authenticated private exports. Each file is a mapping keyed by the same unambiguous row ID, including the policy. See [the invented receipt example](test_forward.py) and [read-only verifier](verify_forward.py). Use one active schedule revision per question and send separate original versions through separate audits.

The verifier checks issue hashes, an independently supplied target and policy, schedule and input clocks, actual delivery, duplicate rows, settlement identity and role separation. It recomputes binary comparisons per panel and tracks pending and excluded rows. It cannot authenticate a signature by trusting a JSON flag. Before use, validate signatures and custody against independent immutable stores, reconstruct the native control and settlement, and reconcile expected fixture coverage separately. Compare the resulting digest and counts with the producer's export. Any discrepancy requires investigation.

## Injury and algorithm validation

See the [injury model](../injuries.md) and the [algorithm ledger](../algorithms.md) for worked checks. The [Stories release](../stories.md) has separate editorial and offline checks. Synthetic tests validate the procedure only. Use verified held-season results to report performance.
