# FBS V181 guarded owner release

The reviewed V181 executable is installed in the FBS SageMaker owner Space and uploaded to the owner’s release archive. The owner launches the next main run.

```bash
bash ~/FBS_V181_LAUNCH.sh
```

The launcher prints six stages with substage counts and a path to the persistent run log. To verify the installed executable and runtime before launching, run `bash ~/FBS_V181_LAUNCH.sh --check`.

| Qualification | Observed result |
|---|---|
| Cold execution | Exited 75 after writing the intended checkpoint |
| Resumed execution | Exited 0 in a fresh working directory |
| Corrupted identity check | The isolated native entry point rejected a different executable digest and exited 1 |
| Installation | Verified exact bytes in the owner home and S3. The installed guarded launcher passed both `--check` and `--help`. |
| Production | The production owner markers retained their previous values. V181 main launch awaits the owner. |

| Installed artifact | Bytes | SHA-256 |
|---|---:|---|
| FBS V181 executable | 5,944,666 | `6a41db5167243232746d7f6021318c2031b3f2b2e2d4d8550634329d94bea800` |
| Guarded shell launcher | 2,066 | `78d0c74c26dfb7424163ab6f51d7ca8b1e212dbd0bc6f01bff0fc6202d4af80f` |
| Native qualification certificate | — | `2e7fc3b816bc98ceafa86f60dd52a870f3a66a20ed1f508c59b92b8aca1f2615` |

The December 8 release published 47 reviewed pregame market decisions at 21:40:03 UTC using the 21:19:28 UTC subscribed Kalshi menu. The remaining board has 144 fixture-market entries, including missing offers and seven unfilled CFP slots. The public board displays the selected spread model’s points for all 942 named games, with the eight revised historical kickoffs identified. Its weekly rankings span 32,074 registered market settings.

[Live FBS dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Current odds and issues](../../forward/week.md) · [Actual issued edition](../../forward/v181/editions/3f2b16c60ec5dc4525ff38b92c44363882bfcab9ce525600c744691799cef461/remaining.csv) · [Reviewed models and held scorecards](../../research/2026-12-08-v181-ranked-serving/README.md) · [Earlier V180 qualification](../v180-qualified/README.md)
