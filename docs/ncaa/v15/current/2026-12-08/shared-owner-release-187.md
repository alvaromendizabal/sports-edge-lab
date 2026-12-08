# Shared NCAA basketball owner release · December 8, 2026

The release completed all seven SageMaker qualification runs at 9:56:15 AM Pacific. The two divisions produced twelve recorded returns. At 9:56:56 AM Pacific, the shared execution environment and encrypted object store agreed on the release and guarded launcher. The next production run remains with the owner.

| Verification | Result |
| --- | --- |
| Executable SHA-256 | `0909e625cdb80b1ae340820b18d05e283b2a5834ca0e91b88fe345d69182211c` |
| Executable size | 9,293,403 bytes |
| Launcher SHA-256 | `8d57781b6c20b7e4472f22116f502393cdcf1587b6b3371bbfbff773d1701ba0` |
| Canonical qualification receipt SHA-256 | `ab1b523230a4dae0275fe4adc6cdf223a4be1de937e87230b78adaaa06a1acfd` |
| Package integrity | 273 checked members, 34 passing tests |
| Readiness | Empty-directory verification, launcher readiness, authenticated object-store receipt and shared pointer readback passed |
| Production-checkpoint replay | Men 2,152/2,152 provider tasks and women 859/859 |

### Recorded qualification cases

| Case | Division returns |
| --- | ---: |
| Combined cold start | 2 |
| Combined warm start | 2 |
| Interrupted run | 2 |
| Combined resume | 2 |
| Men only | 1 |
| Women only | 1 |
| Combined production-checkpoint replay | 2 |

The interrupted case returned a resumable checkpoint for each division. Both final replay queues completed with zero failed and zero remaining tasks. The women’s replay included the newly completed Bucknell game.

### Progress in the main run

Each division reports eight numbered stages. The shared display shows completed division stages out of sixteen, returns out of two, the current substage and the actual number of items processed out of its total. It also shows how many remain, were newly acquired, came from cache, failed or were deferred. The owner retains a detailed log while the terminal shows a readable progress summary.

| Stage | Task |
| ---: | --- |
| 1 | Check release and shared limits |
| 2 | Restore verified returns and source caches |
| 3 | Recover signed forecasts and policies |
| 4 | Refresh fixtures and original score issues |
| 5 | Refresh pregame prices and recover historical menus |
| 6 | Reprice saved forecasts and validate challengers |
| 7 | Save decisions, coverage and boards |
| 8 | Verify durable returns and delivery |

The full-season source audit checked 196 dated NCAA scoreboards for each division. It found 6,089 current men’s fixtures and 5,788 current women’s fixtures. The women's archive also retains one withdrawn fixture. The December 8 fixture-by-population validation census began with 9,739 matched rows and 22,085 specific missing inputs. The final checkpoint replay recovered one more earlier-provider winner, for 9,740 matched and 22,084 missing across 3,978 finals. Men and women retain independent policies, returns and scorecards. [Season directory and all source pages](season-directory/README.md) · [Final replay membership and exclusions](paired-validation-0956/README.md) · [Frozen comparison membership](paired-validation-0938/README.md) · [New challenger results](../../research/2026-12-08-prior-stack-187/README.md)

The preceding qualified build completed the user-launched 9:30 a.m. production run, with 2,152/2,152 provider tasks for men and 858/858 for women. The production run and the new release qualification have their own original clocks. [Earlier release](shared-owner-release-0925.md) · [Men’s signed 9:30 return](../../owner-runs/ncaam/20261208T173042102030Z/publication.json) · [Women’s signed 9:30 return](../../owner-runs/ncaaw/20261208T173009983796Z/publication.json) · [9:38 a.m. published picks](quotes-0938/README.md)
