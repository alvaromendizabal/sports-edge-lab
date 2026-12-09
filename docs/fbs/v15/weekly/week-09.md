# Week 9 · Regular season

[Open the live cutoff dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Top five with features and decision rules](horizon-top-five.csv) · [Every contract, issue and coverage gap](horizon-fixtures.csv)

| Forecast cutoff | Market | Season-selected policy | Correct / graded | Accuracy | Matched Kalshi | Missing finals | More correct for 70% |
|---|---|---|---:|---:|---:|---:|---:|
| T−5 days | Winner | interactions ExtraTrees from 2020 · 25% football blend with corrected-book fallback | 40/52 | 76.92% | 40/52 | 4 | 0 |
| T−5 days | Spread | book, opponent graph and form ridge from 2020 · score means with corrected-book fallback | 29/48 | 60.42% | 24/48 | 8 | 5 |
| T−5 days | Total | book and form ridge from 2020 · score means with corrected-book fallback | 27/52 | 51.92% | 28/52 | 4 | 10 |
| T−1 day | Winner | book and form ridge from 2020 · 55% confidence gate with corrected-book fallback | 41/54 | 75.93% | 41/54 | 2 | 0 |
| T−1 day | Spread | Joint148 book_form ridge since 2020 · Football score advantage of 3 points | 27/50 | 54.00% | 24/50 | 6 | 8 |
| T−1 day | Total | book and form ExtraTrees from 2020 · reverse local curve with corrected-book fallback | 27/54 | 50.00% | 31/54 | 2 | 11 |
| T−1 hour | Winner | football ExtraTrees from 2020 · 55% confidence gate with corrected-book fallback | 42/54 | 77.78% | 43/54 | 2 | 0 |
| T−1 hour | Spread | interactions ExtraTrees from 2020 · global settlement probability | 26/50 | 52.00% | 25/50 | 6 | 9 |
| T−1 hour | Total | book and form ridge from 2020 · 51.5% confidence gate | 33/54 | 61.11% | 28/54 | 2 | 5 |
| Just before T−15 | Winner | forecast-only preseason stack | 44/56 | 78.57% | 45/56 | 0 | 0 |
| Just before T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 36/56 | 64.29% | 28/56 | 0 | 4 |
| Just before T−15 | Total | team_h84_s8_m2 | 31/56 | 55.36% | 24/56 | 0 | 9 |
| Exact T−15 | Winner | forecast-only preseason stack | 44/56 | 78.57% | 45/56 | 0 | 0 |
| Exact T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 30/45 | 66.67% | 23/45 | 11 | 2 |
| Exact T−15 | Total | earlier_season/pooled_opponents/ridge_2016 | 22/40 | 55.00% | 19/40 | 16 | 6 |

Season-selected rules stay fixed across weeks. The top-five file also ranks the policies on each week’s own contracts. Each total uses graded 2026 games and a matched Kalshi reference. Historical model choices are retrospective.


| Date (PT) | Game | Status | Away score | Home score |
|---|---|---|---:|---:|
| 2026-10-27 | Delaware at Western Kentucky | completed | 35.0 | 21.0 |
| 2026-10-27 | Sam Houston at Missouri State | completed | 3.0 | 24.0 |
| 2026-10-28 | Kennesaw State at Middle Tennessee | completed | 44.0 | 28.0 |
| 2026-10-28 | Jacksonville State at New Mexico State | completed | 24.0 | 0.0 |
| 2026-10-29 | Florida Atlantic at North Texas | completed | 41.0 | 48.0 |
| 2026-10-29 | Troy at James Madison | completed | 24.0 | 21.0 |
| 2026-10-30 | Tulane at Charlotte | completed | 38.0 | 31.0 |
| 2026-10-30 | Baylor at UCF | completed | 41.0 | 9.0 |
| 2026-10-30 | Kent State at Sacramento State | completed | 10.0 | 31.0 |
| 2026-10-31 | Arizona at Texas Tech | completed | 26.0 | 34.0 |
| 2026-10-31 | California at NC State | completed | 10.0 | 31.0 |
| 2026-10-31 | SMU at Syracuse | completed | 27.0 | 30.0 |
| 2026-10-31 | Boston College at Duke | completed | 2.0 | 47.0 |
| 2026-10-31 | Illinois at Maryland | completed | 20.0 | 17.0 |
| 2026-10-31 | Notre Dame at Navy | completed | 35.0 | 13.0 |
| 2026-10-31 | UAB at South Florida | completed | 10.0 | 30.0 |
| 2026-10-31 | Bowling Green at Western Michigan | completed | 10.0 | 23.0 |
| 2026-10-31 | Wisconsin at Iowa | completed | 0.0 | 30.0 |
| 2026-10-31 | Michigan at Rutgers | completed | 28.0 | 21.0 |
| 2026-10-31 | Auburn at Ole Miss | completed | 15.0 | 45.0 |
| 2026-10-31 | Marshall at Old Dominion | completed | 36.0 | 23.0 |
| 2026-10-31 | Kansas State at Colorado | completed | 24.0 | 27.0 |
| 2026-10-31 | Coastal Carolina at Georgia State | completed | 31.0 | 20.0 |
| 2026-10-31 | UConn at Air Force | completed | 26.0 | 35.0 |
| 2026-10-31 | Temple at East Carolina | completed | 9.0 | 17.0 |
| 2026-10-31 | Louisiana Tech at South Alabama | completed | 35.0 | 20.0 |
| 2026-10-31 | Stanford at Louisville | completed | 24.0 | 52.0 |
| 2026-10-31 | Florida at Georgia | completed | 8.0 | 27.0 |
| 2026-10-31 | Arizona State at BYU | completed | 20.0 | 27.0 |
| 2026-10-31 | Kansas at TCU | completed | 16.0 | 22.0 |
| 2026-10-31 | Minnesota at Indiana | completed | 16.0 | 23.0 |
| 2026-10-31 | Northwestern at Oregon | completed | 26.0 | 34.0 |
| 2026-10-31 | Colorado State at Utah State | completed | 14.0 | 31.0 |
| 2026-10-31 | UTEP at North Dakota State | completed | 7.0 | 31.0 |
| 2026-10-31 | Florida International at Liberty | completed | 10.0 | 49.0 |
| 2026-10-31 | Southern Miss at UL Monroe | completed | 35.0 | 21.0 |
| 2026-10-31 | Utah at Cincinnati | completed | 49.0 | 25.0 |
| 2026-10-31 | Virginia at Wake Forest | completed | 7.0 | 51.0 |
| 2026-10-31 | New Mexico at San José State | completed | 21.0 | 16.0 |
| 2026-10-31 | South Carolina at Oklahoma | completed | 42.0 | 25.0 |
| 2026-10-31 | Purdue at Penn State | completed | 17.0 | 31.0 |
| 2026-10-31 | Nevada at UCLA | completed | 0.0 | 27.0 |
| 2026-10-31 | App State at Georgia Southern | completed | 3.0 | 19.0 |
| 2026-10-31 | Oklahoma State at Iowa State | completed | 49.0 | 51.0 |
| 2026-10-31 | Clemson at Florida State | completed | 36.0 | 24.0 |
| 2026-10-31 | Washington State at San Diego State | completed | 20.0 | 26.0 |
| 2026-10-31 | Mississippi State at Texas | completed | 3.0 | 31.0 |
| 2026-10-31 | Georgia Tech at Pittsburgh | completed | 11.0 | 34.0 |
| 2026-10-31 | Miami at North Carolina | completed | 38.0 | 35.0 |
| 2026-10-31 | Ohio State at USC | completed | 18.0 | 30.0 |
| 2026-10-31 | Missouri at Arkansas | completed | 34.0 | 10.0 |
| 2026-10-31 | Washington at Nebraska | completed | 17.0 | 10.0 |
| 2026-10-31 | Army at Memphis | completed | 22.0 | 49.0 |
| 2026-10-31 | Texas State at Boise State | completed | 45.0 | 46.0 |
| 2026-10-31 | Northern Illinois at UNLV | completed | 24.0 | 31.0 |
| 2026-10-31 | Oregon State at Fresno State | completed | 22.0 | 38.0 |
