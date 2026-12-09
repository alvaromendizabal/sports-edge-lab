# Week 6 · Regular season

[Open the live cutoff dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Top five with features and decision rules](horizon-top-five.csv) · [Every contract, issue and coverage gap](horizon-fixtures.csv)

| Forecast cutoff | Market | Season-selected policy | Correct / graded | Accuracy | Matched Kalshi | Missing finals | More correct for 70% |
|---|---|---|---:|---:|---:|---:|---:|
| T−5 days | Winner | interactions ExtraTrees from 2020 · 25% football blend with corrected-book fallback | 34/51 | 66.67% | 33/51 | 7 | 2 |
| T−5 days | Spread | book, opponent graph and form ridge from 2020 · score means with corrected-book fallback | 28/47 | 59.57% | 22/47 | 11 | 5 |
| T−5 days | Total | book and form ridge from 2020 · score means with corrected-book fallback | 27/51 | 52.94% | 26/51 | 7 | 9 |
| T−1 day | Winner | book and form ridge from 2020 · 55% confidence gate with corrected-book fallback | 37/56 | 66.07% | 37/56 | 2 | 3 |
| T−1 day | Spread | Joint148 book_form ridge since 2020 · Football score advantage of 3 points | 28/52 | 53.85% | 25/52 | 6 | 9 |
| T−1 day | Total | book and form ExtraTrees from 2020 · reverse local curve with corrected-book fallback | 31/56 | 55.36% | 29/56 | 2 | 9 |
| T−1 hour | Winner | football ExtraTrees from 2020 · 55% confidence gate with corrected-book fallback | 38/57 | 66.67% | 38/57 | 1 | 2 |
| T−1 hour | Spread | interactions ExtraTrees from 2020 · global settlement probability | 31/53 | 58.49% | 24/53 | 5 | 7 |
| T−1 hour | Total | book and form ridge from 2020 · 51.5% confidence gate | 26/57 | 45.61% | 28/57 | 1 | 14 |
| Just before T−15 | Winner | forecast-only preseason stack | 39/58 | 67.24% | 38/58 | 0 | 2 |
| Just before T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 29/58 | 50.00% | 28/58 | 0 | 12 |
| Just before T−15 | Total | team_h84_s8_m2 | 32/58 | 55.17% | 30/58 | 0 | 9 |
| Exact T−15 | Winner | forecast-only preseason stack | 38/57 | 66.67% | 37/57 | 1 | 2 |
| Exact T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 21/41 | 51.22% | 19/41 | 17 | 8 |
| Exact T−15 | Total | earlier_season/pooled_opponents/ridge_2016 | 22/40 | 55.00% | 21/40 | 18 | 6 |

Season-selected rules stay fixed across weeks. The top-five file also ranks the policies on each week’s own contracts. Each total uses graded 2026 games and a matched Kalshi reference. Historical model choices are retrospective.


| Date (PT) | Game | Status | Away score | Home score |
|---|---|---|---:|---:|
| 2026-10-06 | Southern Miss at Troy | completed | 34.0 | 55.0 |
| 2026-10-07 | Jacksonville State at Kennesaw State | completed | 27.0 | 26.0 |
| 2026-10-07 | New Mexico State at Florida International | completed | 3.0 | 22.0 |
| 2026-10-08 | Sam Houston at Liberty | completed | 3.0 | 35.0 |
| 2026-10-08 | Missouri State at Western Kentucky | completed | 13.0 | 34.0 |
| 2026-10-08 | South Florida at UTSA | completed | 24.0 | 31.0 |
| 2026-10-08 | South Alabama at Arkansas State | completed | 56.0 | 49.0 |
| 2026-10-09 | Florida State at Louisville | completed | 20.0 | 44.0 |
| 2026-10-09 | Iowa at Washington | completed | 41.0 | 24.0 |
| 2026-10-09 | Washington State at Utah State | completed | 16.0 | 17.0 |
| 2026-10-09 | Wyoming at San José State | completed | 16.0 | 13.0 |
| 2026-10-09 | Iowa State at BYU | completed | 10.0 | 24.0 |
| 2026-10-10 | Texas A&M at Missouri | completed | 6.0 | 27.0 |
| 2026-10-10 | Arizona at West Virginia | completed | 52.0 | 31.0 |
| 2026-10-10 | UCF at Oklahoma State | completed | 28.0 | 42.0 |
| 2026-10-10 | North Carolina at Pittsburgh | completed | 21.0 | 17.0 |
| 2026-10-10 | Wake Forest at NC State | completed | 38.0 | 14.0 |
| 2026-10-10 | Indiana at Nebraska | completed | 20.0 | 17.0 |
| 2026-10-10 | Tulane at Army | completed | 17.0 | 20.0 |
| 2026-10-10 | Sacramento State at Bowling Green | completed | 10.0 | 38.0 |
| 2026-10-10 | Ball State at Northwestern | completed | 14.0 | 45.0 |
| 2026-10-10 | South Carolina at Florida | completed | 38.0 | 19.0 |
| 2026-10-10 | Rice at East Carolina | completed | 12.0 | 28.0 |
| 2026-10-10 | Old Dominion at App State | completed | 10.0 | 3.0 |
| 2026-10-10 | Miami (OH) at Massachusetts | completed | 20.0 | 19.0 |
| 2026-10-10 | Texas at Oklahoma | completed | 24.0 | 27.0 |
| 2026-10-10 | Ole Miss at Vanderbilt | completed | 52.0 | 17.0 |
| 2026-10-10 | Houston at Kansas State | completed | 35.0 | 16.0 |
| 2026-10-10 | Duke at Georgia Tech | completed | 25.0 | 28.0 |
| 2026-10-10 | Stanford at Notre Dame | completed | 7.0 | 58.0 |
| 2026-10-10 | Virginia Tech at California | completed | 20.0 | 25.0 |
| 2026-10-10 | Illinois at Michigan State | completed | 38.0 | 37.0 |
| 2026-10-10 | UCLA at Oregon | completed | 17.0 | 15.0 |
| 2026-10-10 | Charlotte at North Texas | completed | 10.0 | 50.0 |
| 2026-10-10 | Tulsa at Navy | completed | 26.0 | 34.0 |
| 2026-10-10 | Eastern Michigan at Akron | completed | 25.0 | 23.0 |
| 2026-10-10 | Buffalo at Toledo | completed | 23.0 | 8.0 |
| 2026-10-10 | Central Michigan at Ohio | completed | 14.0 | 31.0 |
| 2026-10-10 | Kent State at Western Michigan | completed | 7.0 | 38.0 |
| 2026-10-10 | UConn at Temple | completed | 34.0 | 20.0 |
| 2026-10-10 | Tennessee at Arkansas | completed | 24.0 | 17.0 |
| 2026-10-10 | Maryland at Ohio State | completed | 16.0 | 45.0 |
| 2026-10-10 | San Diego State at Oregon State | completed | 14.0 | 66.0 |
| 2026-10-10 | LSU at Kentucky | completed | 34.0 | 35.0 |
| 2026-10-10 | UAB at Memphis | completed | 13.0 | 38.0 |
| 2026-10-10 | Nevada at UTEP | completed | 30.0 | 13.0 |
| 2026-10-10 | North Dakota State at UNLV | completed | 7.0 | 13.0 |
| 2026-10-10 | Coastal Carolina at Marshall | completed | 27.0 | 21.0 |
| 2026-10-10 | Georgia at Alabama | completed | 20.0 | 17.0 |
| 2026-10-10 | Syracuse at Virginia | completed | 25.0 | 28.0 |
| 2026-10-10 | USC at Penn State | completed | 31.0 | 23.0 |
| 2026-10-10 | Air Force at Northern Illinois | completed | 28.0 | 7.0 |
| 2026-10-10 | James Madison at Georgia Southern | completed | 27.0 | 24.0 |
| 2026-10-10 | Louisiana at Louisiana Tech | completed | 31.0 | 32.0 |
| 2026-10-10 | Kansas at Utah | completed | 24.0 | 41.0 |
| 2026-10-10 | Minnesota at Purdue | completed | 13.0 | 41.0 |
| 2026-10-10 | Hawai'i at Arizona State | completed | 12.0 | 30.0 |
| 2026-10-10 | Boise State at Fresno State | completed | 38.0 | 31.0 |
