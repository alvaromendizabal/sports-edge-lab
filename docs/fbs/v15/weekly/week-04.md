# Week 4 · Regular season

[Open the live cutoff dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Top five with features and decision rules](horizon-top-five.csv) · [Every contract, issue and coverage gap](horizon-fixtures.csv)

| Forecast cutoff | Market | Season-selected policy | Correct / graded | Accuracy | Matched Kalshi | Missing finals | More correct for 70% |
|---|---|---|---:|---:|---:|---:|---:|
| T−5 days | Winner | interactions ExtraTrees from 2020 · 25% football blend with corrected-book fallback | 29/36 | 80.56% | 29/36 | 35 | 0 |
| T−5 days | Spread | book, opponent graph and form ridge from 2020 · score means with corrected-book fallback | 17/31 | 54.84% | 14/31 | 40 | 5 |
| T−5 days | Total | book and form ridge from 2020 · score means with corrected-book fallback | 15/36 | 41.67% | 15/36 | 35 | 11 |
| T−1 day | Winner | book and form ridge from 2020 · 55% confidence gate with corrected-book fallback | 40/48 | 83.33% | 41/48 | 23 | 0 |
| T−1 day | Spread | Joint148 book_form ridge since 2020 · Football score advantage of 3 points | 20/32 | 62.50% | 16/32 | 39 | 3 |
| T−1 day | Total | book and form ExtraTrees from 2020 · reverse local curve with corrected-book fallback | 33/48 | 68.75% | 23/48 | 23 | 1 |
| T−1 hour | Winner | football ExtraTrees from 2020 · 55% confidence gate with corrected-book fallback | 42/48 | 87.50% | 41/48 | 23 | 0 |
| T−1 hour | Spread | interactions ExtraTrees from 2020 · global settlement probability | 20/32 | 62.50% | 17/32 | 39 | 3 |
| T−1 hour | Total | book and form ridge from 2020 · 51.5% confidence gate | 26/48 | 54.17% | 22/48 | 23 | 8 |
| Just before T−15 | Winner | forecast-only preseason stack | 61/70 | 87.14% | 60/70 | 1 | 0 |
| Just before T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 36/71 | 50.70% | 35/71 | 0 | 14 |
| Just before T−15 | Total | team_h84_s8_m2 | 40/71 | 56.34% | 33/71 | 0 | 10 |
| Exact T−15 | Winner | forecast-only preseason stack | 57/66 | 86.36% | 56/66 | 5 | 0 |
| Exact T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 29/54 | 53.70% | 26/54 | 17 | 9 |
| Exact T−15 | Total | earlier_season/pooled_opponents/ridge_2016 | 27/51 | 52.94% | 24/51 | 20 | 9 |

Season-selected rules stay fixed across weeks. The top-five file also ranks the policies on each week’s own contracts. Each total uses graded 2026 games and a matched Kalshi reference. Historical model choices are retrospective.


| Date (PT) | Game | Status | Away score | Home score |
|---|---|---|---:|---:|
| 2026-09-24 | Liberty at Coastal Carolina | completed | 34.0 | 17.0 |
| 2026-09-25 | Army at Temple | completed | 21.0 | 17.0 |
| 2026-09-25 | Howard at Rutgers | completed | 7.0 | 58.0 |
| 2026-09-25 | Navy at UAB | completed | 20.0 | 24.0 |
| 2026-09-25 | Northwestern at Indiana | completed | 23.0 | 29.0 |
| 2026-09-25 | Clemson at California | completed | 24.0 | 10.0 |
| 2026-09-26 | Texas at Tennessee | completed | 20.0 | 17.0 |
| 2026-09-26 | Sam Houston at Texas Tech | completed | 14.0 | 49.0 |
| 2026-09-26 | Colorado at Baylor | completed | 13.0 | 23.0 |
| 2026-09-26 | Bucknell at Pittsburgh | completed | 0.0 | 59.0 |
| 2026-09-26 | Virginia Tech at Boston College | completed | 21.0 | 14.0 |
| 2026-09-26 | Wake Forest at Louisville | completed | 30.0 | 27.0 |
| 2026-09-26 | Illinois at Ohio State | completed | 19.0 | 42.0 |
| 2026-09-26 | San Diego State at Toledo | completed | 16.0 | 41.0 |
| 2026-09-26 | Colorado State at UTSA | completed | 45.0 | 59.0 |
| 2026-09-26 | UNLV at Akron | completed | 38.0 | 10.0 |
| 2026-09-26 | Ball State at Kent State | completed | 13.0 | 26.0 |
| 2026-09-26 | South Alabama at Kentucky | completed | 21.0 | 45.0 |
| 2026-09-26 | Lindenwood at Eastern Michigan | completed | 3.0 | 29.0 |
| 2026-09-26 | UCLA at Maryland | completed | 54.0 | 3.0 |
| 2026-09-26 | Notre Dame at Purdue | completed | 49.0 | 10.0 |
| 2026-09-26 | Northern Illinois at Georgia State | completed | 14.0 | 35.0 |
| 2026-09-26 | Central Arkansas at Florida State | completed | 7.0 | 34.0 |
| 2026-09-26 | Hawai'i at Wyoming | completed | 10.0 | 27.0 |
| 2026-09-26 | Ole Miss at Florida | completed | 28.0 | 52.0 |
| 2026-09-26 | Oklahoma at Georgia | completed | 13.0 | 41.0 |
| 2026-09-26 | TCU at UCF | completed | 13.0 | 21.0 |
| 2026-09-26 | Utah at Iowa State | completed | 31.0 | 17.0 |
| 2026-09-26 | William & Mary at Duke | completed | 7.0 | 62.0 |
| 2026-09-26 | Iowa at Michigan | completed | 20.0 | 19.0 |
| 2026-09-26 | Boise State at Western Michigan | completed | 32.0 | 7.0 |
| 2026-09-26 | UConn at Miami (OH) | completed | 21.0 | 24.0 |
| 2026-09-26 | New Mexico at New Mexico State | completed | 42.0 | 18.0 |
| 2026-09-26 | Robert Morris at Buffalo | completed | 28.0 | 31.0 |
| 2026-09-26 | Stonehill at Ohio | completed | 7.0 | 35.0 |
| 2026-09-26 | Gardner-Webb at Marshall | completed | 35.0 | 36.0 |
| 2026-09-26 | Houston at Georgia Southern | completed | 42.0 | 28.0 |
| 2026-09-26 | North Carolina Central at East Carolina | completed | 9.0 | 42.0 |
| 2026-09-26 | Vanderbilt at Auburn | completed | 15.0 | 21.0 |
| 2026-09-26 | Nebraska at Michigan State | completed | 31.0 | 13.0 |
| 2026-09-26 | Wisconsin at Penn State | completed | 24.0 | 20.0 |
| 2026-09-26 | South Florida at Bowling Green | completed | 14.0 | 6.0 |
| 2026-09-26 | Delaware at Virginia | completed | 3.0 | 42.0 |
| 2026-09-26 | Incarnate Word at Texas State | completed | 10.0 | 63.0 |
| 2026-09-26 | Long Island University at Florida International | completed | 3.0 | 20.0 |
| 2026-09-26 | James Madison at Old Dominion | completed | 46.0 | 20.0 |
| 2026-09-26 | Central Michigan at Miami | completed | 3.0 | 52.0 |
| 2026-09-26 | Louisiana at Charlotte | completed | 34.0 | 7.0 |
| 2026-09-26 | South Carolina at Alabama | completed | 18.0 | 49.0 |
| 2026-09-26 | Kansas State at Cincinnati | completed | 26.0 | 31.0 |
| 2026-09-26 | Oklahoma State at West Virginia | completed | 41.0 | 24.0 |
| 2026-09-26 | Southern Miss at Tulane | completed | 21.0 | 24.0 |
| 2026-09-26 | Kennesaw State at Arkansas State | completed | 14.0 | 17.0 |
| 2026-09-26 | Mercyhurst at Western Kentucky | completed | 7.0 | 52.0 |
| 2026-09-26 | Middle Tennessee at Jacksonville State | completed | 13.0 | 23.0 |
| 2026-09-26 | Texas A&M at LSU | completed | 6.0 | 35.0 |
| 2026-09-26 | Arizona at Washington State | completed | 34.0 | 24.0 |
| 2026-09-26 | Oregon at USC | completed | 41.0 | 27.0 |
| 2026-09-26 | Troy at Utah State | completed | 10.0 | 21.0 |
| 2026-09-26 | Houston Christian at North Texas | completed | 14.0 | 63.0 |
| 2026-09-26 | App State at NC State | completed | 31.0 | 41.0 |
| 2026-09-26 | Missouri at Mississippi State | completed | 24.0 | 31.0 |
| 2026-09-26 | Tulsa at Arkansas | completed | 6.0 | 34.0 |
| 2026-09-26 | Florida Atlantic at UL Monroe | completed | 45.0 | 17.0 |
| 2026-09-26 | Missouri State at SMU | completed | 24.0 | 34.0 |
| 2026-09-26 | Oregon State at UTEP | completed | 33.0 | 7.0 |
| 2026-09-26 | Massachusetts at Sacramento State | completed | 35.0 | 6.0 |
| 2026-09-26 | Rice at Fresno State | completed | 24.0 | 38.0 |
| 2026-09-26 | Georgia Tech at Stanford | completed | 27.0 | 34.0 |
| 2026-09-26 | Air Force at Nevada | completed | 36.0 | 33.0 |
| 2026-09-26 | Minnesota at Washington | completed | 27.0 | 24.0 |
