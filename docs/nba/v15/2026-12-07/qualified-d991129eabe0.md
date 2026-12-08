# Qualified NBA V15 owner release

SageMaker qualification passed at 05:03 UTC on December 8. Run this block in the NBA SageMaker terminal. It starts at the private S3 release with a pinned GitHub mirror, verifies the installer, restores missing or damaged files from the private release, verifies the launcher and starts the owner. A verified local executable can be reused directly.

```bash
(
  set -euo pipefail
  tmp="$(mktemp)"
  trap 'rm -f "$tmp"' EXIT
  /opt/conda/bin/python -c 'import boto3,sys; boto3.client("s3",region_name="us-west-2").download_file(*sys.argv[1:])' \
    'sagemaker-sports-edge-lab-560403859723-us-west-2' \
    'tracks/nba/v15/owner-r1/releases/sha256/d991129eabe0773913664da1fc5ed749c3ff8344fdbbe74a5d490f94d81ef032/recovery/sha256/53aa4673fdbfcbaf1c9d62bc074339608306be89299fd4c880ef94a908c6df08/restore-d991129eabe0.py' "$tmp" || \
  curl --fail --silent --show-error --location 'https://raw.githubusercontent.com/alvaromendizabal/sports-edge-lab/64aa7c3e71363d246532e851a964273daf18e9db/docs/nba/v15/2026-12-07/restore-d991129eabe0.py' -o "$tmp"
  printf '%s  %s\n' '53aa4673fdbfcbaf1c9d62bc074339608306be89299fd4c880ef94a908c6df08' "$tmp" | sha256sum --check --strict -
  /opt/conda/bin/python "$tmp"
  cd /home/sagemaker-user/sports-edge-lab-work/nba/tools/v15
  printf '%s  %s\n' 'c432bc0fd229dbb052af32e765336c62c3756c2b6d02748c22045b8603180aad' RUN_NBA_V15_d991129eabe0.sh | sha256sum --check --strict -
  bash ./RUN_NBA_V15_d991129eabe0.sh
)
```

## Progress on the terminal

| Stage | Work | Steps | Substages in order |
|---:|---|---:|---|
| 1/5 | Recover the owner and issue pregame picks | 6 | Release · Recovery · Owner state · Schedule · Pregame prices · Board |
| 2/5 | Build exact and provider-observed fixture ledgers | 5 | Cutoff books · Original issues · Fixture ledgers · All listed strikes · Provider snapshots |
| 3/5 | Reprice saved forecasts and validate sides | 4 | Declarations · Exact prices and grades · Checkpoints · Provider prices and grades |
| 4/5 | Validate saved research and cross-project strategies | 11 | Donor catalog · Registered challengers · Saved model and feature review · Pairs and family votes · Neighboring strikes · Team scoring policies · FBS score policies · Archived ensemble and weekly settings · Earlier-season selections · New receiving studies · Scorecards and picks |
| 5/5 | Archive, publish and verify the return | 4 | Source archive · Return files · Durable manifest · GitHub publication |

The live counter includes the stage, step and activity. For example, activity `1.1.1` showed **118/157 files verified**, **39 left**, **118 new / 0 reused** and a two-second estimate during clean-start qualification. Finishing the step printed **1/30 overall**, **29 left** and **Recovery** as the next step. Each run also saves a machine-readable progress journal.

## Qualification

| Verification | Return files | Progress | Elapsed |
|---|---:|---|---:|
| Clean start, all 340 finals | 270/270 | 5/5 stages, 30/30 steps | 3m 15s |
| Restart from saved work, all 340 finals | 270/270 | 5/5 stages, 30/30 steps | 1m 18s |
| Resume after a deliberate fixture-checkpoint interruption | 270/270 | 5/5 stages, 30/30 steps | 1m 49s |
| JSON restart compatibility | 270/270 | 5/5 stages, 30/30 steps | 59s |

The certificate records 250 verified executable members and 566 distinct verified return parts across the four cases. The completed runs verified their final progress journals from S3. The console shows the stage and substage, overall steps completed and remaining, and counts for the current activity. The owner finishes after it saves and publishes the available work.

The separate AWS installation test `sports-edge-lab-nba-v15-d991-launch-r2` completed at 05:12:28 UTC. It restored the executable and launcher from an empty directory, verified both SHA-256 values, repaired a deliberately damaged launcher, and ran the guarded `--help` entry point with exit code zero. The production run starts when you run the command above.

The interrupted December 8 invocation had published its 04:18 UTC board before the error. It also left verified stage outputs for 340 official finals. This release preserves those prior results, reprices saved inputs first and grades models against the shorter-payout side on the same contracts. The 340 winners included two without an exact two-sided cutoff price. The comparable base-model result is 221/338 against Kalshi’s 225/338. All 340 settled winners remain in the season ledger.

| Artifact | SHA-256 |
|---|---|
| Executable, 261,460,708 bytes | `d991129eabe0773913664da1fc5ed749c3ff8344fdbbe74a5d490f94d81ef032` |
| Launcher, 447 bytes | `c432bc0fd229dbb052af32e765336c62c3756c2b6d02748c22045b8603180aad` |
| Release qualification certificate | `5a4b77c5fd624d6fd5bbfdefcfc0381a5266f593db7a97f281a99f3c6807de85` |
| Recovery installer, 2,047 bytes | `53aa4673fdbfcbaf1c9d62bc074339608306be89299fd4c880ef94a908c6df08` |
| Clean installation and guarded entry-point receipt, 4,305 bytes | `095f956246affe3cf23c9c4531242dad0116fb867a84d680a3522317b711f3d6` |
| Verified production predecessor | `3b077227c4c372bc48f8c025add7d7a10e6019fea53e2d56460b97c2eb2930ab` |

[Recovery installer](restore-d991129eabe0.py) · [Versioned launcher](RUN_NBA_V15_d991129eabe0.sh) · [All 340 fixtures, missing quotes and matched validation](validation-0417/README.md) · [December 7–14 picks with quote and issue times](pregame-history/0426z-odds-api/README.md)
