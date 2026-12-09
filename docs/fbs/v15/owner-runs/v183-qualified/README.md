# FBS V183 owner release

The guarded package is installed in the FBS owner SageMaker Space. Run this command in that Space when ready to launch the main run.

```bash
bash ~/FBS_V183_LAUNCH.sh
```

The launcher verifies the SHA-256 of both the executable and the pinned Python runtime before entering the owner program. For a file-integrity check alone, use `bash ~/FBS_V183_LAUNCH.sh --check`. During a main run, the launcher prints the live log path. The owner reports six numbered stages, named substages, completed/total, remaining work, elapsed time, supported ETAs, resource use and source waits. Its heartbeat interval is 12 seconds.

| Verified item | Result |
| --- | --- |
| Executable | `~/FBS_V183.pyz`, 12,344,048 bytes |
| SHA-256 | `ad4f7d83944b50078721c08e4a2354a41629c4a9f6d2c94ee7a742ff1fefee6f` |
| Launcher SHA-256 | `7755f1045dff3119c8a7dae47c234a83abeef03a85d1dbf5466430d249e0ff3a` |
| Native certificate SHA-256 | `3f4e83d922ff2a03d92154673e70d19dd29927c360cb987c9720ca9edaee0ece` |
| Qualification time | December 8, 2026, 7:24 p.m. Pacific |
| Guard and installation | The wrong digest was rejected. The complete private S3 object and the installed Space file matched byte for byte. Both launcher help and the integrity check passed on the installed files. |
| Native cold and resumed run | The cold run intentionally returned 75 after saving its checkpoint. The resumed run restored it and returned 0. Production markers stayed unchanged. |
| Research checks | 15 market/cutoff panels, 42 cross-sport scorecards, and all 1,559 spread decisions in the near-15 and certified exact panels reproduced from saved distribution inputs. |
| Latest completed production owner | V181, run `a241ee9400b543e1891faa135f6f4032`. V183 completed bounded qualification. The owner launches the main. |

The V156 production record, V157 partial and V158 recovery of 2,681 auxiliary tasks remain preserved. The recovered V182 work supplied the five-cutoff comparison. V183 replaces the incomplete V182 executable transfer with a fully verified single-object upload. The rolling public issue uses the December 8 evening subscription refresh. The cold/resumed qualification uses archived input clocks to make its regressions reproducible.

[Machine-readable qualification](qualification.json) · [Live dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site/) · [Current picks and issue times](../../forward/week.md) · [Market and model validation](../../research/2026-12-08-v183-cutoff-recovery/) · [Recovery evidence](../../../v14/owner-status.md)
