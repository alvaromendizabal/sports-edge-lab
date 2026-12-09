# FBS V186 guarded owner package

**Qualified and uploaded to the existing SageMaker owner Space and SHA-addressed S3 storage. The next main run has not been started; the owner launches it.**

This successor resumes the verified V185 production checkpoint and retains the V156–V158 recovery evidence. The next main run is owner launched. Qualification and current quote preparation have separate receipts.

## Executable and launcher

| Verified item | Value |
|---|---|
| Executable SHA-256 | `0181e6cfd4b23000ecc513a04eaa8d8ab6cbae04e0c0a26e8ec4d14ab2bd13ad` |
| Installed owner path | `/home/sagemaker-user/FBS_V186.pyz` |
| Launcher SHA-256 | `02ab977a3dc135c68dba37ebd9a28b5662da717dc7c408e74d3ee331e2180542` |
| Qualification and installed-byte evidence | [Passed native cold/resume qualification](native-qualified.json) · [Installed-byte verification](installation.json) · [Full qualification log](native-qualification.log) |

```bash
(
  set -euo pipefail
  cd "$HOME"
  printf '%s  %s\n' '02ab977a3dc135c68dba37ebd9a28b5662da717dc7c408e74d3ee331e2180542' 'FBS_V186_LAUNCH.sh' | sha256sum -c -
  bash ./FBS_V186_LAUNCH.sh --cores auto --max-workers 42 --max-compute-cost-usd 200 --max-wall-minutes 1440
)
```

## Current evidence

[V186 validation and recovery update](../../research/v186/README.md) · [Current picks with quote and issue times](../../forward/week.md) · [Five-cutoff comparison](../../weekly/README.md) · [Latest completed main execution](../../execution-latest.md)

The publication adapter binds displayed data and downloadable evidence to the same immutable GitHub edition. The site performs a bounded check when opened and offers a manual check; it does not schedule future runs or wait for a game or settlement.
