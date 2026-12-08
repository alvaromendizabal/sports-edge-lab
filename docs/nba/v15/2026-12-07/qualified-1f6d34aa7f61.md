# NBA V15 verified recovery release · 1f6d34aa7f61

The December 7 SageMaker qualification passed a full 340-game cold replay and a full 340-game warm replay. Each completed 30/30 steps and returned 274 verified files. A third case deliberately interrupted after four of seven fixtures. A new process recovered the checkpoint, finished all 30 steps, and verified all 274 files.

| Qualification | Finished | Files verified | Elapsed | Ten-second resource updates |
|---|---:|---:|---:|---:|
| Cold, full census | 340/340 fixtures | 274/274 | 334.9 s | 33 |
| Warm, full census | 340/340 fixtures | 274/274 | 123.8 s | 12 |
| Deliberate interruption | 4/7 fixtures | Last progress journal verified | — | — |
| Fresh-process resume | 7/7 fixtures | 274/274 | 186.1 s | 18 |

The release also passed clean installation, repair of a deliberately damaged launcher, and malformed subscription-response tests. It recovered the original six paid response packets with their original quote and issue clocks. Input isolation in qualification used the existing archived batch and an isolated compute tariff. This release includes the weekly saved-model voting and market-offset receiver through register entry 131. The paired postseason and FBS prior-season scorecards are published separately. [All 132 research findings](weekly-experts-0530/register-001-132.csv) · [Latest available picks](../owner-runs/current-board.md)

| Artifact | SHA-256 |
|---|---|
| Owner executable | `1f6d34aa7f61799a6832a4b9ae7c3a1524763cf35ab88aa9ff02abed119a172a` |
| Versioned shell guard | `beb301745c13ec59a3a38ac02be70fdf9548a3f594241faca02b66c2eef0015e` |
| Verified installer | `50b777401f240396ae73f21c9543a6f712c88a0db640fcd6df014b5fa1a5629e` |
| Qualification certificate | `0034e2b3c23c5fdbbf36ebf09c23afe48ad69ac51e4a352765c3fea45ba9d1d4` |
