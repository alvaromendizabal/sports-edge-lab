# FBS V185 — qualified owner release

The executable and launcher are installed at `/home/sagemaker-user/FBS_V185.pyz` and `/home/sagemaker-user/FBS_V185_LAUNCH.sh`. The executable has also been downloaded back from its private SHA-addressed S3 object and verified byte-for-byte.

## Launch

```bash
( set -e; printf '%s  %s\n' 'cb18981988c930963de80f8301f3d7ac1b35fc493d526d8528459b74c1a0c9b9' "$HOME/FBS_V185_LAUNCH.sh" | sha256sum -c -; bash "$HOME/FBS_V185_LAUNCH.sh" --cores auto --max-workers 42 --max-compute-cost-usd 200 )
```

Executable SHA-256: `ac16231b4da287878cd7c9c19c0ceb5ea4eea3d09dd3c7848c875e0e1a924553`

Launcher SHA-256: `cb18981988c930963de80f8301f3d7ac1b35fc493d526d8528459b74c1a0c9b9`

Pinned runtime SHA-256: `cd43cdbc52d7b28d008c4a7c10a93116eee7be297315118ddaf243b97ce1949f`

## Native qualification

[Full native qualification certificate](native-qualified.json) · [Installed-byte receipt](installation.json) · [Release summary](release.json)

The cold checkpoint stopped with the expected code 75; the fresh-workdir resume completed with code 0. Both reproduced the saved study identities; all 9 prior study groups were restored. Production markers remained unchanged. Final qualification took about148 seconds with4 workers and a bounded $2 allowance. No main owner execution was started.

The exact-T15 source and V156–V158 recovery evidence remain preserved. New receiving tests replay54 fixed settings and4 earlier-week elections, with1,062 scorecards and7 deterministic output hashes. Every newly added early ballot is bound to those probabilities. The older-observed extension independently replays12 native bid/ask observations and preserves the original 878 near decisions, yielding 695/890 versus 692/890.

## Runtime behavior

The owner resolves the newest verified production checkpoint dynamically; reprices saved forecasts first; refreshes subscribed Kalshi winner, spread, total and alternate menus; verifies the official calendar; publishes available issues and validation; saves completion and exits. It does not wait for a future game, market or settlement. Heartbeats occur every 12 seconds and include stage/substage indices, completed/total/remaining, reuse, workers, CPU, memory, I/O and S3 observations. Stop and budget signals escape recoverable-source handlers.

The broad and five-cutoff validations are explicitly tied to the frozen 901-game cohort. A future changed canonical manifest or census cannot silently inherit the old exact panel as an all-current result.
