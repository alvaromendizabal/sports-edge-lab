# Launch the verified NBA V15 owner

Run this command in your SageMaker terminal from any directory. It installs and starts owner `4e4087fc8147`, which includes the research register through finding 147.

```bash
curl -fsSL --retry 2 'https://raw.githubusercontent.com/alvaromendizabal/sports-edge-lab/ddaa8cd6643d84ba8ac57771fe9ea239744ece46/docs/nba/v15/releases/2026-12-07/NBA-V15-4e4087fc8147.pyz' -o /tmp/nba-v15-147.pyz &&
printf '%s  %s\n' 29e5ed92589414d2de588c5e1a82ffba261767b2bc82a83b145da279c1ffd809 /tmp/nba-v15-147.pyz | sha256sum --check --strict - &&
/opt/conda/bin/python -I -u /tmp/nba-v15-147.pyz
```

The launcher verifies the GitHub download, reconstructs the full executable from the previous verified installation or S3, and checks the full owner SHA-256 before starting it. The Space role publishes the owner and launcher to the project’s immutable release path and reads them back. Once running, the owner recovers the newest verified results, refreshes the eight-day board through The Odds API, completes available validation, publishes and exits.

The earlier candidate failed when a one-game total produced a Boolean count. The replacement passed the same interrupted seven-game restart and two full 340-game runs. Each completed 30/30 steps and read back 288/288 return files in isolated qualification. [Qualification evidence and environment](2026-12-07/qualified-4e4087fc8147.md) · [Test receipts](2026-12-07/release-147/qualification.json)

## Progress during the run

| Stage | Steps shown in the console |
|---|---|
| 1/5 · Recover owner and issue pregame picks | 1 Release · 2 Recovery · 3 Owner state · 4 Schedule · 5 Pregame prices · 6 Board |
| 2/5 · Build fixture ledgers | 1 Cutoff books · 2 Original issues · 3 Fixture ledgers · 4 All listed strikes · 5 Provider snapshots |
| 3/5 · Reprice forecasts and validate sides | 1 Declarations · 2 Exact prices and grades · 3 Checkpoints · 4 Provider prices and grades |
| 4/5 · Validate historical research | 1 Donor catalog · 2 Registered challengers · 3 Model and feature review · 4 Pairs and family votes · 5 Neighboring strikes · 6 Team scoring policies · 7 FBS score policies · 8 Archived ensembles and weekly settings · 9 Earlier-season selections · 10 New receiving studies · 11 Scorecards and picks |
| 5/5 · Publish and verify | 1 Source archive · 2 Return files · 3 Durable manifest · 4 GitHub publication |

The owner prints completed units, total units, remaining counts and a ten-second resource heartbeat. Each nested activity has a stage, step and substep number. An interruption saves a verified progress journal.

[Latest picks and issue times](owner-runs/current-board.md) · [All completed fixtures and missing quotes](2026-12-07/validation-0417/completed-fixtures.csv) · [Matched accuracy](2026-12-07/release-147/matched-scorecard.csv) · [All 147 registered research findings](2026-12-07/transfer-147/register-001-147.csv)
