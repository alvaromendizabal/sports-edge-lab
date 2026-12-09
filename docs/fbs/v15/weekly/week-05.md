# Week 5 · Regular season

[Open the live cutoff dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Top five with features and decision rules](horizon-top-five.csv) · [Every contract, issue and coverage gap](horizon-fixtures.csv)

| Forecast cutoff | Market | Season-selected policy | Correct / graded | Accuracy | Matched Kalshi | Missing finals | More correct for 70% |
|---|---|---|---:|---:|---:|---:|---:|
| T−5 days | Winner | interactions ExtraTrees from 2020 · 25% football blend with corrected-book fallback | 27/36 | 75.00% | 27/36 | 23 | 0 |
| T−5 days | Spread | book, opponent graph and form ridge from 2020 · score means with corrected-book fallback | 16/28 | 57.14% | 12/28 | 31 | 4 |
| T−5 days | Total | book and form ridge from 2020 · score means with corrected-book fallback | 17/31 | 54.84% | 12/31 | 28 | 5 |
| T−1 day | Winner | book and form ridge from 2020 · 55% confidence gate with corrected-book fallback | 43/57 | 75.44% | 42/57 | 2 | 0 |
| T−1 day | Spread | Joint148 book_form ridge since 2020 · Football score advantage of 3 points | 27/50 | 54.00% | 30/50 | 9 | 8 |
| T−1 day | Total | book and form ExtraTrees from 2020 · reverse local curve with corrected-book fallback | 35/57 | 61.40% | 31/57 | 2 | 5 |
| T−1 hour | Winner | football ExtraTrees from 2020 · 55% confidence gate with corrected-book fallback | 43/57 | 75.44% | 42/57 | 2 | 0 |
| T−1 hour | Spread | interactions ExtraTrees from 2020 · global settlement probability | 24/50 | 48.00% | 20/50 | 9 | 11 |
| T−1 hour | Total | book and form ridge from 2020 · 51.5% confidence gate | 29/57 | 50.88% | 34/57 | 2 | 11 |
| Just before T−15 | Winner | forecast-only preseason stack | 45/59 | 76.27% | 45/59 | 0 | 0 |
| Just before T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 31/59 | 52.54% | 31/59 | 0 | 11 |
| Just before T−15 | Total | team_h84_s8_m2 | 32/59 | 54.24% | 31/59 | 0 | 10 |
| Exact T−15 | Winner | forecast-only preseason stack | 43/57 | 75.44% | 43/57 | 2 | 0 |
| Exact T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 23/42 | 54.76% | 17/42 | 17 | 7 |
| Exact T−15 | Total | earlier_season/pooled_opponents/ridge_2016 | 26/39 | 66.67% | 23/39 | 20 | 2 |

Season-selected rules stay fixed across weeks. The top-five file also ranks the policies on each week’s own contracts. Each total uses graded 2026 games and a matched Kalshi reference. Historical model choices are retrospective.


| Date (PT) | Game | Status | Away score | Home score |
|---|---|---|---:|---:|
| 2026-10-01 | Western Kentucky at New Mexico State | completed | 13.0 | 34.0 |
| 2026-10-01 | North Texas at Tulsa | completed | 45.0 | 44.0 |
| 2026-10-02 | Pittsburgh at Virginia Tech | completed | 35.0 | 33.0 |
| 2026-10-02 | Liberty at Delaware | completed | 30.0 | 14.0 |
| 2026-10-02 | Penn State at Northwestern | completed | 13.0 | 34.0 |
| 2026-10-03 | Memphis at Charlotte | completed | 59.0 | 8.0 |
| 2026-10-03 | Alabama at Mississippi State | completed | 56.0 | 23.0 |
| 2026-10-03 | Middle Tennessee at Kansas | completed | 0.0 | 55.0 |
| 2026-10-03 | UCF at Houston | completed | 17.0 | 27.0 |
| 2026-10-03 | West Virginia at Iowa State | completed | 42.0 | 45.0 |
| 2026-10-03 | Boston College at SMU | completed | 16.0 | 25.0 |
| 2026-10-03 | Notre Dame at North Carolina | completed | 37.0 | 26.0 |
| 2026-10-03 | Stanford at Wake Forest | completed | 3.0 | 57.0 |
| 2026-10-03 | Syracuse at UConn | completed | 42.0 | 41.0 |
| 2026-10-03 | Michigan at Minnesota | completed | 14.0 | 20.0 |
| 2026-10-03 | Navy at Air Force | completed | 9.0 | 14.0 |
| 2026-10-03 | Michigan State at Wisconsin | completed | 3.0 | 31.0 |
| 2026-10-03 | Vanderbilt at Georgia | completed | 14.0 | 38.0 |
| 2026-10-03 | Western Michigan at Buffalo | completed | 20.0 | 17.0 |
| 2026-10-03 | Toledo at Ball State | completed | 39.0 | 24.0 |
| 2026-10-03 | Florida at Missouri | completed | 17.0 | 45.0 |
| 2026-10-03 | Auburn at Tennessee | completed | 14.0 | 24.0 |
| 2026-10-03 | California at UNLV | completed | 31.0 | 39.0 |
| 2026-10-03 | Louisville at NC State | completed | 28.0 | 31.0 |
| 2026-10-03 | Virginia at Florida State | completed | 7.0 | 38.0 |
| 2026-10-03 | Ohio State at Iowa | completed | 31.0 | 14.0 |
| 2026-10-03 | Samford at UAB | completed | 14.0 | 33.0 |
| 2026-10-03 | Wyoming at North Dakota State | completed | 0.0 | 28.0 |
| 2026-10-03 | Akron at Central Michigan | completed | 17.0 | 41.0 |
| 2026-10-03 | Eastern Michigan at Massachusetts | completed | 38.0 | 14.0 |
| 2026-10-03 | Ohio at Kent State | completed | 13.0 | 10.0 |
| 2026-10-03 | Bowling Green at Miami (OH) | completed | 24.0 | 20.0 |
| 2026-10-03 | Old Dominion at Georgia State | completed | 10.0 | 42.0 |
| 2026-10-03 | Marshall at James Madison | completed | 17.0 | 45.0 |
| 2026-10-03 | Maryland at Nebraska | completed | 23.0 | 48.0 |
| 2026-10-03 | UTEP at New Mexico | completed | 7.0 | 61.0 |
| 2026-10-03 | Kentucky at South Carolina | completed | 35.0 | 34.0 |
| 2026-10-03 | Purdue at Illinois | completed | 24.0 | 17.0 |
| 2026-10-03 | Oregon State at Colorado State | completed | 56.0 | 26.0 |
| 2026-10-03 | Texas Southern at Florida Atlantic | completed | 10.0 | 66.0 |
| 2026-10-03 | Arkansas at Texas A&M | completed | 7.0 | 34.0 |
| 2026-10-03 | BYU at TCU | completed | 17.0 | 10.0 |
| 2026-10-03 | UTSA at Rice | completed | 16.0 | 14.0 |
| 2026-10-03 | Georgia Southern at Coastal Carolina | completed | 31.0 | 24.0 |
| 2026-10-03 | UL Monroe at South Alabama | completed | 35.0 | 52.0 |
| 2026-10-03 | Texas Tech at Colorado | completed | 29.0 | 7.0 |
| 2026-10-03 | Miami at Clemson | completed | 41.0 | 13.0 |
| 2026-10-03 | Washington at USC | completed | 21.0 | 25.0 |
| 2026-10-03 | Utah State at Boise State | completed | 18.0 | 37.0 |
| 2026-10-03 | Temple at South Florida | completed | 17.0 | 13.0 |
| 2026-10-03 | Army at Louisiana Tech | completed | 29.0 | 31.0 |
| 2026-10-03 | McNeese at LSU | completed | 14.0 | 63.0 |
| 2026-10-03 | Indiana at Rutgers | completed | 47.0 | 15.0 |
| 2026-10-03 | Arkansas State at Louisiana | completed | 20.0 | 23.0 |
| 2026-10-03 | Fresno State at Washington State | completed | 26.0 | 6.0 |
| 2026-10-03 | Baylor at Arizona State | completed | 55.0 | 19.0 |
| 2026-10-03 | Texas State at San Diego State | completed | 29.0 | 31.0 |
| 2026-10-03 | Cincinnati at Arizona | completed | 7.0 | 34.0 |
| 2026-10-03 | San José State at Hawai'i | completed | 20.0 | 16.0 |
