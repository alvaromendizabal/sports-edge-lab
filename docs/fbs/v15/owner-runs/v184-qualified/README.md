# FBS V184 owner release

The complete executable and its SHA-256-guarded launcher are installed in the FBS SageMaker Space. Launch the main run there with this command.

```bash
bash ~/FBS_V184_LAUNCH.sh
```

For a file-integrity check alone, use `bash ~/FBS_V184_LAUNCH.sh --check`. The launcher checks both the executable and the pinned interpreter. It prints its log path and reports six numbered stages, named substages, completed/total, remaining work, available ETAs and resource use on a 12-second heartbeat.

| Native qualification | Verified result |
|---|---|
| Completed | December 08, 2026 at 7:42 PM Pacific |
| Installed executable | `~/FBS_V184.pyz` · 12,570,486 bytes |
| Executable SHA-256 | `94c0ea0d2b0694d8d49db90c77851498441bff574e22fcdf9fef5c08197e2e2e` |
| Launcher SHA-256 | `5f176ae663614a9f27f455e5b5a08ca861a062a92b933c691cb6ed883720726c` |
| Certificate SHA-256 | `7d2665428f550a300b5aafb1e9b3efec3d15d83c0c794159cbf4445198eadf32` |
| Guard and transfer | A wrong digest was rejected. The verified private S3 object and installed Space executable matched byte for byte. Both installed launcher help and integrity checks passed. |
| Cold and resumed tests | The cold test intentionally exited 75 after a checkpoint. The resume completed with exit 0. Production markers stayed unchanged. |
| Held signed replays | 15 cutoff/market panels, 212 settings in each early panel, 126 new paired study scorecards, 749 one-day winner calls and 1,559 exact/near spread calls. |
| Latest completed production | V181, run `a241ee9400b543e1891faa135f6f4032`. V184 is ready for the owner's main launch. |

V183 recovered the V182 comparison and replaced its incomplete transfer. V184 adds the reviewed one-day winner and preserves the previous executable, scientific results and issues. The V156 production evidence, V157 partial and V158 recovery of all 2,681 auxiliary slots remain preserved.

[Machine-readable qualification](qualification.json) · [V183 qualification](../v183-qualified/) · [Current dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site/) · [Current results](../../research/2026-12-08-v184-reviewed-frontier/) · [Current picks](../../forward/week.md)
