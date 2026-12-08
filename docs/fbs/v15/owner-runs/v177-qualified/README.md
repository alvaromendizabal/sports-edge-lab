# FBS V177 owner release

The guarded executable and launcher were installed in the existing FBS SageMaker Space. The release qualified there on December 8, 2026 at 10:30:15 a.m. Pacific. The latest verified production return remains the December 8 V176 run. Its price and forecast checkpoint is recorded in the [owner export](../README.md). The V156–V158 recovery evidence remains part of the [FBS history](../../../v14/owner-status.md).

Run the installed launcher in that Space when ready.

```bash
bash ~/FBS_V177_LAUNCH.sh
```

For a read-only runtime and executable integrity check, run `bash ~/FBS_V177_LAUNCH.sh --check`. The executable contains 139,438 bytes. Its SHA-256 is `e24d62238486d9b8ca9381780bf9194966c734f3c7d324d8179007492c960e59`.

| Native qualification check | Result |
|---|---|
| Deliberate interruption and fresh-directory resume | Checkpoint exit 75, resumed exit 0 |
| Independent research outputs restored from persisted digests | 8/8 |
| Simulated nonzero acquisition exit with an authenticated newer return | Recovered and verified |
| Stale return offered for the same nonzero exit | Rejected |
| Current provider menus checked from captured subscription responses | 49/49 |
| Forward fixture-market positions | 144, including 9 in the eight-day window |
| Public research projection | 22 files, 5 priced issues for the 3 games in the window |
| Actual pre-existing public weekly board | 9 rows, 45 columns. The newer picks survived an older or failed acquisition. |
| Same-contract and changed-contract quotes | A later published quote retained its original issue. A new contract received a separate issue with its matching prices and provenance. |
| Dated scorecards and bounds | Publication preserved the dated validation, forecast identities and registered-bounds addendum. |
| Native runtime and production state | Pinned runtime digest verified. Production markers identical before and after qualification. |

The six logged stages resolve the latest owner, reprice saved forecasts, refresh subscribed quotes, reconcile scores, publish, and save. Progress lines show completed and total units, remaining work, new and reused units, elapsed time and estimated time remaining. The quote refresh combines all five requested markets into one request per event and preserves the returned menus for reuse. The owner exits after available work is saved.

[File digests](SHA256SUMS) · [Native certificate](native-qualified.json) · [December 8–15 picks](../../forward/week.md) · [Season accuracy and contract coverage](../../research/2026-12-08-observed-before-cutoff/README.md) · [Historical feature, calibration and cross-sport model audit](../../research/2026-12-08-observed-before-cutoff/historical-settings/README.md)
