# FBS native target evidence, December 6, 2026 Pacific

The verified V159 owner return contains 901 completed 2026-season fixtures and 48 upcoming or participant-pending fixtures. The completed games have 901 established winner markets, 621 certified spreads and 558 certified totals. The observed-pair cohorts contain 897 spreads and 892 totals. Every certificate uses the V15 T−15 maximin selector without a payout floor or cap. The additional source checks below added no graded 2026 outcomes.

| Historical qualification | Native winner | Spread | Total |
| --- | ---: | ---: | ---: |
| 2024 newly documented absence before initial sports listing | 633 | Already documented for 633 | 633 |
| 2025 newly proven no open fixture contract in the registered full-game series | — | 126 | 125 |
| 2025 total proven no pair after qualification, including pre-existing certificates | — | 127 | 126 |

The 2024 football season ended with the national final on January 20, 2025 Pacific. The federal court record dates Kalshi’s first sports-event self-certification to January 22, 2025. Of 919 fixtures, 633 have a verified schedule available at the decision time. The other 286 retain their missing-clock status. Native 2024 cross-season validation accuracy remains unavailable. [Court opinion, printed page 18](https://cdn.ca9.uscourts.gov/datastore/opinions/2026/09/16/25-7504.pdf) · [Initial CFTC filing](https://www.cftc.gov/sites/default/files/filings/ptc/25/01/ptc01222514045.pdf)

## How the 2025 absence certificates were obtained

For each registered full-game spread and total series, 12 cursor-linked Kalshi event pages cover old and current events. Every page, 2,346 spread events and 2,349 total events passed source and hash validation. A verified binding to another fixture excludes that event. Where no binding exists, the source title can exclude an event when at least one named school has a known identity distinct from both fixture schools. The school directory covers 763 programs. Ambiguous aliases retain every plausible school ID. The naming test contradicted none of the 1,381 existing positive native bindings checked in each market. The remaining ambiguous events received separate native lifecycle checks across both live and historical market catalogs. [Kalshi event endpoint](https://docs.kalshi.com/api-reference/events/get-events) · [Football school directory](https://site.api.espn.com/apis/site/v2/sports/football/college-football/teams?limit=1000&groups=80) · [Game-level checks](2025-proven-no-pair.csv)

At Alabama A&M–Arkansas on August 30, 2025, T−15 was 1:00 p.m. Pacific. In the spread catalog, 1,382 events already belonged to another verified fixture and 964 contained a different school. The corresponding counts for total were 1,382 and 967. Each registered series had zero remaining candidates. None of these absence certificates contributes a correct or incorrect pick.

## A certified 2026 spread below the old floor

For Northern Iowa at Iowa on September 19, 2026, the deadline was 12:45 p.m. Pacific. The complete native listing included 18 contracts. Sixteen were open and four had exact pairs. No missing rival could beat the best pair. The YES side was Iowa −38.5 and NO was Northern Iowa +38.5. The closing asks were $0.44 and $0.57. Gross payouts were 2.2727× and 1.7544×, respectively. The ascending rank was (0.57, 0.44, KXNCAAFSPREAD-26SEP19UNIIOWA-IOWA39). The shorter-payout control chose Northern Iowa. Kalshi settled YES. The native quote receipt begins 34c7ac9d and the sealed target begins e833ad0e.

## Remaining 2026 gaps

The 280 uncertified spreads and 343 uncertified totals have complete native listings. Across both markets the audit found 1,944 potentially decisive ticker entries. Of those, 1,938 already have authenticated quote intervals. Their extrema still permit a pair ranked ahead of the observed candidate, or the game has no exact pair.

A bounded alternate-route replay covered eight spreads, eight totals and four missing home-winner controls, across both early and recent 2026 games. Each spread or total started with a single potentially decisive rival. The exchange returned 40 successful responses and 20 HTTP 404s. The widened native minute-window queries produced zero new exact pairs and zero source conflicts. The successful and negative responses were retained with hashes. [Native checks](2026-bounded-native-checks.csv)

The owner’s existing Odds API plan returned Kalshi outcome identifiers and alternative strikes. Two exact-deadline queries covered Texas Tech–Utah and Penn State–Maryland. Each returned a snapshot 264 seconds before the deadline. The next available snapshot was 36 seconds after it. Both samples supplied normalized prices and native outcome identifiers. Neither included a dollar-denominated native ask field, sizes, exchange terms or a gap-free sequence covering the intervening seconds. The vendor reported 100 credits across the two requests. These observations remain available as earlier market inputs. [Provider clock audit](2026-provider-clock-audit.csv) · [Provider historical API](https://the-odds-api.com/liveapi/guides/v4/#historical-event-odds)

[Source receipts](source-receipt.json)

## Twelve recovered October 2025 schedules and five validation picks

On October 4, 2025, a single historical Odds API fixture-list response issued at 12:10:38 p.m. Pacific identified 12 games whose retained schedule lacked a pregame witness. The NCAA's Week 6 scoreboard independently confirmed each home team, away team and 12:30 p.m. kickoff. Each recovered decision time is 12:15 p.m. Pacific. The provider charged one credit for this request, bringing the source qualification total to 101 credits. The receipt hashes in the clock ledger identify both source responses. [Twelve recovered schedule witnesses](2025-supplemental-schedule-witnesses.csv)

Two fixtures were chosen by ascending game ID before recovering menus or grading predictions. Penn State at UCLA and Washington at Maryland yielded five authentic target lines. All five had an earlier-season fitted ridge model, saved score distribution and same-target Kalshi control available. The original training and input clocks passed the existing owner checks. The selections were retrospective replays. All five policy decisions were hashed together before joining the exchange settlements. Zero new fits or tuning trials were needed. These results have their own validation denominator.

| October 4 supplemental validation | Model correct / graded | Shorter-gross Kalshi correct / graded | Model-only / control-only correct |
| --- | ---: | ---: | ---: |
| Established winner | 1/2 | 1/2 | 0/0 |
| Certified spread | Unavailable | Unavailable | — |
| Observed spread | 2/2 | 1/2 | 1/0 |
| Certified total | Unavailable | Unavailable | — |
| Observed total | 1/1 | 1/1 | 0/0 |

Across the two games, unresolved rivals prevent either spread or total from being certified. Penn State–UCLA also lacks an observed total pair. The other ten newly clocked fixtures await native target recovery. A further 315 games in 2025 still lack verified pregame schedule versions, representing 149 distinct candidate deadlines. Each deadline groups the fixtures that a single provider event-list snapshot could cover. For reuse, verify that the historical snapshot was available by the cutoff, match both named teams and kickoff against the NCAA archive, then seal the vintage before fitting or grading. The remaining 286 unverified 2024 clocks span 134 distinct times, all before the first exchange sports filing. [Supplemental target audit](2025-supplemental-native-targets.csv) · [Picks, probabilities and settlements](2025-supplemental-saved-model-picks.csv) · [Validation scorecards and Wilson intervals](2025-supplemental-validation-scorecards.csv) · [Remaining 2025 schedule cohorts](2025-remaining-schedule-cohorts.csv)
