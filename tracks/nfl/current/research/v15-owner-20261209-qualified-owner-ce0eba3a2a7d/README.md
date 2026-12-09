# NFL owner delivery · qualified replacement ce0eba3a2a7d

The owner delivery contains the execution code, standalone executable, complete verified production results, current picks, and new covariance study. The replacement is qualified for the next invocation; **the owner launches the main run**.

## Completed production and the replacement package

| Record | Identity | Verified progress |
|---|---|---|
| Latest completed production | `20261209T205615Z-a27dbba309`, executable `84c1feec77d5` | 7/7 stages; 65/65 substages; 29,420/29,420 scientific tasks |
| Replacement qualification | `ce0eba3a2a7d`, series `4c67e5f7b228462481094cdc989e80d5` | Cold and warm: 7/7 stages; 66/66 substages; zero execution failures |
| Startup and fault behavior | Exact replacement bytes | Eight startup checks; 12-second heartbeat; 14/14 native fault checks |

The completed production return contains **106,959 independently authenticated members**. Its manifest SHA-256 is `bf0869dcce746ec7cbf934d0f5d9b48d46b97970abf242e3afa7beb9952c45b8`. This production completed all available registered work with zero new base-estimator fits. Historical source and competing-menu evidence gaps remain separately recorded; they do not represent failed scientific execution.

The replacement adds the registered covariance study and startup progress/failure reporting. Slow startup now reports the active step and elapsed time every 12 seconds. Failures and interrupts retain their original error and transcript, including failures before a normal invocation folder exists. The full stage plan contains 66 substages; the older completed run retains its original 65.

## Exact native qualification

Qualification/readback verified at **2026-12-09T22:57:52.999162+00:00**. The earlier `87664e754275` build remained unqualified: a driver request for 30 minutes did not override its embedded 12-minute cap, and its second attempt stopped at 57/66 substages. The corrected CE0 build changes only that embedded qualification limit to **30 minutes**, with **$2 per phase** retained; its driver and application now agree. All 437 other payload members match the prior build. Its separate cold and warm phases were qualified on these exact bytes. No owner main was launched. The completed cold return was authenticated before the separate warm phase was accepted.

Each phase verified all 69,790 member sizes and hashes. Cold run `20261209T222910Z-85548844a6` has manifest `60fc0f776d1bde997a378b3db4323aa79866c72f9fed01b549580991eba0b02c`; warm run `20261209T224533Z-c00b0c039c` has manifest `b37041bc8e48217d9d7a6a44c9c8184c92de6852cab5c4a22d13785f4ad424c1`. Both passed all 66 substages with zero scientific task failures. The 13 covariance artifacts exactly match the independently reconstructed study; warm reuse was verified. One-day, five-day and original primary issue hashes match between phases and their authenticated sources. The canonical executable was downloaded and byte-verified, and the production pointer remained unchanged.

The original build manifest retains its historical pending-qualification state. The final qualification receipt establishes the later completed status; build and qualification clocks are intentionally separate.

[Native qualification](qualification.json) · [Independent verification](qualification-readback.json) · [Installed delivery](delivery.json)

## Executable, source, results and full bundle

The executable is **98,296,541 bytes**, SHA-256 **`ce0eba3a2a7d79fd55991f949116d0e8876711fda0cbaf9ed80e02ff460d3341`**. Its 439-member package contains 184 Python modules. Independent local review compiled the modules and byte-matched the execution source; native qualification is established separately above.

The complete validation-results archive is **278,739,029 bytes**, SHA-256 **`1a2105c8b028145f19a800d93e87ca03e2fd231f0dc97694616525f569c11200`**. Its 43 outer files include the complete 106,959-member verified production return, the registered new comparison and current issue evidence. It is the complete results delivery, rather than only the public score summary.

| Installed file | Bytes | SHA-256 |
|---|---:|---|
| NFL_V15_FULL_OWNER_ce0eba3a2a7d.pyz | 98,296,541 | `ce0eba3a2a7d79fd55991f949116d0e8876711fda0cbaf9ed80e02ff460d3341` |
| NFL_V15_ce0eba3a2a7d_Source.zip | 734,248 | `6f3697aeffc43f4fbd2b4f1af983ed91076546c05b445caae928a7181115b9a6` |
| RUN_NFL_OWNER.sh | 6,000 | `5f07d08d6d4e25746a8d086f9569461c5be815e56f682c18f46acfbd4b69e7f6` |
| prepare_runnable_source.py | 2,627 | `20c95a8f0b22abc221154a70056437ff64b05835c2a9c14c43d3a21ee1332e13` |
| qualify_nfl_ce0eba3a2a7d.py | 12,668 | `65b93a8bdd3a99c8b383e9408b73bde474f29a473b0a93cc745bf2c46ba8e522` |
| run_from_source.py | 2,239 | `c99d958a194f31807687ff9a16873c93c812416d14b689e66f60622150f8b9c7` |
| run_nfl_ce0eba3a2a7d.py | 24,996 | `80219e57b2fcc35629ede2b7474e4894d744e28eda883aa9b11415bd44a58b4c` |
| NFL_V15_ce0eba3a2a7d_Validation_Results.zip | 278,739,029 | `1a2105c8b028145f19a800d93e87ca03e2fd231f0dc97694616525f569c11200` |
| NFL_V15_ce0eba3a2a7d_OwnerBundle.zip | 378,071,226 | `baf79e9b64ee9f326ea23aa8abc282ea8bad5fe02843debb1f21ef4fe75414c8` |

All **64 delivery files plus the manifest** were verified in the owner Space at **2026-12-09T23:05:11.266447+00:00**. The **378,071,226-byte owner bundle** has SHA-256 **`baf79e9b64ee9f326ea23aa8abc282ea8bad5fe02843debb1f21ef4fe75414c8`** and contains 65 members, including its delivery manifest. The installed files and complete bundle retain their independently checked sizes and hashes.

[Final Space installation](space-installation.json) · [All delivery metadata](delivery.json)

The executable, source, complete results and owner bundle are installed in the owner Space. This public report contains delivery metadata and derived validation only. The dashboard lists their filenames, sizes and hashes and provides the checksum-guarded command.

```bash
(
  set -e
  cd "$HOME/NFL_V15_DELIVERY_20261209_ce0eba3a2a7d"
  printf '%s\n' \
    'ce0eba3a2a7d79fd55991f949116d0e8876711fda0cbaf9ed80e02ff460d3341  NFL_V15_FULL_OWNER_ce0eba3a2a7d.pyz' \
    '5f07d08d6d4e25746a8d086f9569461c5be815e56f682c18f46acfbd4b69e7f6  RUN_NFL_OWNER.sh' \
    | sha256sum -c -
  bash ./RUN_NFL_OWNER.sh
)
```

The owner launcher reprices saved forecasts first, resumes verified work, completes available registered tasks, writes progress and return receipts, and exits. It does not wait for future games, markets or settlement. A verification-only invocation does not launch main; the command above is the explicit owner launch.

## Current picks and original clocks

The final current-only capture covers all **15 fixtures** from **December 9–16, 2026 Pacific**, with **45 winner/spread/total selections**. **42** use **2026-12-09 22:56:33 UTC** quotes and original **2026-12-09 22:57:02.385718 UTC** issue clocks. **3** selections retain their original earlier quote and issue clocks. The previously published 21:53:01 UTC quote / 21:54:51.711482 UTC issue edition is preserved in the issue archive. The first-issued one-day and five-day previews remain unchanged. The completed production time, current quote capture, forecast/issue times and qualification time are separate evidence clocks.

[Current selections](../../upcoming-game-cards/current-issued-picks.csv) · [Capture receipt](../../upcoming-game-cards/current-quote-refresh.json) · [All weeks](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/weekly-matchups.html)

## Validation populations and remaining goals

| Population | Winner: correct/graded | Spread: correct/graded | Total: correct/graded |
|---|---:|---:|---:|
| Observed at or before T−15 | 139/192 | 116/193 | 122/193 |
| Exact T−15 | 138/191 | 115/192 | 122/192 |
| Certified exact T−15 | 138/191 | 108/178 | 111/175 |
| Exact-T−15 shorter-payout control | 129/191 | 99/192 | 101/192 |

All 193 completed games retain paired observations at or before T−15. The exact price population contains 192 games; Dallas–Seattle's eligible observation precedes the target by 4 minutes 24 seconds. The Giants–Washington tie removes one binary winner grade. Certified populations additionally require sufficient evidence that the selected native pair maximized the lower payout across its competing menu. Certification concerns contract selection, not proven predictive skill.

Every policy/control comparison uses the same games, contracts, quotes and settlements. Weekly policies freeze using earlier settled games. Season-selected leaders remain retrospective and selection-exposed; independently settled forward grades remain **zero**. The exact spread and total leaders need **20** and **13** additional correct calls to reach 70% on these panels. The new covariance comparison tested 24 settings and one weekly election across 42 populations and improved no existing leader or top-five slot.

[All deadlines and top five](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/all-deadlines.html) · [All-game ledger](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/season-review.html) · [Covariance study and independent review](../v15-owner-20261209-covariance/README.md) · [Completed production proof](../v15-owner-20261209-return-closure/README.md)

## Three-market comparison on identical games

Restricting all three markets to the common **191 exact-T−15 games** gives the following validation-only comparison. Each market still uses its own selected native contract and a shorter-payout control on that same contract. The headline panels retain their full market-specific denominators of 191/192/192.

| Market | Reviewed policy | Same-contract control |
|---|---:|---:|
| Winner | 138/191 | 129/191 |
| Spread | 114/191 | 98/191 |
| Total | 121/191 | 101/191 |

[Matched 191-game identities and proof](matched-191-validation.json)
