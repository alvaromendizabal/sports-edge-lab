# Guarded FBS V167 owner package

The installed launcher and executable passed qualification on the FBS SageMaker Space on December 7 at 4:03 p.m. Pacific. V166 is the latest completed production owner. V167 recovered that owner and retained the V156–V158 evidence. The owner launches the main run.

| Qualification check | Verified result |
|---|---|
| Cold run and interruption | Checkpoint saved after 61.505 seconds, exit 75 |
| Concurrent invocation | Lock guard returned 73 |
| Invalid cost, runtime and worker settings | Each rejected with exit 2 |
| Empty-cache resume | 37/37 substages in 54.561 seconds, exit 0 |
| Return reconstruction | 120 private files and 86 public board files verified |
| Space and durable package | Launcher and executable matched |
| Longest interval between recorded progress updates | 4.724 seconds in the measured qualification |
| Acquisition replay | 901 finals and 355 paid snapshots recovered with zero repeated historical provider requests |
| Forward coverage | 123 issued sportsbook picks across 41 named games. Native menus supplied 41 winners, five spreads and one total. |

The console lists the six stages and their substages at startup. Each current substage shows completed and total work, the unit being counted, remaining work, and new and reused counts. The progress log preserves machine-readable events. The stages cover owner recovery, fixture and pregame updates, exact-cutoff evidence, held-game validation, return archival and publication readback.

```bash
cd /home/sagemaker-user && echo "651d83292d1b5101927cd9a690f1548868fb119a292f422b05929861dc2ccf95  FBS_V167_LAUNCH_dc9a38bed647.sh" | sha256sum --check --strict - && bash ./FBS_V167_LAUNCH_dc9a38bed647.sh
```

| Artifact | SHA-256 |
|---|---|
| Guard | `651d83292d1b5101927cd9a690f1548868fb119a292f422b05929861dc2ccf95` |
| Executable | `dc9a38bed64742a0c653af84d25ddf9dc2fe62005a585259374faaf661881747` |
| Qualification return manifest | `15bc0843df21648b3d851cf48bf2c0d305e40d7d9722dadff2762e8bc8aceb5e` |
| Public qualification board | `72fe623a34e9e9b6a398d80984ad65fe5ae4caa52ccf24174902fb8173fb60a2` |
| Independent qualification receipt | `d30f6b0a866dcde4ffa12e6105aad5a3950fa39814be9e7ed8861d7e8498976e` |
| Prior V166 production manifest | `dba15a616efa664e0430037c36164d0df27f6d5116af80f4ad680785a44b166a` |

[Machine-readable qualification summary](qualification.json) · [Full 2026 source coverage and matched scorecards](../v167-validation/README.md) · [Historical method inventory](../v167-validation/final-audit/README.md) · [Exact native source audit](../v167-validation/final-audit/native-source-reconciliation.md) · [Latest pregame picks](../../forward/week.md) · [Production receipt](../../execution-latest.md)

The installed V167 publisher reproduced and reread 120 files, including 97 rolling views, against a fresh local Git remote. Repeating the publication returned the identical commit. The 20,152,989-byte private delivery archive was independently downloaded and verified with SHA-256 `7bf98a0b858318a38cec04e513ab0c9832be94b6cc6f2ef991277f519f8a6463`. [Publisher test receipt](publisher-tests.json) · [All 41 named fixtures with both venues](../../forward/pregame-20261208T000239Z/README.md)
