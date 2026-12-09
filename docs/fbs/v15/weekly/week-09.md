# Week 9 · Regular season

[Open the live cutoff dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Top five with features and decision rules](horizon-top-five.csv) · [Every contract, issue and coverage gap](horizon-fixtures.csv)

| Forecast cutoff | Market | Season-selected policy | Correct / graded | Accuracy | Matched Kalshi | Missing finals | More correct for 70% |
|---|---|---|---:|---:|---:|---:|---:|
| T−5 days | Winner | interactions ExtraTrees from 2020 · 25% football blend | 40/52 | 76.92% | 40/52 | 4 | 0 |
| T−5 days | Spread | book and form ridge from 2020 · 51.5% confidence gate | 29/48 | 60.42% | 24/48 | 8 | 5 |
| T−5 days | Total | book and form ridge from 2020 · score means | 26/52 | 50.00% | 28/52 | 4 | 11 |
| T−1 day | Winner | Joint score law with current and earlier prices | 42/54 | 77.78% | 41/54 | 2 | 0 |
| T−1 day | Spread | Earlier-week native-price gradient boosting · 50% residual correction | 23/50 | 46.00% | 24/50 | 6 | 12 |
| T−1 day | Total | book and form ExtraTrees from 2020 · reverse local curve | 28/54 | 51.85% | 31/54 | 2 | 10 |
| T−1 hour | Winner | football ExtraTrees from 2020 · 55% confidence gate | 42/54 | 77.78% | 43/54 | 2 | 0 |
| T−1 hour | Spread | interactions ExtraTrees from 2020 · global settlement probability | 26/50 | 52.00% | 25/50 | 6 | 9 |
| T−1 hour | Total | book and form ridge from 2020 · 51.5% confidence gate | 33/54 | 61.11% | 28/54 | 2 | 5 |
| Just before T−15 | Winner | forecast-only preseason stack | 44/56 | 78.57% | 45/56 | 0 | 0 |
| Just before T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 36/56 | 64.29% | 28/56 | 0 | 4 |
| Just before T−15 | Total | team_h84_s8_m2 | 31/56 | 55.36% | 24/56 | 0 | 9 |
| Exact T−15 | Winner | forecast-only preseason stack | 44/56 | 78.57% | 45/56 | 0 | 0 |
| Exact T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 30/45 | 66.67% | 23/45 | 11 | 2 |
| Exact T−15 | Total | earlier_season/pooled_opponents/ridge_2016 | 22/40 | 55.00% | 19/40 | 16 | 6 |

Season-selected rules stay fixed across weeks. The top-five file also ranks the policies on each week’s own contracts. Each total uses graded 2026 games and a matched Kalshi reference. Historical model choices are retrospective.

<details><summary>Earlier T−15 release and fixture evidence</summary>

[All weeks](README.md) · [Previous week](week-08.md) · [Next week](week-10.md)

2026-10-27 through 2026-10-31 Pacific · 56 fixtures · 56 finals · NCAA schedule.

| Market, same saved model | Latest at or before T−15 | Matched Kalshi | Exact T−15 | Matched Kalshi |
|---|---:|---:|---:|---:|
| Winner · Preseason winner stack | 44/56 | 45/56 | 44/56 | 45/56 |
| Spread · Confidence-gated joint margin | 27/56 | 28/56 | 23/45 | 23/45 |
| Total · Team scoring residual | 31/56 | 24/56 | 23/40 | 19/40 |


## Registered top five

<details><summary>Latest at or before T−15</summary>

| Market | Rank | Model and policy | Correct / graded | Accuracy | Matched Kalshi |
|---|---:|---|---:|---:|---:|
| Winner | 1 | Archived football probability · <code>earlier_season/best_opponent/none</code> | 47/56 | 83.9% | 45/56 |
| Winner | 1 | Historical probability pool · <code>earlier_season/best_opponent/online_pools</code> | 47/56 | 83.9% | 45/56 |
| Winner | 1 | Football ridge model · <code>earlier_season/best_opponent/ridge_2016</code> | 47/56 | 83.9% | 45/56 |
| Winner | 1 | Football ridge model · <code>earlier_season/best_opponent/ridge_2020</code> | 47/56 | 83.9% | 45/56 |
| Winner | 1 | Archived football probability · <code>earlier_week/best_opponent/draftkings_score_cdf</code> | 47/56 | 83.9% | 45/56 |
| Spread | 1 | Archived football probability · <code>s157:1,0,3:6:0:disagree_gross</code> | 36/56 | 64.3% | 28/56 |
| Spread | 1 | Archived football probability · <code>s157:1,0,3:9:0:disagree_gross</code> | 36/56 | 64.3% | 28/56 |
| Spread | 1 | Archived football probability · <code>s157:1,0,3:9:3:disagree_gross</code> | 36/56 | 64.3% | 28/56 |
| Spread | 1 | Archived football probability · <code>s157:2,0,2:4:3:disagree_gross</code> | 36/56 | 64.3% | 28/56 |
| Spread | 1 | Archived football probability · <code>s157:2,0,2:6:0:disagree_gross</code> | 36/56 | 64.3% | 28/56 |
| Total | 1 | Archived football probability · <code>disagreement</code> | 33/56 | 58.9% | 24/56 |
| Total | 2 | Team points adjustment · <code>points_s8_clip0_center0_m2</code> | 32/56 | 57.1% | 24/56 |
| Total | 2 | Team points adjustment · <code>points_s8_clip0_center1_m2</code> | 32/56 | 57.1% | 24/56 |
| Total | 2 | Team residual adjustment · <code>team_h28_s24_m2</code> | 32/56 | 57.1% | 24/56 |
| Total | 2 | Team residual adjustment · <code>team_h28_s2_m0.5</code> | 32/56 | 57.1% | 24/56 |

</details>

<details><summary>Verified exact T−15</summary>

| Market | Rank | Model and policy | Correct / graded | Accuracy | Matched Kalshi |
|---|---:|---|---:|---:|---:|
| Winner | 1 | Archived football probability · <code>earlier_season/best_opponent/none</code> | 47/56 | 83.9% | 45/56 |
| Winner | 1 | Historical probability pool · <code>earlier_season/best_opponent/online_pools</code> | 47/56 | 83.9% | 45/56 |
| Winner | 1 | Football ridge model · <code>earlier_season/best_opponent/ridge_2016</code> | 47/56 | 83.9% | 45/56 |
| Winner | 1 | Football ridge model · <code>earlier_season/best_opponent/ridge_2020</code> | 47/56 | 83.9% | 45/56 |
| Winner | 1 | Archived football probability · <code>earlier_week/best_opponent/draftkings_score_cdf</code> | 47/56 | 83.9% | 45/56 |
| Spread | 1 | Archived football probability · <code>s157:1,0,3:6:0:disagree_gross</code> | 30/45 | 66.7% | 23/45 |
| Spread | 1 | Archived football probability · <code>s157:1,0,3:9:0:disagree_gross</code> | 30/45 | 66.7% | 23/45 |
| Spread | 1 | Archived football probability · <code>s157:1,0,3:9:3:disagree_gross</code> | 30/45 | 66.7% | 23/45 |
| Spread | 1 | Archived football probability · <code>s157:2,0,2:6:0:disagree_gross</code> | 30/45 | 66.7% | 23/45 |
| Spread | 1 | Archived football probability · <code>s157:2,0,2:9:0:disagree_gross</code> | 30/45 | 66.7% | 23/45 |
| Total | 1 | Archived football probability · <code>disagreement</code> | 26/40 | 65.0% | 19/40 |
| Total | 2 | Team residual adjustment · <code>team residual 28d/24/0.5</code> | 24/40 | 60.0% | 19/40 |
| Total | 2 | Team residual adjustment · <code>team_h28_s24_m0.5</code> | 24/40 | 60.0% | 19/40 |
| Total | 2 | Confidence-gated football ridge model · <code>conf_0505_curve__ridge2020_point</code> | 24/40 | 60.0% | 19/40 |
| Total | 2 | Confidence-gated football tree ensemble · <code>conf_0505_curve__trees2020_point</code> | 24/40 | 60.0% | 19/40 |

</details>

Each entry represents a distinct full-season set of signed calls. The dashboard gives input features, policy rules, registration aliases and the number tied at fifth. Scores use held 2026 outcomes. [Live FBS dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Whole-season top five](top-five.csv)

## All games

| Game and kickoff | Final score or status | Reviewed spread-model points and earlier forecast | Winner pick | Signed spread pick | Total pick |
|---|---|---|---|---|---|
| Delaware vs. Western Kentucky · Oct 27, 16:00:00 PT | 35–21 (away–home) | Delaware 27.1 · Western Kentucky 28.7 · <details><summary>Earlier score forecast</summary>Delaware 20.5 · Western Kentucky 33.1 · Western Kentucky 79.5% · Earlier score model · V148 football ridge, local score distribution</details> | Western Kentucky · wrong | Delaware +2.5 · correct | Under 55.5 · wrong |
| Sam Houston vs. Missouri State · Oct 27, 17:00:00 PT | 3–24 (away–home) | Sam Houston 22.9 · Missouri State 29.6 · <details><summary>Earlier score forecast</summary>Sam Houston 23.0 · Missouri State 27.4 · Missouri State 59.9% · Earlier score model · V148 football ridge, local score distribution</details> | Missouri State · correct | Missouri State -5.5 · correct | Under 51.5 · correct |
| Kennesaw State vs. Middle Tennessee · Oct 28, 16:00:00 PT | 44–28 (away–home) | Kennesaw State 26.2 · Middle Tennessee 25.7 · <details><summary>Earlier score forecast</summary>Kennesaw State 25.9 · Middle Tennessee 23.6 · Kennesaw State 57.8% · Earlier score model · V148 football ridge, local score distribution</details> | Middle Tennessee · wrong | Middle Tennessee +1.5 · wrong | Under 49.5 · wrong |
| Jacksonville State vs. New Mexico State · Oct 28, 17:00:00 PT | 24–0 (away–home) | Jacksonville State 27.1 · New Mexico State 24.6 · <details><summary>Earlier score forecast</summary>Jacksonville State 28.6 · New Mexico State 24.0 · Jacksonville State 61.8% · Earlier score model · V148 football ridge, local score distribution</details> | Jacksonville State · correct | New Mexico State +3.5 · wrong | Over 50.5 · wrong |
| Florida Atlantic vs. North Texas · Oct 29, 16:30:00 PT | 41–48 (away–home) | Florida Atlantic 31.1 · North Texas 46.2 · <details><summary>Earlier score forecast</summary>Florida Atlantic 26.1 · North Texas 45.9 · North Texas 91.0% · Earlier score model · V148 football ridge, local score distribution</details> | North Texas · correct | North Texas -14.5 · wrong | Over 79.5 · correct |
| Troy vs. James Madison · Oct 29, 16:30:00 PT | 24–21 (away–home) | Troy 16.2 · James Madison 36.6 · <details><summary>Earlier score forecast</summary>Troy 14.8 · James Madison 39.0 · James Madison 94.7% · Earlier score model · V148 football ridge, local score distribution</details> | James Madison · wrong | James Madison -17.5 · wrong | Under 51.5 · correct |
| Tulane vs. Charlotte · Oct 30, 16:00:00 PT | 38–31 (away–home) | Tulane 28.7 · Charlotte 20.6 · <details><summary>Earlier score forecast</summary>Tulane 33.5 · Charlotte 14.2 · Tulane 86.6% · Earlier score model · V148 football ridge, local score distribution</details> | Tulane · correct | Tulane -7.5 · wrong | Over 47.5 · correct |
| Baylor vs. UCF · Oct 30, 16:30:00 PT | 41–9 (away–home) | Baylor 25.9 · UCF 24.2 · <details><summary>Earlier score forecast</summary>Baylor 23.1 · UCF 28.9 · UCF 64.0% · Earlier score model · V148 football ridge, local score distribution</details> | Baylor · correct | UCF +2.5 · wrong | Under 49.5 · wrong |
| Kent State vs. Sacramento State · Oct 30, 19:30:00 PT | 10–31 (away–home) | Kent State 27.1 · Sacramento State 21.2 · <details><summary>Earlier score forecast</summary>Kent State 25.8 · Sacramento State 22.9 · Kent State 61.2% · Earlier score model · V148 football ridge, local score distribution</details> | Kent State · wrong | Sacramento State +7.5 · correct | Under 47.5 · correct |
| Arizona vs. Texas Tech · Oct 31, 09:00:00 PT | 26–34 (away–home) | Arizona 25.3 · Texas Tech 29.3 · <details><summary>Earlier score forecast</summary>Arizona 21.4 · Texas Tech 33.5 · Texas Tech 77.6% · Earlier score model · V148 football ridge, local score distribution</details> | Texas Tech · correct | Texas Tech -3.5 · correct | Over 54.5 · correct |
| California vs. NC State · Oct 31, 09:00:00 PT | 10–31 (away–home) | California 23.4 · NC State 33.1 · <details><summary>Earlier score forecast</summary>California 22.2 · NC State 32.5 · NC State 71.1% · Earlier score model · V148 football ridge, local score distribution</details> | NC State · correct | NC State -9.5 · correct | Over 56.5 · wrong |
| SMU vs. Syracuse · Oct 31, 09:00:00 PT | 27–30 (away–home) | SMU 33.6 · Syracuse 25.4 · <details><summary>Earlier score forecast</summary>SMU 30.1 · Syracuse 24.8 · SMU 60.6% · Earlier score model · V148 football ridge, local score distribution</details> | SMU · wrong | SMU -7.5 · wrong | Over 58.5 · wrong |
| Boston College vs. Duke · Oct 31, 09:00:00 PT | 2–47 (away–home) | Boston College 22.8 · Duke 29.9 · <details><summary>Earlier score forecast</summary>Boston College 16.3 · Duke 32.8 · Duke 85.4% · Earlier score model · V148 football ridge, local score distribution</details> | Duke · correct | Boston College +7.5 · wrong | Under 49.5 · correct |
| Illinois vs. Maryland · Oct 31, 09:00:00 PT | 20–17 (away–home) | Illinois 28.4 · Maryland 26.1 · <details><summary>Earlier score forecast</summary>Illinois 30.1 · Maryland 27.3 · Illinois 57.1% · Earlier score model · V148 football ridge, local score distribution</details> | Illinois · correct | Illinois -2.5 · correct | Over 53.5 · wrong |
| Notre Dame vs. Navy · Oct 31, 09:00:00 PT | 35–13 (away–home) | Notre Dame 43.5 · Navy 12.8 · <details><summary>Earlier score forecast</summary>Notre Dame 37.3 · Navy 15.1 · Notre Dame 90.7% · Earlier score model · V148 football ridge, local score distribution</details> | Notre Dame · correct | Notre Dame -30.5 · wrong | Over 54.5 · wrong |
| UAB vs. South Florida · Oct 31, 09:00:00 PT | 10–30 (away–home) | UAB 18.3 · South Florida 26.2 · <details><summary>Earlier score forecast</summary>UAB 15.8 · South Florida 34.8 · South Florida 91.9% · Earlier score model · V148 football ridge, local score distribution</details> | South Florida · correct | South Florida -7.5 · correct | Under 44.5 · correct |
| Bowling Green vs. Western Michigan · Oct 31, 09:00:00 PT | 10–23 (away–home) | Bowling Green 15.7 · Western Michigan 30.4 · <details><summary>Earlier score forecast</summary>Bowling Green 14.8 · Western Michigan 30.3 · Western Michigan 83.5% · Earlier score model · V148 football ridge, local score distribution</details> | Western Michigan · correct | Western Michigan -14.5 · wrong | Over 44.5 · wrong |
| Wisconsin vs. Iowa · Oct 31, 09:10:00 PT | 0–30 (away–home) | Wisconsin 17.8 · Iowa 20.4 · <details><summary>Earlier score forecast</summary>Wisconsin 18.5 · Iowa 23.2 · Iowa 57.7% · Earlier score model · V160 eight-game football team scores</details> | Iowa · correct | Iowa -2.5 · correct | Under 34.5 · correct |
| Michigan vs. Rutgers · Oct 31, 09:30:00 PT | 28–21 (away–home) | Michigan 32.7 · Rutgers 16.9 · <details><summary>Earlier score forecast</summary>Michigan 28.9 · Rutgers 22.8 · Michigan 64.6% · Earlier score model · V148 football ridge, local score distribution</details> | Michigan · correct | Rutgers +16.5 · correct | Under 47.5 · wrong |
| Auburn vs. Ole Miss · Oct 31, 09:45:00 PT | 15–45 (away–home) | Auburn 22.4 · Ole Miss 34.9 · <details><summary>Earlier score forecast</summary>Auburn 19.3 · Ole Miss 34.1 · Ole Miss 86.0% · Earlier score model · V148 football ridge, local score distribution</details> | Ole Miss · correct | Ole Miss -10.5 · correct | Over 58.5 · correct |
| Marshall vs. Old Dominion · Oct 31, 10:00:00 PT | 36–23 (away–home) | Marshall 24.5 · Old Dominion 22.6 · <details><summary>Earlier score forecast</summary>Marshall 20.7 · Old Dominion 27.8 · Old Dominion 70.5% · Earlier score model · V148 football ridge, local score distribution</details> | Marshall · correct | Old Dominion +2.5 · wrong | Under 45.5 · wrong |
| Kansas State vs. Colorado · Oct 31, 11:00:00 PT | 24–27 (away–home) | Kansas State 21.7 · Colorado 26.0 · <details><summary>Earlier score forecast</summary>Kansas State 27.9 · Colorado 22.1 · Kansas State 62.4% · Earlier score model · V148 football ridge, local score distribution</details> | Colorado · correct | Colorado -3.5 · wrong | Over 46.5 · correct |
| Coastal Carolina vs. Georgia State · Oct 31, 11:00:00 PT | 31–20 (away–home) | Coastal Carolina 25.3 · Georgia State 29.7 · <details><summary>Earlier score forecast</summary>Coastal Carolina 24.5 · Georgia State 33.5 · Georgia State 62.4% · Earlier score model · V148 football ridge, local score distribution</details> | Georgia State · wrong | Georgia State -3.5 · wrong | Under 56.5 · correct |
| UConn vs. Air Force · Oct 31, 12:00:00 PT | 26–35 (away–home) | UConn 25.5 · Air Force 27.8 · <details><summary>Earlier score forecast</summary>UConn 26.6 · Air Force 30.3 · Air Force 55.6% · Earlier score model · V148 football ridge, local score distribution</details> | Air Force · correct | Air Force -1.5 · correct | Under 52.5 · wrong |
| Temple vs. East Carolina · Oct 31, 12:00:00 PT | 9–17 (away–home) | Temple 24.7 · East Carolina 28.9 · <details><summary>Earlier score forecast</summary>Temple 19.8 · East Carolina 31.9 · East Carolina 74.8% · Earlier score model · V148 football ridge, local score distribution</details> | East Carolina · correct | Temple +4.5 · wrong | Under 51.5 · correct |
| Louisiana Tech vs. South Alabama · Oct 31, 12:00:00 PT | 35–20 (away–home) | Louisiana Tech 31.7 · South Alabama 26.5 · <details><summary>Earlier score forecast</summary>Louisiana Tech 30.5 · South Alabama 32.7 · South Alabama 53.4% · Earlier score model · V148 football ridge, local score distribution</details> | Louisiana Tech · correct | South Alabama +6.5 · wrong | Over 58.5 · wrong |
| Stanford vs. Louisville · Oct 31, 12:15:00 PT | 24–52 (away–home) | Stanford 17.3 · Louisville 41.1 · <details><summary>Earlier score forecast</summary>Stanford 15.2 · Louisville 42.7 · Louisville 98.1% · Earlier score model · V148 football ridge, local score distribution</details> | Louisville · correct | Louisville -21.5 · correct | Over 60.5 · correct |
| Florida vs. Georgia · Oct 31, 12:30:00 PT | 8–27 (away–home) | Florida 22.1 · Georgia 34.1 · <details><summary>Earlier score forecast</summary>Florida 22.2 · Georgia 34.1 · Georgia 76.4% · Earlier score model · V148 football ridge, local score distribution</details> | Georgia · correct | Georgia -11.5 · correct | Over 56.5 · wrong |
| Arizona State vs. BYU · Oct 31, 12:30:00 PT | 20–27 (away–home) | Arizona State 16.1 · BYU 33.4 · <details><summary>Earlier score forecast</summary>Arizona State 18.1 · BYU 34.7 · BYU 86.3% · Earlier score model · V148 football ridge, local score distribution</details> | BYU · correct | BYU -16.5 · wrong | Over 46.5 · correct |
| Kansas vs. TCU · Oct 31, 12:30:00 PT | 16–22 (away–home) | Kansas 20.4 · TCU 27.2 · <details><summary>Earlier score forecast</summary>Kansas 20.3 · TCU 29.5 · TCU 73.0% · Earlier score model · V148 football ridge, local score distribution</details> | TCU · correct | TCU -6.5 · wrong | Under 46.5 · correct |
| Minnesota vs. Indiana · Oct 31, 12:30:00 PT | 16–23 (away–home) | Minnesota 10.9 · Indiana 31.8 · <details><summary>Earlier score forecast</summary>Minnesota 9.7 · Indiana 38.0 · Indiana 97.8% · Earlier score model · V148 football ridge, local score distribution</details> | Indiana · correct | Indiana -20.5 · wrong | Under 41.5 · correct |
| Northwestern vs. Oregon · Oct 31, 12:30:00 PT | 26–34 (away–home) | Northwestern 22.6 · Oregon 26.8 · <details><summary>Earlier score forecast</summary>Northwestern 19.0 · Oregon 33.4 · Oregon 84.2% · Earlier score model · V148 football ridge, local score distribution</details> | Oregon · correct | Northwestern +4.5 · wrong | Over 46.5 · correct |
| Colorado State vs. Utah State · Oct 31, 12:30:00 PT | 14–31 (away–home) | Colorado State 25.5 · Utah State 34.8 · <details><summary>Earlier score forecast</summary>Colorado State 24.0 · Utah State 33.2 · Utah State 65.2% · Earlier score model · V148 football ridge, local score distribution</details> | Utah State · correct | Colorado State +9.5 · wrong | Under 62.5 · correct |
| UTEP vs. North Dakota State · Oct 31, 12:30:00 PT | 7–31 (away–home) | UTEP 10.9 · North Dakota State 35.4 · <details><summary>Earlier score forecast</summary>UTEP 7.3 · North Dakota State 37.5 · North Dakota State 98.4% · Earlier score model · V148 football ridge, local score distribution</details> | North Dakota State · correct | North Dakota State -23.5 · correct | Under 44.5 · correct |
| Florida International vs. Liberty · Oct 31, 12:30:00 PT | 10–49 (away–home) | Florida International 16.8 · Liberty 31.0 · <details><summary>Earlier score forecast</summary>Florida International 16.8 · Liberty 29.2 · Liberty 81.7% · Earlier score model · V148 football ridge, local score distribution</details> | Liberty · correct | Liberty -13.5 · correct | Under 46.5 · wrong |
| Southern Miss vs. UL Monroe · Oct 31, 12:30:00 PT | 35–21 (away–home) | Southern Miss 29.7 · UL Monroe 25.8 · <details><summary>Earlier score forecast</summary>Southern Miss 30.5 · UL Monroe 24.3 · Southern Miss 61.5% · Earlier score model · V148 football ridge, local score distribution</details> | Southern Miss · correct | Southern Miss -3.5 · correct | Under 55.5 · wrong |
| Utah vs. Cincinnati · Oct 31, 12:45:00 PT | 49–25 (away–home) | Utah 30.5 · Cincinnati 25.1 · <details><summary>Earlier score forecast</summary>Utah 34.1 · Cincinnati 23.2 · Utah 81.7% · Earlier score model · V148 football ridge, local score distribution</details> | Utah · correct | Cincinnati +7.5 · wrong | Over 56.5 · correct |
| Virginia vs. Wake Forest · Oct 31, 12:45:00 PT | 7–51 (away–home) | Virginia 17.3 · Wake Forest 31.9 · <details><summary>Earlier score forecast</summary>Virginia 19.6 · Wake Forest 30.9 · Wake Forest 75.5% · Earlier score model · V148 football ridge, local score distribution</details> | Wake Forest · correct | Wake Forest -11.5 · correct | Under 48.5 · wrong |
| New Mexico vs. San José State · Oct 31, 13:00:00 PT | 21–16 (away–home) | New Mexico 28.5 · San José State 15.3 · <details><summary>Earlier score forecast</summary>New Mexico 30.8 · San José State 20.4 · New Mexico 77.6% · Earlier score model · V148 football ridge, local score distribution</details> | New Mexico · correct | San José State +14.5 · correct | Under 42.5 · correct |
| South Carolina vs. Oklahoma · Oct 31, 13:15:00 PT | 42–25 (away–home) | South Carolina 20.2 · Oklahoma 24.9 · <details><summary>Earlier score forecast</summary>South Carolina 21.8 · Oklahoma 26.0 · Oklahoma 67.1% · Earlier score model · V148 football ridge, local score distribution</details> | Oklahoma · wrong | Oklahoma -3.5 · wrong | Under 44.5 · wrong |
| Purdue vs. Penn State · Oct 31, 13:15:00 PT | 17–31 (away–home) | Purdue 22.0 · Penn State 33.0 · <details><summary>Earlier score forecast</summary>Purdue 16.9 · Penn State 37.7 · Penn State 92.5% · Earlier score model · V148 football ridge, local score distribution</details> | Penn State · correct | Penn State -10.5 · correct | Over 56.5 · wrong |
| Nevada vs. UCLA · Oct 31, 13:15:00 PT | 0–27 (away–home) | Nevada 10.1 · UCLA 33.9 · <details><summary>Earlier score forecast</summary>Nevada 15.6 · UCLA 34.5 · UCLA 91.3% · Earlier score model · V148 football ridge, local score distribution</details> | UCLA · correct | UCLA -21.5 · correct | Under 43.5 · correct |
| App State vs. Georgia Southern · Oct 31, 15:30:00 PT | 3–19 (away–home) | App State 24.4 · Georgia Southern 30.6 · <details><summary>Earlier score forecast</summary>App State 22.8 · Georgia Southern 30.4 · Georgia Southern 64.6% · Earlier score model · V148 football ridge, local score distribution</details> | Georgia Southern · correct | App State +6.5 · wrong | Over 53.5 · wrong |
| Oklahoma State vs. Iowa State · Oct 31, 16:00:00 PT | 49–51 (away–home) | Oklahoma State 32.8 · Iowa State 24.6 · <details><summary>Earlier score forecast</summary>Oklahoma State 22.4 · Iowa State 31.4 · Iowa State 70.2% · Earlier score model · V148 football ridge, local score distribution</details> | Oklahoma State · wrong | Iowa State +9.5 · correct | Over 58.5 · correct |
| Clemson vs. Florida State · Oct 31, 16:00:00 PT | 36–24 (away–home) | Clemson 22.6 · Florida State 29.3 · <details><summary>Earlier score forecast</summary>Clemson 22.1 · Florida State 28.8 · Florida State 66.8% · Earlier score model · V148 football ridge, local score distribution</details> | Florida State · wrong | Florida State -5.5 · wrong | Under 50.5 · wrong |
| Washington State vs. San Diego State · Oct 31, 16:00:00 PT | 20–26 (away–home) | Washington State 23.0 · San Diego State 25.9 · <details><summary>Earlier score forecast</summary>Washington State 24.7 · San Diego State 23.2 · Washington State 56.2% · Earlier score model · V148 football ridge, local score distribution</details> | San Diego State · correct | San Diego State -2.5 · correct | Over 47.5 · wrong |
| Mississippi State vs. Texas · Oct 31, 16:30:00 PT | 3–31 (away–home) | Mississippi State 15.3 · Texas 36.8 · <details><summary>Earlier score forecast</summary>Mississippi State 19.3 · Texas 35.6 · Texas 83.9% · Earlier score model · V148 football ridge, local score distribution</details> | Texas · correct | Texas -20.5 · correct | Under 49.5 · correct |
| Georgia Tech vs. Pittsburgh · Oct 31, 16:30:00 PT | 11–34 (away–home) | Georgia Tech 23.2 · Pittsburgh 31.5 · <details><summary>Earlier score forecast</summary>Georgia Tech 20.9 · Pittsburgh 32.3 · Pittsburgh 73.6% · Earlier score model · V148 football ridge, local score distribution</details> | Pittsburgh · correct | Georgia Tech +9.5 · wrong | Over 54.5 · wrong |
| Miami vs. North Carolina · Oct 31, 16:30:00 PT | 38–35 (away–home) | Miami 33.3 · North Carolina 20.2 · <details><summary>Earlier score forecast</summary>Miami 34.1 · North Carolina 18.0 · Miami 84.2% · Earlier score model · V148 football ridge, local score distribution</details> | Miami · correct | North Carolina +13.5 · correct | Over 51.5 · correct |
| Ohio State vs. USC · Oct 31, 16:30:00 PT | 18–30 (away–home) | Ohio State 28.7 · USC 22.9 · <details><summary>Earlier score forecast</summary>Ohio State 33.3 · USC 22.6 · Ohio State 83.5% · Earlier score model · V148 football ridge, local score distribution</details> | Ohio State · wrong | USC +6.5 · correct | Over 50.5 · wrong |
| Missouri vs. Arkansas · Oct 31, 16:45:00 PT | 34–10 (away–home) | Missouri 29.3 · Arkansas 20.3 · <details><summary>Earlier score forecast</summary>Missouri 27.5 · Arkansas 21.6 · Missouri 60.9% · Earlier score model · V148 football ridge, local score distribution</details> | Missouri · correct | Arkansas +10.5 · wrong | Under 48.5 · correct |
| Washington vs. Nebraska · Oct 31, 17:00:00 PT | 17–10 (away–home) | Washington 21.8 · Nebraska 30.1 · <details><summary>Earlier score forecast</summary>Washington 20.5 · Nebraska 29.3 · Nebraska 71.7% · Earlier score model · V148 football ridge, local score distribution</details> | Nebraska · wrong | Nebraska -7.5 · wrong | Under 50.5 · correct |
| Army vs. Memphis · Oct 31, 17:00:00 PT | 22–49 (away–home) | Army 25.6 · Memphis 32.5 · <details><summary>Earlier score forecast</summary>Army 24.3 · Memphis 30.5 · Memphis 60.2% · Earlier score model · V148 football ridge, local score distribution</details> | Memphis · correct | Memphis -6.5 · correct | Over 59.5 · correct |
| Texas State vs. Boise State · Oct 31, 19:00:00 PT | 45–46 (away–home) | Texas State 25.5 · Boise State 36.9 · <details><summary>Earlier score forecast</summary>Texas State 25.4 · Boise State 38.6 · Boise State 82.3% · Earlier score model · V148 football ridge, local score distribution</details> | Boise State · correct | Boise State -10.5 · wrong | Over 64.5 · correct |
| Northern Illinois vs. UNLV · Oct 31, 19:30:00 PT | 24–31 (away–home) | Northern Illinois 16.4 · UNLV 38.8 · <details><summary>Earlier score forecast</summary>Northern Illinois 15.4 · UNLV 34.5 · UNLV 91.9% · Earlier score model · V148 football ridge, local score distribution</details> | UNLV · correct | UNLV -21.5 · wrong | Under 56.5 · correct |
| Oregon State vs. Fresno State · Oct 31, 20:00:00 PT | 22–38 (away–home) | Oregon State 30.7 · Fresno State 26.1 · <details><summary>Earlier score forecast</summary>Oregon State 26.8 · Fresno State 28.2 · Oregon State 55.3% · Earlier score model · V148 football ridge, local score distribution</details> | Oregon State · wrong | Fresno State +6.5 · correct | Under 56.5 · wrong |

<details><summary>Forecast clocks, market quote and issue times, model IDs and exact-pair proof for each game</summary>

| Game | Market | Policy / score source | Quote, PT | Issued, PT | Market evidence |
|---|---|---|---|---|---|
| Delaware vs. Western Kentucky | Score forecast | V148 football ridge, local score distribution | Input Oct 27, 15:00:00 PT | — | archived pregame-input replay |
| Delaware vs. Western Kentucky | Winner | forecast-only preseason stack | Oct 27, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Delaware vs. Western Kentucky | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 27, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Delaware vs. Western Kentucky | Total | team_h84_s8_m2 | Oct 27, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Sam Houston vs. Missouri State | Score forecast | V148 football ridge, local score distribution | Input Oct 27, 16:00:00 PT | — | archived pregame-input replay |
| Sam Houston vs. Missouri State | Winner | forecast-only preseason stack | Oct 27, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Sam Houston vs. Missouri State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 27, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Sam Houston vs. Missouri State | Total | team_h84_s8_m2 | Oct 27, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kennesaw State vs. Middle Tennessee | Score forecast | V148 football ridge, local score distribution | Input Oct 28, 15:00:00 PT | — | archived pregame-input replay |
| Kennesaw State vs. Middle Tennessee | Winner | forecast-only preseason stack | Oct 28, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kennesaw State vs. Middle Tennessee | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 28, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kennesaw State vs. Middle Tennessee | Total | team_h84_s8_m2 | Oct 28, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Jacksonville State vs. New Mexico State | Score forecast | V148 football ridge, local score distribution | Input Oct 28, 16:00:00 PT | — | archived pregame-input replay |
| Jacksonville State vs. New Mexico State | Winner | forecast-only preseason stack | Oct 28, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Jacksonville State vs. New Mexico State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 28, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Jacksonville State vs. New Mexico State | Total | team_h84_s8_m2 | Oct 28, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida Atlantic vs. North Texas | Score forecast | V148 football ridge, local score distribution | Input Oct 29, 15:30:00 PT | — | archived pregame-input replay |
| Florida Atlantic vs. North Texas | Winner | forecast-only preseason stack | Oct 29, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida Atlantic vs. North Texas | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 29, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida Atlantic vs. North Texas | Total | team_h84_s8_m2 | Oct 29, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Troy vs. James Madison | Score forecast | V148 football ridge, local score distribution | Input Oct 29, 15:30:00 PT | — | archived pregame-input replay |
| Troy vs. James Madison | Winner | forecast-only preseason stack | Oct 29, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Troy vs. James Madison | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 29, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Troy vs. James Madison | Total | team_h84_s8_m2 | Oct 29, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Tulane vs. Charlotte | Score forecast | V148 football ridge, local score distribution | Input Oct 30, 15:00:00 PT | — | archived pregame-input replay |
| Tulane vs. Charlotte | Winner | forecast-only preseason stack | Oct 30, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tulane vs. Charlotte | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 30, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tulane vs. Charlotte | Total | team_h84_s8_m2 | Oct 30, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Baylor vs. UCF | Score forecast | V148 football ridge, local score distribution | Input Oct 30, 15:30:00 PT | — | archived pregame-input replay |
| Baylor vs. UCF | Winner | forecast-only preseason stack | Oct 30, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Baylor vs. UCF | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 30, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Baylor vs. UCF | Total | team_h84_s8_m2 | Oct 30, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kent State vs. Sacramento State | Score forecast | V148 football ridge, local score distribution | Input Oct 30, 18:30:00 PT | — | archived pregame-input replay |
| Kent State vs. Sacramento State | Winner | forecast-only preseason stack | Oct 30, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kent State vs. Sacramento State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 30, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Kent State vs. Sacramento State | Total | team_h84_s8_m2 | Oct 30, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arizona vs. Texas Tech | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 08:00:00 PT | — | archived pregame-input replay |
| Arizona vs. Texas Tech | Winner | forecast-only preseason stack | Oct 31, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arizona vs. Texas Tech | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arizona vs. Texas Tech | Total | team_h84_s8_m2 | Oct 31, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| California vs. NC State | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 08:00:00 PT | — | archived pregame-input replay |
| California vs. NC State | Winner | forecast-only preseason stack | Oct 31, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| California vs. NC State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| California vs. NC State | Total | team_h84_s8_m2 | Oct 31, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| SMU vs. Syracuse | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 08:00:00 PT | — | archived pregame-input replay |
| SMU vs. Syracuse | Winner | forecast-only preseason stack | Oct 31, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| SMU vs. Syracuse | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| SMU vs. Syracuse | Total | team_h84_s8_m2 | Oct 31, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Boston College vs. Duke | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 08:00:00 PT | — | archived pregame-input replay |
| Boston College vs. Duke | Winner | forecast-only preseason stack | Oct 31, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Boston College vs. Duke | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Boston College vs. Duke | Total | team_h84_s8_m2 | Oct 31, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Illinois vs. Maryland | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 08:00:00 PT | — | archived pregame-input replay |
| Illinois vs. Maryland | Winner | forecast-only preseason stack | Oct 31, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Illinois vs. Maryland | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Illinois vs. Maryland | Total | team_h84_s8_m2 | Oct 31, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Notre Dame vs. Navy | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 08:00:00 PT | — | archived pregame-input replay |
| Notre Dame vs. Navy | Winner | forecast-only preseason stack | Oct 31, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Notre Dame vs. Navy | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Notre Dame vs. Navy | Total | team_h84_s8_m2 | Oct 31, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UAB vs. South Florida | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 08:00:00 PT | — | archived pregame-input replay |
| UAB vs. South Florida | Winner | forecast-only preseason stack | Oct 31, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UAB vs. South Florida | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UAB vs. South Florida | Total | team_h84_s8_m2 | Oct 31, 08:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Bowling Green vs. Western Michigan | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 08:00:00 PT | — | archived pregame-input replay |
| Bowling Green vs. Western Michigan | Winner | forecast-only preseason stack | Oct 31, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Bowling Green vs. Western Michigan | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Bowling Green vs. Western Michigan | Total | team_h84_s8_m2 | Oct 31, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wisconsin vs. Iowa | Score forecast | V160 eight-game football team scores | Input Oct 25, 17:00:00 PT | — | chronological held-week reconstruction |
| Wisconsin vs. Iowa | Winner | forecast-only preseason stack | Oct 31, 08:55:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wisconsin vs. Iowa | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 08:55:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wisconsin vs. Iowa | Total | team_h84_s8_m2 | Oct 31, 08:55:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Michigan vs. Rutgers | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 08:30:00 PT | — | archived pregame-input replay |
| Michigan vs. Rutgers | Winner | forecast-only preseason stack | Oct 31, 09:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Michigan vs. Rutgers | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 09:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Michigan vs. Rutgers | Total | team_h84_s8_m2 | Oct 31, 09:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Auburn vs. Ole Miss | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 08:45:00 PT | — | archived pregame-input replay |
| Auburn vs. Ole Miss | Winner | forecast-only preseason stack | Oct 31, 09:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Auburn vs. Ole Miss | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 09:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Auburn vs. Ole Miss | Total | team_h84_s8_m2 | Oct 31, 09:30:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Marshall vs. Old Dominion | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 09:00:00 PT | — | archived pregame-input replay |
| Marshall vs. Old Dominion | Winner | forecast-only preseason stack | Oct 31, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| Marshall vs. Old Dominion | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Marshall vs. Old Dominion | Total | team_h84_s8_m2 | Oct 31, 09:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Kansas State vs. Colorado | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 10:00:00 PT | — | archived pregame-input replay |
| Kansas State vs. Colorado | Winner | forecast-only preseason stack | Oct 31, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kansas State vs. Colorado | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kansas State vs. Colorado | Total | team_h84_s8_m2 | Oct 31, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Coastal Carolina vs. Georgia State | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 10:00:00 PT | — | archived pregame-input replay |
| Coastal Carolina vs. Georgia State | Winner | forecast-only preseason stack | Oct 31, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| Coastal Carolina vs. Georgia State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Coastal Carolina vs. Georgia State | Total | team_h84_s8_m2 | Oct 31, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UConn vs. Air Force | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 11:00:00 PT | — | archived pregame-input replay |
| UConn vs. Air Force | Winner | forecast-only preseason stack | Oct 31, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| UConn vs. Air Force | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UConn vs. Air Force | Total | team_h84_s8_m2 | Oct 31, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Temple vs. East Carolina | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 11:00:00 PT | — | archived pregame-input replay |
| Temple vs. East Carolina | Winner | forecast-only preseason stack | Oct 31, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| Temple vs. East Carolina | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 11:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Temple vs. East Carolina | Total | team_h84_s8_m2 | Oct 31, 11:44:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| Louisiana Tech vs. South Alabama | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 11:00:00 PT | — | archived pregame-input replay |
| Louisiana Tech vs. South Alabama | Winner | forecast-only preseason stack | Oct 31, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| Louisiana Tech vs. South Alabama | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisiana Tech vs. South Alabama | Total | team_h84_s8_m2 | Oct 31, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Stanford vs. Louisville | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 11:15:00 PT | — | archived pregame-input replay |
| Stanford vs. Louisville | Winner | forecast-only preseason stack | Oct 31, 12:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Stanford vs. Louisville | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 12:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Stanford vs. Louisville | Total | team_h84_s8_m2 | Oct 31, 12:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida vs. Georgia | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 11:30:00 PT | — | archived pregame-input replay |
| Florida vs. Georgia | Winner | forecast-only preseason stack | Oct 31, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida vs. Georgia | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida vs. Georgia | Total | team_h84_s8_m2 | Oct 31, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Arizona State vs. BYU | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 11:30:00 PT | — | archived pregame-input replay |
| Arizona State vs. BYU | Winner | forecast-only preseason stack | Oct 31, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arizona State vs. BYU | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arizona State vs. BYU | Total | team_h84_s8_m2 | Oct 31, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kansas vs. TCU | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 11:30:00 PT | — | archived pregame-input replay |
| Kansas vs. TCU | Winner | forecast-only preseason stack | Oct 31, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kansas vs. TCU | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Kansas vs. TCU | Total | team_h84_s8_m2 | Oct 31, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Minnesota vs. Indiana | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 11:30:00 PT | — | archived pregame-input replay |
| Minnesota vs. Indiana | Winner | forecast-only preseason stack | Oct 31, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Minnesota vs. Indiana | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Minnesota vs. Indiana | Total | team_h84_s8_m2 | Oct 31, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northwestern vs. Oregon | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 11:30:00 PT | — | archived pregame-input replay |
| Northwestern vs. Oregon | Winner | forecast-only preseason stack | Oct 31, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northwestern vs. Oregon | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Northwestern vs. Oregon | Total | team_h84_s8_m2 | Oct 31, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Colorado State vs. Utah State | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 11:30:00 PT | — | archived pregame-input replay |
| Colorado State vs. Utah State | Winner | forecast-only preseason stack | Oct 31, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Colorado State vs. Utah State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Colorado State vs. Utah State | Total | team_h84_s8_m2 | Oct 31, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| UTEP vs. North Dakota State | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 11:30:00 PT | — | archived pregame-input replay |
| UTEP vs. North Dakota State | Winner | forecast-only preseason stack | Oct 31, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| UTEP vs. North Dakota State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UTEP vs. North Dakota State | Total | team_h84_s8_m2 | Oct 31, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida International vs. Liberty | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 11:30:00 PT | — | archived pregame-input replay |
| Florida International vs. Liberty | Winner | forecast-only preseason stack | Oct 31, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida International vs. Liberty | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Florida International vs. Liberty | Total | team_h84_s8_m2 | Oct 31, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Southern Miss vs. UL Monroe | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 11:30:00 PT | — | archived pregame-input replay |
| Southern Miss vs. UL Monroe | Winner | forecast-only preseason stack | Oct 31, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Southern Miss vs. UL Monroe | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Southern Miss vs. UL Monroe | Total | team_h84_s8_m2 | Oct 31, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Utah vs. Cincinnati | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 11:45:00 PT | — | archived pregame-input replay |
| Utah vs. Cincinnati | Winner | forecast-only preseason stack | Oct 31, 12:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Utah vs. Cincinnati | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 12:30:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Utah vs. Cincinnati | Total | team_h84_s8_m2 | Oct 31, 12:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Virginia vs. Wake Forest | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 11:45:00 PT | — | archived pregame-input replay |
| Virginia vs. Wake Forest | Winner | forecast-only preseason stack | Oct 31, 12:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Virginia vs. Wake Forest | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 12:30:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Virginia vs. Wake Forest | Total | team_h84_s8_m2 | Oct 31, 12:30:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| New Mexico vs. San José State | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 12:00:00 PT | — | archived pregame-input replay |
| New Mexico vs. San José State | Winner | forecast-only preseason stack | Oct 31, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Mexico vs. San José State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Mexico vs. San José State | Total | team_h84_s8_m2 | Oct 31, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Carolina vs. Oklahoma | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 12:15:00 PT | — | archived pregame-input replay |
| South Carolina vs. Oklahoma | Winner | forecast-only preseason stack | Oct 31, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Carolina vs. Oklahoma | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Carolina vs. Oklahoma | Total | team_h84_s8_m2 | Oct 31, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Purdue vs. Penn State | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 12:15:00 PT | — | archived pregame-input replay |
| Purdue vs. Penn State | Winner | forecast-only preseason stack | Oct 31, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Purdue vs. Penn State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Purdue vs. Penn State | Total | team_h84_s8_m2 | Oct 31, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Nevada vs. UCLA | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 12:15:00 PT | — | archived pregame-input replay |
| Nevada vs. UCLA | Winner | forecast-only preseason stack | Oct 31, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Nevada vs. UCLA | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Nevada vs. UCLA | Total | team_h84_s8_m2 | Oct 31, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| App State vs. Georgia Southern | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 14:30:00 PT | — | archived pregame-input replay |
| App State vs. Georgia Southern | Winner | forecast-only preseason stack | Oct 31, 15:15:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| App State vs. Georgia Southern | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 15:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| App State vs. Georgia Southern | Total | team_h84_s8_m2 | Oct 31, 15:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Oklahoma State vs. Iowa State | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 15:00:00 PT | — | archived pregame-input replay |
| Oklahoma State vs. Iowa State | Winner | forecast-only preseason stack | Oct 31, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oklahoma State vs. Iowa State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oklahoma State vs. Iowa State | Total | team_h84_s8_m2 | Oct 31, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Clemson vs. Florida State | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 15:00:00 PT | — | archived pregame-input replay |
| Clemson vs. Florida State | Winner | forecast-only preseason stack | Oct 31, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Clemson vs. Florida State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Clemson vs. Florida State | Total | team_h84_s8_m2 | Oct 31, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Washington State vs. San Diego State | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 15:00:00 PT | — | archived pregame-input replay |
| Washington State vs. San Diego State | Winner | forecast-only preseason stack | Oct 31, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Washington State vs. San Diego State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Washington State vs. San Diego State | Total | team_h84_s8_m2 | Oct 31, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Mississippi State vs. Texas | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 15:30:00 PT | — | archived pregame-input replay |
| Mississippi State vs. Texas | Winner | forecast-only preseason stack | Oct 31, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Mississippi State vs. Texas | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Mississippi State vs. Texas | Total | team_h84_s8_m2 | Oct 31, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Georgia Tech vs. Pittsburgh | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 15:30:00 PT | — | archived pregame-input replay |
| Georgia Tech vs. Pittsburgh | Winner | forecast-only preseason stack | Oct 31, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia Tech vs. Pittsburgh | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia Tech vs. Pittsburgh | Total | team_h84_s8_m2 | Oct 31, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Miami vs. North Carolina | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 15:30:00 PT | — | archived pregame-input replay |
| Miami vs. North Carolina | Winner | forecast-only preseason stack | Oct 31, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Miami vs. North Carolina | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Miami vs. North Carolina | Total | team_h84_s8_m2 | Oct 31, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ohio State vs. USC | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 15:30:00 PT | — | archived pregame-input replay |
| Ohio State vs. USC | Winner | forecast-only preseason stack | Oct 31, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ohio State vs. USC | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ohio State vs. USC | Total | team_h84_s8_m2 | Oct 31, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Missouri vs. Arkansas | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 15:45:00 PT | — | archived pregame-input replay |
| Missouri vs. Arkansas | Winner | forecast-only preseason stack | Oct 31, 16:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Missouri vs. Arkansas | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 16:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Missouri vs. Arkansas | Total | team_h84_s8_m2 | Oct 31, 16:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Washington vs. Nebraska | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 16:00:00 PT | — | archived pregame-input replay |
| Washington vs. Nebraska | Winner | forecast-only preseason stack | Oct 31, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Washington vs. Nebraska | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Washington vs. Nebraska | Total | team_h84_s8_m2 | Oct 31, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Army vs. Memphis | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 16:00:00 PT | — | archived pregame-input replay |
| Army vs. Memphis | Winner | forecast-only preseason stack | Oct 31, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Army vs. Memphis | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Army vs. Memphis | Total | team_h84_s8_m2 | Oct 31, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas State vs. Boise State | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 18:00:00 PT | — | archived pregame-input replay |
| Texas State vs. Boise State | Winner | forecast-only preseason stack | Oct 31, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas State vs. Boise State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas State vs. Boise State | Total | team_h84_s8_m2 | Oct 31, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northern Illinois vs. UNLV | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 18:30:00 PT | — | archived pregame-input replay |
| Northern Illinois vs. UNLV | Winner | forecast-only preseason stack | Oct 31, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northern Illinois vs. UNLV | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Northern Illinois vs. UNLV | Total | team_h84_s8_m2 | Oct 31, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oregon State vs. Fresno State | Score forecast | V148 football ridge, local score distribution | Input Oct 31, 19:00:00 PT | — | archived pregame-input replay |
| Oregon State vs. Fresno State | Winner | forecast-only preseason stack | Oct 31, 19:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oregon State vs. Fresno State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 31, 19:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oregon State vs. Fresno State | Total | team_h84_s8_m2 | Oct 31, 19:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |

| Delaware vs. Western Kentucky | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 27, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Sam Houston vs. Missouri State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 27, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Kennesaw State vs. Middle Tennessee | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 28, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Jacksonville State vs. New Mexico State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 28, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Florida Atlantic vs. North Texas | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 29, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Troy vs. James Madison | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 29, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Tulane vs. Charlotte | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 30, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Baylor vs. UCF | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 30, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Kent State vs. Sacramento State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 30, 18:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Arizona vs. Texas Tech | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| California vs. NC State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| SMU vs. Syracuse | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Boston College vs. Duke | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Illinois vs. Maryland | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Notre Dame vs. Navy | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UAB vs. South Florida | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Bowling Green vs. Western Michigan | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Wisconsin vs. Iowa | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 08:00:00 PT | — | Archived point preview on superseded kickoff · source held by Dec 4, 15:21:09 PT |
| Michigan vs. Rutgers | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 08:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Auburn vs. Ole Miss | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 08:45:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Marshall vs. Old Dominion | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 09:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Kansas State vs. Colorado | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 10:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Coastal Carolina vs. Georgia State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 10:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UConn vs. Air Force | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 11:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Temple vs. East Carolina | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 11:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Louisiana Tech vs. South Alabama | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 11:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Stanford vs. Louisville | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 11:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Florida vs. Georgia | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Arizona State vs. BYU | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Kansas vs. TCU | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Minnesota vs. Indiana | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Northwestern vs. Oregon | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Colorado State vs. Utah State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UTEP vs. North Dakota State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Florida International vs. Liberty | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Southern Miss vs. UL Monroe | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Utah vs. Cincinnati | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 11:45:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Virginia vs. Wake Forest | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 11:45:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| New Mexico vs. San José State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 12:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| South Carolina vs. Oklahoma | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 12:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Purdue vs. Penn State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 12:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Nevada vs. UCLA | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 12:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| App State vs. Georgia Southern | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 14:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Oklahoma State vs. Iowa State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Clemson vs. Florida State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Washington State vs. San Diego State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Mississippi State vs. Texas | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Georgia Tech vs. Pittsburgh | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Miami vs. North Carolina | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Ohio State vs. USC | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Missouri vs. Arkansas | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 15:45:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Washington vs. Nebraska | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Army vs. Memphis | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Texas State vs. Boise State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 18:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Northern Illinois vs. UNLV | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 18:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Oregon State vs. Fresno State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 31, 19:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |

</details>

Selected model and Kalshi each choose a side on the same contract. The projected scores use the score source shown in the clock table. A missing pair remains in the fixture count.

[All weeks](README.md) · [Previous week](week-08.md) · [Next week](week-10.md)

</details>
