# Launch the qualified V173 FBS owner

Run this in the terminal on your FBS SageMaker Space. It retrieves the exact tested launcher, checks its SHA-256 and starts the owner. The launcher verifies the runtime and its saved executable dependencies. The user launches production.

```bash
cd /home/sagemaker-user && aws s3 cp s3://sagemaker-sports-edge-lab-560403859723-us-west-2/tracks/ncaaf/derived/fbs_v173/executable/sha256/8cc18c537611d94ea5d75da5c1d1e052002390ec2808e5107f16983379295373/FBS_V173_LAUNCH_adf8fdb196c1.sh ./FBS_V173_LAUNCH_adf8fdb196c1.sh --region us-west-2 --only-show-errors && echo "8cc18c537611d94ea5d75da5c1d1e052002390ec2808e5107f16983379295373  FBS_V173_LAUNCH_adf8fdb196c1.sh" | sha256sum --check --strict - && bash ./FBS_V173_LAUNCH_adf8fdb196c1.sh
```

| File | SHA-256 |
|---|---|
| Launcher | `8cc18c537611d94ea5d75da5c1d1e052002390ec2808e5107f16983379295373` |
| Executable | `adf8fdb196c10002085b371d4a9ffe33972e1f999f129e18ee51f6d827effe8d` |
| Qualified archive | `87dbbb3f0219375afbfc6772acf5599ad039c37227fb187ea59ba19d0cd279c5` |
| Qualification receipt | `2ae4198e959ab9877389729cc9e39e0cc272fabda4352ba3128762a988325db6` |

The cold test stopped at a durable checkpoint. An empty-cache run on the FBS Space restored the checkpoint and reached publication. The guard, executable, package and qualification receipt were read back from private storage. The production return at qualification was V172, SHA-256 `745abef5faaed1351ce84a027739b49c1e7d7862f987fa5cbc4d954ee0e6f82e`.

## Console progress from the qualified release

The terminal prints the stage and substage, counts completed and remaining, and separates work computed this time from verified cached work. The counts below come from qualification. They change on production when new games, quotes or settlements arrive.

| Overall | Stage | Substage | Completed / total | New | Reused |
|---:|---:|---|---:|---:|---:|
| 1/33 | 1/6 | Startup | 1/1 startup | 1 | 0 |
| 2/33 | 1/6 | Verify the active owner paths, completed V172 return and execution receipts | 3/3 owner checks | 0 | 3 |
| 3/33 | 1/6 | Authenticate logical file hashes for all recovered rows, models and V156–V158 science | 254/254 return files | 0 | 254 |
| 4/33 | 2/6 | Refresh official FBS/FCS and postseason schedules and reconcile completed games | 2/2 calendar checks | 1 | 1 |
| 5/33 | 2/6 | Recover previously issued score distributions and freeze newly named games | 1/1 frozen score laws | 0 | 1 |
| 6/33 | 2/6 | Refresh featured and alternate Kalshi lines from the subscribed feed | 44/44 provider requests | 44 | 0 |
| 7/33 | 2/6 | Verify every fixture-market record and retain original quote and issue clocks | 144/144 current fixture markets | 144 | 0 |
| 8/33 | 2/6 | Commit the complete current board to immutable owner storage | 1/1 dated boards | 1 | 0 |
| 9/33 | 3/6 | Resolve the subscribed Kalshi featured prices for each completed cutoff | 355/355 historical snapshots | 0 | 355 |
| 10/33 | 3/6 | Complete the subscribed alternate-line menu for every finished fixture | 901/901 fixture alternate menus | 0 | 901 |
| 11/33 | 4/6 | Read back saved repricing for every completed football fixture | 901/901 observed-price comparisons | 0 | 901 |
| 12/33 | 4/6 | Validate registered football panels, spreads, ensembles and cross-sport transfers | 4/4 cross-sport validation | 0 | 4 |
| 13/33 | 4/6 | Reconcile the preserved exact proof and the expanded provider population | 1/1 exact target audits | 0 | 1 |
| 14/33 | 4/6 | Verify exact native rivals and earlier subscribed rows | 1,802/1,802 historical evidence audits | 0 | 1,802 |
| 15/33 | 4/6 | Validate prior-season football features and registered cross-sport choices | 294/294 registered FBS challengers | 0 | 294 |
| 16/33 | 4/6 | Bound paired model and Kalshi grades across the outstanding exact-time fixture markets | 1/1 exact grade bounds | 1 | 0 |
| 17/33 | 4/6 | Restore signed decision grades from the identical validated population | 3,292,885/3,292,885 registered transfer decisions | 0 | 3,292,885 |
| 18/33 | 4/6 | Restore matched rankings and archived votes for identical signed contracts | 27/27 family leader comparisons | 0 | 27 |
| 19/33 | 4/6 | Audit each completed game and rank subscription-only held comparisons | 2,703/2,703 subscription fixture markets | 0 | 2,703 |
| 20/33 | 4/6 | Read back supplemental winner source searches and whole-season outcome proofs | 6/6 supplemental source and outcome proofs | 0 | 6 |
| 21/33 | 4/6 | Reconcile both native winner representations at the official T−15 for every completed fixture | 901/901 exact winner fixture controls | 0 | 901 |
| 22/33 | 4/6 | Restore registered NFL grades on identical frozen inputs | 25,570/25,570 NFL transfer scorecards | 0 | 25,570 |
| 23/33 | 4/6 | Verify the registered NFL study and extended historical subscription search against signed inputs | 17/17 receiving and coverage evidence | 0 | 17 |
| 24/33 | 4/6 | Read the registered broader winner-control study and its signed decisions | 4/4 expanded winner research | 0 | 4 |
| 25/33 | 4/6 | Read the registered NCAA menu and team-repeat methods with correctly scoped FBS scorecards | 8/8 registered NCAA research | 0 | 8 |
| 26/33 | 5/6 | Build fixture, gap, source, model and Kalshi tables and both forward views | 1/1 reports | 1 | 0 |
| 27/33 | 5/6 | Archive content-addressed private return parts | 1/1 return parts | 1 | 0 |
| 28/33 | 5/6 | Reconstruct and verify private files from durable parts | 261/261 private files | 0 | 261 |
| 29/33 | 5/6 | Verify every published board file against the durable bundle | 211/211 public files | 0 | 211 |
| 30/33 | 6/6 | Read back content-addressed owner and public pointers | 2/2 durable pointers | 0 | 2 |
| 31/33 | 6/6 | Authenticate each public board file for the GitHub edition | 211/211 GitHub members | 0 | 211 |
| 32/33 | 6/6 | Build, publish and verify the GitHub edition and rolling views | 1/1 GitHub publication | 1 | 0 |
| 33/33 | 6/6 | Read back the publication disposition and completion receipt | 2/2 execution receipts | 2 | 0 |

[Validation, model and market scorecards, every fixture and each missing price](../v173-validation/README.md) · [Dated picks](../../forward/week.md)
