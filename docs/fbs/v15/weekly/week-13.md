# Week 13 · Regular season

[Open the live cutoff dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Top five with features and decision rules](horizon-top-five.csv) · [Every contract, issue and coverage gap](horizon-fixtures.csv)

| Forecast cutoff | Market | Season-selected policy | Correct / graded | Accuracy | Matched Kalshi | Missing finals | More correct for 70% |
|---|---|---|---:|---:|---:|---:|---:|
| T−5 days | Winner | interactions ExtraTrees from 2020 · 25% football blend with corrected-book fallback | 50/65 | 76.92% | 51/65 | 4 | 0 |
| T−5 days | Spread | book, opponent graph and form ridge from 2020 · score means with corrected-book fallback | 33/60 | 55.00% | 30/60 | 9 | 9 |
| T−5 days | Total | book and form ridge from 2020 · score means with corrected-book fallback | 28/64 | 43.75% | 35/64 | 5 | 17 |
| T−1 day | Winner | book and form ridge from 2020 · 55% confidence gate with corrected-book fallback | 52/68 | 76.47% | 51/68 | 1 | 0 |
| T−1 day | Spread | Joint148 book_form ridge since 2020 · Football score advantage of 3 points | 28/64 | 43.75% | 25/64 | 5 | 17 |
| T−1 day | Total | book and form ExtraTrees from 2020 · reverse local curve with corrected-book fallback | 37/68 | 54.41% | 36/68 | 1 | 11 |
| T−1 hour | Winner | football ExtraTrees from 2020 · 55% confidence gate with corrected-book fallback | 51/68 | 75.00% | 52/68 | 1 | 0 |
| T−1 hour | Spread | interactions ExtraTrees from 2020 · global settlement probability | 40/64 | 62.50% | 35/64 | 5 | 5 |
| T−1 hour | Total | book and form ridge from 2020 · 51.5% confidence gate | 36/68 | 52.94% | 34/68 | 1 | 12 |
| Just before T−15 | Winner | forecast-only preseason stack | 53/69 | 76.81% | 52/69 | 0 | 0 |
| Just before T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 44/69 | 63.77% | 31/69 | 0 | 5 |
| Just before T−15 | Total | team_h84_s8_m2 | 39/69 | 56.52% | 30/69 | 0 | 10 |
| Exact T−15 | Winner | forecast-only preseason stack | 53/69 | 76.81% | 52/69 | 0 | 0 |
| Exact T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 33/53 | 62.26% | 24/53 | 16 | 5 |
| Exact T−15 | Total | earlier_season/pooled_opponents/ridge_2016 | 29/54 | 53.70% | 22/54 | 15 | 9 |

Season-selected rules stay fixed across weeks. The top-five file also ranks the policies on each week’s own contracts. Each total uses graded 2026 games and a matched Kalshi reference. Historical model choices are retrospective.


| Date (PT) | Game | Status | Away score | Home score |
|---|---|---|---:|---:|
| 2026-11-24 | Kent State at Eastern Michigan | completed | 12.0 | 17.0 |
| 2026-11-24 | Miami (OH) at Western Michigan | completed | 28.0 | 24.0 |
| 2026-11-26 | TCU at Texas Tech | completed | 27.0 | 48.0 |
| 2026-11-27 | Mississippi State at Ole Miss | completed | 17.0 | 41.0 |
| 2026-11-27 | Nebraska at Iowa | completed | 7.0 | 31.0 |
| 2026-11-27 | Tulsa at UTSA | completed | 22.0 | 28.0 |
| 2026-11-27 | Buffalo at Akron | completed | 17.0 | 9.0 |
| 2026-11-27 | Toledo at Ohio | completed | 34.0 | 31.0 |
| 2026-11-27 | App State at South Alabama | completed | 13.0 | 20.0 |
| 2026-11-27 | Florida at Florida State | completed | 26.0 | 10.0 |
| 2026-11-27 | Temple at Memphis | completed | 35.0 | 31.0 |
| 2026-11-27 | North Dakota State at San José State | completed | 38.0 | 31.0 |
| 2026-11-27 | Air Force at New Mexico | completed | 19.0 | 42.0 |
| 2026-11-27 | Texas at Texas A&M | completed | 16.0 | 6.0 |
| 2026-11-27 | Minnesota at Wisconsin | completed | 5.0 | 28.0 |
| 2026-11-27 | West Virginia at Utah | completed | 28.0 | 52.0 |
| 2026-11-28 | Louisville at Kentucky | completed | 21.0 | 24.0 |
| 2026-11-28 | Boston College at Miami | completed | 11.0 | 45.0 |
| 2026-11-28 | NC State at North Carolina | completed | 6.0 | 35.0 |
| 2026-11-28 | Notre Dame at Syracuse | completed | 52.0 | 17.0 |
| 2026-11-28 | Michigan at Ohio State | completed | 0.0 | 45.0 |
| 2026-11-28 | UConn at Wyoming | completed | 17.0 | 10.0 |
| 2026-11-28 | Navy at Charlotte | completed | 28.0 | 26.0 |
| 2026-11-28 | Central Michigan at Ball State | completed | 17.0 | 10.0 |
| 2026-11-28 | Louisiana Tech at Georgia Southern | completed | 3.0 | 41.0 |
| 2026-11-28 | Illinois at Northwestern | completed | 17.0 | 31.0 |
| 2026-11-28 | LSU at Arkansas | completed | 25.0 | 10.0 |
| 2026-11-28 | Florida Atlantic at East Carolina | completed | 42.0 | 16.0 |
| 2026-11-28 | Kennesaw State at Western Kentucky | completed | 35.0 | 31.0 |
| 2026-11-28 | Marshall at UL Monroe | completed | 27.0 | 17.0 |
| 2026-11-28 | Southern Miss at Old Dominion | completed | 27.0 | 10.0 |
| 2026-11-28 | UCF at Colorado | completed | 28.0 | 47.0 |
| 2026-11-28 | Kansas State at Iowa State | completed | 20.0 | 38.0 |
| 2026-11-28 | Army at Rice | completed | 35.0 | 17.0 |
| 2026-11-28 | Coastal Carolina at James Madison | completed | 10.0 | 66.0 |
| 2026-11-28 | Louisiana at Georgia State | completed | 40.0 | 38.0 |
| 2026-11-28 | Liberty at Missouri State | completed | 52.0 | 29.0 |
| 2026-11-28 | Sam Houston at Florida International | completed | 16.0 | 28.0 |
| 2026-11-28 | New Mexico State at Middle Tennessee | completed | 35.0 | 49.0 |
| 2026-11-28 | South Carolina at Clemson | completed | 17.0 | 21.0 |
| 2026-11-28 | Virginia at Virginia Tech | completed | 37.0 | 13.0 |
| 2026-11-28 | Troy at Arkansas State | completed | 7.0 | 21.0 |
| 2026-11-28 | Georgia Tech at Georgia | completed | 0.0 | 63.0 |
| 2026-11-28 | Cincinnati at BYU | completed | 10.0 | 42.0 |
| 2026-11-28 | Duke at Wake Forest | completed | 7.0 | 31.0 |
| 2026-11-28 | SMU at Stanford | completed | 34.0 | 35.0 |
| 2026-11-28 | Penn State at Maryland | completed | 27.0 | 26.0 |
| 2026-11-28 | USC at UCLA | completed | 45.0 | 10.0 |
| 2026-11-28 | Tulane at South Florida | completed | 24.0 | 34.0 |
| 2026-11-28 | UTEP at Northern Illinois | completed | 24.0 | 31.0 |
| 2026-11-28 | Massachusetts at Bowling Green | completed | 16.0 | 13.0 |
| 2026-11-28 | Jacksonville State at Delaware | completed | 28.0 | 14.0 |
| 2026-11-28 | UAB at North Texas | completed | 8.0 | 23.0 |
| 2026-11-28 | Oklahoma at Missouri | completed | 34.0 | 31.0 |
| 2026-11-28 | Michigan State at Rutgers | completed | 25.0 | 21.0 |
| 2026-11-28 | Boise State at Colorado State | completed | 49.0 | 28.0 |
| 2026-11-28 | Kansas at Oklahoma State | completed | 47.0 | 49.0 |
| 2026-11-28 | San Diego State at Washington State | completed | 14.0 | 20.0 |
| 2026-11-28 | Tennessee at Vanderbilt | completed | 26.0 | 12.0 |
| 2026-11-28 | Purdue at Indiana | completed | 14.0 | 41.0 |
| 2026-11-28 | Auburn at Alabama | completed | 30.0 | 23.0 |
| 2026-11-28 | Pittsburgh at California | completed | 17.0 | 41.0 |
| 2026-11-28 | Washington at Oregon | completed | 33.0 | 27.0 |
| 2026-11-28 | Arizona State at Arizona | completed | 21.0 | 42.0 |
| 2026-11-28 | Nevada at UNLV | completed | 14.0 | 34.0 |
| 2026-11-28 | Baylor at Houston | completed | 27.0 | 30.0 |
| 2026-11-28 | Texas State at Utah State | completed | 31.0 | 37.0 |
| 2026-11-28 | Oregon State at Fresno State | completed | 38.0 | 10.0 |
| 2026-11-28 | Sacramento State at Hawai'i | completed | 13.0 | 16.0 |
