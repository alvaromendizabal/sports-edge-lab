# Week 3 · Regular season

[Open the live cutoff dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Top five with features and decision rules](horizon-top-five.csv) · [Every contract, issue and coverage gap](horizon-fixtures.csv)

| Forecast cutoff | Market | Season-selected policy | Correct / graded | Accuracy | Matched Kalshi | Missing finals | More correct for 70% |
|---|---|---|---:|---:|---:|---:|---:|
| T−5 days | Winner | interactions ExtraTrees from 2020 · 25% football blend with corrected-book fallback | 39/45 | 86.67% | 38/45 | 30 | 0 |
| T−5 days | Spread | book, opponent graph and form ridge from 2020 · score means with corrected-book fallback | 19/28 | 67.86% | 14/28 | 47 | 1 |
| T−5 days | Total | book and form ridge from 2020 · score means with corrected-book fallback | 26/44 | 59.09% | 24/44 | 31 | 5 |
| T−1 day | Winner | book and form ridge from 2020 · 55% confidence gate with corrected-book fallback | 39/46 | 84.78% | 38/46 | 29 | 0 |
| T−1 day | Spread | Joint148 book_form ridge since 2020 · Football score advantage of 3 points | 16/28 | 57.14% | 7/28 | 47 | 4 |
| T−1 day | Total | book and form ExtraTrees from 2020 · reverse local curve with corrected-book fallback | 17/46 | 36.96% | 21/46 | 29 | 16 |
| T−1 hour | Winner | football ExtraTrees from 2020 · 55% confidence gate with corrected-book fallback | 39/46 | 84.78% | 38/46 | 29 | 0 |
| T−1 hour | Spread | interactions ExtraTrees from 2020 · global settlement probability | 13/28 | 46.43% | 12/28 | 47 | 7 |
| T−1 hour | Total | book and form ridge from 2020 · 51.5% confidence gate | 24/46 | 52.17% | 23/46 | 29 | 9 |
| Just before T−15 | Winner | forecast-only preseason stack | 60/69 | 86.96% | 60/69 | 6 | 0 |
| Just before T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 42/75 | 56.00% | 40/75 | 0 | 11 |
| Just before T−15 | Total | team_h84_s8_m2 | 36/75 | 48.00% | 36/75 | 0 | 17 |
| Exact T−15 | Winner | forecast-only preseason stack | 49/58 | 84.48% | 49/58 | 17 | 0 |
| Exact T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 28/53 | 52.83% | 25/53 | 22 | 10 |
| Exact T−15 | Total | earlier_season/pooled_opponents/ridge_2016 | 24/42 | 57.14% | 21/42 | 33 | 6 |

Season-selected rules stay fixed across weeks. The top-five file also ranks the policies on each week’s own contracts. Each total uses graded 2026 games and a matched Kalshi reference. Historical model choices are retrospective.


| Date (PT) | Game | Status | Away score | Home score |
|---|---|---|---:|---:|
| 2026-09-17 | Syracuse at Pittsburgh | completed | 13.0 | 27.0 |
| 2026-09-18 | Miami at Wake Forest | completed | 33.0 | 20.0 |
| 2026-09-18 | Houston at Texas Tech | completed | 26.0 | 28.0 |
| 2026-09-18 | Portland State at Oregon | completed | 0.0 | 84.0 |
| 2026-09-19 | Coastal Carolina at Delaware | completed | 14.0 | 22.0 |
| 2026-09-19 | Georgia at Arkansas | completed | 45.0 | 17.0 |
| 2026-09-19 | Tulane at Kansas State | completed | 20.0 | 31.0 |
| 2026-09-19 | Bowling Green at Iowa State | completed | 7.0 | 55.0 |
| 2026-09-19 | Arizona State at Kansas | completed | 24.0 | 17.0 |
| 2026-09-19 | Mercer at Georgia Tech | completed | 11.0 | 44.0 |
| 2026-09-19 | North Carolina at Clemson | completed | 20.0 | 28.0 |
| 2026-09-19 | Akron at Minnesota | completed | 7.0 | 41.0 |
| 2026-09-19 | Kent State at Ohio State | completed | 3.0 | 59.0 |
| 2026-09-19 | Buffalo at Penn State | completed | 13.0 | 55.0 |
| 2026-09-19 | North Texas at Texas State | completed | 35.0 | 49.0 |
| 2026-09-19 | Eastern Michigan at Wisconsin | completed | 10.0 | 54.0 |
| 2026-09-19 | NC State at Vanderbilt | completed | 31.0 | 35.0 |
| 2026-09-19 | Wyoming at Central Michigan | completed | 10.0 | 24.0 |
| 2026-09-19 | Maine at Boston College | completed | 16.0 | 22.0 |
| 2026-09-19 | Southern Illinois at Illinois | completed | 10.0 | 48.0 |
| 2026-09-19 | Temple at Toledo | completed | 48.0 | 49.0 |
| 2026-09-19 | Florida State at Alabama | completed | 36.0 | 50.0 |
| 2026-09-19 | Kentucky at Texas A&M | completed | 31.0 | 21.0 |
| 2026-09-19 | Miami (OH) at Cincinnati | completed | 31.0 | 35.0 |
| 2026-09-19 | Utah State at Utah | completed | 0.0 | 33.0 |
| 2026-09-19 | SMU at Louisville | completed | 31.0 | 41.0 |
| 2026-09-19 | Wagner at California | completed | 7.0 | 49.0 |
| 2026-09-19 | UTEP at Michigan | completed | 17.0 | 52.0 |
| 2026-09-19 | USC at Rutgers | completed | 42.0 | 35.0 |
| 2026-09-19 | Duquesne at Washington State | completed | 7.0 | 48.0 |
| 2026-09-19 | Stonehill at Massachusetts | completed | 14.0 | 36.0 |
| 2026-09-19 | Stanford at Duke | completed | 7.0 | 35.0 |
| 2026-09-19 | Western Kentucky at Indiana | completed | 0.0 | 38.0 |
| 2026-09-19 | Northern Iowa at Iowa | completed | 0.0 | 55.0 |
| 2026-09-19 | Ball State at Liberty | completed | 15.0 | 51.0 |
| 2026-09-19 | Louisiana Tech at Baylor | completed | 19.0 | 36.0 |
| 2026-09-19 | Mississippi State at South Carolina | completed | 41.0 | 34.0 |
| 2026-09-19 | SE Louisiana at UL Monroe | completed | 38.0 | 35.0 |
| 2026-09-19 | East Carolina at Old Dominion | completed | 20.0 | 17.0 |
| 2026-09-19 | Florida International at Florida Atlantic | completed | 10.0 | 16.0 |
| 2026-09-19 | Charlotte at App State | completed | 21.0 | 26.0 |
| 2026-09-19 | Marshall at Missouri State | completed | 30.0 | 24.0 |
| 2026-09-19 | Florida at Auburn | completed | 44.0 | 39.0 |
| 2026-09-19 | Troy at Missouri | completed | 17.0 | 27.0 |
| 2026-09-19 | Georgia State at UCF | completed | 30.0 | 44.0 |
| 2026-09-19 | Murray State at Oklahoma State | completed | 0.0 | 59.0 |
| 2026-09-19 | UConn at Southern Miss | completed | 48.0 | 20.0 |
| 2026-09-19 | UT Martin at Memphis | completed | 21.0 | 45.0 |
| 2026-09-19 | Western Michigan at Rice | completed | 28.0 | 21.0 |
| 2026-09-19 | Delaware State at South Florida | completed | 17.0 | 59.0 |
| 2026-09-19 | Nevada at Middle Tennessee | completed | 20.0 | 27.0 |
| 2026-09-19 | Ohio at South Alabama | completed | 36.0 | 41.0 |
| 2026-09-19 | Georgia Southern at Jacksonville State | completed | 27.0 | 31.0 |
| 2026-09-19 | Nicholls at Sam Houston | completed | 0.0 | 59.0 |
| 2026-09-19 | North Dakota at Nebraska | completed | 7.0 | 34.0 |
| 2026-09-19 | Eastern Washington at Washington | completed | 16.0 | 48.0 |
| 2026-09-19 | LSU at Ole Miss | completed | 24.0 | 32.0 |
| 2026-09-19 | New Mexico at Oklahoma | completed | 6.0 | 14.0 |
| 2026-09-19 | BYU at Colorado State | completed | 41.0 | 23.0 |
| 2026-09-19 | Colorado at Northwestern | completed | 7.0 | 41.0 |
| 2026-09-19 | West Virginia at Virginia | completed | 38.0 | 27.0 |
| 2026-09-19 | Virginia Tech at Maryland | completed | 35.0 | 26.0 |
| 2026-09-19 | Michigan State at Notre Dame | completed | 10.0 | 27.0 |
| 2026-09-19 | Kennesaw State at Tennessee | completed | 9.0 | 42.0 |
| 2026-09-19 | UTSA at Texas | completed | 6.0 | 30.0 |
| 2026-09-19 | Arkansas State at TCU | completed | 7.0 | 31.0 |
| 2026-09-19 | East Texas A&M at Tulsa | completed | 0.0 | 42.0 |
| 2026-09-19 | UAB at Louisiana | completed | 14.0 | 21.0 |
| 2026-09-19 | South Dakota at Boise State | completed | 24.0 | 38.0 |
| 2026-09-19 | James Madison at San Diego State | completed | 26.0 | 13.0 |
| 2026-09-19 | Northern Illinois at Arizona | completed | 17.0 | 42.0 |
| 2026-09-19 | North Dakota State at Sacramento State | completed | 31.0 | 10.0 |
| 2026-09-19 | Purdue at UCLA | completed | 38.0 | 52.0 |
| 2026-09-19 | Montana at Oregon State | completed | 17.0 | 52.0 |
| 2026-09-19 | Fresno State at San José State | completed | 26.0 | 10.0 |
