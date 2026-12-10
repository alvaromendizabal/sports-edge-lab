> **Postseason clarification as of December 6:** the official NFL calendar establishes zero completed 2026-season playoff games; postseason begins January 16, 2027. Future matchups and native bindings remain pending. The fixture-adapter census flag is unchanged. [Calendar audit and official source](POSTSEASON_CALENDAR_AUDIT.md).

> **Later forecast update:** [20 new game forecasts, 34 native-line model previews with matched market controls, and original early issues](../forecast-board-20261206/) are now available. They remain separate from the measured T−15 snapshot below.

# NFL T−15 · December 6, 2026

Evidence time: **11:11 a.m. Pacific**. The latest main completed **4,760 evaluations: 2,140 new inferences + 2,620 reused, zero new fits**. No measured leader reaches 70%. Results are **current-season selection-exposed**, not measured future performance.

| Market | Selected trained | Matched Kalshi control | Eligible / completed | Unresolved | No qualifying pair |
|---|---:|---:|---:|---:|---:|
| Winner | 114/179 (63.7%) | 122/179 (68.2%) | 180/180 | 0 | 0 |
| Spread | 81/135 (60.0%) | 67/135 (49.6%) | 135/180 | 12 | 33 |
| Total | 70/157 (44.6%) | 78/157 (49.7%) | 157/180 | 16 | 7 |

The winner hybrid scores **118/179 (65.9%)**, with 129 direct decisions and 51 market fallbacks. The complete-direct trained winner scores 114/179; the pure-market policy is the overall winner leader. The tied game is ungraded for actual-team winner accuracy. Spread and total grade the exact native binary settlement.

The target is kickoff minus **900 seconds**. Winner has no payout filter. Spreads and totals require **both** gross reciprocal-ask payouts ≥1.86, with **no upper cap**. All contenders receive the same selected contract. The market control selects the shorter gross payout, with canonical native NO for an equal payout.

**Full-season accuracy remains unavailable:** 272 known regular-season fixtures are visible, with 180 completed and 92 future or unfinished at the evidence time. Independent postseason census remains unresolved. The season label remains 2026 through the 2027 postseason. Earlier 179/180-game studies retain their original targets.

All 816 game–market rows (unavailable public artifact; original target: `all-games.csv`) · Selected leader metrics and uncertainty (unavailable public artifact; original target: `selected-leaders.csv`) · Full summary (unavailable public artifact; original target: `summary.json`) · [HTML dashboard source](index.html)

## Today and next week: December 6–13

**No authenticated new winner, spread or total picks were delivered in this return.** Native capture was not active. This table shows all 27 scheduled games for the calendar dates, including seven already underway at the evidence time; it does not invent picks or future T−15 lines.

| Game | T−15 Pacific | Status at evidence time | Winner / spread / total picks |
|---|---|---|---|
| Cincinnati Bengals at Cleveland Browns | 2026-12-06 09:45 AM PST | IN_PROGRESS | No authenticated picks |
| Detroit Lions at Atlanta Falcons | 2026-12-06 09:45 AM PST | IN_PROGRESS | No authenticated picks |
| Green Bay Packers at New Orleans Saints | 2026-12-06 09:45 AM PST | IN_PROGRESS | No authenticated picks |
| Jacksonville Jaguars at Chicago Bears | 2026-12-06 09:45 AM PST | IN_PROGRESS | No authenticated picks |
| Los Angeles Chargers at Tampa Bay Buccaneers | 2026-12-06 09:45 AM PST | IN_PROGRESS | No authenticated picks |
| San Francisco 49ers at New York Giants | 2026-12-06 09:45 AM PST | IN_PROGRESS | No authenticated picks |
| Washington Commanders at Tennessee Titans | 2026-12-06 09:45 AM PST | IN_PROGRESS | No authenticated picks |
| Miami Dolphins at Denver Broncos | 2026-12-06 12:50 PM PST | SCHEDULED | No authenticated picks |
| Philadelphia Eagles at Arizona Cardinals | 2026-12-06 12:50 PM PST | SCHEDULED | No authenticated picks |
| Buffalo Bills at New England Patriots | 2026-12-06 01:10 PM PST | SCHEDULED | No authenticated picks |
| Carolina Panthers at Minnesota Vikings | 2026-12-06 01:10 PM PST | SCHEDULED | No authenticated picks |
| Houston Texans at Pittsburgh Steelers | 2026-12-06 05:05 PM PST | SCHEDULED | No authenticated picks |
| Dallas Cowboys at Seattle Seahawks | 2026-12-07 05:00 PM PST | SCHEDULED | No authenticated picks |
| Minnesota Vikings at New England Patriots | 2026-12-10 05:00 PM PST | SCHEDULED | No authenticated picks |
| Atlanta Falcons at Cleveland Browns | 2026-12-13 09:45 AM PST | SCHEDULED | No authenticated picks |
| Chicago Bears at Miami Dolphins | 2026-12-13 09:45 AM PST | SCHEDULED | No authenticated picks |
| Denver Broncos at New York Jets | 2026-12-13 09:45 AM PST | SCHEDULED | No authenticated picks |
| Houston Texans at Washington Commanders | 2026-12-13 09:45 AM PST | SCHEDULED | No authenticated picks |
| Indianapolis Colts at Philadelphia Eagles | 2026-12-13 09:45 AM PST | SCHEDULED | No authenticated picks |
| Kansas City Chiefs at Cincinnati Bengals | 2026-12-13 09:45 AM PST | SCHEDULED | No authenticated picks |
| New Orleans Saints at Carolina Panthers | 2026-12-13 09:45 AM PST | SCHEDULED | No authenticated picks |
| Tampa Bay Buccaneers at Baltimore Ravens | 2026-12-13 09:45 AM PST | SCHEDULED | No authenticated picks |
| Tennessee Titans at Detroit Lions | 2026-12-13 09:45 AM PST | SCHEDULED | No authenticated picks |
| Los Angeles Chargers at Las Vegas Raiders | 2026-12-13 12:50 PM PST | SCHEDULED | No authenticated picks |
| Los Angeles Rams at San Francisco 49ers | 2026-12-13 01:10 PM PST | SCHEDULED | No authenticated picks |
| New York Giants at Seattle Seahawks | 2026-12-13 01:10 PM PST | SCHEDULED | No authenticated picks |
| Buffalo Bills at Green Bay Packers | 2026-12-13 05:05 PM PST | SCHEDULED | No authenticated picks |

Calendar board: 81 market rows (unavailable public artifact; original target: `dec6-13-board.csv`) · Strict next-168-hour export: 16 future games (unavailable public artifact; original target: `next-168-hours.csv`)

Current-target measured trials: winner 16, spread 20, total 8. Prior-program search exposure of 96 and 3,338 trials remains preserved. Frozen historical and sport-plus-market roles are unavailable. Descriptive 95% Wilson intervals are not adjusted for selection. Overfitting the completed season does not establish forward accuracy.

Source manifest SHA-256: `4df386900c5a37efec228e36706c2785ac80041ec7160b513d4ea324e825edf0`.

Published data excludes raw asks, private recipe IDs, model bodies, provider arrays, credentials and private cloud paths. GitHub source publication, hosted deployment and source refresh are separate events.
