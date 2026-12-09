# Week 2 · Regular season

[Open the live cutoff dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Top five with features and decision rules](horizon-top-five.csv) · [Every contract, issue and coverage gap](horizon-fixtures.csv)

| Forecast cutoff | Market | Season-selected policy | Correct / graded | Accuracy | Matched Kalshi | Missing finals | More correct for 70% |
|---|---|---|---:|---:|---:|---:|---:|
| T−5 days | Winner | interactions ExtraTrees from 2020 · 25% football blend with corrected-book fallback | 41/48 | 85.42% | 42/48 | 38 | 0 |
| T−5 days | Spread | book, opponent graph and form ridge from 2020 · score means with corrected-book fallback | 8/22 | 36.36% | 8/22 | 64 | 8 |
| T−5 days | Total | book and form ridge from 2020 · score means with corrected-book fallback | 30/48 | 62.50% | 26/48 | 38 | 4 |
| T−1 day | Winner | book and form ridge from 2020 · 55% confidence gate with corrected-book fallback | 44/51 | 86.27% | 45/51 | 35 | 0 |
| T−1 day | Spread | Joint148 book_form ridge since 2020 · Football score advantage of 3 points | 9/22 | 40.91% | 9/22 | 64 | 7 |
| T−1 day | Total | book and form ExtraTrees from 2020 · reverse local curve with corrected-book fallback | 21/51 | 41.18% | 27/51 | 35 | 15 |
| T−1 hour | Winner | football ExtraTrees from 2020 · 55% confidence gate with corrected-book fallback | 45/52 | 86.54% | 46/52 | 34 | 0 |
| T−1 hour | Spread | interactions ExtraTrees from 2020 · global settlement probability | 12/22 | 54.55% | 9/22 | 64 | 4 |
| T−1 hour | Total | book and form ridge from 2020 · 51.5% confidence gate | 34/52 | 65.38% | 30/52 | 34 | 3 |
| Just before T−15 | Winner | forecast-only preseason stack | 69/81 | 85.19% | 71/81 | 5 | 0 |
| Just before T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 50/86 | 58.14% | 46/86 | 0 | 11 |
| Just before T−15 | Total | team_h84_s8_m2 | 39/86 | 45.35% | 42/86 | 0 | 22 |
| Exact T−15 | Winner | forecast-only preseason stack | 53/64 | 82.81% | 55/64 | 22 | 0 |
| Exact T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 35/65 | 53.85% | 33/65 | 21 | 11 |
| Exact T−15 | Total | earlier_season/pooled_opponents/ridge_2016 | 23/45 | 51.11% | 18/45 | 41 | 9 |

Season-selected rules stay fixed across weeks. The top-five file also ranks the policies on each week’s own contracts. Each total uses graded 2026 games and a matched Kalshi reference. Historical model choices are retrospective.


| Date (PT) | Game | Status | Away score | Home score |
|---|---|---|---:|---:|
| 2026-09-10 | Florida A&M at Miami | completed | 7.0 | 77.0 |
| 2026-09-11 | Villanova at Louisville | completed | 13.0 | 59.0 |
| 2026-09-11 | Norfolk State at Virginia | completed | 3.0 | 59.0 |
| 2026-09-11 | Richmond at NC State | completed | 0.0 | 73.0 |
| 2026-09-11 | Rutgers at Boston College | completed | 21.0 | 28.0 |
| 2026-09-11 | Missouri at Kansas | completed | 38.0 | 21.0 |
| 2026-09-12 | Oklahoma at Michigan | completed | 10.0 | 17.0 |
| 2026-09-12 | Arizona State at Texas A&M | completed | 20.0 | 48.0 |
| 2026-09-12 | Washington State at Kansas State | completed | 7.0 | 34.0 |
| 2026-09-12 | Oregon at Oklahoma State | completed | 31.0 | 39.0 |
| 2026-09-12 | East Tennessee State at North Carolina | completed | 3.0 | 35.0 |
| 2026-09-12 | Old Dominion at Virginia Tech | completed | 21.0 | 44.0 |
| 2026-09-12 | Wake Forest at Purdue | completed | 38.0 | 36.0 |
| 2026-09-12 | Howard at Indiana | completed | 0.0 | 55.0 |
| 2026-09-12 | Penn State at Temple | completed | 27.0 | 9.0 |
| 2026-09-12 | South Florida at Army | completed | 28.0 | 24.0 |
| 2026-09-12 | App State at East Carolina | completed | 27.0 | 24.0 |
| 2026-09-12 | Wofford at Kent State | completed | 15.0 | 36.0 |
| 2026-09-12 | Wagner at James Madison | completed | 3.0 | 87.0 |
| 2026-09-12 | Gardner-Webb at Liberty | completed | 23.0 | 24.0 |
| 2026-09-12 | Western Kentucky at Georgia | completed | 20.0 | 70.0 |
| 2026-09-12 | UT Martin at West Virginia | completed | 7.0 | 52.0 |
| 2026-09-12 | Colgate at Central Michigan | completed | 10.0 | 13.0 |
| 2026-09-12 | Holy Cross at Miami (OH) | completed | 7.0 | 45.0 |
| 2026-09-12 | Stony Brook at Ball State | completed | 17.0 | 41.0 |
| 2026-09-12 | Alabama at Kentucky | completed | 45.0 | 17.0 |
| 2026-09-12 | Mississippi State at Minnesota | completed | 38.0 | 13.0 |
| 2026-09-12 | Weber State at Colorado | completed | 21.0 | 52.0 |
| 2026-09-12 | UCF at Pittsburgh | completed | 7.0 | 12.0 |
| 2026-09-12 | Arizona at BYU | completed | 17.0 | 28.0 |
| 2026-09-12 | California at Syracuse | completed | 21.0 | 18.0 |
| 2026-09-12 | Duke at Illinois | completed | 31.0 | 27.0 |
| 2026-09-12 | Eastern Michigan at Michigan State | completed | 7.0 | 35.0 |
| 2026-09-12 | Maryland at UConn | completed | 38.0 | 14.0 |
| 2026-09-12 | Utah State at Washington | completed | 14.0 | 16.0 |
| 2026-09-12 | Rice at Notre Dame | completed | 0.0 | 52.0 |
| 2026-09-12 | UTSA at Texas State | completed | 31.0 | 26.0 |
| 2026-09-12 | UL Monroe at UAB | completed | 20.0 | 26.0 |
| 2026-09-12 | Robert Morris at Akron | completed | 10.0 | 45.0 |
| 2026-09-12 | Central Connecticut at Toledo | completed | 10.0 | 63.0 |
| 2026-09-12 | Sacred Heart at Massachusetts | completed | 10.0 | 37.0 |
| 2026-09-12 | UNLV at North Texas | completed | 6.0 | 44.0 |
| 2026-09-12 | UC Davis at SMU | completed | 10.0 | 56.0 |
| 2026-09-12 | Northern Colorado at Wyoming | completed | 13.0 | 21.0 |
| 2026-09-12 | Mercyhurst at New Mexico | completed | 7.0 | 70.0 |
| 2026-09-12 | Alabama State at Troy | completed | 17.0 | 34.0 |
| 2026-09-12 | Delaware at Vanderbilt | completed | 26.0 | 35.0 |
| 2026-09-12 | Campbell at Florida | completed | 3.0 | 52.0 |
| 2026-09-12 | Memphis at Boise State | completed | 20.0 | 38.0 |
| 2026-09-12 | Buffalo at Florida International | completed | 20.0 | 33.0 |
| 2026-09-12 | Jacksonville State at Ohio | completed | 27.0 | 29.0 |
| 2026-09-12 | Monmouth at Western Michigan | completed | 14.0 | 49.0 |
| 2026-09-12 | Towson at South Carolina | completed | 9.0 | 45.0 |
| 2026-09-12 | Tennessee at Georgia Tech | completed | 45.0 | 24.0 |
| 2026-09-12 | Western Carolina at Cincinnati | completed | 10.0 | 62.0 |
| 2026-09-12 | Southern at Houston | completed | 6.0 | 77.0 |
| 2026-09-12 | Bowling Green at Nebraska | completed | 7.0 | 56.0 |
| 2026-09-12 | Southern Utah at Colorado State | completed | 24.0 | 58.0 |
| 2026-09-12 | Tulsa at Sam Houston | completed | 23.0 | 17.0 |
| 2026-09-12 | Illinois State at Northern Illinois | completed | 28.0 | 24.0 |
| 2026-09-12 | South Alabama at Tulane | completed | 24.0 | 28.0 |
| 2026-09-12 | West Georgia at Arkansas State | completed | 7.0 | 52.0 |
| 2026-09-12 | Georgia State at Kennesaw State | completed | 31.0 | 17.0 |
| 2026-09-12 | Middle Tennessee at Marshall | completed | 26.0 | 28.0 |
| 2026-09-12 | Lindenwood at Missouri State | completed | 14.0 | 48.0 |
| 2026-09-12 | San Diego State at UCLA | completed | 10.0 | 28.0 |
| 2026-09-12 | Western Illinois at Wisconsin | completed | 9.0 | 36.0 |
| 2026-09-12 | Ohio State at Texas | completed | 23.0 | 24.0 |
| 2026-09-12 | Texas Tech at Oregon State | completed | 35.0 | 24.0 |
| 2026-09-12 | Georgia Southern at Clemson | completed | 7.0 | 22.0 |
| 2026-09-12 | Navy at Florida Atlantic | completed | 30.0 | 38.0 |
| 2026-09-12 | Louisiana Tech at LSU | completed | 14.0 | 45.0 |
| 2026-09-12 | Fordham at Coastal Carolina | completed | 7.0 | 45.0 |
| 2026-09-12 | Iowa State at Iowa | completed | 13.0 | 16.0 |
| 2026-09-12 | Southern Miss at Auburn | completed | 8.0 | 43.0 |
| 2026-09-12 | Charlotte at Ole Miss | completed | 9.0 | 41.0 |
| 2026-09-12 | Prairie View A&M at Baylor | completed | 3.0 | 44.0 |
| 2026-09-12 | Grambling at TCU | completed | 7.0 | 63.0 |
| 2026-09-12 | Cal Poly at San José State | completed | 20.0 | 30.0 |
| 2026-09-12 | Texas Southern at UTEP | completed | 10.0 | 51.0 |
| 2026-09-12 | North Dakota State at Air Force | completed | 38.0 | 32.0 |
| 2026-09-12 | Arkansas at Utah | completed | 10.0 | 43.0 |
| 2026-09-12 | Sacramento State at Fresno State | completed | 3.0 | 49.0 |
| 2026-09-12 | Montana State at Nevada | completed | 20.0 | 7.0 |
| 2026-09-12 | Louisiana at USC | completed | 30.0 | 49.0 |
| 2026-09-12 | New Mexico State at Hawai'i | completed | 19.0 | 29.0 |
