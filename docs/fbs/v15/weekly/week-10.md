# Week 10 · Regular season

[Open the live cutoff dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Top five with features and decision rules](horizon-top-five.csv) · [Every contract, issue and coverage gap](horizon-fixtures.csv)

| Forecast cutoff | Market | Season-selected policy | Correct / graded | Accuracy | Matched Kalshi | Missing finals | More correct for 70% |
|---|---|---|---:|---:|---:|---:|---:|
| T−5 days | Winner | interactions ExtraTrees from 2020 · 25% football blend with corrected-book fallback | 37/59 | 62.71% | 38/59 | 4 | 5 |
| T−5 days | Spread | book, opponent graph and form ridge from 2020 · score means with corrected-book fallback | 23/58 | 39.66% | 34/58 | 5 | 18 |
| T−5 days | Total | book and form ridge from 2020 · score means with corrected-book fallback | 28/58 | 48.28% | 29/58 | 5 | 13 |
| T−1 day | Winner | book and form ridge from 2020 · 55% confidence gate with corrected-book fallback | 43/62 | 69.35% | 41/62 | 1 | 1 |
| T−1 day | Spread | Joint148 book_form ridge since 2020 · Football score advantage of 3 points | 25/60 | 41.67% | 36/60 | 3 | 17 |
| T−1 day | Total | book and form ExtraTrees from 2020 · reverse local curve with corrected-book fallback | 39/62 | 62.90% | 34/62 | 1 | 5 |
| T−1 hour | Winner | football ExtraTrees from 2020 · 55% confidence gate with corrected-book fallback | 43/62 | 69.35% | 43/62 | 1 | 1 |
| T−1 hour | Spread | interactions ExtraTrees from 2020 · global settlement probability | 30/60 | 50.00% | 32/60 | 3 | 12 |
| T−1 hour | Total | book and form ridge from 2020 · 51.5% confidence gate | 34/62 | 54.84% | 38/62 | 1 | 10 |
| Just before T−15 | Winner | forecast-only preseason stack | 45/63 | 71.43% | 44/63 | 0 | 0 |
| Just before T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 30/63 | 47.62% | 30/63 | 0 | 15 |
| Just before T−15 | Total | team_h84_s8_m2 | 34/63 | 53.97% | 34/63 | 0 | 11 |
| Exact T−15 | Winner | forecast-only preseason stack | 42/59 | 71.19% | 41/59 | 4 | 0 |
| Exact T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 18/38 | 47.37% | 17/38 | 25 | 9 |
| Exact T−15 | Total | earlier_season/pooled_opponents/ridge_2016 | 25/43 | 58.14% | 23/43 | 20 | 6 |

Season-selected rules stay fixed across weeks. The top-five file also ranks the policies on each week’s own contracts. Each total uses graded 2026 games and a matched Kalshi reference. Historical model choices are retrospective.


| Date (PT) | Game | Status | Away score | Home score |
|---|---|---|---:|---:|
| 2026-11-03 | Ohio at Akron | completed | 28.0 | 20.0 |
| 2026-11-03 | Buffalo at Miami (OH) | completed | 34.0 | 31.0 |
| 2026-11-04 | Ball State at Massachusetts | completed | 30.0 | 31.0 |
| 2026-11-04 | Toledo at Sacramento State | completed | 20.0 | 17.0 |
| 2026-11-04 | Central Michigan at Eastern Michigan | completed | 35.0 | 7.0 |
| 2026-11-05 | UTSA at Florida Atlantic | completed | 29.0 | 60.0 |
| 2026-11-05 | James Madison at Southern Miss | completed | 54.0 | 23.0 |
| 2026-11-06 | Virginia Tech at SMU | completed | 28.0 | 51.0 |
| 2026-11-06 | South Florida at East Carolina | completed | 17.0 | 20.0 |
| 2026-11-06 | Nebraska at Illinois | completed | 13.0 | 24.0 |
| 2026-11-06 | New Mexico at Nevada | completed | 31.0 | 3.0 |
| 2026-11-06 | TCU at Arizona | completed | 28.0 | 29.0 |
| 2026-11-07 | Texas at Missouri | completed | 34.0 | 20.0 |
| 2026-11-07 | BYU at Utah | completed | 20.0 | 28.0 |
| 2026-11-07 | Iowa State at Baylor | completed | 31.0 | 42.0 |
| 2026-11-07 | Clemson at Syracuse | completed | 18.0 | 13.0 |
| 2026-11-07 | Florida State at Boston College | completed | 31.0 | 24.0 |
| 2026-11-07 | North Carolina at UConn | completed | 38.0 | 21.0 |
| 2026-11-07 | UCLA at Minnesota | completed | 34.0 | 20.0 |
| 2026-11-07 | Tulsa at Tulane | completed | 60.0 | 10.0 |
| 2026-11-07 | Duke at NC State | completed | 41.0 | 3.0 |
| 2026-11-07 | Maryland at Purdue | completed | 34.0 | 29.0 |
| 2026-11-07 | Arkansas at Auburn | completed | 23.0 | 26.0 |
| 2026-11-07 | Oklahoma State at Kansas State | completed | 66.0 | 28.0 |
| 2026-11-07 | Old Dominion at Coastal Carolina | completed | 21.0 | 8.0 |
| 2026-11-07 | Georgia State at App State | completed | 39.0 | 23.0 |
| 2026-11-07 | Texas A&M at South Carolina | completed | 9.0 | 17.0 |
| 2026-11-07 | UL Monroe at Arkansas State | completed | 19.0 | 17.0 |
| 2026-11-07 | Delaware at Kennesaw State | completed | 40.0 | 42.0 |
| 2026-11-07 | Alabama at LSU | completed | 31.0 | 13.0 |
| 2026-11-07 | Cincinnati at Houston | completed | 24.0 | 31.0 |
| 2026-11-07 | Merrimack at Wake Forest | completed | 0.0 | 77.0 |
| 2026-11-07 | Oregon at Ohio State | completed | 41.0 | 28.0 |
| 2026-11-07 | Penn State at Washington | completed | 28.0 | 25.0 |
| 2026-11-07 | Charlotte at UAB | completed | 12.0 | 23.0 |
| 2026-11-07 | Temple at Navy | completed | 35.0 | 42.0 |
| 2026-11-07 | Marshall at Georgia Southern | completed | 13.0 | 49.0 |
| 2026-11-07 | Western Kentucky at Middle Tennessee | completed | 42.0 | 51.0 |
| 2026-11-07 | UCF at Kansas | completed | 33.0 | 32.0 |
| 2026-11-07 | Rice at North Texas | completed | 23.0 | 52.0 |
| 2026-11-07 | Northern Illinois at San José State | completed | 19.0 | 30.0 |
| 2026-11-07 | Missouri State at Florida International | completed | 20.0 | 23.0 |
| 2026-11-07 | Louisiana Tech at Troy | completed | 41.0 | 17.0 |
| 2026-11-07 | Vanderbilt at Mississippi State | completed | 25.0 | 23.0 |
| 2026-11-07 | Rutgers at Wisconsin | completed | 10.0 | 31.0 |
| 2026-11-07 | South Alabama at Louisiana | completed | 26.0 | 28.0 |
| 2026-11-07 | Boise State at Colorado State | completed | 64.0 | 38.0 |
| 2026-11-07 | Kentucky at Tennessee | completed | 6.0 | 34.0 |
| 2026-11-07 | Sam Houston at Jacksonville State | completed | 14.0 | 47.0 |
| 2026-11-07 | Georgia at Ole Miss | completed | 42.0 | 7.0 |
| 2026-11-07 | Colorado at Arizona State | completed | 10.0 | 20.0 |
| 2026-11-07 | Louisville at Georgia Tech | completed | 44.0 | 17.0 |
| 2026-11-07 | Miami at Notre Dame | completed | 24.0 | 31.0 |
| 2026-11-07 | Michigan State at Michigan | completed | 15.0 | 6.0 |
| 2026-11-07 | Iowa at Northwestern | completed | 24.0 | 10.0 |
| 2026-11-07 | Air Force at Army | completed | 24.0 | 21.0 |
| 2026-11-07 | Oklahoma at Florida | completed | 23.0 | 7.0 |
| 2026-11-07 | Liberty at New Mexico State | completed | 30.0 | 14.0 |
| 2026-11-07 | West Virginia at Texas Tech | completed | 48.0 | 53.0 |
| 2026-11-07 | Fresno State at Utah State | completed | 10.0 | 17.0 |
| 2026-11-07 | Hawai'i at UTEP | completed | 17.0 | 14.0 |
| 2026-11-07 | Texas State at Oregon State | completed | 42.0 | 21.0 |
| 2026-11-07 | Wyoming at UNLV | completed | 41.0 | 35.0 |
