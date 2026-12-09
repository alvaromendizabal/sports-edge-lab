# FBS owner execution and release

**[Open the FBS forecast desk](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site/)** · [Current pregame issues](../forward/week.md) · [Five-cutoff validation](../weekly/README.md)

## Latest verified completed main run

The recovered completed production execution is **V184**, run `e4ed1f64a1c941ff94d7b553fb480a08`. Its subscribed Kalshi check occurred at **December 8, 2026, 7:59:16 p.m. Pacific** (`2026-12-09T03:59:16.491017+00:00`). The run evaluated nine registered studies, all nine restored from verified checkpoints.

[Production execution and source counts](v184/e4ed1f64a1c941ff94d7b553fb480a08/execution.json) · [Registered weekly comparison](v184/e4ed1f64a1c941ff94d7b553fb480a08/weekly-validation.json) · [Latest execution record](../execution-latest.md)

## Next owner executable

**V185 is natively qualified and installed in the owner SageMaker Space.** Final cold/resume qualification passed on December 9, 2026 at 2026-12-09T22:41:22.002502+00:00. The main owner run has not been launched.

Executable SHA-256: `ac16231b4da287878cd7c9c19c0ceb5ea4eea3d09dd3c7848c875e0e1a924553`

```bash
( set -e; printf '%s  %s\n' 'cb18981988c930963de80f8301f3d7ac1b35fc493d526d8528459b74c1a0c9b9' "$HOME/FBS_V185_LAUNCH.sh" | sha256sum -c -; bash "$HOME/FBS_V185_LAUNCH.sh" --cores auto --max-workers 42 --max-compute-cost-usd 200 )
```

[V185 qualification and installed-byte receipt](v185-qualified/README.md)

The owner launches the next main research run. Cold and resumed qualification are separate evidence from completion of that main run. The package should finish available work, save, publish and exit without waiting for a future game or settlement.

## Preserved recovery and prior releases

[V156 production, V157 partial and V158 auxiliary-cache recovery](../../v14/owner-status.md) · [V184 qualification](v184-qualified/README.md) · [V183 recovery qualification](v183-qualified/README.md) · [V181 qualification](v181-qualified/README.md)

The earlier owner landing page is preserved as [README-pre-v185.md](README-pre-v185.md). Immutable owner-run directories and their receipts remain in place.
