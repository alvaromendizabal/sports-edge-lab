# Guarded FBS V166 owner package

The SageMaker FBS Space qualified this executable at 2026-12-07T23:37:40.162836+00:00. V165 remains the latest completed production run. Preparation exercised the guarded qualification on the owning Space and left the main invocation for the owner.

The cold run checkpointed with exit 75 in 50.822 seconds. The concurrent guard returned 73. With an empty local cache, the resumed run finished all 31 substages in 47.600 seconds with exit 0. Independent durable readback verified 100 private files and all 73 public files. The guard and executable matched their installed and durable copies.

| Verified artifact | SHA-256 |
|---|---|
| Executable | `a9859b03a97ab963cc381a51ab910612e20052122dba990e5ae389a40e79123d` |
| Guard | `ca581305f5a5efb716266eefef9ef41e4484558d55055464347eca9a6fd3c86c` |
| Qualification return | `e8c9ccba55e9be59f8ad9ff3fdfec05339257325f6a97e4da6ae41c2145306cb` |
| Public board | `728fbda6816c7d084743190038d027d63fb150056379127bc8f09d78c7ab9fc2` |
| Qualification receipt | `24efeee2cd5ef8813981d22a9ae68dc7d789620d327f61eee01f4164008c2e20` |

[Latest production receipt](../../execution-latest.md) · [Historical methods, 2026 validation and coverage gaps](../v166-validation/README.md) · [Matched qualification scorecards and fixtures](owner-board/README.md) · [Latest rolling pregame issues](../../forward/week.md) · [Dated full-season issues](../../forward/pregame-20261207T233715Z-ddd6a48d/README.md)

## Progress on the terminal

[Actual 31-substage SageMaker terminal transcript](terminal-example.txt)

Each stage shows its place in the six-stage run, its substage number and the current unit count. The display reports remaining work, new and reused units, worker occupancy and an ETA as measurements become available. Completed tasks and unresolved market evidence have separate counts.

| Stage | Work | Substages | Units reported in order |
|---:|---|---:|---|
| 1/6 | Recover the verified owner | 3 | startup, owner checks, journal groups |
| 2/6 | Update fixtures and issue pregame picks | 4 | schedule steps, issue sources, native markets, pregame boards |
| 3/6 | Recover exact-cutoff evidence | 5 | fixture markets, native requests, source receipts, exchange rule checks, target ledgers |
| 4/6 | Validate on held games | 11 | research families, feature removals, score distributions, archive comparisons, archived forecast policies, postseason policies, direct vote policies, held scorecards, family routing comparisons, prior-season selection, supplemental winner control |
| 5/6 | Build and archive the verified return | 4 | reports, return parts, private files, public files |
| 6/6 | Verify publication and exit | 4 | S3 pointers, GitHub members, GitHub publication, execution receipts |

## Publication and qualification evidence

The exact package published into a disposable bare Git repository and reread 103 files. Repeating it returned the same commit. An older edition preserved the newer current board. The checks also covered corrupted content, immutable receipt conflicts and preservation of unrelated repository navigation. The previous live owner already verified its repository-specific writing key on GitHub.

[Qualification receipt](qualification.json) · [Member-by-member digests](board-member-digests.json) · [Exact package transport checks](publication-checks.json) · [Live matchup and cutoff boundary checks](forward-clock-tests.json) · [Expanded winner benchmark](owner-board/winner-companion-summary.json)

## Launch from the FBS Space

The guard verifies its runtime and application before starting the owner.

```bash
cd /home/sagemaker-user && echo "ca581305f5a5efb716266eefef9ef41e4484558d55055464347eca9a6fd3c86c  FBS_V166_LAUNCH_a9859b03a97a.sh" | sha256sum --check --strict - && bash ./FBS_V166_LAUNCH_a9859b03a97a.sh
```
