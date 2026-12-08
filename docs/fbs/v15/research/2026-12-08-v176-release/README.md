# FBS V176 qualified release

V176 was uploaded and read back by SHA-256. It passed cold and empty-directory resume qualification in the FBS owner’s SageMaker workspace at 9:24:41 a.m. Pacific on December 8. The last completed production run was V174R1 at 8:59:41 a.m. Pacific. Its verified V173 return supplies the checkpoint for V176. The V156–V158 recovery evidence remains in the project record.

The installed launcher verifies the executable and Python interpreter before entering the owner workflow. Run this command in the FBS SageMaker terminal when ready to start the next main run.

```bash
bash ~/FBS_V176_LAUNCH.sh
```

| Guard or test | Verified result |
|---|---|
| Executable SHA-256 | `e9a841e447557080704cb7edc062642e7981ea705caf94ce2c3a90b7b57f242e` |
| Size read back from private S3 | 49,483 bytes |
| Installed launcher SHA-256 | `aff06158e90388021bbfae167e6184398cd9ddafa8f80356b01a3de066bdfa59` |
| Native qualification receipt SHA-256 | `f356e9ad6670bd4d3dfff33a67d4100f00fbc51085e952f38443f56192f0980a` |
| Cold checkpoint and empty-directory recovery | Expected test exit 75, resumed exit 0 |
| Restored research | 7/7 studies with identical saved outputs, covering 632 scorecards |
| Native owner parser | Accepted fractional remaining time and cost |
| Child-return recovery | Verified a fresh return after a simulated nonzero child exit and rejected a stale return |
| Publication retry | In an isolated failure test the retry reused the acquired result. Two invocations made one acquisition. |
| Production state | Qualification finished with production markers unchanged. The next main run remains with the owner. |

Each stage reports completed/total, remaining, new, reused, worker limit and elapsed time. The six stages resolve the verified owner, reprice saved forecasts, refresh subscribed quotes, reconcile contracts and studies, publish and read back the results, then save completion and exit. The run schedules no future collection.

[Machine-readable qualification](qualification.json) · [Matched validation and transfer results](../2026-12-08-prior-portfolio-and-native-agreement/README.md) · [Full native contract recount](../2026-12-08-native-menu-recount/README.md) · [Current issues and coverage](../../forward/20261208T171207Z/README.md) · [V156–V158 recovery history](../../../v14/owner-status.md)
