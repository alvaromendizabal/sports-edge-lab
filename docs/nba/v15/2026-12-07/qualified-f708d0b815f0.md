# Qualified NBA V15 owner release

Release `f708d0b815f0` is installed in the NBA SageMaker Space. The owner launches the next production run. The launcher checks the executable before starting it.

```bash
cd /home/sagemaker-user/sports-edge-lab-work/nba/tools/v15 && \
printf '%s  %s\n' 38c8d7b51111d3913d6a2aa191cb9bb7fb6a442c16a90cc9899c52be45fea9dd RUN_NBA_V15_f708d0b815f0.sh | sha256sum --check --strict - && \
./RUN_NBA_V15_f708d0b815f0.sh
```

| Item | SHA-256 |
|---|---|
| Executable | `f708d0b815f0a9e49c97a5c239967077285df457f8ad3db70c1705748b1c13c7` |
| Qualification certificate | `f4137597e88933bd93553b3e54a39b91ec0ae93d8054a08a60725f588f7b7827` |
| Previous verified production return | `8910c35e3d9e6b56c00d06e9d104ebc4093a7d644f0dfce3615c3df07b738c04` |

| On-Space qualification | Finals | Completed steps | Verified return files | Seconds |
|---|---:|---:|---:|---:|
| Cold start | 336 | 29/29 | 250/250 | 172 |
| Warm restart | 336 | 29/29 | 250/250 | 75 |
| Resume after interruption | 7 | 29/29 | 250/250 | 103 |

The corrected model-family comparison reads the settlement ledger sealed in stage 2. The terminal names each stage, step and activity, shows work completed and remaining, and gives the timings of the corresponding steps from the previous full run. The eight-day summary counts current, last-known, frozen, forecast-only and missing selections by date and market.

The closing official scoreboard at 6:25:50 p.m. Pacific on December 7 contained 336 finals and four live games. The historical provider replay reused 758 verified responses across 211 cutoff times. An independent payout calculation reproduced both selected lines for all 336 finals separately in the exact and provider populations. The release reviewed 86 donor records. Its held model-family study and supplemental NFL receiving study reused archived predictions throughout.

The retained FBS routing cache identifies the original manifest that produced it. Qualification verified all five scientific files against the current comparison and recorded both source manifests.

[Published picks](pregame-history/0215z-odds-api/README.md) · [All 135 fixture-market slots](pregame-history/0215z-odds-api/full-eight-day-slate.csv) · [Native exact T−15 scorecards](expanded-studies/README.md) · [Provider validation and missing inputs](provider-validation/README.md) · [Earlier-season model families](provider-validation/odds-family-historical.md) · [Latest NFL procedure tested on NBA games](provider-validation/registry-86-nba-review.md)
