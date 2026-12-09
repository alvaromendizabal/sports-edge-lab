# FBS owner execution and release

**[Open the FBS forecast desk](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site/)** · [Current pregame issues](../forward/week.md) · [Five-cutoff validation](../weekly/README.md)

## Latest verified completed main run

The completed production execution is **V185**, run `a027cf14c5c3440bb6f4223bdd5b2461`. Its subscribed Kalshi check occurred at **December 9, 2026, 3:08:02 p.m. Pacific** (`2026-12-09T23:08:02.833521+00:00`). It evaluated nine registered studies, all nine restored from verified checkpoints. Its current pregame issues were recorded at `2026-12-09T23:08:24.468216+00:00`.

[Production execution and source counts](v185/a027cf14c5c3440bb6f4223bdd5b2461/execution.json) · [Registered weekly comparison](v185/a027cf14c5c3440bb6f4223bdd5b2461/weekly-validation.json) · [Latest execution record](../execution-latest.md)

Later fresh quote captures and successor qualification retain their own receipts. They do not relabel this completed main execution.

## Next owner executable

**Qualified and uploaded to the existing SageMaker owner Space and SHA-addressed S3 storage. The next main run has not been started; the owner launches it.**

Executable SHA-256: `0181e6cfd4b23000ecc513a04eaa8d8ab6cbae04e0c0a26e8ec4d14ab2bd13ad`

```bash
(
  set -euo pipefail
  cd "$HOME"
  printf '%s  %s\n' '02ab977a3dc135c68dba37ebd9a28b5662da717dc7c408e74d3ee331e2180542' 'FBS_V186_LAUNCH.sh' | sha256sum -c -
  bash ./FBS_V186_LAUNCH.sh --cores auto --max-workers 42 --max-compute-cost-usd 200 --max-wall-minutes 1440
)
```

[V186 qualification and installed-byte receipt](v186-qualified/README.md) · [V186 validation update](../research/v186/README.md)

The owner launches the next main research run. Cold and resumed qualification are distinct from completion of that run. Finish available work, save, publish and exit without waiting for a future game, market or settlement.

## Preserved recovery and prior releases

[V156 production, V157 partial and V158 auxiliary-cache recovery](../../v14/owner-status.md) · [V185 qualification](v185-qualified/README.md) · [V184 qualification](v184-qualified/README.md) · [V183 recovery qualification](v183-qualified/README.md) · [V181 qualification](v181-qualified/README.md)

[Owner landing page before V186](README-pre-v186.md) · [Owner landing page before V185](README-pre-v185.md). Immutable owner-run directories and their receipts remain preserved.
