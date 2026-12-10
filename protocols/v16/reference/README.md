# Run the V16 clock checks and see live output

[Cutoff selection code](cutoffs.py) · [Regression tests](test_cutoffs.py) · [Shared live logging supervisor](../../../runtime/execution/sports_edge_live_runner.py)

Run the clock tests from the repository root.

```sh
python3 -m unittest discover -s protocols/v16/reference -p 'test_*.py' -v
```

The standard-library function accepts one fixture, market and as-known schedule revision at a time. Supply the UTC instants of reconciled, eligible books, and identify which instants have verified native-state evidence. It returns the actual evidence time for each of the five tabs and the single preferred fifteen-minute result. Empty views return `None`. Join each returned time back to the authenticated book and its receipt. Preserve the age, competing-menu evidence and issue time in the owner ledger. The adapter must validate identity, lifecycle, source precision, both sides and the decision’s inputs. The helper operates on the accepted times after that work. [Market rules](../markets.md)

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
