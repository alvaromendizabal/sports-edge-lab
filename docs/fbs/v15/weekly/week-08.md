# Week 8 · Regular season

[Open the live cutoff dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Top five with features and decision rules](horizon-top-five.csv) · [Every contract, issue and coverage gap](horizon-fixtures.csv)

| Forecast cutoff | Market | Season-selected policy | Correct / graded | Accuracy | Matched Kalshi | Missing finals | More correct for 70% |
|---|---|---|---:|---:|---:|---:|---:|
| T−5 days | Winner | interactions ExtraTrees from 2020 · 25% football blend with corrected-book fallback | 33/52 | 63.46% | 31/52 | 4 | 4 |
| T−5 days | Spread | book, opponent graph and form ridge from 2020 · score means with corrected-book fallback | 28/51 | 54.90% | 27/51 | 5 | 8 |
| T−5 days | Total | book and form ridge from 2020 · score means with corrected-book fallback | 27/52 | 51.92% | 24/52 | 4 | 10 |
| T−1 day | Winner | book and form ridge from 2020 · 55% confidence gate with corrected-book fallback | 36/55 | 65.45% | 33/55 | 1 | 3 |
| T−1 day | Spread | Joint148 book_form ridge since 2020 · Football score advantage of 3 points | 29/54 | 53.70% | 23/54 | 2 | 9 |
| T−1 day | Total | book and form ExtraTrees from 2020 · reverse local curve with corrected-book fallback | 30/55 | 54.55% | 21/55 | 1 | 9 |
| T−1 hour | Winner | football ExtraTrees from 2020 · 55% confidence gate with corrected-book fallback | 37/55 | 67.27% | 33/55 | 1 | 2 |
| T−1 hour | Spread | interactions ExtraTrees from 2020 · global settlement probability | 27/54 | 50.00% | 35/54 | 2 | 11 |
| T−1 hour | Total | book and form ridge from 2020 · 51.5% confidence gate | 32/55 | 58.18% | 30/55 | 1 | 7 |
| Just before T−15 | Winner | forecast-only preseason stack | 37/56 | 66.07% | 37/56 | 0 | 3 |
| Just before T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 34/56 | 60.71% | 27/56 | 0 | 6 |
| Just before T−15 | Total | team_h84_s8_m2 | 28/56 | 50.00% | 34/56 | 0 | 12 |
| Exact T−15 | Winner | forecast-only preseason stack | 36/55 | 65.45% | 36/55 | 1 | 3 |
| Exact T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 26/42 | 61.90% | 20/42 | 14 | 4 |
| Exact T−15 | Total | earlier_season/pooled_opponents/ridge_2016 | 21/39 | 53.85% | 23/39 | 17 | 7 |

Season-selected rules stay fixed across weeks. The top-five file also ranks the policies on each week’s own contracts. Each total uses graded 2026 games and a matched Kalshi reference. Historical model choices are retrospective.


| Date (PT) | Game | Status | Away score | Home score |
|---|---|---|---:|---:|
| 2026-10-20 | Middle Tennessee at Florida International | completed | 26.0 | 23.0 |
| 2026-10-20 | Missouri State at Delaware | completed | 38.0 | 61.0 |
| 2026-10-20 | South Alabama at Marshall | completed | 13.0 | 20.0 |
| 2026-10-21 | New Mexico State at Sam Houston | completed | 30.0 | 24.0 |
| 2026-10-22 | James Madison at App State | completed | 31.0 | 34.0 |
| 2026-10-22 | Liberty at Kennesaw State | completed | 34.0 | 6.0 |
| 2026-10-22 | East Carolina at Memphis | completed | 34.0 | 41.0 |
| 2026-10-23 | Duke at Virginia | completed | 19.0 | 16.0 |
| 2026-10-23 | Massachusetts at UConn | completed | 16.0 | 35.0 |
| 2026-10-23 | Army at Tulsa | completed | 38.0 | 35.0 |
| 2026-10-23 | Air Force at Wyoming | completed | 14.0 | 28.0 |
| 2026-10-23 | NC State at Stanford | completed | 28.0 | 31.0 |
| 2026-10-24 | LSU at Auburn | completed | 38.0 | 17.0 |
| 2026-10-24 | Texas Tech at Cincinnati | completed | 24.0 | 37.0 |
| 2026-10-24 | West Virginia at TCU | completed | 24.0 | 20.0 |
| 2026-10-24 | California at SMU | completed | 20.0 | 59.0 |
| 2026-10-24 | Pittsburgh at Miami | completed | 23.0 | 52.0 |
| 2026-10-24 | Indiana at Michigan | completed | 13.0 | 6.0 |
| 2026-10-24 | Rutgers at Northwestern | completed | 14.0 | 42.0 |
| 2026-10-24 | Rice at Florida Atlantic | completed | 49.0 | 51.0 |
| 2026-10-24 | Western Michigan at Toledo | completed | 38.0 | 45.0 |
| 2026-10-24 | Baylor at Kansas | completed | 24.0 | 25.0 |
| 2026-10-24 | Akron at Kent State | completed | 20.0 | 35.0 |
| 2026-10-24 | Miami (OH) at Central Michigan | completed | 28.0 | 27.0 |
| 2026-10-24 | Oregon at Illinois | completed | 10.0 | 21.0 |
| 2026-10-24 | Texas A&M at Alabama | completed | 20.0 | 31.0 |
| 2026-10-24 | Oklahoma at Mississippi State | completed | 23.0 | 15.0 |
| 2026-10-24 | Tennessee at South Carolina | completed | 24.0 | 27.0 |
| 2026-10-24 | BYU at UCF | completed | 31.0 | 39.0 |
| 2026-10-24 | Boston College at Georgia Tech | completed | 49.0 | 27.0 |
| 2026-10-24 | Iowa at Minnesota | completed | 10.0 | 13.0 |
| 2026-10-24 | Michigan State at UCLA | completed | 10.0 | 28.0 |
| 2026-10-24 | North Texas at Navy | completed | 49.0 | 39.0 |
| 2026-10-24 | Hawai'i at Northern Illinois | completed | 56.0 | 21.0 |
| 2026-10-24 | Sacramento State at Ball State | completed | 17.0 | 34.0 |
| 2026-10-24 | Bowling Green at Buffalo | completed | 24.0 | 31.0 |
| 2026-10-24 | Kansas State at Arizona State | completed | 17.0 | 28.0 |
| 2026-10-24 | Eastern Michigan at Ohio | completed | 20.0 | 24.0 |
| 2026-10-24 | UL Monroe at Troy | completed | 21.0 | 14.0 |
| 2026-10-24 | San José State at Nevada | completed | 13.0 | 28.0 |
| 2026-10-24 | Louisiana at Southern Miss | completed | 31.0 | 35.0 |
| 2026-10-24 | Old Dominion at Louisiana Tech | completed | 0.0 | 26.0 |
| 2026-10-24 | Boise State at Washington State | completed | 31.0 | 10.0 |
| 2026-10-24 | San Diego State at Colorado State | completed | 49.0 | 56.0 |
| 2026-10-24 | Colorado at Oklahoma State | completed | 24.0 | 57.0 |
| 2026-10-24 | Virginia Tech at Clemson | completed | 20.0 | 16.0 |
| 2026-10-24 | Georgia State at Arkansas State | completed | 32.0 | 38.0 |
| 2026-10-24 | Vanderbilt at Kentucky | completed | 17.0 | 34.0 |
| 2026-10-24 | Ole Miss at Texas | completed | 27.0 | 34.0 |
| 2026-10-24 | Iowa State at Arizona | completed | 3.0 | 39.0 |
| 2026-10-24 | Syracuse at North Carolina | completed | 31.0 | 30.0 |
| 2026-10-24 | USC at Wisconsin | completed | 7.0 | 24.0 |
| 2026-10-24 | Utah State at Texas State | completed | 17.0 | 20.0 |
| 2026-10-24 | UTSA at Tulane | completed | 42.0 | 19.0 |
| 2026-10-24 | North Dakota State at New Mexico | completed | 16.0 | 21.0 |
| 2026-10-24 | Houston at Utah | completed | 13.0 | 21.0 |
