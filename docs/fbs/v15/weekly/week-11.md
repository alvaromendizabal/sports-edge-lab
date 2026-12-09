# Week 11 · Regular season

[Open the live cutoff dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Top five with features and decision rules](horizon-top-five.csv) · [Every contract, issue and coverage gap](horizon-fixtures.csv)

| Forecast cutoff | Market | Season-selected policy | Correct / graded | Accuracy | Matched Kalshi | Missing finals | More correct for 70% |
|---|---|---|---:|---:|---:|---:|---:|
| T−5 days | Winner | interactions ExtraTrees from 2020 · 25% football blend with corrected-book fallback | 40/54 | 74.07% | 39/54 | 13 | 0 |
| T−5 days | Spread | book, opponent graph and form ridge from 2020 · score means with corrected-book fallback | 27/54 | 50.00% | 27/54 | 13 | 11 |
| T−5 days | Total | book and form ridge from 2020 · score means with corrected-book fallback | 19/55 | 34.55% | 27/55 | 12 | 20 |
| T−1 day | Winner | book and form ridge from 2020 · 55% confidence gate with corrected-book fallback | 41/59 | 69.49% | 41/59 | 8 | 1 |
| T−1 day | Spread | Joint148 book_form ridge since 2020 · Football score advantage of 3 points | 27/58 | 46.55% | 29/58 | 9 | 14 |
| T−1 day | Total | book and form ExtraTrees from 2020 · reverse local curve with corrected-book fallback | 33/59 | 55.93% | 33/59 | 8 | 9 |
| T−1 hour | Winner | football ExtraTrees from 2020 · 55% confidence gate with corrected-book fallback | 46/66 | 69.70% | 45/66 | 1 | 1 |
| T−1 hour | Spread | interactions ExtraTrees from 2020 · global settlement probability | 41/65 | 63.08% | 38/65 | 2 | 5 |
| T−1 hour | Total | book and form ridge from 2020 · 51.5% confidence gate | 31/66 | 46.97% | 29/66 | 1 | 16 |
| Just before T−15 | Winner | forecast-only preseason stack | 45/67 | 67.16% | 46/67 | 0 | 2 |
| Just before T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 35/67 | 52.24% | 35/67 | 0 | 12 |
| Just before T−15 | Total | team_h84_s8_m2 | 48/67 | 71.64% | 30/67 | 0 | 0 |
| Exact T−15 | Winner | forecast-only preseason stack | 44/66 | 66.67% | 45/66 | 1 | 3 |
| Exact T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 25/49 | 51.02% | 24/49 | 18 | 10 |
| Exact T−15 | Total | earlier_season/pooled_opponents/ridge_2016 | 17/44 | 38.64% | 20/44 | 23 | 14 |

Season-selected rules stay fixed across weeks. The top-five file also ranks the policies on each week’s own contracts. Each total uses graded 2026 games and a matched Kalshi reference. Historical model choices are retrospective.


| Date (PT) | Game | Status | Away score | Home score |
|---|---|---|---:|---:|
| 2026-11-10 | Western Michigan at Akron | completed | 42.0 | 14.0 |
| 2026-11-10 | Kent State at Bowling Green | completed | 28.0 | 33.0 |
| 2026-11-10 | Ohio at Miami (OH) | completed | 17.0 | 34.0 |
| 2026-11-11 | Buffalo at Ball State | completed | 28.0 | 7.0 |
| 2026-11-11 | Sacramento State at Central Michigan | completed | 7.0 | 28.0 |
| 2026-11-11 | Massachusetts at Toledo | completed | 0.0 | 24.0 |
| 2026-11-12 | Memphis at South Florida | completed | 52.0 | 41.0 |
| 2026-11-12 | Louisiana at UL Monroe | completed | 42.0 | 21.0 |
| 2026-11-13 | Florida State at Pittsburgh | completed | 16.0 | 10.0 |
| 2026-11-13 | Illinois at UCLA | completed | 14.0 | 22.0 |
| 2026-11-13 | Houston at Colorado | completed | 32.0 | 42.0 |
| 2026-11-14 | Cincinnati at Iowa State | completed | 13.0 | 41.0 |
| 2026-11-14 | Duke at Miami | completed | 25.0 | 36.0 |
| 2026-11-14 | Syracuse at NC State | completed | 34.0 | 31.0 |
| 2026-11-14 | Wake Forest at SMU | completed | 49.0 | 7.0 |
| 2026-11-14 | Wisconsin at Maryland | completed | 21.0 | 24.0 |
| 2026-11-14 | Northwestern at Ohio State | completed | 19.0 | 28.0 |
| 2026-11-14 | James Madison at UConn | completed | 22.0 | 46.0 |
| 2026-11-14 | Georgia Tech at Clemson | completed | 20.0 | 6.0 |
| 2026-11-14 | Nebraska at Rutgers | completed | 31.0 | 0.0 |
| 2026-11-14 | Alabama at Vanderbilt | completed | 21.0 | 6.0 |
| 2026-11-14 | East Carolina at Charlotte | completed | 17.0 | 16.0 |
| 2026-11-14 | UAB at Temple | completed | 36.0 | 10.0 |
| 2026-11-14 | Arkansas State at Coastal Carolina | completed | 21.0 | 28.0 |
| 2026-11-14 | Kansas State at TCU | completed | 10.0 | 20.0 |
| 2026-11-14 | Kennesaw State at Sam Houston | completed | 26.0 | 7.0 |
| 2026-11-14 | Tennessee at Texas A&M | completed | 22.0 | 7.0 |
| 2026-11-14 | New Mexico State at Missouri State | completed | 21.0 | 27.0 |
| 2026-11-14 | Florida International at Delaware | completed | 16.0 | 24.0 |
| 2026-11-14 | Kansas at West Virginia | completed | 37.0 | 14.0 |
| 2026-11-14 | Missouri at Georgia | completed | 21.0 | 48.0 |
| 2026-11-14 | Boston College at Notre Dame | completed | 7.0 | 41.0 |
| 2026-11-14 | California at Virginia | completed | 7.0 | 36.0 |
| 2026-11-14 | USC at Indiana | completed | 13.0 | 27.0 |
| 2026-11-14 | Michigan at Oregon | completed | 7.0 | 31.0 |
| 2026-11-14 | Nevada at Northern Illinois | completed | 28.0 | 7.0 |
| 2026-11-14 | Georgia Southern at Georgia State | completed | 34.0 | 17.0 |
| 2026-11-14 | Jacksonville State at Western Kentucky | completed | 24.0 | 34.0 |
| 2026-11-14 | Middle Tennessee at Liberty | completed | 23.0 | 28.0 |
| 2026-11-14 | Fresno State at Texas State | completed | 35.0 | 37.0 |
| 2026-11-14 | Auburn at Mississippi State | completed | 41.0 | 9.0 |
| 2026-11-14 | Tulane at Rice | completed | 20.0 | 17.0 |
| 2026-11-14 | Southern Miss at Louisiana Tech | completed | 31.0 | 63.0 |
| 2026-11-14 | Arizona State at UCF | completed | 26.0 | 13.0 |
| 2026-11-14 | Washington at Michigan State | completed | 21.0 | 14.0 |
| 2026-11-14 | Oregon State at Boise State | completed | 41.0 | 46.0 |
| 2026-11-14 | App State at Marshall | completed | 20.0 | 16.0 |
| 2026-11-14 | Florida at Kentucky | completed | 21.0 | 14.0 |
| 2026-11-14 | Baylor at BYU | completed | 7.0 | 28.0 |
| 2026-11-14 | Louisville at North Carolina | completed | 16.0 | 14.0 |
| 2026-11-14 | Minnesota at Penn State | completed | 14.0 | 42.0 |
| 2026-11-14 | San José State at Air Force | completed | 3.0 | 24.0 |
| 2026-11-14 | Troy at South Alabama | completed | 14.0 | 27.0 |
| 2026-11-14 | Florida Atlantic at Tulsa | completed | 21.0 | 38.0 |
| 2026-11-14 | Texas at LSU | completed | 22.0 | 21.0 |
| 2026-11-14 | Stanford at Virginia Tech | completed | 40.0 | 22.0 |
| 2026-11-14 | Purdue at Iowa | completed | 7.0 | 28.0 |
| 2026-11-14 | UNLV at New Mexico | completed | 21.0 | 17.0 |
| 2026-11-14 | South Carolina at Arkansas | completed | 6.0 | 34.0 |
| 2026-11-14 | North Texas at UTSA | completed | 16.0 | 35.0 |
| 2026-11-14 | Texas Tech at Oklahoma State | completed | 52.0 | 27.0 |
| 2026-11-14 | Utah State at San Diego State | completed | 13.0 | 30.0 |
| 2026-11-14 | Wyoming at UTEP | completed | 27.0 | 15.0 |
| 2026-11-14 | Utah at Arizona | completed | 40.0 | 39.0 |
| 2026-11-14 | Colorado State at Washington State | completed | 7.0 | 73.0 |
| 2026-11-14 | North Dakota State at Hawai'i | completed | 21.0 | 13.0 |
| 2026-11-15 | Ole Miss at Oklahoma | completed | 17.0 | 24.0 |
