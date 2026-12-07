# Guarded FBS V165 qualification

V164 remains the latest completed production owner. V165 was exercised on the owner runtime with a controlled interruption and a pristine restart. The verified qualification has 66 public files. The completed user-run V164 production publication and its earlier pregame records remain available.

[Completed production return](../../execution-latest.md) · [Expanded source and transfer results](../v165-validation/README.md) · [All future picks and gaps](../../forward/pregame-20261207T231038Z-d55676c8/README.md) · [Six-stage progress example](terminal-example.txt)

The first execution checkpointed 75.8 seconds into qualification. A clean restart restored 3 checkpoint groups, completed 25/25 substages in 54.9 seconds and exited with code 0. The longest recorded progress interval was 4.9 seconds. The verifier reconstructed 92 private files and checked all 66 public files.

## Exact-cutoff 2026 validation

| Market | Proof | Highest correct / graded | Matched model / Kalshi | Matched games | Additional correct for 70% |
|---|---|---:|---:|---:|---:|
| Winner | established | 704/901 | 592–593 / 591 | 780 | 0 |
| Spread | certified | 354/658 | 354 / 331 | 658 | 107 |
| Total | certified | 312/606 | 312 / 300 | 606 | 113 |
| Spread | observed | 482/897 | 482 / 458 | 897 | 146 |
| Total | observed | 462/892 | 462 / 444 | 892 | 163 |

These are retrospective ranks on equal target populations. Unverified historic competitors and native prices remain visible in the fixture and per-rival gap ledgers. The original observed book and every pregame issue keep their own clocks.

[Fixed scorecard and full fixture inventory](owner-board/README.md) · [All qualification file digests](board-member-digests.json) · [Qualification receipt](qualification.json) · [Controlled upcoming-game clock tests](forward-clock-tests.json) · [Latest Navy–Army native clocks](forward-receipt.json) · [Original native market responses](native-source/)

The Space publication key wrote the immutable qualification receipt to GitHub main. The remote content and the committed bytes were compared independently. [Publisher receipt](https://github.com/alvaromendizabal/sports-edge-lab/blob/faae2092fe6b54a42b5ebb8121d0d0b71857dc2c/docs/fbs/v15/research/v165-validation/publisher-receipts/4c0fa5bad9dcdf6e475a3e9febc435f85dde115c8f5f906c10732f62617f47f3.json)

## Owner launch

The prepared guard and application matched their durable copies. The application SHA-256 is `4c0fa5bad9dcdf6e475a3e9febc435f85dde115c8f5f906c10732f62617f47f3`. The independently reconstructed qualification manifest is `aeed85176b7842a7010e536c1d545dff1fd281219424c5d7bebad064310c97b6`. The main invocation is reserved for the owner.

```bash
cd /home/sagemaker-user && echo "ea9b90558e38ef89363d165a8b7ad6f7f63ea57074da79adcbdb737020a197ff  FBS_V165_LAUNCH_4c0fa5bad9dc.sh" | sha256sum --check --strict - && bash ./FBS_V165_LAUNCH_4c0fa5bad9dc.sh
```
