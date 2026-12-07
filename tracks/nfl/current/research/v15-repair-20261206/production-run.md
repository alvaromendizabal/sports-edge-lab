# NFL V15 production return, December 6

The 6:27 p.m. Pacific owner run completed its first 382 spread and total selection computations from cached inputs. It ran on the 191-final panel, applied existing validation recipes and fitted zero new models. Its return archive passed reconstruction and read-back and advanced the NFL latest pointer.

The live recovery stage had 31 unresolved game–market combinations and 45 possible competing tickers. On the first game's fourth wire request, Kalshi rate-limited the Arizona–Los Angeles Chargers total. Three earlier responses had already been recorded. The program passed through the remaining 30 queue entries while the same cooldown was active. The subsequent preview stage made zero wire requests. It produced conditional directions for 45 upcoming game–market rows, with every current line marked pending.

| File in the return | Physical rows | Games represented | What it contains |
|---|---:|---:|---|
| Season targets | 1,360 | 272 | One winner row and separate observed and certified rows for spread and total per fixture |
| Current cutoff board | 135 | 27 | The same five entries per game for Dec 6–13 |
| Missing target entries | 431 | 106 | Missing states from the five-entry target layout |
| Earlier weekly snapshot | 84 | 28 | Three markets per fixture, including the extra Dec 14 Monday |
| Fresh future previews | 45 | 15 | Three markets per upcoming fixture through Dec 13, all pending after the cooldown |

The return recorded a GitHub publication request. Its reported 1,360 “current board rows” counted the season-wide five-entry layout. Actual weekly coverage was 27 games. No further fixtures reached final status during the run.

A new three-catalog read at 6:31 p.m. Pacific found Buffalo–Green Bay spreads and totals open. The [refreshed board](upcoming.md) gives named winner, spread and total directions for all 27 Dec 6–13 games, with original issues, previews and replays labeled. The Dec 14 supplementary Pittsburgh–Jacksonville row still has conditional spread and total directions. The official schedule still had Houston–Pittsburgh in progress. Across the 191 finals the 14 spread and 17 total target-certification gaps remain open.

Return manifest SHA-256 is 72269f7892675fe3ae2456e3f57ea5c80cca72075b9857385808037252807ebe. Original run ID is 20261207T022759Z-164434bc47.

## Replacement acceptance

The replacement uses the production acquisition and fitting code for its bounded check. The isolated retry test reproduced a 60-second throttle, retained the same job and verified the Detroit–Atlanta total after the retry. An insufficient-time case retained the job as deferred. The dated previews kept their actual quote and issue times when a fresh request failed. On the sealed local replay, the cold check made 102 new model fits and the warm check made zero new fits. These are engineering checks and do not add games or change the model's validation percentages.

The replacement package SHA-256 is `ede027ca53b6b84c1afee44e3dc755c36212e730b3aa6b1278dc319cc2683053`. The owner handles the production launch.
