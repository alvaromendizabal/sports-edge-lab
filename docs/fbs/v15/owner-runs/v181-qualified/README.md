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
| Publication replay | The final executable republished the same signed 144 rows and verified the original immutable receipt bytes after a JSON key-order change. The native result was read back from [the verified GitHub commit](https://github.com/alvaromendizabal/sports-edge-lab/commit/12f32d52d88a16dcc5d78e570a6d1db11bf88cc7). |
| Production | The production owner markers retained their previous values. V181 main launch awaits the owner. |

| Installed artifact | Bytes | SHA-256 |
|---|---:|---|
| FBS V181 executable | 5,944,964 | `36311f5443bee8cb9aea151cf919b542c5802a22b07a493f0fc8b6edcd1365bb` |
| Guarded shell launcher | 2,066 | `7064cfab4cf255763f456b2b16b1df9d6f2185dfd579bbd7c373416f47c46c8e` |
| Native qualification certificate | — | `a7abe9f7aad079c3140a3309c89199acf23dd681cb1afc3c77cb56162cdaa8ab` |

The final dashboard displays the gross payout whenever a priced side is issued, including the signed spread and total policies that supply a binary direction without a calibrated probability. All 47 priced picks passed this check. Public Site version 87 went live at 21:46:12 UTC. Its standalone HTML SHA-256 is `4178b185007141813f507b54e46ccee0915bd6c119a7d3a1dad87f9e55012b8a`.

The December 8 release published 47 reviewed pregame market decisions at 21:40:03 UTC using the 21:19:28 UTC subscribed Kalshi menu. The remaining board has 144 fixture-market entries, including missing offers and seven unfilled CFP slots. The public board displays the selected spread model’s points for all 942 named games, with the eight revised historical kickoffs identified. Its weekly rankings span 32,074 registered market settings.

[Live FBS dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Current odds and issues](../../forward/week.md) · [Actual issued edition](../../forward/v181/editions/3f2b16c60ec5dc4525ff38b92c44363882bfcab9ce525600c744691799cef461/remaining.csv) · [Reviewed models and held scorecards](../../research/2026-12-08-v181-ranked-serving/README.md) · [Earlier V180 qualification](../v180-qualified/README.md)
