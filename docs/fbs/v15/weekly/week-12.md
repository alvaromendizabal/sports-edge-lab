# Week 12 · Regular season

[Open the live cutoff dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Top five with features and decision rules](horizon-top-five.csv) · [Every contract, issue and coverage gap](horizon-fixtures.csv)

| Forecast cutoff | Market | Season-selected policy | Correct / graded | Accuracy | Matched Kalshi | Missing finals | More correct for 70% |
|---|---|---|---:|---:|---:|---:|---:|
| T−5 days | Winner | interactions ExtraTrees from 2020 · 25% football blend with corrected-book fallback | 48/61 | 78.69% | 47/61 | 9 | 0 |
| T−5 days | Spread | book, opponent graph and form ridge from 2020 · score means with corrected-book fallback | 35/58 | 60.34% | 38/58 | 12 | 6 |
| T−5 days | Total | book and form ridge from 2020 · score means with corrected-book fallback | 37/63 | 58.73% | 30/63 | 7 | 8 |
| T−1 day | Winner | book and form ridge from 2020 · 55% confidence gate with corrected-book fallback | 56/69 | 81.16% | 53/69 | 1 | 0 |
| T−1 day | Spread | Joint148 book_form ridge since 2020 · Football score advantage of 3 points | 37/60 | 61.67% | 31/60 | 10 | 5 |
| T−1 day | Total | book and form ExtraTrees from 2020 · reverse local curve with corrected-book fallback | 29/69 | 42.03% | 31/69 | 1 | 20 |
| T−1 hour | Winner | football ExtraTrees from 2020 · 55% confidence gate with corrected-book fallback | 54/69 | 78.26% | 51/69 | 1 | 0 |
| T−1 hour | Spread | interactions ExtraTrees from 2020 · global settlement probability | 26/60 | 43.33% | 32/60 | 10 | 16 |
| T−1 hour | Total | book and form ridge from 2020 · 51.5% confidence gate | 42/69 | 60.87% | 37/69 | 1 | 7 |
| Just before T−15 | Winner | forecast-only preseason stack | 55/70 | 78.57% | 52/70 | 0 | 0 |
| Just before T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 34/70 | 48.57% | 38/70 | 0 | 15 |
| Just before T−15 | Total | team_h84_s8_m2 | 29/70 | 41.43% | 35/70 | 0 | 20 |
| Exact T−15 | Winner | forecast-only preseason stack | 51/66 | 77.27% | 48/66 | 4 | 0 |
| Exact T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 26/51 | 50.98% | 29/51 | 19 | 10 |
| Exact T−15 | Total | earlier_season/pooled_opponents/ridge_2016 | 26/45 | 57.78% | 23/45 | 25 | 6 |

Season-selected rules stay fixed across weeks. The top-five file also ranks the policies on each week’s own contracts. Each total uses graded 2026 games and a matched Kalshi reference. Historical model choices are retrospective.


| Date (PT) | Game | Status | Away score | Home score |
|---|---|---|---:|---:|
| 2026-11-17 | Eastern Michigan at Western Michigan | completed | 27.0 | 34.0 |
| 2026-11-17 | Ball State at Ohio | completed | 28.0 | 35.0 |
| 2026-11-17 | Miami (OH) at Kent State | completed | 20.0 | 3.0 |
| 2026-11-18 | Akron at Massachusetts | completed | 34.0 | 33.0 |
| 2026-11-18 | Central Michigan at Buffalo | completed | 21.0 | 40.0 |
| 2026-11-19 | Rice at Temple | completed | 31.0 | 27.0 |
| 2026-11-20 | Iowa State at UCF | completed | 17.0 | 48.0 |
| 2026-11-20 | Clemson at Duke | completed | 20.0 | 10.0 |
| 2026-11-20 | Bowling Green at Toledo | completed | 0.0 | 19.0 |
| 2026-11-20 | Oregon at Michigan State | completed | 45.0 | 7.0 |
| 2026-11-20 | UTEP at Air Force | completed | 3.0 | 52.0 |
| 2026-11-20 | New Mexico at Wyoming | completed | 24.0 | 17.0 |
| 2026-11-21 | Vanderbilt at Florida | completed | 27.0 | 34.0 |
| 2026-11-21 | Wofford at Ole Miss | completed | 17.0 | 59.0 |
| 2026-11-21 | BYU at Kansas | completed | 31.0 | 29.0 |
| 2026-11-21 | Colorado at Cincinnati | completed | 28.0 | 35.0 |
| 2026-11-21 | Syracuse at Boston College | completed | 15.0 | 27.0 |
| 2026-11-21 | Wake Forest at Georgia Tech | completed | 50.0 | 29.0 |
| 2026-11-21 | Northwestern at Minnesota | completed | 17.0 | 20.0 |
| 2026-11-21 | Ohio State at Nebraska | completed | 28.0 | 31.0 |
| 2026-11-21 | Wisconsin at Purdue | completed | 42.0 | 10.0 |
| 2026-11-21 | East Carolina at Army | completed | 10.0 | 6.0 |
| 2026-11-21 | Memphis at Navy | completed | 34.0 | 38.0 |
| 2026-11-21 | North Texas at Tulane | completed | 24.0 | 28.0 |
| 2026-11-21 | North Carolina at Virginia | completed | 24.0 | 41.0 |
| 2026-11-21 | Tennessee Tech at Mississippi State | completed | 16.0 | 34.0 |
| 2026-11-21 | Houston at West Virginia | completed | 34.0 | 31.0 |
| 2026-11-21 | Western Kentucky at Liberty | completed | 14.0 | 45.0 |
| 2026-11-21 | Chattanooga at Alabama | completed | 0.0 | 47.0 |
| 2026-11-21 | Charlotte at Tulsa | completed | 14.0 | 42.0 |
| 2026-11-21 | Missouri State at Jacksonville State | completed | 20.0 | 25.0 |
| 2026-11-21 | Middle Tennessee at Sam Houston | completed | 31.0 | 28.0 |
| 2026-11-21 | Iowa at Illinois | completed | 34.0 | 17.0 |
| 2026-11-21 | South Florida at Florida Atlantic | completed | 14.0 | 35.0 |
| 2026-11-21 | UL Monroe at App State | completed | 16.0 | 17.0 |
| 2026-11-21 | Coastal Carolina at Louisiana | completed | 24.0 | 38.0 |
| 2026-11-21 | Delaware at New Mexico State | completed | 42.0 | 30.0 |
| 2026-11-21 | Florida International at Kennesaw State | completed | 24.0 | 35.0 |
| 2026-11-21 | Samford at Auburn | completed | 17.0 | 59.0 |
| 2026-11-21 | LSU at Tennessee | completed | 13.0 | 27.0 |
| 2026-11-21 | Arkansas at Texas | completed | 3.0 | 45.0 |
| 2026-11-21 | Texas Tech at Baylor | completed | 20.0 | 10.0 |
| 2026-11-21 | NC State at Florida State | completed | 28.0 | 10.0 |
| 2026-11-21 | UCLA at Michigan | completed | 16.0 | 18.0 |
| 2026-11-21 | Rutgers at Penn State | completed | 25.0 | 24.0 |
| 2026-11-21 | Indiana at Washington | completed | 24.0 | 27.0 |
| 2026-11-21 | Old Dominion at UConn | completed | 21.0 | 29.0 |
| 2026-11-21 | Texas A&M at Oklahoma | completed | 7.0 | 28.0 |
| 2026-11-21 | Northern Illinois at North Dakota State | completed | 25.0 | 31.0 |
| 2026-11-21 | Georgia Southern at Troy | completed | 45.0 | 7.0 |
| 2026-11-21 | Georgia State at Marshall | completed | 27.0 | 28.0 |
| 2026-11-21 | South Alabama at Southern Miss | completed | 40.0 | 35.0 |
| 2026-11-21 | Washington State at Texas State | completed | 14.0 | 42.0 |
| 2026-11-21 | Maryland at USC | completed | 21.0 | 35.0 |
| 2026-11-21 | Arizona at Kansas State | completed | 35.0 | 28.0 |
| 2026-11-21 | Virginia Tech at Miami | completed | 20.0 | 28.0 |
| 2026-11-21 | UNLV at San José State | completed | 24.0 | 22.0 |
| 2026-11-21 | Arkansas State at Louisiana Tech | completed | 3.0 | 48.0 |
| 2026-11-21 | Kentucky at Missouri | completed | 14.0 | 28.0 |
| 2026-11-21 | Georgia at South Carolina | completed | 34.0 | 6.0 |
| 2026-11-21 | Pittsburgh at Louisville | completed | 10.0 | 42.0 |
| 2026-11-21 | SMU at Notre Dame | completed | 3.0 | 24.0 |
| 2026-11-21 | Stanford at California | completed | 44.0 | 28.0 |
| 2026-11-21 | Colorado State at Fresno State | completed | 42.0 | 49.0 |
| 2026-11-21 | UTSA at UAB | completed | 19.0 | 17.0 |
| 2026-11-21 | Utah at TCU | completed | 38.0 | 17.0 |
| 2026-11-21 | San Diego State at Boise State | completed | 22.0 | 20.0 |
| 2026-11-21 | Oklahoma State at Arizona State | completed | 30.0 | 27.0 |
| 2026-11-21 | Utah State at Oregon State | completed | 24.0 | 31.0 |
| 2026-11-21 | Hawai'i at Nevada | completed | 8.0 | 16.0 |
