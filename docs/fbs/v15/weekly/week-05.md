# Week 5 · Regular season

[Open the live cutoff dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Top five with features and decision rules](horizon-top-five.csv) · [Every contract, issue and coverage gap](horizon-fixtures.csv)

| Forecast cutoff | Market | Season-selected policy | Correct / graded | Accuracy | Matched Kalshi | Missing finals | More correct for 70% |
|---|---|---|---:|---:|---:|---:|---:|
| T−5 days | Winner | interactions ExtraTrees from 2020 · 25% football blend | 27/36 | 75.00% | 27/36 | 23 | 0 |
| T−5 days | Spread | book and form ridge from 2020 · 51.5% confidence gate | 14/28 | 50.00% | 12/28 | 31 | 6 |
| T−5 days | Total | book and form ridge from 2020 · score means | 17/31 | 54.84% | 12/31 | 28 | 5 |
| T−1 day | Winner | Joint score law with current and earlier prices | 43/57 | 75.44% | 42/57 | 2 | 0 |
| T−1 day | Spread | Earlier-week native-price gradient boosting · 50% residual correction | 30/50 | 60.00% | 30/50 | 9 | 5 |
| T−1 day | Total | book and form ExtraTrees from 2020 · reverse local curve | 35/57 | 61.40% | 31/57 | 2 | 5 |
| T−1 hour | Winner | football ExtraTrees from 2020 · 55% confidence gate | 43/57 | 75.44% | 42/57 | 2 | 0 |
| T−1 hour | Spread | interactions ExtraTrees from 2020 · global settlement probability | 24/50 | 48.00% | 20/50 | 9 | 11 |
| T−1 hour | Total | book and form ridge from 2020 · 51.5% confidence gate | 29/57 | 50.88% | 34/57 | 2 | 11 |
| Just before T−15 | Winner | forecast-only preseason stack | 45/59 | 76.27% | 45/59 | 0 | 0 |
| Just before T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 31/59 | 52.54% | 31/59 | 0 | 11 |
| Just before T−15 | Total | team_h84_s8_m2 | 32/59 | 54.24% | 31/59 | 0 | 10 |
| Exact T−15 | Winner | forecast-only preseason stack | 43/57 | 75.44% | 43/57 | 2 | 0 |
| Exact T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 23/42 | 54.76% | 17/42 | 17 | 7 |
| Exact T−15 | Total | earlier_season/pooled_opponents/ridge_2016 | 26/39 | 66.67% | 23/39 | 20 | 2 |

Season-selected rules stay fixed across weeks. The top-five file also ranks the policies on each week’s own contracts. Each total uses graded 2026 games and a matched Kalshi reference. Historical model choices are retrospective.

<details><summary>Earlier T−15 release and fixture evidence</summary>

[All weeks](README.md) · [Previous week](week-04.md) · [Next week](week-06.md)

2026-10-01 through 2026-10-03 Pacific · 59 fixtures · 59 finals · NCAA schedule.

| Market, same saved model | Latest at or before T−15 | Matched Kalshi | Exact T−15 | Matched Kalshi |
|---|---:|---:|---:|---:|
| Winner · Preseason winner stack | 45/59 | 45/59 | 43/57 | 43/57 |
| Spread · Confidence-gated joint margin | 32/59 | 31/59 | 23/42 | 17/42 |
| Total · Team scoring residual | 32/59 | 31/59 | 19/39 | 23/39 |


## Registered top five

<details><summary>Latest at or before T−15</summary>

| Market | Rank | Model and policy | Correct / graded | Accuracy | Matched Kalshi |
|---|---:|---|---:|---:|---:|
| Winner | 1 | Team residual adjustment · <code>team residual 28d/2/1</code> | 48/59 | 81.4% | 45/59 |
| Winner | 1 | Team residual adjustment · <code>team residual 28d/8/2</code> | 48/59 | 81.4% | 45/59 |
| Winner | 1 | Team residual adjustment · <code>team_h28_s2_m1</code> | 48/59 | 81.4% | 45/59 |
| Winner | 1 | Team residual adjustment · <code>team_h28_s8_m2</code> | 48/59 | 81.4% | 45/59 |
| Winner | 5 | Earlier-settled model election · <code>earlier-settled weekly election</code> | 47/59 | 79.7% | 45/59 |
| Spread | 1 | Joint margin model · <code>joint_margin_20e57eb5c548</code> | 38/59 | 64.4% | 31/59 |
| Spread | 1 | Team points adjustment · <code>points_s24_clip0_center0_m1</code> | 38/59 | 64.4% | 31/59 |
| Spread | 1 | Team points adjustment · <code>points_s8_clip0_center0_m0.5</code> | 38/59 | 64.4% | 31/59 |
| Spread | 1 | Confidence-gated team points adjustment · <code>conf_0515_curve__v160_points8</code> | 38/59 | 64.4% | 31/59 |
| Spread | 1 | Confidence-gated archived football score distribution · <code>conf_0525_kalshi__dk_bias_saved_cdf</code> | 38/59 | 64.4% | 31/59 |
| Total | 1 | Historical probability pool · <code>earlier_week/pooled_opponents/team_score_transfer</code> | 38/59 | 64.4% | 31/59 |
| Total | 2 | Archived football probability · <code>earlier_week/best_opponent/nfl_total_transfer</code> | 37/59 | 62.7% | 31/59 |
| Total | 2 | Archived football probability · <code>earlier_week/best_opponent/none</code> | 37/59 | 62.7% | 31/59 |
| Total | 2 | Football ridge model · <code>earlier_week/best_opponent/ridge_2016</code> | 37/59 | 62.7% | 31/59 |
| Total | 2 | Archived football probability · <code>earlier_week/best_opponent/team_score_transfer</code> | 37/59 | 62.7% | 31/59 |

</details>

<details><summary>Verified exact T−15</summary>

| Market | Rank | Model and policy | Correct / graded | Accuracy | Matched Kalshi |
|---|---:|---|---:|---:|---:|
| Winner | 1 | Team residual adjustment · <code>team residual 28d/2/1</code> | 46/57 | 80.7% | 43/57 |
| Winner | 1 | Team residual adjustment · <code>team residual 28d/8/2</code> | 46/57 | 80.7% | 43/57 |
| Winner | 1 | Team residual adjustment · <code>team_h28_s2_m1</code> | 46/57 | 80.7% | 43/57 |
| Winner | 1 | Team residual adjustment · <code>team_h28_s8_m2</code> | 46/57 | 80.7% | 43/57 |
| Winner | 5 | Earlier-settled model election · <code>earlier-settled weekly election</code> | 45/57 | 78.9% | 43/57 |
| Spread | 1 | Historical probability pool · <code>earlier_week/pooled_opponents/native_control</code> | 29/42 | 69.0% | 17/42 |
| Spread | 2 | Football ridge model · <code>ridge2020/drop_score/64</code> | 28/42 | 66.7% | 17/42 |
| Spread | 2 | Football ridge model · <code>ridge2020/drop_score/64</code> | 28/42 | 66.7% | 17/42 |
| Spread | 2 | Archived football probability · <code>earlier_week/best_opponent/native_control</code> | 28/42 | 66.7% | 17/42 |
| Spread | 5 | Team points adjustment · <code>points_s2_clip0_center0_m2</code> | 27/42 | 64.3% | 17/42 |
| Total | 1 | Historical probability pool · <code>earlier_week/pooled_opponents/earlier_side_models</code> | 27/39 | 69.2% | 23/39 |
| Total | 1 | Historical probability pool · <code>earlier_week/pooled_opponents/team_score_transfer</code> | 27/39 | 69.2% | 23/39 |
| Total | 3 | Historical probability pool · <code>earlier_season/pooled_opponents/ridge_2016</code> | 26/39 | 66.7% | 23/39 |
| Total | 3 | Historical probability pool · <code>earlier_week/pooled_opponents/native_blends</code> | 26/39 | 66.7% | 23/39 |
| Total | 3 | Historical probability pool · <code>earlier_week/pooled_opponents/nfl_total_transfer</code> | 26/39 | 66.7% | 23/39 |

</details>

Each entry represents a distinct full-season set of signed calls. The dashboard gives input features, policy rules, registration aliases and the number tied at fifth. Scores use held 2026 outcomes. [Live FBS dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Whole-season top five](top-five.csv)

## All games

| Game and kickoff | Final score or status | Reviewed spread-model points and earlier forecast | Winner pick | Signed spread pick | Total pick |
|---|---|---|---|---|---|
| Western Kentucky vs. New Mexico State · Oct 1, 17:00:00 PT | 13–34 (away–home) | Western Kentucky 26.6 · New Mexico State 29.4 · <details><summary>Earlier score forecast</summary>Western Kentucky 24.6 · New Mexico State 28.6 · New Mexico State 58.4% · Earlier score model · V148 football ridge, local score distribution</details> | New Mexico State · correct | New Mexico State -1.5 · correct | Over 56.5 · wrong |
| North Texas vs. Tulsa · Oct 1, 18:00:00 PT | 45–44 (away–home) | North Texas 28.7 · Tulsa 27.1 · <details><summary>Earlier score forecast</summary>North Texas 30.7 · Tulsa 27.8 · North Texas 57.1% · Earlier score model · V148 football ridge, local score distribution</details> | North Texas · correct | Tulsa +2.5 · correct | Under 56.5 · wrong |
| Pittsburgh vs. Virginia Tech · Oct 2, 16:00:00 PT | 35–33 (away–home) | Pittsburgh 25.5 · Virginia Tech 28.8 · <details><summary>Earlier score forecast</summary>Pittsburgh 23.6 · Virginia Tech 32.2 · Virginia Tech 65.2% · Earlier score model · V148 football ridge, local score distribution</details> | Virginia Tech · wrong | Virginia Tech -1.5 · wrong | Under 54.5 · wrong |
| Liberty vs. Delaware · Oct 2, 16:00:00 PT | 30–14 (away–home) | Liberty 29.9 · Delaware 23.6 · <details><summary>Earlier score forecast</summary>Liberty 24.3 · Delaware 27.7 · Delaware 56.2% · Earlier score model · V148 football ridge, local score distribution</details> | Liberty · correct | Delaware +7.5 · wrong | Under 51.5 · correct |
| Penn State vs. Northwestern · Oct 2, 17:00:00 PT | 13–34 (away–home) | Penn State 24.8 · Northwestern 23.0 · <details><summary>Earlier score forecast</summary>Penn State 29.1 · Northwestern 19.0 · Penn State 71.7% · Earlier score model · V148 football ridge, local score distribution</details> | Penn State · wrong | Northwestern +2.5 · correct | Over 47.5 · wrong |
| Memphis vs. Charlotte · Oct 3, 08:00:00 PT | 59–8 (away–home) | Memphis 36.5 · Charlotte 16.8 · <details><summary>Earlier score forecast</summary>Memphis 34.5 · Charlotte 20.8 · Memphis 85.4% · Earlier score model · V148 football ridge, local score distribution</details> | Memphis · correct | Memphis -17.5 · correct | Under 52.5 · wrong |
| Alabama vs. Mississippi State · Oct 3, 09:00:00 PT | 56–23 (away–home) | Alabama 32.3 · Mississippi State 27.7 · <details><summary>Earlier score forecast</summary>Alabama 32.2 · Mississippi State 29.5 · Alabama 57.8% · Earlier score model · V148 football ridge, local score distribution</details> | Alabama · correct | Mississippi State +5.5 · wrong | Over 62.5 · correct |
| Middle Tennessee vs. Kansas · Oct 3, 09:00:00 PT | 0–55 (away–home) | Middle Tennessee 15.3 · Kansas 36.3 · <details><summary>Earlier score forecast</summary>Middle Tennessee 19.1 · Kansas 35.1 · Kansas 86.3% · Earlier score model · V148 football ridge, local score distribution</details> | Kansas · correct | Kansas -20.5 · correct | Under 50.5 · wrong |
| UCF vs. Houston · Oct 3, 09:00:00 PT | 17–27 (away–home) | UCF 19.9 · Houston 31.0 · <details><summary>Earlier score forecast</summary>UCF 23.5 · Houston 31.2 · Houston 66.1% · Earlier score model · V148 football ridge, local score distribution</details> | Houston · correct | Houston -10.5 · wrong | Over 50.5 · wrong |
| West Virginia vs. Iowa State · Oct 3, 09:00:00 PT | 42–45 (away–home) | West Virginia 24.8 · Iowa State 28.3 · <details><summary>Earlier score forecast</summary>West Virginia 19.9 · Iowa State 34.0 · Iowa State 85.4% · Earlier score model · V148 football ridge, local score distribution</details> | Iowa State · correct | Iowa State -2.5 · correct | Over 53.5 · correct |
| Boston College vs. SMU · Oct 3, 09:00:00 PT | 16–25 (away–home) | Boston College 16.2 · SMU 38.6 · <details><summary>Earlier score forecast</summary>Boston College 13.7 · SMU 39.1 · SMU 95.7% · Earlier score model · V148 football ridge, local score distribution</details> | SMU · correct | SMU -21.5 · wrong | Under 55.5 · correct |
| Notre Dame vs. North Carolina · Oct 3, 09:00:00 PT | 37–26 (away–home) | Notre Dame 33.8 · North Carolina 13.7 · <details><summary>Earlier score forecast</summary>Notre Dame 31.5 · North Carolina 17.3 · Notre Dame 79.8% · Earlier score model · V148 football ridge, local score distribution</details> | Notre Dame · correct | North Carolina +21.5 · correct | Over 45.5 · correct |
| Stanford vs. Wake Forest · Oct 3, 09:00:00 PT | 3–57 (away–home) | Stanford 19.9 · Wake Forest 34.4 · <details><summary>Earlier score forecast</summary>Stanford 17.4 · Wake Forest 34.9 · Wake Forest 88.2% · Earlier score model · V148 football ridge, local score distribution</details> | Wake Forest · correct | Wake Forest -14.5 · correct | Over 54.5 · correct |
| Syracuse vs. UConn · Oct 3, 09:00:00 PT | 42–41 (away–home) | Syracuse 29.2 · UConn 22.6 · <details><summary>Earlier score forecast</summary>Syracuse 23.3 · UConn 33.7 · UConn 70.8% · Earlier score model · V148 football ridge, local score distribution</details> | Syracuse · correct | Syracuse -6.5 · wrong | Under 51.5 · wrong |
| Michigan vs. Minnesota · Oct 3, 09:00:00 PT | 14–20 (away–home) | Michigan 23.6 · Minnesota 19.0 · <details><summary>Earlier score forecast</summary>Michigan 23.8 · Minnesota 21.4 · Michigan 54.7% · Earlier score model · V148 football ridge, local score distribution</details> | Michigan · wrong | Minnesota +6.5 · correct | Under 41.5 · correct |
| Navy vs. Air Force · Oct 3, 09:00:00 PT | 9–14 (away–home) | Navy 21.4 · Air Force 25.1 · <details><summary>Earlier score forecast</summary>Navy 26.9 · Air Force 26.8 · Navy 59.6% · Earlier score model · V148 football ridge, local score distribution</details> | Air Force · correct | Air Force -2.5 · correct | Over 45.5 · wrong |
| Michigan State vs. Wisconsin · Oct 3, 09:30:00 PT | 3–31 (away–home) | Michigan State 18.0 · Wisconsin 27.7 · <details><summary>Earlier score forecast</summary>Michigan State 19.7 · Wisconsin 26.4 · Wisconsin 70.8% · Earlier score model · V148 football ridge, local score distribution</details> | Wisconsin · correct | Wisconsin -7.5 · correct | Under 43.5 · correct |
| Vanderbilt vs. Georgia · Oct 3, 09:45:00 PT | 14–38 (away–home) | Vanderbilt 12.3 · Georgia 39.0 · <details><summary>Earlier score forecast</summary>Vanderbilt 18.3 · Georgia 41.8 · Georgia 93.8% · Earlier score model · V148 football ridge, local score distribution</details> | Georgia · correct | Georgia -24.5 · wrong | Over 48.5 · correct |
| Western Michigan vs. Buffalo · Oct 3, 10:00:00 PT | 20–17 (away–home) | Western Michigan 29.5 · Buffalo 18.1 · <details><summary>Earlier score forecast</summary>Western Michigan 28.9 · Buffalo 21.4 · Western Michigan 68.0% · Earlier score model · V148 football ridge, local score distribution</details> | Western Michigan · correct | Buffalo +11.5 · correct | Over 45.5 · wrong |
| Toledo vs. Ball State · Oct 3, 11:00:00 PT | 39–24 (away–home) | Toledo 36.8 · Ball State 16.8 · <details><summary>Earlier score forecast</summary>Toledo 36.6 · Ball State 19.9 · Toledo 86.3% · Earlier score model · V148 football ridge, local score distribution</details> | Toledo · correct | Ball State +20.5 · correct | Over 52.5 · correct |
| Florida vs. Missouri · Oct 3, 12:30:00 PT | 17–45 (away–home) | Florida 30.8 · Missouri 26.4 · <details><summary>Earlier score forecast</summary>Florida 25.8 · Missouri 29.9 · Missouri 56.5% · Earlier score model · V148 football ridge, local score distribution</details> | Florida · wrong | Missouri +5.5 · correct | Over 57.5 · correct |
| Auburn vs. Tennessee · Oct 3, 12:30:00 PT | 14–24 (away–home) | Auburn 24.4 · Tennessee 31.1 · <details><summary>Earlier score forecast</summary>Auburn 19.9 · Tennessee 37.6 · Tennessee 87.0% · Earlier score model · V148 football ridge, local score distribution</details> | Tennessee · correct | Tennessee -5.5 · correct | Under 54.5 · correct |
| California vs. UNLV · Oct 3, 12:30:00 PT | 31–39 (away–home) | California 26.0 · UNLV 27.8 · <details><summary>Earlier score forecast</summary>California 21.3 · UNLV 28.4 · UNLV 69.6% · Earlier score model · V148 football ridge, local score distribution</details> | UNLV · correct | UNLV -1.5 · correct | Under 52.5 · wrong |
| Louisville vs. NC State · Oct 3, 12:30:00 PT | 28–31 (away–home) | Louisville 30.3 · NC State 26.8 · <details><summary>Earlier score forecast</summary>Louisville 29.1 · NC State 31.1 · NC State 52.2% · Earlier score model · V148 football ridge, local score distribution</details> | Louisville · wrong | NC State +5.5 · correct | Over 54.5 · correct |
| Virginia vs. Florida State · Oct 3, 12:30:00 PT | 7–38 (away–home) | Virginia 27.7 · Florida State 26.4 · <details><summary>Earlier score forecast</summary>Virginia 26.6 · Florida State 28.0 · Virginia 55.6% · Earlier score model · V148 football ridge, local score distribution</details> | Florida State · correct | Florida State +1.5 · correct | Under 51.5 · correct |
| Ohio State vs. Iowa · Oct 3, 12:30:00 PT | 31–14 (away–home) | Ohio State 31.8 · Iowa 17.8 · <details><summary>Earlier score forecast</summary>Ohio State 26.0 · Iowa 18.1 · Ohio State 67.4% · Earlier score model · V148 football ridge, local score distribution</details> | Ohio State · correct | Iowa +14.5 · wrong | Over 45.5 · wrong |
| Samford vs. UAB · Oct 3, 12:30:00 PT | 14–33 (away–home) | Samford 12.2 · UAB 45.3 · <details><summary>Earlier score forecast</summary>Samford 13.8 · UAB 42.0 · UAB 98.4% · Earlier score model · V148 football ridge, local score distribution</details> | UAB · correct | UAB -30.5 · wrong | Under 54.5 · correct |
| Wyoming vs. North Dakota State · Oct 3, 12:30:00 PT | 0–28 (away–home) | Wyoming 14.0 · North Dakota State 32.4 · <details><summary>Earlier score forecast</summary>Wyoming 8.3 · North Dakota State 32.5 · North Dakota State 95.7% · Earlier score model · V148 football ridge, local score distribution</details> | North Dakota State · correct | North Dakota State -16.5 · correct | Under 45.5 · correct |
| Akron vs. Central Michigan · Oct 3, 12:30:00 PT | 17–41 (away–home) | Akron 21.2 · Central Michigan 28.8 · <details><summary>Earlier score forecast</summary>Akron 20.1 · Central Michigan 26.0 · Central Michigan 73.3% · Earlier score model · V148 football ridge, local score distribution</details> | Central Michigan · correct | Central Michigan -6.5 · correct | Under 47.5 · wrong |
| Eastern Michigan vs. Massachusetts · Oct 3, 12:30:00 PT | 38–14 (away–home) | Eastern Michigan 22.9 · Massachusetts 28.5 · <details><summary>Earlier score forecast</summary>Eastern Michigan 22.3 · Massachusetts 29.9 · Massachusetts 65.8% · Earlier score model · V148 football ridge, local score distribution</details> | Massachusetts · wrong | Massachusetts -5.5 · wrong | Under 50.5 · wrong |
| Ohio vs. Kent State · Oct 3, 12:30:00 PT | 13–10 (away–home) | Ohio 28.5 · Kent State 24.7 · <details><summary>Earlier score forecast</summary>Ohio 35.8 · Kent State 19.6 · Ohio 87.0% · Earlier score model · V148 football ridge, local score distribution</details> | Ohio · correct | Ohio -3.5 · wrong | Over 50.5 · wrong |
| Bowling Green vs. Miami (OH) · Oct 3, 12:30:00 PT | 24–20 (away–home) | Bowling Green 16.2 · Miami (OH) 27.3 · <details><summary>Earlier score forecast</summary>Bowling Green 17.5 · Miami (OH) 33.5 · Miami (OH) 83.5% · Earlier score model · V148 football ridge, local score distribution</details> | Miami (OH) · wrong | Miami (OH) -10.5 · wrong | Over 41.5 · correct |
| Old Dominion vs. Georgia State · Oct 3, 12:30:00 PT | 10–42 (away–home) | Old Dominion 26.1 · Georgia State 28.1 · <details><summary>Earlier score forecast</summary>Old Dominion 26.1 · Georgia State 28.9 · Georgia State 51.6% · Earlier score model · V148 football ridge, local score distribution</details> | Georgia State · correct | Old Dominion +2.5 · wrong | Under 52.5 · correct |
| Marshall vs. James Madison · Oct 3, 12:45:00 PT | 17–45 (away–home) | Marshall 19.5 · James Madison 36.1 · <details><summary>Earlier score forecast</summary>Marshall 14.7 · James Madison 39.6 · James Madison 96.0% · Earlier score model · V148 football ridge, local score distribution</details> | James Madison · correct | James Madison -14.5 · correct | Under 55.5 · wrong |
| Maryland vs. Nebraska · Oct 3, 13:00:00 PT | 23–48 (away–home) | Maryland 18.6 · Nebraska 34.8 · <details><summary>Earlier score forecast</summary>Maryland 23.1 · Nebraska 31.2 · Nebraska 66.8% · Earlier score model · V148 football ridge, local score distribution</details> | Nebraska · correct | Nebraska -14.5 · correct | Over 52.5 · correct |
| UTEP vs. New Mexico · Oct 3, 13:00:00 PT | 7–61 (away–home) | UTEP 12.3 · New Mexico 37.0 · <details><summary>Earlier score forecast</summary>UTEP 17.0 · New Mexico 39.6 · New Mexico 93.8% · Earlier score model · V148 football ridge, local score distribution</details> | New Mexico · correct | New Mexico -23.5 · correct | Over 47.5 · correct |
| Kentucky vs. South Carolina · Oct 3, 13:15:00 PT | 35–34 (away–home) | Kentucky 25.0 · South Carolina 28.3 · <details><summary>Earlier score forecast</summary>Kentucky 20.1 · South Carolina 30.2 · South Carolina 70.5% · Earlier score model · V148 football ridge, local score distribution</details> | South Carolina · wrong | South Carolina -2.5 · wrong | Over 52.5 · correct |
| Purdue vs. Illinois · Oct 3, 13:15:00 PT | 24–17 (away–home) | Purdue 24.9 · Illinois 36.2 · <details><summary>Earlier score forecast</summary>Purdue 21.5 · Illinois 37.8 · Illinois 88.5% · Earlier score model · V148 football ridge, local score distribution</details> | Illinois · wrong | Illinois -9.5 · wrong | Over 61.5 · wrong |
| Oregon State vs. Colorado State · Oct 3, 15:00:00 PT | 56–26 (away–home) | Oregon State 33.6 · Colorado State 28.3 · <details><summary>Earlier score forecast</summary>Oregon State 27.4 · Colorado State 28.4 · Oregon State 53.4% · Earlier score model · V148 football ridge, local score distribution</details> | Oregon State · correct | Colorado State +6.5 · wrong | Over 60.5 · correct |
| Texas Southern vs. Florida Atlantic · Oct 3, 15:00:00 PT | 10–66 (away–home) | Texas Southern 8.3 · Florida Atlantic 56.9 · <details><summary>Earlier score forecast</summary>Texas Southern 12.0 · Florida Atlantic 48.7 · Florida Atlantic 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Florida Atlantic · correct | Florida Atlantic -45.5 · correct | Over 62.5 · correct |
| Arkansas vs. Texas A&amp;M · Oct 3, 16:00:00 PT | 7–34 (away–home) | Arkansas 18.8 · Texas A&amp;M 33.5 · <details><summary>Earlier score forecast</summary>Arkansas 17.6 · Texas A&amp;M 36.2 · Texas A&amp;M 89.4% · Earlier score model · V148 football ridge, local score distribution</details> | Texas A&amp;M · correct | Texas A&amp;M -13.5 · correct | Under 50.5 · correct |
| BYU vs. TCU · Oct 3, 16:00:00 PT | 17–10 (away–home) | BYU 27.5 · TCU 22.8 · <details><summary>Earlier score forecast</summary>BYU 25.9 · TCU 26.9 · BYU 56.8% · Earlier score model · V148 football ridge, local score distribution</details> | BYU · correct | TCU +5.5 · wrong | Over 47.5 · wrong |
| UTSA vs. Rice · Oct 3, 16:00:00 PT | 16–14 (away–home) | UTSA 33.8 · Rice 22.8 · <details><summary>Earlier score forecast</summary>UTSA 31.4 · Rice 19.3 · UTSA 78.9% · Earlier score model · V148 football ridge, local score distribution</details> | UTSA · correct | Rice +11.5 · correct | Over 56.5 · wrong |
| Georgia Southern vs. Coastal Carolina · Oct 3, 16:00:00 PT | 31–24 (away–home) | Georgia Southern 28.4 · Coastal Carolina 26.6 · <details><summary>Earlier score forecast</summary>Georgia Southern 23.7 · Coastal Carolina 28.2 · Coastal Carolina 59.9% · Earlier score model · V148 football ridge, local score distribution</details> | Georgia Southern · correct | Coastal Carolina +2.5 · wrong | Under 53.5 · wrong |
| UL Monroe vs. South Alabama · Oct 3, 16:00:00 PT | 35–52 (away–home) | UL Monroe 21.0 · South Alabama 35.8 · <details><summary>Earlier score forecast</summary>UL Monroe 19.3 · South Alabama 37.5 · South Alabama 88.5% · Earlier score model · V148 football ridge, local score distribution</details> | South Alabama · correct | South Alabama -13.5 · correct | Over 57.5 · correct |
| Texas Tech vs. Colorado · Oct 3, 16:30:00 PT | 29–7 (away–home) | Texas Tech 29.4 · Colorado 26.7 · <details><summary>Earlier score forecast</summary>Texas Tech 30.1 · Colorado 20.5 · Texas Tech 73.9% · Earlier score model · V148 football ridge, local score distribution</details> | Texas Tech · correct | Colorado +13.5 · wrong | Over 50.5 · wrong |
| Miami vs. Clemson · Oct 3, 16:30:00 PT | 41–13 (away–home) | Miami 32.3 · Clemson 19.1 · <details><summary>Earlier score forecast</summary>Miami 32.9 · Clemson 17.4 · Miami 85.4% · Earlier score model · V148 football ridge, local score distribution</details> | Miami · correct | Clemson +14.5 · wrong | Over 49.5 · correct |
| Washington vs. USC · Oct 3, 16:30:00 PT | 21–25 (away–home) | Washington 24.6 · USC 33.5 · <details><summary>Earlier score forecast</summary>Washington 22.9 · USC 32.9 · USC 71.1% · Earlier score model · V148 football ridge, local score distribution</details> | USC · correct | USC -7.5 · wrong | Over 57.5 · wrong |
| Utah State vs. Boise State · Oct 3, 16:30:00 PT | 18–37 (away–home) | Utah State 16.3 · Boise State 36.6 · <details><summary>Earlier score forecast</summary>Utah State 18.5 · Boise State 35.0 · Boise State 85.7% · Earlier score model · V148 football ridge, local score distribution</details> | Boise State · correct | Boise State -17.5 · correct | Under 51.5 · wrong |
| Temple vs. South Florida · Oct 3, 16:30:00 PT | 17–13 (away–home) | Temple 23.0 · South Florida 29.1 · <details><summary>Earlier score forecast</summary>Temple 19.8 · South Florida 39.9 · South Florida 93.8% · Earlier score model · V148 football ridge, local score distribution</details> | South Florida · wrong | South Florida -5.5 · wrong | Under 50.5 · correct |
| Army vs. Louisiana Tech · Oct 3, 16:30:00 PT | 29–31 (away–home) | Army 23.5 · Louisiana Tech 25.5 · <details><summary>Earlier score forecast</summary>Army 25.4 · Louisiana Tech 27.0 · Army 53.7% · Earlier score model · V148 football ridge, local score distribution</details> | Louisiana Tech · correct | Louisiana Tech +1.5 · correct | Over 46.5 · correct |
| McNeese vs. LSU · Oct 3, 16:45:00 PT | 14–63 (away–home) | McNeese 6.1 · LSU 60.7 · <details><summary>Earlier score forecast</summary>McNeese 3.6 · LSU 52.6 · LSU 99.7% · Earlier score model · V148 football ridge, local score distribution</details> | LSU · correct | LSU -54.5 · wrong | Under 62.5 · wrong |
| Indiana vs. Rutgers · Oct 3, 17:00:00 PT | 47–15 (away–home) | Indiana 39.5 · Rutgers 16.3 · <details><summary>Earlier score forecast</summary>Indiana 39.9 · Rutgers 14.2 · Indiana 94.4% · Earlier score model · V148 football ridge, local score distribution</details> | Indiana · correct | Rutgers +24.5 · wrong | Over 56.5 · correct |
| Arkansas State vs. Louisiana · Oct 3, 17:00:00 PT | 20–23 (away–home) | Arkansas State 22.1 · Louisiana 28.4 · <details><summary>Earlier score forecast</summary>Arkansas State 23.9 · Louisiana 29.8 · Louisiana 59.0% · Earlier score model · V148 football ridge, local score distribution</details> | Louisiana · correct | Louisiana -5.5 · wrong | Under 49.5 · correct |
| Fresno State vs. Washington State · Oct 3, 18:30:00 PT | 26–6 (away–home) | Fresno State 22.3 · Washington State 24.7 · <details><summary>Earlier score forecast</summary>Fresno State 20.4 · Washington State 23.8 · Washington State 67.4% · Earlier score model · V148 football ridge, local score distribution</details> | Washington State · wrong | Fresno State +2.5 · correct | Over 44.5 · wrong |
| Baylor vs. Arizona State · Oct 3, 19:30:00 PT | 55–19 (away–home) | Baylor 23.2 · Arizona State 27.2 · <details><summary>Earlier score forecast</summary>Baylor 24.1 · Arizona State 33.0 · Arizona State 64.0% · Earlier score model · V148 football ridge, local score distribution</details> | Arizona State · wrong | Arizona State -3.5 · wrong | Under 50.5 · wrong |
| Texas State vs. San Diego State · Oct 3, 19:30:00 PT | 29–31 (away–home) | Texas State 32.3 · San Diego State 23.6 · <details><summary>Earlier score forecast</summary>Texas State 23.8 · San Diego State 29.5 · San Diego State 59.6% · Earlier score model · V148 football ridge, local score distribution</details> | Texas State · wrong | San Diego State +9.5 · correct | Over 57.5 · correct |
| Cincinnati vs. Arizona · Oct 3, 20:00:00 PT | 7–34 (away–home) | Cincinnati 23.3 · Arizona 32.1 · <details><summary>Earlier score forecast</summary>Cincinnati 21.9 · Arizona 31.3 · Arizona 69.6% · Earlier score model · V148 football ridge, local score distribution</details> | Arizona · correct | Arizona -7.5 · correct | Over 55.5 · wrong |
| San José State vs. Hawai&#x27;i · Oct 3, 21:00:00 PT | 20–16 (away–home) | San José State 24.1 · Hawai&#x27;i 28.2 · <details><summary>Earlier score forecast</summary>San José State 24.2 · Hawai&#x27;i 33.0 · Hawai&#x27;i 61.7% · Earlier score model · V160 eight-game football team scores</details> | Hawai&#x27;i · wrong | Hawai&#x27;i -2.5 · wrong | Under 52.5 · correct |

<details><summary>Forecast clocks, market quote and issue times, model IDs and exact-pair proof for each game</summary>

| Game | Market | Policy / score source | Quote, PT | Issued, PT | Market evidence |
|---|---|---|---|---|---|
| Western Kentucky vs. New Mexico State | Score forecast | V148 football ridge, local score distribution | Input Oct 1, 16:00:00 PT | — | archived pregame-input replay |
| Western Kentucky vs. New Mexico State | Winner | forecast-only preseason stack | Oct 1, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Western Kentucky vs. New Mexico State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 1, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Western Kentucky vs. New Mexico State | Total | team_h84_s8_m2 | Oct 1, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Texas vs. Tulsa | Score forecast | V148 football ridge, local score distribution | Input Oct 1, 17:00:00 PT | — | archived pregame-input replay |
| North Texas vs. Tulsa | Winner | forecast-only preseason stack | Oct 1, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Texas vs. Tulsa | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 1, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Texas vs. Tulsa | Total | team_h84_s8_m2 | Oct 1, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Pittsburgh vs. Virginia Tech | Score forecast | V148 football ridge, local score distribution | Input Oct 2, 15:00:00 PT | — | archived pregame-input replay |
| Pittsburgh vs. Virginia Tech | Winner | forecast-only preseason stack | Oct 2, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Pittsburgh vs. Virginia Tech | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 2, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Pittsburgh vs. Virginia Tech | Total | team_h84_s8_m2 | Oct 2, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Liberty vs. Delaware | Score forecast | V148 football ridge, local score distribution | Input Oct 2, 15:00:00 PT | — | archived pregame-input replay |
| Liberty vs. Delaware | Winner | forecast-only preseason stack | Oct 2, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Liberty vs. Delaware | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 2, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Liberty vs. Delaware | Total | team_h84_s8_m2 | Oct 2, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Penn State vs. Northwestern | Score forecast | V148 football ridge, local score distribution | Input Oct 2, 16:00:00 PT | — | archived pregame-input replay |
| Penn State vs. Northwestern | Winner | forecast-only preseason stack | Oct 2, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Penn State vs. Northwestern | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 2, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Penn State vs. Northwestern | Total | team_h84_s8_m2 | Oct 2, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Memphis vs. Charlotte | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 07:00:00 PT | — | archived pregame-input replay |
| Memphis vs. Charlotte | Winner | forecast-only preseason stack | Oct 3, 07:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Memphis vs. Charlotte | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 07:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Memphis vs. Charlotte | Total | team_h84_s8_m2 | Oct 3, 07:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Alabama vs. Mississippi State | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 08:00:00 PT | — | archived pregame-input replay |
| Alabama vs. Mississippi State | Winner | forecast-only preseason stack | Oct 3, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Alabama vs. Mississippi State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Alabama vs. Mississippi State | Total | team_h84_s8_m2 | Oct 3, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Middle Tennessee vs. Kansas | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 08:00:00 PT | — | archived pregame-input replay |
| Middle Tennessee vs. Kansas | Winner | forecast-only preseason stack | Oct 3, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| Middle Tennessee vs. Kansas | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Middle Tennessee vs. Kansas | Total | team_h84_s8_m2 | Oct 3, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UCF vs. Houston | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 08:00:00 PT | — | archived pregame-input replay |
| UCF vs. Houston | Winner | forecast-only preseason stack | Oct 3, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UCF vs. Houston | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UCF vs. Houston | Total | team_h84_s8_m2 | Oct 3, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| West Virginia vs. Iowa State | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 08:00:00 PT | — | archived pregame-input replay |
| West Virginia vs. Iowa State | Winner | forecast-only preseason stack | Oct 3, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| West Virginia vs. Iowa State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| West Virginia vs. Iowa State | Total | team_h84_s8_m2 | Oct 3, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Boston College vs. SMU | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 08:00:00 PT | — | archived pregame-input replay |
| Boston College vs. SMU | Winner | forecast-only preseason stack | Oct 3, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Boston College vs. SMU | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Boston College vs. SMU | Total | team_h84_s8_m2 | Oct 3, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Notre Dame vs. North Carolina | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 08:00:00 PT | — | archived pregame-input replay |
| Notre Dame vs. North Carolina | Winner | forecast-only preseason stack | Oct 3, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Notre Dame vs. North Carolina | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Notre Dame vs. North Carolina | Total | team_h84_s8_m2 | Oct 3, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Stanford vs. Wake Forest | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 08:00:00 PT | — | archived pregame-input replay |
| Stanford vs. Wake Forest | Winner | forecast-only preseason stack | Oct 3, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Stanford vs. Wake Forest | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Stanford vs. Wake Forest | Total | team_h84_s8_m2 | Oct 3, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Syracuse vs. UConn | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 08:00:00 PT | — | archived pregame-input replay |
| Syracuse vs. UConn | Winner | forecast-only preseason stack | Oct 3, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Syracuse vs. UConn | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Syracuse vs. UConn | Total | team_h84_s8_m2 | Oct 3, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Michigan vs. Minnesota | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 08:00:00 PT | — | archived pregame-input replay |
| Michigan vs. Minnesota | Winner | forecast-only preseason stack | Oct 3, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Michigan vs. Minnesota | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Michigan vs. Minnesota | Total | team_h84_s8_m2 | Oct 3, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Navy vs. Air Force | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 08:00:00 PT | — | archived pregame-input replay |
| Navy vs. Air Force | Winner | forecast-only preseason stack | Oct 3, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Navy vs. Air Force | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Navy vs. Air Force | Total | team_h84_s8_m2 | Oct 3, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Michigan State vs. Wisconsin | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 08:30:00 PT | — | archived pregame-input replay |
| Michigan State vs. Wisconsin | Winner | forecast-only preseason stack | Oct 3, 09:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Michigan State vs. Wisconsin | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 09:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Michigan State vs. Wisconsin | Total | team_h84_s8_m2 | Oct 3, 09:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Vanderbilt vs. Georgia | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 08:45:00 PT | — | archived pregame-input replay |
| Vanderbilt vs. Georgia | Winner | forecast-only preseason stack | Oct 3, 09:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Vanderbilt vs. Georgia | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 09:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Vanderbilt vs. Georgia | Total | team_h84_s8_m2 | Oct 3, 09:30:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Western Michigan vs. Buffalo | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 09:00:00 PT | — | archived pregame-input replay |
| Western Michigan vs. Buffalo | Winner | forecast-only preseason stack | Oct 3, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Western Michigan vs. Buffalo | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Western Michigan vs. Buffalo | Total | team_h84_s8_m2 | Oct 3, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Toledo vs. Ball State | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 10:00:00 PT | — | archived pregame-input replay |
| Toledo vs. Ball State | Winner | forecast-only preseason stack | Oct 3, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Toledo vs. Ball State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Toledo vs. Ball State | Total | team_h84_s8_m2 | Oct 3, 10:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Florida vs. Missouri | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 11:30:00 PT | — | archived pregame-input replay |
| Florida vs. Missouri | Winner | forecast-only preseason stack | Oct 3, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida vs. Missouri | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida vs. Missouri | Total | team_h84_s8_m2 | Oct 3, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Auburn vs. Tennessee | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 11:30:00 PT | — | archived pregame-input replay |
| Auburn vs. Tennessee | Winner | forecast-only preseason stack | Oct 3, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Auburn vs. Tennessee | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Auburn vs. Tennessee | Total | team_h84_s8_m2 | Oct 3, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| California vs. UNLV | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 11:30:00 PT | — | archived pregame-input replay |
| California vs. UNLV | Winner | forecast-only preseason stack | Oct 3, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| California vs. UNLV | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| California vs. UNLV | Total | team_h84_s8_m2 | Oct 3, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisville vs. NC State | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 11:30:00 PT | — | archived pregame-input replay |
| Louisville vs. NC State | Winner | forecast-only preseason stack | Oct 3, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisville vs. NC State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisville vs. NC State | Total | team_h84_s8_m2 | Oct 3, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Virginia vs. Florida State | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 11:30:00 PT | — | archived pregame-input replay |
| Virginia vs. Florida State | Winner | forecast-only preseason stack | Oct 3, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Virginia vs. Florida State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Virginia vs. Florida State | Total | team_h84_s8_m2 | Oct 3, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ohio State vs. Iowa | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 11:30:00 PT | — | archived pregame-input replay |
| Ohio State vs. Iowa | Winner | forecast-only preseason stack | Oct 3, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ohio State vs. Iowa | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ohio State vs. Iowa | Total | team_h84_s8_m2 | Oct 3, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Samford vs. UAB | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 11:30:00 PT | — | archived pregame-input replay |
| Samford vs. UAB | Winner | forecast-only preseason stack | Oct 3, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| Samford vs. UAB | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 12:12:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| Samford vs. UAB | Total | team_h84_s8_m2 | Oct 3, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Wyoming vs. North Dakota State | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 11:30:00 PT | — | archived pregame-input replay |
| Wyoming vs. North Dakota State | Winner | forecast-only preseason stack | Oct 3, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wyoming vs. North Dakota State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Wyoming vs. North Dakota State | Total | team_h84_s8_m2 | Oct 3, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Akron vs. Central Michigan | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 11:30:00 PT | — | archived pregame-input replay |
| Akron vs. Central Michigan | Winner | forecast-only preseason stack | Oct 3, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Akron vs. Central Michigan | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Akron vs. Central Michigan | Total | team_h84_s8_m2 | Oct 3, 12:14:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| Eastern Michigan vs. Massachusetts | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 11:30:00 PT | — | archived pregame-input replay |
| Eastern Michigan vs. Massachusetts | Winner | forecast-only preseason stack | Oct 3, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Eastern Michigan vs. Massachusetts | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Eastern Michigan vs. Massachusetts | Total | team_h84_s8_m2 | Oct 3, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Ohio vs. Kent State | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 11:30:00 PT | — | archived pregame-input replay |
| Ohio vs. Kent State | Winner | forecast-only preseason stack | Oct 3, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ohio vs. Kent State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Ohio vs. Kent State | Total | team_h84_s8_m2 | Oct 3, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Bowling Green vs. Miami (OH) | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 11:30:00 PT | — | archived pregame-input replay |
| Bowling Green vs. Miami (OH) | Winner | forecast-only preseason stack | Oct 3, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Bowling Green vs. Miami (OH) | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Bowling Green vs. Miami (OH) | Total | team_h84_s8_m2 | Oct 3, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Old Dominion vs. Georgia State | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 11:30:00 PT | — | archived pregame-input replay |
| Old Dominion vs. Georgia State | Winner | forecast-only preseason stack | Oct 3, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Old Dominion vs. Georgia State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Old Dominion vs. Georgia State | Total | team_h84_s8_m2 | Oct 3, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Marshall vs. James Madison | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 11:45:00 PT | — | archived pregame-input replay |
| Marshall vs. James Madison | Winner | forecast-only preseason stack | Oct 3, 12:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Marshall vs. James Madison | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 12:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Marshall vs. James Madison | Total | team_h84_s8_m2 | Oct 3, 12:30:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Maryland vs. Nebraska | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 12:00:00 PT | — | archived pregame-input replay |
| Maryland vs. Nebraska | Winner | forecast-only preseason stack | Oct 3, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Maryland vs. Nebraska | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Maryland vs. Nebraska | Total | team_h84_s8_m2 | Oct 3, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UTEP vs. New Mexico | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 12:00:00 PT | — | archived pregame-input replay |
| UTEP vs. New Mexico | Winner | forecast-only preseason stack | Oct 3, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UTEP vs. New Mexico | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UTEP vs. New Mexico | Total | team_h84_s8_m2 | Oct 3, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kentucky vs. South Carolina | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 12:15:00 PT | — | archived pregame-input replay |
| Kentucky vs. South Carolina | Winner | forecast-only preseason stack | Oct 3, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kentucky vs. South Carolina | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kentucky vs. South Carolina | Total | team_h84_s8_m2 | Oct 3, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Purdue vs. Illinois | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 12:15:00 PT | — | archived pregame-input replay |
| Purdue vs. Illinois | Winner | forecast-only preseason stack | Oct 3, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Purdue vs. Illinois | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Purdue vs. Illinois | Total | team_h84_s8_m2 | Oct 3, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oregon State vs. Colorado State | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 14:00:00 PT | — | archived pregame-input replay |
| Oregon State vs. Colorado State | Winner | forecast-only preseason stack | Oct 3, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oregon State vs. Colorado State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oregon State vs. Colorado State | Total | team_h84_s8_m2 | Oct 3, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas Southern vs. Florida Atlantic | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 14:00:00 PT | — | archived pregame-input replay |
| Texas Southern vs. Florida Atlantic | Winner | forecast-only preseason stack | Oct 3, 14:40:33 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Texas Southern vs. Florida Atlantic | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas Southern vs. Florida Atlantic | Total | team_h84_s8_m2 | Oct 3, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas vs. Texas A&amp;M | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 15:00:00 PT | — | archived pregame-input replay |
| Arkansas vs. Texas A&amp;M | Winner | forecast-only preseason stack | Oct 3, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas vs. Texas A&amp;M | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas vs. Texas A&amp;M | Total | team_h84_s8_m2 | Oct 3, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| BYU vs. TCU | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 15:00:00 PT | — | archived pregame-input replay |
| BYU vs. TCU | Winner | forecast-only preseason stack | Oct 3, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| BYU vs. TCU | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| BYU vs. TCU | Total | team_h84_s8_m2 | Oct 3, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UTSA vs. Rice | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 15:00:00 PT | — | archived pregame-input replay |
| UTSA vs. Rice | Winner | forecast-only preseason stack | Oct 3, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UTSA vs. Rice | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UTSA vs. Rice | Total | team_h84_s8_m2 | Oct 3, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia Southern vs. Coastal Carolina | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 15:00:00 PT | — | archived pregame-input replay |
| Georgia Southern vs. Coastal Carolina | Winner | forecast-only preseason stack | Oct 3, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia Southern vs. Coastal Carolina | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 15:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Georgia Southern vs. Coastal Carolina | Total | team_h84_s8_m2 | Oct 3, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UL Monroe vs. South Alabama | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 15:00:00 PT | — | archived pregame-input replay |
| UL Monroe vs. South Alabama | Winner | forecast-only preseason stack | Oct 3, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UL Monroe vs. South Alabama | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UL Monroe vs. South Alabama | Total | team_h84_s8_m2 | Oct 3, 15:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Texas Tech vs. Colorado | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 15:30:00 PT | — | archived pregame-input replay |
| Texas Tech vs. Colorado | Winner | forecast-only preseason stack | Oct 3, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas Tech vs. Colorado | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Texas Tech vs. Colorado | Total | team_h84_s8_m2 | Oct 3, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Miami vs. Clemson | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 15:30:00 PT | — | archived pregame-input replay |
| Miami vs. Clemson | Winner | forecast-only preseason stack | Oct 3, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Miami vs. Clemson | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Miami vs. Clemson | Total | team_h84_s8_m2 | Oct 3, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Washington vs. USC | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 15:30:00 PT | — | archived pregame-input replay |
| Washington vs. USC | Winner | forecast-only preseason stack | Oct 3, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Washington vs. USC | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Washington vs. USC | Total | team_h84_s8_m2 | Oct 3, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Utah State vs. Boise State | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 15:30:00 PT | — | archived pregame-input replay |
| Utah State vs. Boise State | Winner | forecast-only preseason stack | Oct 3, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Utah State vs. Boise State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Utah State vs. Boise State | Total | team_h84_s8_m2 | Oct 3, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Temple vs. South Florida | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 15:30:00 PT | — | archived pregame-input replay |
| Temple vs. South Florida | Winner | forecast-only preseason stack | Oct 3, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Temple vs. South Florida | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Temple vs. South Florida | Total | team_h84_s8_m2 | Oct 3, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Army vs. Louisiana Tech | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 15:30:00 PT | — | archived pregame-input replay |
| Army vs. Louisiana Tech | Winner | forecast-only preseason stack | Oct 3, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Army vs. Louisiana Tech | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Army vs. Louisiana Tech | Total | team_h84_s8_m2 | Oct 3, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| McNeese vs. LSU | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 15:45:00 PT | — | archived pregame-input replay |
| McNeese vs. LSU | Winner | forecast-only preseason stack | Oct 3, 16:25:24 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| McNeese vs. LSU | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 16:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| McNeese vs. LSU | Total | team_h84_s8_m2 | Oct 3, 16:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Indiana vs. Rutgers | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 16:00:00 PT | — | archived pregame-input replay |
| Indiana vs. Rutgers | Winner | forecast-only preseason stack | Oct 3, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Indiana vs. Rutgers | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Indiana vs. Rutgers | Total | team_h84_s8_m2 | Oct 3, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas State vs. Louisiana | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 16:00:00 PT | — | archived pregame-input replay |
| Arkansas State vs. Louisiana | Winner | forecast-only preseason stack | Oct 3, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas State vs. Louisiana | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas State vs. Louisiana | Total | team_h84_s8_m2 | Oct 3, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Fresno State vs. Washington State | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 17:30:00 PT | — | archived pregame-input replay |
| Fresno State vs. Washington State | Winner | forecast-only preseason stack | Oct 3, 18:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Fresno State vs. Washington State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 18:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Fresno State vs. Washington State | Total | team_h84_s8_m2 | Oct 3, 18:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Baylor vs. Arizona State | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 18:30:00 PT | — | archived pregame-input replay |
| Baylor vs. Arizona State | Winner | forecast-only preseason stack | Oct 3, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Baylor vs. Arizona State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Baylor vs. Arizona State | Total | team_h84_s8_m2 | Oct 3, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Texas State vs. San Diego State | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 18:30:00 PT | — | archived pregame-input replay |
| Texas State vs. San Diego State | Winner | forecast-only preseason stack | Oct 3, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas State vs. San Diego State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas State vs. San Diego State | Total | team_h84_s8_m2 | Oct 3, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Cincinnati vs. Arizona | Score forecast | V148 football ridge, local score distribution | Input Oct 3, 19:00:00 PT | — | archived pregame-input replay |
| Cincinnati vs. Arizona | Winner | forecast-only preseason stack | Oct 3, 19:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Cincinnati vs. Arizona | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 19:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Cincinnati vs. Arizona | Total | team_h84_s8_m2 | Oct 3, 19:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| San José State vs. Hawai&#x27;i | Score forecast | V160 eight-game football team scores | Input Sep 27, 17:00:00 PT | — | chronological held-week reconstruction |
| San José State vs. Hawai&#x27;i | Winner | forecast-only preseason stack | Oct 3, 20:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| San José State vs. Hawai&#x27;i | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 3, 20:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| San José State vs. Hawai&#x27;i | Total | team_h84_s8_m2 | Oct 3, 20:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |

| Western Kentucky vs. New Mexico State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 1, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| North Texas vs. Tulsa | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 1, 17:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Pittsburgh vs. Virginia Tech | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 2, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Liberty vs. Delaware | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 2, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Penn State vs. Northwestern | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 2, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Memphis vs. Charlotte | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 07:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Alabama vs. Mississippi State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Middle Tennessee vs. Kansas | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UCF vs. Houston | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| West Virginia vs. Iowa State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Boston College vs. SMU | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Notre Dame vs. North Carolina | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Stanford vs. Wake Forest | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Syracuse vs. UConn | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Michigan vs. Minnesota | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Navy vs. Air Force | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Michigan State vs. Wisconsin | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 08:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Vanderbilt vs. Georgia | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 08:45:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Western Michigan vs. Buffalo | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 09:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Toledo vs. Ball State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 10:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Florida vs. Missouri | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Auburn vs. Tennessee | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| California vs. UNLV | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Louisville vs. NC State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Virginia vs. Florida State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Ohio State vs. Iowa | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Samford vs. UAB | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Wyoming vs. North Dakota State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Akron vs. Central Michigan | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Eastern Michigan vs. Massachusetts | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Ohio vs. Kent State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Bowling Green vs. Miami (OH) | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Old Dominion vs. Georgia State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Marshall vs. James Madison | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 11:45:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Maryland vs. Nebraska | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 12:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UTEP vs. New Mexico | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 12:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Kentucky vs. South Carolina | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 12:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Purdue vs. Illinois | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 12:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Oregon State vs. Colorado State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 14:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Texas Southern vs. Florida Atlantic | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 14:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Arkansas vs. Texas A&amp;M | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| BYU vs. TCU | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UTSA vs. Rice | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Georgia Southern vs. Coastal Carolina | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UL Monroe vs. South Alabama | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Texas Tech vs. Colorado | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Miami vs. Clemson | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Washington vs. USC | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Utah State vs. Boise State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Temple vs. South Florida | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Army vs. Louisiana Tech | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| McNeese vs. LSU | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 15:45:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Indiana vs. Rutgers | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Arkansas State vs. Louisiana | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Fresno State vs. Washington State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 17:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Baylor vs. Arizona State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 18:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Texas State vs. San Diego State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 18:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Cincinnati vs. Arizona | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 19:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| San José State vs. Hawai&#x27;i | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 3, 19:59:00 PT | — | Archived point preview on superseded kickoff · source held by Dec 4, 15:21:09 PT |

</details>

Selected model and Kalshi each choose a side on the same contract. The projected scores use the score source shown in the clock table. A missing pair remains in the fixture count.

[All weeks](README.md) · [Previous week](week-04.md) · [Next week](week-06.md)

</details>
