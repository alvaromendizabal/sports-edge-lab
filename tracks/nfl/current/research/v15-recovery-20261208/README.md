# NFL V15 execution · December 8

**Archived launcher.** [Use the current standalone executable and SHA-256-guarded command](../v15-owner-repair-20261208/README.md). The new entry point accepts the standard resource flags. The private edition includes its saved model engine.

[Download the guarded executable](https://raw.githubusercontent.com/alvaromendizabal/sports-edge-lab/main/tracks/nfl/current/research/v15-recovery-20261208/NFL_V15_Owner_Recovery.pyz) · [Game cards](../../upcoming-game-cards/README.md) · [Validation and progress](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/validation-and-progress.html) · [Validation, gaps and challenger inventory](../v15-validation-20261208/README.md)

## Launch in SageMaker

Run this command in the NFL owner terminal. It downloads the 41,663-byte launcher, checks its full SHA-256, and restores or verifies the pinned private research executable before entering the owner. The production invocation uses automatic core admission, the 42-worker ceiling, a $200 compute guard and a 1,380-minute wall limit. The executable runs once.

```bash
cd /home/sagemaker-user && (
  set -e
  pkg=$(mktemp ./NFL_V15_Owner_Recovery.XXXXXXXX.pyz)
  trap 'rm -f -- "$pkg"' EXIT
  curl --fail --location --silent --show-error --retry 2 --output "$pkg" https://raw.githubusercontent.com/alvaromendizabal/sports-edge-lab/main/tracks/nfl/current/research/v15-recovery-20261208/NFL_V15_Owner_Recovery.pyz
  printf '%s  %s\n' d636fe0f95774965596188c5beef41602ce68d0857b49db77c821e88641d5178 "$pkg" | sha256sum --check -
  python3 -u "$pkg" --run-owner
)
```

## Replay the published scorecard

After downloading the file, run `python3 NFL_V15_Owner_Recovery.pyz --validation-only` with Python 3.9 or newer. The offline replay checks 578 contracts and 39 market/week policy locks and reports nine scorecards across the exact, observed and certified populations. Append `--json` for machine-readable output. The recovery-only option `--check` verifies the private owner executable and exits.

The new launcher passed an offline clean-directory replay. Its recovery path accepts a local verified executable or private delivery ZIP, then checks the owner's private S3 executable store when needed. Local restore tests used the earlier real package family and simulated S3 pagination. The underlying 22,651,926-byte engine has SHA-256 `7178b26c80e7513a392934e4bc98b0b1730d8681b2f70a1a4a73dd0655c55699`. Its recorded native cold and warm qualifications each finished 7/7 stages, 45/45 substages and 27,756/27,756 scientific tasks and verified 3,610/3,610 Space/S3 files. AWS reconnection was pending during the December 8 launcher verification. The owner starts production.

[Launch source](recover_and_launch.py) · [Validation source](validation.py) · [Recovery checks](launcher-checks.json) · [Native qualification and production checkpoint](../v15-release-7178b26c80e7/qualification.json)
