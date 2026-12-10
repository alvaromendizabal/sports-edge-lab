# Run the V16 clock checks and see live output

[Cutoff selection code](cutoffs.py) · [Regression tests](test_cutoffs.py) · [Shared live logging supervisor](../../../runtime/execution/sports_edge_live_runner.py)

Run the clock tests from the repository root.

```sh
python3 -m unittest discover -s protocols/v16/reference -p 'test_*.py' -v
```

The standard-library function accepts one fixture, market and as-known schedule revision at a time. Supply the UTC instants of reconciled, eligible books, and identify which instants have verified native-state evidence. It returns the evidence time for each of the eight dashboard views and the preferred fifteen-minute summary. `T5D` means five days and `T5M` means five minutes. Empty views return `None`. Join each returned time back to its authenticated book and receipt. Preserve the age, competing-menu evidence and issue time in the owner ledger. The adapter validates identity, lifecycle, source precision, both sides and the decision’s inputs. [Market rules](../markets.md)

## Add the model comparison to a game page

Use the [offline game panel](pick_panel.py) from the owner’s normal weekly dashboard publisher or implement the same controls in the existing frontend. Link the generated panel from the fixture card. The renderer takes one fixture display record and produces a self-contained HTML page. The initial view shows the top five at every cutoff. Choose a market, a cutoff, all reviewed models or a named model. Switching filters reuses the supplied ballots. The page sends no network requests.

```sh
python3 protocols/v16/reference/pick_panel.py private-game.json owner-game.html
```

| Display input | Fields |
| --- | --- |
| Fixture | `competition`, `edition`, `scheduled_start` with timezone, and `away` / `home` with name, abbreviation and optional six-digit hex color. Supply an approved, base64-encoded PNG as `logo_png` when available. |
| Model directory | `models` with a unique display `id`, readable `name`, `family` and an array of approved `feature_groups`. |
| Market and cutoff | `markets[winner/spread/total][cutoff]`. Each cell can contain `contract`, `quote_time`, `quote_age`, `coverage`, `missing` and `ballots`. Omitted cells are rendered with an explicit gap. Use the eight keys defined in the clock reference. |
| Model ballot | `model` display ID, `rank`, `leader` when applicable, and the model’s own `pick`, `state` and `issue_time` (or `missing`). Optional `quote_time`, `price_label`, `probability_label` and matched `record` with integer `correct`, `graded`, `kalshi_correct`. Include time zones and preserve each model’s actual clocks. |

The complete input belongs to the private owner dashboard. The output contains every supplied display ballot, including ones currently filtered out. Pass only independently cleared fields and ballots if generating a public edition. The [invented two-model example](test_pick_panel.py) exercises disagreement, a common control and missing cutoffs.

### Watch a heartbeat before a command finishes

This runs the existing supervisor with a quiet demonstration child in a temporary directory. It needs Python on Linux and uses no subscription or owner package. The terminal should show startup immediately, child output, heartbeats during the pause and a final receipt.

```sh
demo_root=$(mktemp -d)
python3 -u runtime/execution/sports_edge_live_runner.py \
  --project nba --root "$demo_root" --release v16-terminal-check --interval 10 -- \
  python3 -u -c 'import time
print("Starting the terminal check", flush=True)
time.sleep(22)
print("Finished the terminal check", flush=True)'
```

Launchers integrate the existing supervisor (or their tested equivalent) and supply real stage and work counters. The actual sport qualification must observe the guarded entry point, including its parent process, with output piped and the child still alive. A user receives the separately verified command for the installed sport executable. [Execution and release](../execution.md)
