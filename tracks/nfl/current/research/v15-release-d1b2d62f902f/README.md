# NFL qualified owner release · d1b2d62f902f

**Current owner release.** [Open the postgame release with the guarded command, 38 substages and 993 grades](../v15-release-a10a311fed60/README.md). [Week 13 accuracy and all six independent settled calls](../v15-weekly-expert-aggregation-20261207/README.md)

The release completed **7/7 stages and 35/35 substages** in both SageMaker qualifications. The warm run reused all three cached study groups, including the archive combinations. It verified **4,563 scorecards** against the cold run. Changing a model-relevant input invalidates its study cache. Each run saved and exited without launching the main production owner.

## Start in the owner SageMaker terminal

```bash
bash /home/sagemaker-user/launch-nfl-v15-d1b2d62f902f.sh
```

The launcher verifies the entire Python model archive before starting the owner. The qualified executable is 14,208,780 bytes and has SHA-256 `d1b2d62f902f3160792f1b634c63067511ef3695ba2fcb0e244e9f01296e024f`. The owner first restores the latest verified return and reprices saved forecasts. The run uses the existing Kalshi bookmaker subscription, batches and caches quote work, preserves the original issue clocks and writes verified output. The CPU ceiling is 42 workers and the compute ceiling is $200.

## Reproduce the accuracies

```bash
python3 /home/sagemaker-user/nfl_v15_d1b2d62f902f.py
```

The one-file driver includes the historical census and works offline. Its SHA-256 is `3d1c69491d2339bbaa332862d4665eb01794810cab51af2277388ef29b08e1ea`. The public audit reproduced 27 scorecards and 990 graded decisions when run in an empty SageMaker directory. The downloadable owner package also contains the four new studies and `replay_release.py`, which executes them on the saved checkpoint.

| 2026 market | Frozen weekly model | Matched Kalshi | Best eligible observed |
|---|---:|---:|---:|
| Winner | 125/191 | 129/191 | 133/191 (69.6%) |
| Spread | 94/192 | 99/192 | 113/192 (58.9%) |
| Total | 105/192 | 101/192 | 109/192 (56.8%) |

The warm acceptance reused 3,388 of 3,391 scientific tasks and all three new study groups. Its 17 regression checks preserved the original clocks while rejecting altered inputs or cache outputs. [Cache regression results](cache-tests.json)

The new spread strategy's weekly selector scored 105/192. The 113/192 retrospective setting gained 27 correct spreads and gave up 21 compared with the previous 107/192 setting. [All 48 changed contract decisions](spread-pick-changes.csv) Separate complete-market certification covers 178 spreads and 175 totals. The three-market research has zero settled independent grades.

[Open 35-substage progress](qualified-progress.html) · [Cold and warm verification](qualification.json) · [One-file driver verification](driver-verification.json) · [Launcher](launch-owner.sh) · [SHA-256 sums](SHA256SUMS.txt) · [Standalone public audit](../v15-settled-contract-validation-20261207/accuracy.py) · [Every fixture and missing market](../v15-settled-contract-validation-20261207/README.md) · [All game cards](../../upcoming-game-cards/README.md) · [Live dashboard](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/)
