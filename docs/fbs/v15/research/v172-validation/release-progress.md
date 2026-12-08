# Qualified FBS V172 launcher and progress

The SHA-256 guarded launcher was installed on the FBS SageMaker Space and read back from the private S3 release. Qualification ran against the actual V171 production source. It exercised a controlled interruption, an empty-cache restoration and a competing-launch lock. The resumed execution exited successfully, with 28/28 substages, 223/223 private and 184/184 public files rehashed and 193 rolling publication members read back. A private Git remote exercised the launcher's complete publication path. The dated picks and validation evidence have been published to the live repository.

| Artifact | SHA-256 |
|---|---|
| Launcher | `ed60e9739bbcac47c1d14200d6191a04d60bcb7da5aa312ec0d502454d30d4e4` |
| Executable | `afb53bb3127ae2ff2fea4d6bc87e0d0e57d25c2e8f0cab3a1d693d7b6ca1b166` |
| Qualified archive | `f3f5a6f7ce5d19bea874576a4658768c34b170b9e567eb384e93c436df107ffb` |
| Qualification receipt | `08610f52d7621e4f694c192df7534485fbd26da64667dfa9a45893a216ec61a3` |

The terminal displays each stage, substage, overall position, completed/total items, remaining items and new/reused counts. Long operations also report worker activity and elapsed time. Qualification counts below provide one real example. Live request counts and the number of returned files can change as evidence is added.

| Overall | Stage | Substage | Completed / total | New | Reused |
|---:|---:|---|---:|---:|---:|
| 1/28 | 1/6 | Startup | 1/1 startup | 1 | 0 |
| 2/28 | 1/6 | Verify the active owner paths, completed V171 return and execution receipts | 3/3 owner checks | 0 | 3 |
| 3/28 | 1/6 | Authenticate logical file hashes for all recovered rows, models and V156–V158 science | 223/223 return files | 0 | 223 |
| 4/28 | 2/6 | Refresh official FBS/FCS and postseason schedules and reconcile completed games | 2/2 calendar checks | 1 | 1 |
| 5/28 | 2/6 | Recover previously issued score distributions and freeze newly named games | 1/1 frozen score laws | 0 | 1 |
| 6/28 | 2/6 | Refresh featured and alternate Kalshi lines from the subscribed feed | 43/43 provider requests | 43 | 0 |
| 7/28 | 2/6 | Verify every fixture-market record and retain original quote and issue clocks | 144/144 current fixture markets | 144 | 0 |
| 8/28 | 2/6 | Commit the complete current board to immutable owner storage | 1/1 dated boards | 1 | 0 |
| 9/28 | 3/6 | Resolve the subscribed Kalshi featured prices for each completed cutoff | 355/355 historical snapshots | 0 | 355 |
| 10/28 | 3/6 | Complete the subscribed alternate-line menu for every finished fixture | 901/901 fixture alternate menus | 0 | 901 |
| 11/28 | 4/6 | Read back saved repricing for every completed football fixture | 901/901 observed-price comparisons | 0 | 901 |
| 12/28 | 4/6 | Validate registered football panels, spreads, ensembles and cross-sport transfers | 4/4 cross-sport validation | 0 | 4 |
| 13/28 | 4/6 | Reconcile the preserved exact proof and the expanded provider population | 1/1 exact target audits | 0 | 1 |
| 14/28 | 4/6 | Verify exact native rivals and earlier subscribed rows | 1,802/1,802 historical evidence audits | 0 | 1,802 |
| 15/28 | 4/6 | Validate prior-season football features and registered cross-sport choices | 294/294 registered FBS challengers | 0 | 294 |
| 16/28 | 4/6 | Bound paired model and Kalshi grades across the outstanding exact-time fixture markets | 1/1 exact grade bounds | 1 | 0 |
| 17/28 | 4/6 | Restore signed decision grades from the identical validated population | 3,182,393/3,182,393 registered transfer decisions | 0 | 3,182,393 |
| 18/28 | 4/6 | Restore matched rankings and archived votes for identical signed contracts | 26/26 family leader comparisons | 0 | 26 |
| 19/28 | 4/6 | Audit each completed game and rank subscription-only held comparisons | 2,703/2,703 subscription fixture markets | 0 | 2,703 |
| 20/28 | 4/6 | Read back supplemental winner source searches and whole-season outcome proofs | 3/3 supplemental source and outcome proofs | 0 | 3 |
| 21/28 | 5/6 | Build fixture, gap, source, model and Kalshi tables and both forward views | 1/1 reports | 1 | 0 |
| 22/28 | 5/6 | Archive content-addressed private return parts | 1/1 return parts | 1 | 0 |
| 23/28 | 5/6 | Reconstruct and verify private files from durable parts | 223/223 private files | 0 | 223 |
| 24/28 | 5/6 | Verify every published board file against the durable bundle | 184/184 public files | 0 | 184 |
| 25/28 | 6/6 | Read back content-addressed owner and public pointers | 2/2 durable pointers | 0 | 2 |
| 26/28 | 6/6 | Authenticate each public board file for the GitHub edition | 184/184 GitHub members | 0 | 184 |
| 27/28 | 6/6 | Build, publish and verify the GitHub edition and rolling views | 1/1 GitHub publication | 1 | 0 |
| 28/28 | 6/6 | Read back the publication disposition and completion receipt | 2/2 execution receipts | 2 | 0 |

## Recovery lineage

V156’s production manifest and its 47 logical files were reconstructed and rehashed. The December 6 V157 owner attempt stopped on an absent auxiliary task file. Its original failure, progress and completed-stage receipts were archived individually. The V158 qualification and later completed V158 production return each reconstructed 70 logical files. The authenticated V158 qualification receipt records all 2,681 auxiliary slots restored and zero missing journal bodies.

| Source | SHA-256 |
|---|---|
| V156 production manifest | `a0205bfb1fe828b0cef0630239fc9921ae5cfe2fd6f35004db2cea3e81c131c2` |
| V158 qualification manifest | `443984bf1b169ad93cf9ed31afb4189233e3ccb1e66de7fc4985282be3e4344f` |
| V158 production manifest | `218636ae8809de2332608822968410f18996c53cab159ad70f426069d03e5deb` |
| V157 original failure receipt | `fe28f5aaacf723b8207ebe97cbf74c136dc41cb980f7f241812d942c045df36e` |
| V171 production manifest used for V172 | `80136227c5735c46492afb60a61249c637faa897494f272b4849ab1d4f54cf69` |

[Historical owner recovery record](../../../v14/owner-status.md) · [V172 accuracy and coverage](README.md)

## Qualification with the completed winner search

The same guarded executable then restored 54,636 subscription lookup receipts and verified their 27 fixture summaries. It finished all 28 substages in 34 seconds with zero failed, blocked or deferred tasks. The final return contained 227 verified private files and the board contained 186 verified public files. The supplemental acceptance receipt has SHA-256 `d8441abb316412cc9f00cb0569ae20d46a4f78277300a508dac69795038405e6`. The qualified return manifest has SHA-256 `a36be07f6ed4719d9edc58c3cd816560afd321714e03554836f94d367dd180ec`.
