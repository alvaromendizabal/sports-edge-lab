# Launch the qualified NBA V15 owner

From any directory in the existing NBA SageMaker Space, run the prepared R13 release with this command.

```bash
bash "$HOME/RUN_NBA_V15.sh"
```

The shortcut verifies the installer and executable SHA-256 before execution. The release uses automatic core selection, up to 42 workers and a $200 compute ceiling. It publishes the available forward picks, resumes the newest verified return, reprices saved forecasts and finishes its available work. The terminal shows five stages, 32 substages and completed / total work within each stage. Qualification finished December 8 at 2:52 p.m. Pacific. The next main run is yours to launch.

[Qualification, file hashes and measured run times](2026-12-08/release-r13-a38f5908.md) · [Launch code pinned to this exact R13 binary](2026-12-08/run-r13-in-sagemaker.sh) · [NBA Game Center](https://sports-edge-lab-nba.alv-mendizabal.chatgpt.site/) · [Eight-day picks](2026-12-08/upcoming.md)

<details>
<summary>Archived launch instructions for earlier releases</summary>

## R11 for the NBA SageMaker Space

The installed shortcut follows the prepared release, verifies the launcher and checks the executable's SHA-256 before it starts. From any directory in the NBA Space terminal, run:

```bash
bash "$HOME/RUN_NBA_V15.sh"
```

To pin this invocation to R11, run the entire block together:

```bash
expected=88cf52fdeb19f1bb0875863bf16eae3ca1a02b72bf866c5bc608b94434dd658e
owner_file="$HOME/sports-edge-lab-work/nba/tools/v15/$expected/nba_v15_owner_r1.pyz"
printf '%s  %s\n' "$expected" "$owner_file" | sha256sum --check --strict - &&
  /opt/conda/bin/python -I -u "$owner_file" --cores auto --max-workers 42 --max-compute-cost-usd 200
```

The owner publishes current pregame picks, then reprices saved score laws and evaluates registered challengers on the season's matched contracts. Its final GitHub update includes all scheduled fixtures, leaderboard and game files, and a measured stage-by-stage progress summary for the dashboard. It saves and exits when the available work is complete.

[Release checks and qualification outcomes](2026-12-08/release-88cf52fdeb19.md) · [Dashboard data and run progress](owner-runs/current-season.json) · [Latest pregame board](owner-runs/current-board.md)

## R10.1 for SageMaker

Paste this block into the NBA SageMaker Space terminal from any directory. It checks the installed executable against the prepared release and starts the main run.

```bash
expected=ee09e90cf96532a43f83ba225abf37a76886e28bda8a8297e5b3f84604fdd3bd
owner_file="$HOME/sports-edge-lab-work/nba/tools/v15/$expected/nba_v15_owner_r1.pyz"
printf '%s  %s\n' "$expected" "$owner_file" | sha256sum --check --strict - &&
  /opt/conda/bin/python -I -u "$owner_file" --cores auto --max-workers 42 --max-compute-cost-usd 200
```

The command uses automatic core selection, up to 42 workers and a $200 compute ceiling. The owner recovers the newest verified return and publishes available pregame picks early. It then compares saved forecasts and registered challengers against the same settled contracts and exits after saving and publishing the available work. The terminal shows the stage, step, study, completed units and remaining work.

The installed shortcut `bash "$HOME/RUN_NBA_V15.sh"` also verified this release after promotion. It follows the current prepared pointer.

If the executable needs to be installed, the private handoff includes `NBA-V15-Run-in-SageMaker-ee09e90cf965.sh`. Run this from the directory containing that file. The script retrieves the pinned launcher through the Space's storage configuration, verifies it and installs the exact owner before starting.

```bash
script=NBA-V15-Run-in-SageMaker-ee09e90cf965.sh
printf '%s  %s\n' 556cf96320005a80faadff7ac6cb7ab306317270daa36eac24780c0963e9e067 "$script" | sha256sum --check --strict - &&
  bash "$script"
```

[Qualification and checksums](2026-12-08/release-ee09e90cf965.md) · [Five stages, 30 steps and elapsed times](2026-12-08/progress-ee09e90cf965.md) · [235/340 winner result and matched market grades](2026-12-08/season-results.md) · [Current picks](owner-runs/current-board.md)

<details>
<summary>Earlier release instructions</summary>

These entries document previous releases. The stable launcher resolves the prepared release in effect when it runs.

## R9 release · December 8, 2026

Run these three lines together in the existing NBA SageMaker Space, from any directory. They identify the installed R9 executable by its full SHA-256 and start the registered NBA owner after that exact file passes verification.

```bash
sha=6097f741fdbe5413461d65364cb52470b5cae5b79c2268c993471cba4f8b8914
p="$HOME/sports-edge-lab-work/nba/tools/v15/$sha/nba_v15_owner_r1.pyz"
printf '%s  %s\n' "$sha" "$p" | sha256sum --check --strict - &&
  /opt/conda/bin/python -I -u "$p" --cores auto --max-workers 42 --max-compute-cost-usd 200
```

R9 recovers the latest verified checkpoint, refreshes and publishes the available pregame board, and reprices the saved forecasts. It runs the registered winner, spread and total comparisons and publishes one row per official game. The terminal shows the current stage, study, completed/total units and remaining work. Its signed return distinguishes the leaders selected on this season, the earlier-season nominations, and genuinely issued picks. It saves and exits when available work finishes. [R9 qualification and hashes](2026-12-08/release-6097f741fdbe.md) · [All 30 steps and 12 nested studies](2026-12-08/progress-6097f741fdbe.md) · [All games and grades](2026-12-08/games/README.md)

## Prior R7.1 release · December 8, 2026

Run the following in the existing NBA SageMaker Space from any directory. The stable script verifies the prepared R7.1 launcher, executable and qualification receipt before the main run starts.

```bash
p="$HOME/RUN_NBA_V15.sh" &&
printf '%s  %s\n' 575f990e8e49d36d8eaf98bbadcdc0b0994781a66ce3c1f26750b55a7c5e6831 "$p" | sha256sum --check --strict - &&
bash "$p"
```

R7.1 restores the verified predecessor, prints each stage, study, completed/total count and remaining work, and issues the eight-day board as soon as prices are available. The final terminal tables identify the winning method and matched Kalshi count for each market on all graded games. The executable saves its return and exits. [Qualification and hashes](2026-12-08/release-7e5c8a416bbf.md) · [Full-season validation](2026-12-08/closest-matched/README.md)

## R6 release · 5a3a64d68184

Run these lines together in the existing NBA SageMaker terminal. They work from any directory. The installed script reads the current prepared release, checks its qualification receipt and verifies both executables by SHA-256.

```bash
p="$HOME/RUN_NBA_V15.sh" &&
printf '%s  %s\n' 575f990e8e49d36d8eaf98bbadcdc0b0994781a66ce3c1f26750b55a7c5e6831 "$p" | sha256sum --check --strict - &&
bash "$p"
```

The main run uses automatic CPU selection, up to 42 workers and the $200 compute ceiling. It publishes the pregame board as soon as it is ready, completes available research, saves the return and exits. The preparation below used a separate qualification directory. [R6 qualification and release hashes](2026-12-08/release-5a3a64d68184.md) · [Current picks and prices](owner-runs/current-board.md)

## R5 release · 6edf1cd85eca

Run this in the NBA SageMaker terminal from any directory. The command verifies the installed R5 executable’s complete SHA-256 before starting the main owner run.

```bash
expected=6edf1cd85ecacba25eb26dedd3d9b496d064e8bde16b2f3bf8630663bc0dcbfb &&
owner="$HOME/sports-edge-lab-work/nba/tools/v15/$expected/nba_v15_owner_r1.pyz" &&
printf '%s  %s\n' "$expected" "$owner" | sha256sum --check --strict - &&
/opt/conda/bin/python -I -u "$owner" --cores auto --max-workers 42 --max-compute-cost-usd 200
```

The owner uses automatic CPU selection, up to 42 workers and a $200 compute ceiling. Stage and substage counters show completed, total and remaining work. The owner saves its return and exits after publishing the available results. [R5 recovery and qualification](2026-12-08/release-6edf1cd85eca.md) · [Latest picks and timestamps](owner-runs/current-board.md) · [Validation on matching contracts](2026-12-08/owner-scorecard.md)

### Recover the installed executable

If installation is needed, the portable Bash command in the private handoff installs and verifies the same owner from any directory. With the supplied launcher file, set `launcher` to its local path and run the following. The launcher verifies the downloaded owner before starting it.

```bash
launcher=NBA-V15-Launcher-6edf1cd85eca.pyz &&
printf '%s  %s\n' 15723ff098b2e7f5081143e85f9ef2ec8640b65728395dba9d325060c39f1a57 "$launcher" | sha256sum --check --strict - &&
/opt/conda/bin/python -I -u "$launcher"
```

## Earlier December 8 release · 896812f8f122

Use the December 8 owner package from the private handoff. In the SageMaker terminal, run the following from the directory containing `NBA-V15-Owner-896812f8f122.pyz`. The SHA-256 check must pass before Python starts the owner.

```bash
p=NBA-V15-Owner-896812f8f122.pyz &&
printf '%s  %s\n' 896812f8f122c62a872a199107f856b81f5cea763bfda37cfedfc4c6c7652523 "$p" | sha256sum --check --strict - &&
python3 -I -u "$p" --cores auto --max-workers 42 --max-compute-cost-usd 200
```

The owner recovers verified fixtures, refreshes the eight-day pregame board with The Odds API’s Kalshi feed, reprices saved NBA forecasts and validates registered challengers. Stage and substage counts show completed and remaining work. The owner publishes available results and exits.

[December 8 release and qualification](2026-12-08/release-896812f8f122.md) · [Latest pregame picks](owner-runs/current-board.md) · [Common-game validation](2026-12-08/common-games/README.md) · [Cross-sport validation](2026-12-08/transfer-165/README.md)

## Previous release from December 7

The December 7 command installed and started owner `4e4087fc8147`, which includes the research register through finding 147.

```bash
curl -fsSL --retry 2 'https://raw.githubusercontent.com/alvaromendizabal/sports-edge-lab/ddaa8cd6643d84ba8ac57771fe9ea239744ece46/docs/nba/v15/releases/2026-12-07/NBA-V15-4e4087fc8147.pyz' -o /tmp/nba-v15-147.pyz &&
printf '%s  %s\n' 29e5ed92589414d2de588c5e1a82ffba261767b2bc82a83b145da279c1ffd809 /tmp/nba-v15-147.pyz | sha256sum --check --strict - &&
/opt/conda/bin/python -I -u /tmp/nba-v15-147.pyz
```

The launcher verifies the GitHub download, reconstructs the full executable from the previous verified installation or S3, and checks the full owner SHA-256 before starting it. The Space role publishes the owner and launcher to the project’s immutable release path and reads them back. Once running, the owner recovers the newest verified results, refreshes the eight-day board through The Odds API, completes available validation, publishes and exits.

The earlier candidate failed when a one-game total produced a Boolean count. The replacement passed the same interrupted seven-game restart and two full 340-game runs. Each completed 30/30 steps and read back 288/288 return files in isolated qualification. [Qualification evidence and environment](2026-12-07/qualified-4e4087fc8147.md) · [Test receipts](2026-12-07/release-147/qualification.json)

### Progress in the December 7 owner

| Stage | Steps shown in the console |
|---|---|
| 1/5 · Recover owner and issue pregame picks | 1 Release · 2 Recovery · 3 Owner state · 4 Schedule · 5 Pregame prices · 6 Board |
| 2/5 · Build fixture ledgers | 1 Cutoff books · 2 Original issues · 3 Fixture ledgers · 4 All listed strikes · 5 Provider snapshots |
| 3/5 · Reprice forecasts and validate sides | 1 Declarations · 2 Exact prices and grades · 3 Checkpoints · 4 Provider prices and grades |
| 4/5 · Validate historical research | 1 Donor catalog · 2 Registered challengers · 3 Model and feature review · 4 Pairs and family votes · 5 Neighboring strikes · 6 Team scoring policies · 7 FBS score policies · 8 Archived ensembles and weekly settings · 9 Earlier-season selections · 10 New receiving studies · 11 Scorecards and picks |
| 5/5 · Publish and verify | 1 Source archive · 2 Return files · 3 Durable manifest · 4 GitHub publication |

The owner prints completed units, total units, remaining counts and a ten-second resource heartbeat. Each nested activity has a stage, step and substep number. An interruption saves a verified progress journal.

[Latest picks and issue times](owner-runs/current-board.md) · [All completed fixtures and missing quotes](2026-12-07/validation-0417/completed-fixtures.csv) · [Matched accuracy](2026-12-07/release-147/matched-scorecard.csv) · [All 147 registered research findings](2026-12-07/transfer-147/register-001-147.csv)

</details>

</details>
