# Shared NCAA owner and full-season comparisons

The shared owner passed all seven live qualification cases and recorded 12 division returns by 11:07:04 AM Pacific on December 8. At 11:09:08 AM Pacific, the shared launch pointers, authenticated release bytes and guarded launcher passed readback. The production run is reserved for the owner.

| Verification | Result |
| --- | --- |
| Executable SHA-256 | `645980c74c702fc50ef71be869bf92079c6a1a7f9ee958cf66430db82aaba8d7` |
| Executable size | 16,680,506 bytes |
| Launcher SHA-256 | `0b7e46d0be8aa57751eaa7d0c300c62715984de6e72e75bc7e1046104f932476` |
| Qualification receipt SHA-256 | `ffbda83fe5fdb9b2c3e8d9b042a6b794a32310fd95ca6fd10ff85e114542bd50` |
| Verified contents | 318 package members and 43 passing tests |
| Final checkpoint replay | Men 2,152/2,152, women 860/860 provider tasks completed |
| Readiness | Clean-directory verification, receipt guard, saved scorecard and shared launch pointers passed |

### Qualification and saved progress

| Case | Men’s and women’s returns |
| --- | ---: |
| Combined cold start | 2 |
| Combined warm start | 2 |
| Interrupt and checkpoint | 2 |
| Combined resume | 2 |
| Men only | 1 |
| Women only | 1 |
| Combined production-checkpoint replay | 2 |

The combined dashboard counts completed stages out of 16 and division returns out of two. The current substage reports processed and total items, the number remaining, cache reuse, new acquisitions and source errors.

| Stage in each division | Work |
| ---: | --- |
| 1 | Verify release and shared limits |
| 2 | Restore signed returns and cached sources |
| 3 | Recover forecasts and registered policies |
| 4 | Refresh official schedules and original issues |
| 5 | Refresh pregame quotes and historical menus |
| 6 | Reprice forecasts and compare challengers |
| 7 | Save the boards, model decisions and coverage |
| 8 | Verify durable returns and delivery |

Both final replay queues closed with zero failures and zero remaining jobs. The guarded shared launcher supports `--check-ready` and `--scorecard`. The executable supports offline `--game TEAM_OR_GAME_ID` and `--export-results NEW_ZIP`. Each completed-game record identifies the market, price clock, model and control or the missing input. The published pregame edition preserves all 239 priced decisions and their issue clocks. [All six independent market comparisons](../../research/2026-12-08-all-final-games/README.md) · [Latest 11:10 pregame boards](quotes-1110/README.md) · [10:39 boards frozen in this executable](quotes-1039/README.md) · [Full fixture and native-game directories](season-directory/README.md) · [Original pregame results on December 8](quotes-1039/dec08-original-market-grades.md) · [Preceding release](shared-owner-release-190.md)

[Machine-readable verification, case-return IDs and archive digests](shared-owner-season-comparisons-verification.json)
