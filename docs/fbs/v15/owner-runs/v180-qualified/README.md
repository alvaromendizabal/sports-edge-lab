# FBS V180 owner release

V180 is installed in the FBS SageMaker owner Space and stored in the project’s release archive. The owner launches the next main run.

```bash
bash ~/FBS_V180_LAUNCH.sh
```

The launcher verifies the executable and its native Python runtime. To check the installation, run `bash ~/FBS_V180_LAUNCH.sh --check`. During an owner run, the terminal shows six stages and writes the same progress to the log path printed at launch.

| Qualification | Native result |
|---|---|
| Cold run | Saved a durable checkpoint and exited 75 |
| Resumed run | Restored the checkpoint and exited 0 |
| Historical evidence | Nine earlier study panels restored and 12 legacy replay files reproduced |
| V180 validation | Twelve new files, 126 scorecards and 56,532 held policy decisions on 2,692 matched game-markets |
| Weekly board | All 949 fixtures across 20 schedule groups. Projected points and winner probabilities cover all 942 named games. Seven CFP slots await teams. |
| Main owner run | Awaiting the owner’s launch |

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| FBS V180 executable | 4,751,848 | `b09f686dd565282c37013c658a67cb38a61db28a9285f1c9ecb2253305aa0814` |
| Guarded launcher | 2,066 | `a9e7c93a6704920f751a3b1af07dacfcd4e3cc3fe29409f848762e32a3069e75` |
| Native qualification certificate | — | `8d21ef068f18d88cc4effc92f9e6217f7136e8e80b655ed7d1da5915ba91371c` |

[Season and weekly scoreboards](../../weekly/README.md) · [Current pregame picks and quote times](../../forward/week.md) · [Three local cross-sport tests and the 217-entry register](../../research/2026-12-08-v180-registered-receivers/README.md) · [Previous qualified release](../v179-qualified/README.md) · [Latest verified production](../../execution-latest.md)
