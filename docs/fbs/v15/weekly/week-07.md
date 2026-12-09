# Week 7 · Regular season

[Open the live cutoff dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Top five with features and decision rules](horizon-top-five.csv) · [Every contract, issue and coverage gap](horizon-fixtures.csv)

| Forecast cutoff | Market | Season-selected policy | Correct / graded | Accuracy | Matched Kalshi | Missing finals | More correct for 70% |
|---|---|---|---:|---:|---:|---:|---:|
| T−5 days | Winner | interactions ExtraTrees from 2020 · 25% football blend with corrected-book fallback | 40/55 | 72.73% | 40/55 | 7 | 0 |
| T−5 days | Spread | book, opponent graph and form ridge from 2020 · score means with corrected-book fallback | 24/45 | 53.33% | 24/45 | 17 | 8 |
| T−5 days | Total | book and form ridge from 2020 · score means with corrected-book fallback | 30/47 | 63.83% | 20/47 | 15 | 3 |
| T−1 day | Winner | book and form ridge from 2020 · 55% confidence gate with corrected-book fallback | 43/62 | 69.35% | 43/62 | 0 | 1 |
| T−1 day | Spread | Joint148 book_form ridge since 2020 · Football score advantage of 3 points | 30/57 | 52.63% | 28/57 | 5 | 10 |
| T−1 day | Total | book and form ExtraTrees from 2020 · reverse local curve with corrected-book fallback | 33/62 | 53.23% | 29/62 | 0 | 11 |
| T−1 hour | Winner | football ExtraTrees from 2020 · 55% confidence gate with corrected-book fallback | 43/62 | 69.35% | 43/62 | 0 | 1 |
| T−1 hour | Spread | interactions ExtraTrees from 2020 · global settlement probability | 31/57 | 54.39% | 25/57 | 5 | 9 |
| T−1 hour | Total | book and form ridge from 2020 · 51.5% confidence gate | 30/62 | 48.39% | 26/62 | 0 | 14 |
| Just before T−15 | Winner | forecast-only preseason stack | 43/62 | 69.35% | 43/62 | 0 | 1 |
| Just before T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 38/62 | 61.29% | 36/62 | 0 | 6 |
| Just before T−15 | Total | team_h84_s8_m2 | 34/62 | 54.84% | 29/62 | 0 | 10 |
| Exact T−15 | Winner | forecast-only preseason stack | 41/60 | 68.33% | 41/60 | 2 | 1 |
| Exact T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 26/40 | 65.00% | 27/40 | 22 | 2 |
| Exact T−15 | Total | earlier_season/pooled_opponents/ridge_2016 | 27/43 | 62.79% | 22/43 | 19 | 4 |

Season-selected rules stay fixed across weeks. The top-five file also ranks the policies on each week’s own contracts. Each total uses graded 2026 games and a matched Kalshi reference. Historical model choices are retrospective.


| Date (PT) | Game | Status | Away score | Home score |
|---|---|---|---:|---:|
| 2026-10-13 | Delaware at Middle Tennessee | completed | 30.0 | 33.0 |
| 2026-10-13 | Florida International at Jacksonville State | completed | 24.0 | 27.0 |
| 2026-10-14 | Kennesaw State at Missouri State | completed | 21.0 | 24.0 |
| 2026-10-14 | Western Kentucky at Sam Houston | completed | 16.0 | 3.0 |
| 2026-10-15 | East Carolina at UAB | completed | 17.0 | 30.0 |
| 2026-10-15 | Georgia Southern at Old Dominion | completed | 23.0 | 15.0 |
| 2026-10-15 | Colorado State at Texas State | completed | 27.0 | 66.0 |
| 2026-10-16 | Memphis at Tulane | completed | 17.0 | 31.0 |
| 2026-10-16 | Washington at Purdue | completed | 38.0 | 26.0 |
| 2026-10-16 | App State at Coastal Carolina | completed | 35.0 | 32.0 |
| 2026-10-17 | Mississippi State at LSU | completed | 0.0 | 31.0 |
| 2026-10-17 | Florida at Texas | completed | 27.0 | 24.0 |
| 2026-10-17 | Cincinnati at West Virginia | completed | 42.0 | 45.0 |
| 2026-10-17 | Kansas at Kansas State | completed | 24.0 | 35.0 |
| 2026-10-17 | Charleston Southern at Clemson | completed | 0.0 | 37.0 |
| 2026-10-17 | Pittsburgh at Boston College | completed | 21.0 | 27.0 |
| 2026-10-17 | Virginia at SMU | completed | 13.0 | 23.0 |
| 2026-10-17 | Ohio State at Indiana | completed | 19.0 | 15.0 |
| 2026-10-17 | Northwestern at Michigan State | completed | 24.0 | 21.0 |
| 2026-10-17 | Florida Atlantic at Army | completed | 24.0 | 56.0 |
| 2026-10-17 | Ball State at Bowling Green | completed | 32.0 | 31.0 |
| 2026-10-17 | Georgia State at James Madison | completed | 22.0 | 49.0 |
| 2026-10-17 | Rutgers at Maryland | completed | 37.0 | 30.0 |
| 2026-10-17 | The Citadel at Texas A&M | completed | 0.0 | 41.0 |
| 2026-10-17 | Charlotte at Temple | completed | 38.0 | 31.0 |
| 2026-10-17 | Massachusetts at Buffalo | completed | 18.0 | 25.0 |
| 2026-10-17 | Western Michigan at Central Michigan | completed | 21.0 | 14.0 |
| 2026-10-17 | Auburn at Georgia | completed | 27.0 | 24.0 |
| 2026-10-17 | Missouri at Ole Miss | completed | 3.0 | 31.0 |
| 2026-10-17 | Alabama at Tennessee | completed | 10.0 | 26.0 |
| 2026-10-17 | Arizona State at Texas Tech | completed | 25.0 | 53.0 |
| 2026-10-17 | Georgia Tech at Virginia Tech | completed | 24.0 | 34.0 |
| 2026-10-17 | North Carolina at Duke | completed | 24.0 | 20.0 |
| 2026-10-17 | Penn State at Michigan | completed | 18.0 | 21.0 |
| 2026-10-17 | Northern Illinois at Wyoming | completed | 23.0 | 41.0 |
| 2026-10-17 | UNLV at Air Force | completed | 31.0 | 41.0 |
| 2026-10-17 | Toledo at Eastern Michigan | completed | 34.0 | 14.0 |
| 2026-10-17 | Akron at Miami (OH) | completed | 14.0 | 34.0 |
| 2026-10-17 | Tulsa at Rice | completed | 38.0 | 17.0 |
| 2026-10-17 | Troy at Louisiana | completed | 6.0 | 33.0 |
| 2026-10-17 | Washington State at Oregon State | completed | 30.0 | 48.0 |
| 2026-10-17 | Arkansas at Vanderbilt | completed | 31.0 | 21.0 |
| 2026-10-17 | TCU at Baylor | completed | 17.0 | 6.0 |
| 2026-10-17 | Florida State at Miami | completed | 35.0 | 43.0 |
| 2026-10-17 | Kent State at South Florida | completed | 2.0 | 29.0 |
| 2026-10-17 | Nevada at North Dakota State | completed | 17.0 | 31.0 |
| 2026-10-17 | Arkansas State at Southern Miss | completed | 23.0 | 13.0 |
| 2026-10-17 | Kentucky at Oklahoma | completed | 21.0 | 13.0 |
| 2026-10-17 | Notre Dame at BYU | completed | 24.0 | 28.0 |
| 2026-10-17 | Oklahoma State at Houston | completed | 32.0 | 35.0 |
| 2026-10-17 | Elon at Stanford | completed | 7.0 | 34.0 |
| 2026-10-17 | Louisville at Syracuse | completed | 34.0 | 26.0 |
| 2026-10-17 | Wisconsin at UCLA | completed | 7.0 | 17.0 |
| 2026-10-17 | Navy at UTSA | completed | 34.0 | 38.0 |
| 2026-10-17 | Louisiana Tech at UL Monroe | completed | 24.0 | 0.0 |
| 2026-10-17 | San José State at UTEP | completed | 24.0 | 11.0 |
| 2026-10-17 | Ohio at Sacramento State | completed | 48.0 | 7.0 |
| 2026-10-17 | Utah at Colorado | completed | 27.0 | 24.0 |
| 2026-10-17 | Wake Forest at California | completed | 41.0 | 7.0 |
| 2026-10-17 | Fresno State at San Diego State | completed | 23.0 | 26.0 |
| 2026-10-17 | New Mexico at Hawai'i | completed | 21.0 | 10.0 |
| 2026-10-17 | Nebraska at Oregon | completed | 14.0 | 17.0 |
