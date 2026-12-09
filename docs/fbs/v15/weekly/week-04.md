# Week 4 · Regular season

[Open the live cutoff dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Top five with features and decision rules](horizon-top-five.csv) · [Every contract, issue and coverage gap](horizon-fixtures.csv)

| Forecast cutoff | Market | Season-selected policy | Correct / graded | Accuracy | Matched Kalshi | Missing finals | More correct for 70% |
|---|---|---|---:|---:|---:|---:|---:|
| T−5 days | Winner | interactions ExtraTrees from 2020 · 25% football blend | 29/36 | 80.56% | 29/36 | 35 | 0 |
| T−5 days | Spread | book and form ridge from 2020 · 51.5% confidence gate | 13/31 | 41.94% | 14/31 | 40 | 9 |
| T−5 days | Total | book and form ridge from 2020 · score means | 15/36 | 41.67% | 15/36 | 35 | 11 |
| T−1 day | Winner | Joint score law with current and earlier prices | 41/48 | 85.42% | 41/48 | 23 | 0 |
| T−1 day | Spread | Earlier-week native-price gradient boosting · 50% residual correction | 16/32 | 50.00% | 16/32 | 39 | 7 |
| T−1 day | Total | book and form ExtraTrees from 2020 · reverse local curve | 33/48 | 68.75% | 23/48 | 23 | 1 |
| T−1 hour | Winner | football ExtraTrees from 2020 · 55% confidence gate | 42/48 | 87.50% | 41/48 | 23 | 0 |
| T−1 hour | Spread | interactions ExtraTrees from 2020 · global settlement probability | 20/32 | 62.50% | 17/32 | 39 | 3 |
| T−1 hour | Total | book and form ridge from 2020 · 51.5% confidence gate | 26/48 | 54.17% | 22/48 | 23 | 8 |
| Just before T−15 | Winner | forecast-only preseason stack | 61/70 | 87.14% | 60/70 | 1 | 0 |
| Just before T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 36/71 | 50.70% | 35/71 | 0 | 14 |
| Just before T−15 | Total | team_h84_s8_m2 | 40/71 | 56.34% | 33/71 | 0 | 10 |
| Exact T−15 | Winner | forecast-only preseason stack | 57/66 | 86.36% | 56/66 | 5 | 0 |
| Exact T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 29/54 | 53.70% | 26/54 | 17 | 9 |
| Exact T−15 | Total | earlier_season/pooled_opponents/ridge_2016 | 27/51 | 52.94% | 24/51 | 20 | 9 |

Season-selected rules stay fixed across weeks. The top-five file also ranks the policies on each week’s own contracts. Each total uses graded 2026 games and a matched Kalshi reference. Historical model choices are retrospective.

<details><summary>Earlier T−15 release and fixture evidence</summary>

[All weeks](README.md) · [Previous week](week-03.md) · [Next week](week-05.md)

2026-09-24 through 2026-09-26 Pacific · 71 fixtures · 71 finals · NCAA schedule.

| Market, same saved model | Latest at or before T−15 | Matched Kalshi | Exact T−15 | Matched Kalshi |
|---|---:|---:|---:|---:|
| Winner · Preseason winner stack | 61/70 | 60/70 | 57/66 | 56/66 |
| Spread · Confidence-gated joint margin | 34/71 | 35/71 | 26/54 | 26/54 |
| Total · Team scoring residual | 40/71 | 33/71 | 29/51 | 24/51 |


## Registered top five

<details><summary>Latest at or before T−15</summary>

| Market | Rank | Model and policy | Correct / graded | Accuracy | Matched Kalshi |
|---|---:|---|---:|---:|---:|
| Winner | 1 | Football ridge model · <code>ridge2016/book_margin/64</code> | 62/70 | 88.6% | 60/70 |
| Winner | 1 | Football ridge model · <code>ridge2020/book_margin/64</code> | 62/70 | 88.6% | 60/70 |
| Winner | 3 | Recorded By 120 Minutes / Forecast-Only Preseason Stack · <code>recorded by 120 minutes / forecast-only preseason stack</code> | 61/70 | 87.1% | 60/70 |
| Winner | 3 | Archived football probability · <code>intercept</code> | 61/70 | 87.1% | 60/70 |
| Winner | 3 | Earlier-settled model election · <code>recorded by 120 minutes / weekly design</code> | 61/70 | 87.1% | 60/70 |
| Spread | 1 | Confidence-gated joint margin model · <code>conf_0515_frozen_stack__joint_margin_08b7130dc5bd</code> | 46/71 | 64.8% | 35/71 |
| Spread | 2 | Confidence-gated joint margin model · <code>conf_0525_frozen_stack__joint_margin_08b7130dc5bd</code> | 45/71 | 63.4% | 35/71 |
| Spread | 2 | Joint margin model · <code>joint_margin_08b7130dc5bd</code> | 45/71 | 63.4% | 35/71 |
| Spread | 4 | Team residual adjustment · <code>team residual 28d/2/2</code> | 44/71 | 62.0% | 35/71 |
| Spread | 4 | Team residual adjustment · <code>team_h28_s2_m2</code> | 44/71 | 62.0% | 35/71 |
| Total | 1 | Football tree ensemble · <code>fbs_nfl_tree_total_reversed_q45</code> | 41/71 | 57.7% | 33/71 |
| Total | 1 | Football tree ensemble · <code>fbs_nfl_tree_total_reversed_q45</code> | 41/71 | 57.7% | 33/71 |
| Total | 1 | Archived football probability · <code>disagreement</code> | 41/71 | 57.7% | 33/71 |
| Total | 4 | Team residual adjustment · <code>team residual 0d/2/2</code> | 40/71 | 56.3% | 33/71 |
| Total | 4 | Team residual adjustment · <code>team residual 0d/8/2</code> | 40/71 | 56.3% | 33/71 |

</details>

<details><summary>Verified exact T−15</summary>

| Market | Rank | Model and policy | Correct / graded | Accuracy | Matched Kalshi |
|---|---:|---|---:|---:|---:|
| Winner | 1 | Football ridge model · <code>ridge2016/book_margin/64</code> | 58/66 | 87.9% | 56/66 |
| Winner | 1 | Football ridge model · <code>ridge2020/book_margin/64</code> | 58/66 | 87.9% | 56/66 |
| Winner | 3 | Recorded By 120 Minutes / Forecast-Only Preseason Stack · <code>recorded by 120 minutes / forecast-only preseason stack</code> | 57/66 | 86.4% | 56/66 |
| Winner | 3 | Archived football probability · <code>intercept</code> | 57/66 | 86.4% | 56/66 |
| Winner | 3 | Earlier-settled model election · <code>recorded by 120 minutes / weekly design</code> | 57/66 | 86.4% | 56/66 |
| Spread | 1 | Confidence-gated joint margin model · <code>conf_0505_frozen_stack__joint_margin_08b7130dc5bd</code> | 35/54 | 64.8% | 26/54 |
| Spread | 1 | Confidence-gated joint margin model · <code>conf_0515_frozen_stack__joint_margin_08b7130dc5bd</code> | 35/54 | 64.8% | 26/54 |
| Spread | 3 | Joint margin model · <code>joint_margin_08b7130dc5bd</code> | 34/54 | 63.0% | 26/54 |
| Spread | 3 | Joint margin model · <code>joint_margin_08b7130dc5bd</code> | 34/54 | 63.0% | 26/54 |
| Spread | 3 | Confidence-gated joint margin model · <code>conf_0505_frozen_stack__joint_margin_14f9034d5b83</code> | 34/54 | 63.0% | 26/54 |
| Total | 1 | Archived football probability · <code>earlier_week/best_opponent/native_control</code> | 34/51 | 66.7% | 24/51 |
| Total | 1 | Historical probability pool · <code>earlier_week/pooled_opponents/native_control</code> | 34/51 | 66.7% | 24/51 |
| Total | 3 | Archived football probability · <code>earlier_week/best_opponent/nfl_total_transfer</code> | 32/51 | 62.7% | 24/51 |
| Total | 3 | Historical probability pool · <code>earlier_week/pooled_opponents/nfl_total_transfer</code> | 32/51 | 62.7% | 24/51 |
| Total | 5 | Archived football probability · <code>earlier_week/best_opponent/none</code> | 31/51 | 60.8% | 24/51 |

</details>

Each entry represents a distinct full-season set of signed calls. The dashboard gives input features, policy rules, registration aliases and the number tied at fifth. Scores use held 2026 outcomes. [Live FBS dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Whole-season top five](top-five.csv)

## All games

| Game and kickoff | Final score or status | Reviewed spread-model points and earlier forecast | Winner pick | Signed spread pick | Total pick |
|---|---|---|---|---|---|
| Liberty vs. Coastal Carolina · Sep 24, 16:30:00 PT | 34–17 (away–home) | Liberty 27.0 · Coastal Carolina 24.5 · <details><summary>Earlier score forecast</summary>Liberty 23.9 · Coastal Carolina 28.9 · Coastal Carolina 58.4% · Earlier score model · V148 football ridge, local score distribution</details> | Liberty · correct | Liberty -2.5 · correct | Under 51.5 · correct |
| Army vs. Temple · Sep 25, 13:00:00 PT | 21–17 (away–home) | Army 26.4 · Temple 23.9 · <details><summary>Earlier score forecast</summary>Army 28.8 · Temple 19.6 · Army 67.7% · Earlier score model · V148 football ridge, local score distribution</details> | Army · correct | Temple +3.5 · wrong | Over 48.5 · wrong |
| Howard vs. Rutgers · Sep 25, 16:00:00 PT | 7–58 (away–home) | Howard 9.0 · Rutgers 51.5 · <details><summary>Earlier score forecast</summary>Howard 12.6 · Rutgers 44.0 · Rutgers 98.8% · Earlier score model · V148 football ridge, local score distribution</details> | Rutgers · correct | Rutgers -41.5 · correct | Under 57.5 · wrong |
| Navy vs. UAB · Sep 25, 16:00:00 PT | 20–24 (away–home) | Navy 28.9 · UAB 23.2 · <details><summary>Earlier score forecast</summary>Navy 32.3 · UAB 23.4 · Navy 76.4% · Earlier score model · V148 football ridge, local score distribution</details> | Navy · wrong | UAB +6.5 · correct | Over 49.5 · wrong |
| Northwestern vs. Indiana · Sep 25, 17:00:00 PT | 23–29 (away–home) | Northwestern 14.9 · Indiana 36.0 · <details><summary>Earlier score forecast</summary>Northwestern 11.7 · Indiana 42.0 · Indiana 98.4% · Earlier score model · V148 football ridge, local score distribution</details> | Indiana · correct | Indiana -20.5 · wrong | Over 49.5 · correct |
| Clemson vs. California · Sep 25, 19:30:00 PT | 24–10 (away–home) | Clemson 27.5 · California 25.8 · <details><summary>Earlier score forecast</summary>Clemson 25.9 · California 23.2 · Clemson 60.2% · Earlier score model · V148 football ridge, local score distribution</details> | Clemson · correct | California +2.5 · wrong | Over 51.5 · wrong |
| Texas vs. Tennessee · Sep 26, 09:00:00 PT | 20–17 (away–home) | Texas 30.1 · Tennessee 25.2 · <details><summary>Earlier score forecast</summary>Texas 26.5 · Tennessee 32.8 · Tennessee 61.8% · Earlier score model · V148 football ridge, local score distribution</details> | Texas · correct | Texas -4.5 · wrong | Under 54.5 · correct |
| Sam Houston vs. Texas Tech · Sep 26, 09:00:00 PT | 14–49 (away–home) | Sam Houston 10.7 · Texas Tech 46.3 · <details><summary>Earlier score forecast</summary>Sam Houston 10.8 · Texas Tech 42.5 · Texas Tech 98.8% · Earlier score model · V148 football ridge, local score distribution</details> | Texas Tech · correct | Texas Tech -33.5 · correct | Over 56.5 · correct |
| Colorado vs. Baylor · Sep 26, 09:00:00 PT | 13–23 (away–home) | Colorado 22.8 · Baylor 33.1 · <details><summary>Earlier score forecast</summary>Colorado 22.4 · Baylor 31.8 · Baylor 69.9% · Earlier score model · V148 football ridge, local score distribution</details> | Baylor · correct | Baylor -9.5 · correct | Under 54.5 · correct |
| Bucknell vs. Pittsburgh · Sep 26, 09:00:00 PT | 0–59 (away–home) | Bucknell 6.1 · Pittsburgh 62.1 · <details><summary>Earlier score forecast</summary>Bucknell 9.3 · Pittsburgh 47.4 · Pittsburgh 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Pittsburgh · correct | Pittsburgh -54.5 · correct | Under 62.5 · correct |
| Virginia Tech vs. Boston College · Sep 26, 09:00:00 PT | 21–14 (away–home) | Virginia Tech 30.6 · Boston College 17.5 · <details><summary>Earlier score forecast</summary>Virginia Tech 29.6 · Boston College 24.0 · Virginia Tech 63.7% · Earlier score model · V148 football ridge, local score distribution</details> | Virginia Tech · correct | Boston College +14.5 · correct | Over 45.5 · wrong |
| Wake Forest vs. Louisville · Sep 26, 09:00:00 PT | 30–27 (away–home) | Wake Forest 22.4 · Louisville 35.1 · <details><summary>Earlier score forecast</summary>Wake Forest 23.9 · Louisville 36.7 · Louisville 81.7% · Earlier score model · V148 football ridge, local score distribution</details> | Louisville · wrong | Louisville -11.5 · wrong | Over 57.5 · wrong |
| Illinois vs. Ohio State · Sep 26, 09:00:00 PT | 19–42 (away–home) | Illinois 14.5 · Ohio State 40.5 · <details><summary>Earlier score forecast</summary>Illinois 12.4 · Ohio State 38.2 · Ohio State 95.3% · Earlier score model · V148 football ridge, local score distribution</details> | Ohio State · correct | Ohio State -24.5 · wrong | Over 53.5 · correct |
| San Diego State vs. Toledo · Sep 26, 09:00:00 PT | 16–41 (away–home) | San Diego State 24.6 · Toledo 27.9 · <details><summary>Earlier score forecast</summary>San Diego State 19.8 · Toledo 31.2 · Toledo 72.7% · Earlier score model · V148 football ridge, local score distribution</details> | Toledo · correct | San Diego State +3.5 · wrong | Over 50.5 · correct |
| Colorado State vs. UTSA · Sep 26, 09:00:00 PT | 45–59 (away–home) | Colorado State 20.9 · UTSA 36.3 · <details><summary>Earlier score forecast</summary>Colorado State 21.8 · UTSA 37.9 · UTSA 88.2% · Earlier score model · V148 football ridge, local score distribution</details> | UTSA · correct | UTSA -13.5 · correct | Over 57.5 · correct |
| UNLV vs. Akron · Sep 26, 09:00:00 PT | 38–10 (away–home) | UNLV 34.2 · Akron 21.0 · <details><summary>Earlier score forecast</summary>UNLV 27.5 · Akron 23.8 · UNLV 59.6% · Earlier score model · V148 football ridge, local score distribution</details> | UNLV · correct | Akron +13.5 · wrong | Over 49.5 · wrong |
| Ball State vs. Kent State · Sep 26, 09:00:00 PT | 13–26 (away–home) | Ball State 24.4 · Kent State 27.9 · <details><summary>Earlier score forecast</summary>Ball State 26.7 · Kent State 28.0 · Ball State 54.7% · Earlier score model · V148 football ridge, local score distribution</details> | Kent State · correct | Kent State -2.5 · correct | Over 50.5 · wrong |
| South Alabama vs. Kentucky · Sep 26, 09:45:00 PT | 21–45 (away–home) | South Alabama 17.5 · Kentucky 38.0 · <details><summary>Earlier score forecast</summary>South Alabama 24.6 · Kentucky 27.5 · Kentucky 54.3% · Earlier score model · V148 football ridge, local score distribution</details> | Kentucky · correct | Kentucky -20.5 · correct | Over 54.5 · correct |
| Lindenwood vs. Eastern Michigan · Sep 26, 10:00:00 PT | 3–29 (away–home) | Lindenwood 14.7 · Eastern Michigan 39.7 · <details><summary>Earlier score forecast</summary>Lindenwood 14.0 · Eastern Michigan 38.8 · Eastern Michigan 94.7% · Earlier score model · V148 football ridge, local score distribution</details> | Eastern Michigan · correct | Eastern Michigan -23.5 · correct | Under 53.5 · correct |
| UCLA vs. Maryland · Sep 26, 10:30:00 PT | 54–3 (away–home) | UCLA 28.7 · Maryland 27.2 · <details><summary>Earlier score forecast</summary>UCLA 21.4 · Maryland 32.3 · Maryland 71.4% · Earlier score model · V148 football ridge, local score distribution</details> | UCLA · correct | Maryland +2.5 · wrong | Over 55.5 · correct |
| Notre Dame vs. Purdue · Sep 26, 11:00:00 PT | 49–10 (away–home) | Notre Dame 40.9 · Purdue 14.9 · <details><summary>Earlier score forecast</summary>Notre Dame 41.6 · Purdue 15.8 · Notre Dame 95.3% · Earlier score model · V148 football ridge, local score distribution</details> | Notre Dame · correct | Purdue +27.5 · wrong | Over 56.5 · correct |
| Northern Illinois vs. Georgia State · Sep 26, 11:00:00 PT | 14–35 (away–home) | Northern Illinois 22.3 · Georgia State 34.2 · <details><summary>Earlier score forecast</summary>Northern Illinois 19.6 · Georgia State 32.3 · Georgia State 78.9% · Earlier score model · V148 football ridge, local score distribution</details> | Georgia State · correct | Georgia State -9.5 · correct | Over 56.5 · wrong |
| Central Arkansas vs. Florida State · Sep 26, 12:00:00 PT | 7–34 (away–home) | Central Arkansas 9.3 · Florida State 58.5 · <details><summary>Earlier score forecast</summary>Central Arkansas 10.4 · Florida State 44.1 · Florida State 98.4% · Earlier score model · V148 football ridge, local score distribution</details> | Pair unavailable | Florida State -45.5 · wrong | Under 62.5 · correct |
| Hawai&#x27;i vs. Wyoming · Sep 26, 12:00:00 PT | 10–27 (away–home) | Hawai&#x27;i 23.7 · Wyoming 22.4 · <details><summary>Earlier score forecast</summary>Hawai&#x27;i 19.4 · Wyoming 23.2 · Wyoming 68.3% · Earlier score model · V148 football ridge, local score distribution</details> | Wyoming · correct | Wyoming +1.5 · correct | Under 44.5 · correct |
| Ole Miss vs. Florida · Sep 26, 12:30:00 PT | 28–52 (away–home) | Ole Miss 26.5 · Florida 31.2 · <details><summary>Earlier score forecast</summary>Ole Miss 28.7 · Florida 28.9 · Ole Miss 54.3% · Earlier score model · V148 football ridge, local score distribution</details> | Florida · correct | Florida -3.5 · correct | Under 59.5 · wrong |
| Oklahoma vs. Georgia · Sep 26, 12:30:00 PT | 13–41 (away–home) | Oklahoma 16.1 · Georgia 29.7 · <details><summary>Earlier score forecast</summary>Oklahoma 19.7 · Georgia 33.8 · Georgia 84.8% · Earlier score model · V148 football ridge, local score distribution</details> | Georgia · correct | Georgia -11.5 · correct | Over 42.5 · correct |
| TCU vs. UCF · Sep 26, 12:30:00 PT | 13–21 (away–home) | TCU 26.6 · UCF 23.9 · <details><summary>Earlier score forecast</summary>TCU 23.9 · UCF 28.0 · UCF 56.2% · Earlier score model · V148 football ridge, local score distribution</details> | TCU · wrong | UCF +4.5 · correct | Under 49.5 · correct |
| Utah vs. Iowa State · Sep 26, 12:30:00 PT | 31–17 (away–home) | Utah 28.0 · Iowa State 21.4 · <details><summary>Earlier score forecast</summary>Utah 27.6 · Iowa State 23.2 · Utah 60.2% · Earlier score model · V148 football ridge, local score distribution</details> | Utah · correct | Iowa State +7.5 · wrong | Under 47.5 · wrong |
| William &amp; Mary vs. Duke · Sep 26, 12:30:00 PT | 7–62 (away–home) | William &amp; Mary 11.4 · Duke 46.0 · <details><summary>Earlier score forecast</summary>William &amp; Mary 10.9 · Duke 46.2 · Duke 98.8% · Earlier score model · V148 football ridge, local score distribution</details> | Duke · correct | William &amp; Mary +43.5 · wrong | Under 62.5 · wrong |
| Iowa vs. Michigan · Sep 26, 12:30:00 PT | 20–19 (away–home) | Iowa 18.3 · Michigan 24.5 · <details><summary>Earlier score forecast</summary>Iowa 18.8 · Michigan 19.7 · Michigan 57.8% · Earlier score model · V148 football ridge, local score distribution</details> | Michigan · wrong | Michigan -5.5 · wrong | Under 39.5 · correct |
| Boise State vs. Western Michigan · Sep 26, 12:30:00 PT | 32–7 (away–home) | Boise State 29.6 · Western Michigan 22.8 · <details><summary>Earlier score forecast</summary>Boise State 25.1 · Western Michigan 25.8 · Boise State 55.3% · Earlier score model · V148 football ridge, local score distribution</details> | Boise State · correct | Western Michigan +7.5 · wrong | Under 50.5 · correct |
| UConn vs. Miami (OH) · Sep 26, 12:30:00 PT | 21–24 (away–home) | UConn 25.2 · Miami (OH) 28.3 · <details><summary>Earlier score forecast</summary>UConn 25.3 · Miami (OH) 29.4 · Miami (OH) 56.8% · Earlier score model · V148 football ridge, local score distribution</details> | Miami (OH) · correct | Miami (OH) -2.5 · correct | Over 52.5 · wrong |
| New Mexico vs. New Mexico State · Sep 26, 12:30:00 PT | 42–18 (away–home) | New Mexico 29.7 · New Mexico State 19.2 · <details><summary>Earlier score forecast</summary>New Mexico 29.9 · New Mexico State 25.6 · New Mexico 58.4% · Earlier score model · V148 football ridge, local score distribution</details> | New Mexico · correct | New Mexico State +11.5 · wrong | Under 51.5 · wrong |
| Robert Morris vs. Buffalo · Sep 26, 12:30:00 PT | 28–31 (away–home) | Robert Morris 9.5 · Buffalo 39.8 · <details><summary>Earlier score forecast</summary>Robert Morris 11.0 · Buffalo 43.0 · Buffalo 98.8% · Earlier score model · V148 football ridge, local score distribution</details> | Buffalo · correct | Buffalo -28.5 · wrong | Over 46.5 · correct |
| Stonehill vs. Ohio · Sep 26, 12:30:00 PT | 7–35 (away–home) | Stonehill 12.2 · Ohio 47.5 · <details><summary>Earlier score forecast</summary>Stonehill 15.5 · Ohio 39.9 · Ohio 95.0% · Earlier score model · V148 football ridge, local score distribution</details> | Ohio · correct | Ohio -33.5 · wrong | Over 52.5 · wrong |
| Gardner-Webb vs. Marshall · Sep 26, 12:30:00 PT | 35–36 (away–home) | Gardner-Webb 16.2 · Marshall 42.2 · <details><summary>Earlier score forecast</summary>Gardner-Webb 20.7 · Marshall 34.7 · Marshall 85.7% · Earlier score model · V148 football ridge, local score distribution</details> | Marshall · correct | Marshall -24.5 · wrong | Under 55.5 · wrong |
| Houston vs. Georgia Southern · Sep 26, 13:00:00 PT | 42–28 (away–home) | Houston 36.1 · Georgia Southern 19.9 · <details><summary>Earlier score forecast</summary>Houston 28.0 · Georgia Southern 23.8 · Houston 59.6% · Earlier score model · V148 football ridge, local score distribution</details> | Houston · correct | Georgia Southern +17.5 · correct | Over 56.5 · correct |
| North Carolina Central vs. East Carolina · Sep 26, 13:00:00 PT | 9–42 (away–home) | North Carolina Central 10.7 · East Carolina 50.6 · <details><summary>Earlier score forecast</summary>North Carolina Central 10.4 · East Carolina 46.3 · East Carolina 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | East Carolina · correct | East Carolina -35.5 · wrong | Under 55.5 · correct |
| Vanderbilt vs. Auburn · Sep 26, 13:15:00 PT | 15–21 (away–home) | Vanderbilt 22.3 · Auburn 32.7 · <details><summary>Earlier score forecast</summary>Vanderbilt 22.2 · Auburn 28.3 · Auburn 67.7% · Earlier score model · V148 football ridge, local score distribution</details> | Auburn · correct | Vanderbilt +10.5 · correct | Over 54.5 · wrong |
| Nebraska vs. Michigan State · Sep 26, 14:00:00 PT | 31–13 (away–home) | Nebraska 28.1 · Michigan State 23.2 · <details><summary>Earlier score forecast</summary>Nebraska 28.3 · Michigan State 24.5 · Nebraska 63.0% · Earlier score model · V148 football ridge, local score distribution</details> | Nebraska · correct | Michigan State +6.5 · wrong | Under 49.5 · correct |
| Wisconsin vs. Penn State · Sep 26, 14:00:00 PT | 24–20 (away–home) | Wisconsin 17.3 · Penn State 28.4 · <details><summary>Earlier score forecast</summary>Wisconsin 11.3 · Penn State 33.8 · Penn State 93.5% · Earlier score model · V148 football ridge, local score distribution</details> | Penn State · wrong | Penn State -9.5 · wrong | Over 43.5 · correct |
| South Florida vs. Bowling Green · Sep 26, 14:00:00 PT | 14–6 (away–home) | South Florida 34.0 · Bowling Green 16.7 · <details><summary>Earlier score forecast</summary>South Florida 30.6 · Bowling Green 18.4 · South Florida 75.8% · Earlier score model · V148 football ridge, local score distribution</details> | South Florida · correct | Bowling Green +17.5 · correct | Over 48.5 · wrong |
| Delaware vs. Virginia · Sep 26, 15:00:00 PT | 3–42 (away–home) | Delaware 17.1 · Virginia 37.2 · <details><summary>Earlier score forecast</summary>Delaware 17.5 · Virginia 38.8 · Virginia 92.5% · Earlier score model · V148 football ridge, local score distribution</details> | Virginia · correct | Delaware +20.5 · wrong | Under 53.5 · correct |
| Incarnate Word vs. Texas State · Sep 26, 15:00:00 PT | 10–63 (away–home) | Incarnate Word 18.6 · Texas State 50.7 · <details><summary>Earlier score forecast</summary>Incarnate Word 17.8 · Texas State 42.1 · Texas State 94.7% · Earlier score model · V148 football ridge, local score distribution</details> | Texas State · correct | Texas State -30.5 · correct | Over 67.5 · correct |
| Long Island University vs. Florida International · Sep 26, 15:00:00 PT | 3–20 (away–home) | Long Island University 13.3 · Florida International 41.7 · <details><summary>Earlier score forecast</summary>Long Island University 11.3 · Florida International 43.1 · Florida International 98.8% · Earlier score model · V148 football ridge, local score distribution</details> | Florida International · correct | Florida International -35.5 · wrong | Over 53.5 · wrong |
| James Madison vs. Old Dominion · Sep 26, 15:00:00 PT | 46–20 (away–home) | James Madison 24.9 · Old Dominion 20.1 · <details><summary>Earlier score forecast</summary>James Madison 30.1 · Old Dominion 22.8 · James Madison 68.3% · Earlier score model · V148 football ridge, local score distribution</details> | James Madison · correct | James Madison -6.5 · correct | Under 43.5 · wrong |
| Central Michigan vs. Miami · Sep 26, 15:30:00 PT | 3–52 (away–home) | Central Michigan 5.9 · Miami 48.1 · <details><summary>Earlier score forecast</summary>Central Michigan 6.9 · Miami 44.4 · Miami 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Miami · correct | Miami -41.5 · correct | Under 52.5 · wrong |
| Louisiana vs. Charlotte · Sep 26, 15:30:00 PT | 34–7 (away–home) | Louisiana 30.2 · Charlotte 21.1 · <details><summary>Earlier score forecast</summary>Louisiana 32.6 · Charlotte 22.8 · Louisiana 82.0% · Earlier score model · V148 football ridge, local score distribution</details> | Louisiana · correct | Charlotte +9.5 · wrong | Under 49.5 · correct |
| South Carolina vs. Alabama · Sep 26, 16:00:00 PT | 18–49 (away–home) | South Carolina 20.2 · Alabama 33.3 · <details><summary>Earlier score forecast</summary>South Carolina 19.3 · Alabama 33.2 · Alabama 83.9% · Earlier score model · V148 football ridge, local score distribution</details> | Alabama · correct | Alabama -11.5 · correct | Over 53.5 · correct |
| Kansas State vs. Cincinnati · Sep 26, 16:00:00 PT | 26–31 (away–home) | Kansas State 30.1 · Cincinnati 24.6 · <details><summary>Earlier score forecast</summary>Kansas State 29.2 · Cincinnati 27.7 · Kansas State 58.4% · Earlier score model · V148 football ridge, local score distribution</details> | Kansas State · wrong | Cincinnati +5.5 · correct | Over 55.5 · correct |
| Oklahoma State vs. West Virginia · Sep 26, 16:00:00 PT | 41–24 (away–home) | Oklahoma State 28.5 · West Virginia 31.5 · <details><summary>Earlier score forecast</summary>Oklahoma State 20.2 · West Virginia 32.9 · West Virginia 79.5% · Earlier score model · V148 football ridge, local score distribution</details> | West Virginia · wrong | West Virginia -1.5 · wrong | Under 60.5 · wrong |
| Southern Miss vs. Tulane · Sep 26, 16:00:00 PT | 21–24 (away–home) | Southern Miss 17.5 · Tulane 36.1 · <details><summary>Earlier score forecast</summary>Southern Miss 17.0 · Tulane 31.3 · Tulane 82.9% · Earlier score model · V148 football ridge, local score distribution</details> | Tulane · correct | Tulane -17.5 · wrong | Over 52.5 · wrong |
| Kennesaw State vs. Arkansas State · Sep 26, 16:00:00 PT | 14–17 (away–home) | Kennesaw State 23.8 · Arkansas State 30.6 · <details><summary>Earlier score forecast</summary>Kennesaw State 23.1 · Arkansas State 32.1 · Arkansas State 66.1% · Earlier score model · V148 football ridge, local score distribution</details> | Arkansas State · correct | Arkansas State -6.5 · wrong | Under 53.5 · correct |
| Mercyhurst vs. Western Kentucky · Sep 26, 16:00:00 PT | 7–52 (away–home) | Mercyhurst 10.3 · Western Kentucky 51.7 · <details><summary>Earlier score forecast</summary>Mercyhurst 13.4 · Western Kentucky 52.4 · Western Kentucky 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Western Kentucky · correct | Mercyhurst +41.5 · wrong | Over 58.5 · correct |
| Middle Tennessee vs. Jacksonville State · Sep 26, 16:00:00 PT | 13–23 (away–home) | Middle Tennessee 22.3 · Jacksonville State 30.1 · <details><summary>Earlier score forecast</summary>Middle Tennessee 19.3 · Jacksonville State 35.0 · Jacksonville State 86.6% · Earlier score model · V148 football ridge, local score distribution</details> | Jacksonville State · correct | Jacksonville State -7.5 · correct | Under 51.5 · correct |
| Texas A&amp;M vs. LSU · Sep 26, 16:30:00 PT | 6–35 (away–home) | Texas A&amp;M 22.0 · LSU 31.6 · <details><summary>Earlier score forecast</summary>Texas A&amp;M 25.8 · LSU 27.4 · Texas A&amp;M 54.3% · Earlier score model · V148 football ridge, local score distribution</details> | LSU · correct | LSU -8.5 · correct | Over 52.5 · wrong |
| Arizona vs. Washington State · Sep 26, 16:30:00 PT | 34–24 (away–home) | Arizona 30.1 · Washington State 20.7 · <details><summary>Earlier score forecast</summary>Arizona 22.9 · Washington State 22.6 · Washington State 51.6% · Earlier score model · V148 football ridge, local score distribution</details> | Arizona · correct | Washington State +11.5 · correct | Under 47.5 · wrong |
| Oregon vs. USC · Sep 26, 16:30:00 PT | 41–27 (away–home) | Oregon 30.9 · USC 29.3 · <details><summary>Earlier score forecast</summary>Oregon 28.6 · USC 31.2 · USC 53.7% · Earlier score model · V148 football ridge, local score distribution</details> | Oregon · correct | USC +3.5 · wrong | Over 61.5 · correct |
| Troy vs. Utah State · Sep 26, 16:30:00 PT | 10–21 (away–home) | Troy 22.8 · Utah State 26.8 · <details><summary>Earlier score forecast</summary>Troy 22.2 · Utah State 26.9 · Utah State 60.6% · Earlier score model · V148 football ridge, local score distribution</details> | Utah State · correct | Utah State -2.5 · correct | Under 49.5 · correct |
| Houston Christian vs. North Texas · Sep 26, 16:30:00 PT | 14–63 (away–home) | Houston Christian 11.8 · North Texas 46.3 · <details><summary>Earlier score forecast</summary>Houston Christian 7.2 · North Texas 56.0 · North Texas 99.7% · Earlier score model · V148 football ridge, local score distribution</details> | North Texas · correct | Houston Christian +38.5 · wrong | Over 60.5 · correct |
| App State vs. NC State · Sep 26, 16:30:00 PT | 31–41 (away–home) | App State 21.1 · NC State 34.6 · <details><summary>Earlier score forecast</summary>App State 22.4 · NC State 35.3 · NC State 82.0% · Earlier score model · V148 football ridge, local score distribution</details> | NC State · correct | App State +13.5 · correct | Over 55.5 · correct |
| Missouri vs. Mississippi State · Sep 26, 16:45:00 PT | 24–31 (away–home) | Missouri 26.5 · Mississippi State 31.5 · <details><summary>Earlier score forecast</summary>Missouri 28.7 · Mississippi State 29.6 · Missouri 50.9% · Earlier score model · V148 football ridge, local score distribution</details> | Mississippi State · correct | Mississippi State -3.5 · correct | Over 58.5 · wrong |
| Tulsa vs. Arkansas · Sep 26, 17:00:00 PT | 6–34 (away–home) | Tulsa 22.3 · Arkansas 30.2 · <details><summary>Earlier score forecast</summary>Tulsa 18.7 · Arkansas 33.9 · Arkansas 85.1% · Earlier score model · V148 football ridge, local score distribution</details> | Arkansas · correct | Arkansas -6.5 · correct | Under 50.5 · correct |
| Florida Atlantic vs. UL Monroe · Sep 26, 17:00:00 PT | 45–17 (away–home) | Florida Atlantic 34.4 · UL Monroe 23.8 · <details><summary>Earlier score forecast</summary>Florida Atlantic 28.6 · UL Monroe 29.6 · Florida Atlantic 51.2% · Earlier score model · V148 football ridge, local score distribution</details> | Florida Atlantic · correct | UL Monroe +11.5 · wrong | Over 57.5 · correct |
| Missouri State vs. SMU · Sep 26, 18:00:00 PT | 24–34 (away–home) | Missouri State 14.3 · SMU 45.3 · <details><summary>Earlier score forecast</summary>Missouri State 13.4 · SMU 43.8 · SMU 98.4% · Earlier score model · V148 football ridge, local score distribution</details> | SMU · correct | SMU -30.5 · wrong | Over 60.5 · wrong |
| Oregon State vs. UTEP · Sep 26, 18:00:00 PT | 33–7 (away–home) | Oregon State 33.2 · UTEP 22.0 · <details><summary>Earlier score forecast</summary>Oregon State 25.9 · UTEP 27.1 · Oregon State 56.5% · Earlier score model · V148 football ridge, local score distribution</details> | Oregon State · correct | UTEP +11.5 · wrong | Over 55.5 · wrong |
| Massachusetts vs. Sacramento State · Sep 26, 18:00:00 PT | 35–6 (away–home) | Massachusetts 28.0 · Sacramento State 22.7 · <details><summary>Earlier score forecast</summary>Massachusetts 20.3 · Sacramento State 32.6 · Sacramento State 76.1% · Earlier score model · V148 football ridge, local score distribution</details> | Massachusetts · correct | Sacramento State +5.5 · wrong | Under 49.5 · correct |
| Rice vs. Fresno State · Sep 26, 19:00:00 PT | 24–38 (away–home) | Rice 15.7 · Fresno State 29.9 · <details><summary>Earlier score forecast</summary>Rice 13.6 · Fresno State 31.8 · Fresno State 86.0% · Earlier score model · V148 football ridge, local score distribution</details> | Fresno State · correct | Fresno State -12.5 · correct | Under 43.5 · wrong |
| Georgia Tech vs. Stanford · Sep 26, 19:30:00 PT | 27–34 (away–home) | Georgia Tech 26.8 · Stanford 24.4 · <details><summary>Earlier score forecast</summary>Georgia Tech 27.8 · Stanford 21.7 · Georgia Tech 63.0% · Earlier score model · V148 football ridge, local score distribution</details> | Georgia Tech · wrong | Georgia Tech -2.5 · wrong | Over 48.5 · correct |
| Air Force vs. Nevada · Sep 26, 19:30:00 PT | 36–33 (away–home) | Air Force 28.7 · Nevada 23.9 · <details><summary>Earlier score forecast</summary>Air Force 25.1 · Nevada 23.0 · Air Force 56.2% · Earlier score model · V148 football ridge, local score distribution</details> | Air Force · correct | Nevada +5.5 · correct | Under 56.5 · wrong |
| Minnesota vs. Washington · Sep 26, 20:00:00 PT | 27–24 (away–home) | Minnesota 17.4 · Washington 29.8 · <details><summary>Earlier score forecast</summary>Minnesota 17.4 · Washington 27.6 · Washington 72.7% · Earlier score model · V148 football ridge, local score distribution</details> | Washington · wrong | Washington -11.5 · wrong | Under 45.5 · wrong |

<details><summary>Forecast clocks, market quote and issue times, model IDs and exact-pair proof for each game</summary>

| Game | Market | Policy / score source | Quote, PT | Issued, PT | Market evidence |
|---|---|---|---|---|---|
| Liberty vs. Coastal Carolina | Score forecast | V148 football ridge, local score distribution | Input Sep 24, 15:30:00 PT | — | archived pregame-input replay |
| Liberty vs. Coastal Carolina | Winner | forecast-only preseason stack | Sep 24, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Liberty vs. Coastal Carolina | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 24, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Liberty vs. Coastal Carolina | Total | team_h84_s8_m2 | Sep 24, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Army vs. Temple | Score forecast | V148 football ridge, local score distribution | Input Sep 25, 12:00:00 PT | — | archived pregame-input replay |
| Army vs. Temple | Winner | forecast-only preseason stack | Sep 25, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Army vs. Temple | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 25, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Army vs. Temple | Total | team_h84_s8_m2 | Sep 25, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Howard vs. Rutgers | Score forecast | V148 football ridge, local score distribution | Input Sep 25, 15:00:00 PT | — | archived pregame-input replay |
| Howard vs. Rutgers | Winner | forecast-only preseason stack | Sep 25, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Howard vs. Rutgers | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 25, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Howard vs. Rutgers | Total | team_h84_s8_m2 | Sep 25, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Navy vs. UAB | Score forecast | V148 football ridge, local score distribution | Input Sep 25, 15:00:00 PT | — | archived pregame-input replay |
| Navy vs. UAB | Winner | forecast-only preseason stack | Sep 25, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Navy vs. UAB | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 25, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Navy vs. UAB | Total | team_h84_s8_m2 | Sep 25, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northwestern vs. Indiana | Score forecast | V148 football ridge, local score distribution | Input Sep 25, 16:00:00 PT | — | archived pregame-input replay |
| Northwestern vs. Indiana | Winner | forecast-only preseason stack | Sep 25, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northwestern vs. Indiana | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 25, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northwestern vs. Indiana | Total | team_h84_s8_m2 | Sep 25, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Clemson vs. California | Score forecast | V148 football ridge, local score distribution | Input Sep 25, 18:30:00 PT | — | archived pregame-input replay |
| Clemson vs. California | Winner | forecast-only preseason stack | Sep 25, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Clemson vs. California | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 25, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Clemson vs. California | Total | team_h84_s8_m2 | Sep 25, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Texas vs. Tennessee | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 08:00:00 PT | — | archived pregame-input replay |
| Texas vs. Tennessee | Winner | forecast-only preseason stack | Sep 26, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas vs. Tennessee | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas vs. Tennessee | Total | team_h84_s8_m2 | Sep 26, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Sam Houston vs. Texas Tech | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 08:00:00 PT | — | archived pregame-input replay |
| Sam Houston vs. Texas Tech | Winner | forecast-only preseason stack | Sep 26, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Sam Houston vs. Texas Tech | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Sam Houston vs. Texas Tech | Total | team_h84_s8_m2 | Sep 26, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Colorado vs. Baylor | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 08:00:00 PT | — | archived pregame-input replay |
| Colorado vs. Baylor | Winner | forecast-only preseason stack | Sep 26, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Colorado vs. Baylor | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Colorado vs. Baylor | Total | team_h84_s8_m2 | Sep 26, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Bucknell vs. Pittsburgh | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 08:00:00 PT | — | archived pregame-input replay |
| Bucknell vs. Pittsburgh | Winner | forecast-only preseason stack | Sep 26, 08:40:28 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Bucknell vs. Pittsburgh | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Bucknell vs. Pittsburgh | Total | team_h84_s8_m2 | Sep 26, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Virginia Tech vs. Boston College | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 08:00:00 PT | — | archived pregame-input replay |
| Virginia Tech vs. Boston College | Winner | forecast-only preseason stack | Sep 26, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Virginia Tech vs. Boston College | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Virginia Tech vs. Boston College | Total | team_h84_s8_m2 | Sep 26, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wake Forest vs. Louisville | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 08:00:00 PT | — | archived pregame-input replay |
| Wake Forest vs. Louisville | Winner | forecast-only preseason stack | Sep 26, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wake Forest vs. Louisville | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wake Forest vs. Louisville | Total | team_h84_s8_m2 | Sep 26, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Illinois vs. Ohio State | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 08:00:00 PT | — | archived pregame-input replay |
| Illinois vs. Ohio State | Winner | forecast-only preseason stack | Sep 26, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Illinois vs. Ohio State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Illinois vs. Ohio State | Total | team_h84_s8_m2 | Sep 26, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| San Diego State vs. Toledo | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 08:00:00 PT | — | archived pregame-input replay |
| San Diego State vs. Toledo | Winner | forecast-only preseason stack | Sep 26, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| San Diego State vs. Toledo | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 08:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| San Diego State vs. Toledo | Total | team_h84_s8_m2 | Sep 26, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Colorado State vs. UTSA | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 08:00:00 PT | — | archived pregame-input replay |
| Colorado State vs. UTSA | Winner | forecast-only preseason stack | Sep 26, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Colorado State vs. UTSA | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Colorado State vs. UTSA | Total | team_h84_s8_m2 | Sep 26, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UNLV vs. Akron | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 08:00:00 PT | — | archived pregame-input replay |
| UNLV vs. Akron | Winner | forecast-only preseason stack | Sep 26, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UNLV vs. Akron | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UNLV vs. Akron | Total | team_h84_s8_m2 | Sep 26, 08:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Ball State vs. Kent State | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 08:00:00 PT | — | archived pregame-input replay |
| Ball State vs. Kent State | Winner | forecast-only preseason stack | Sep 26, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ball State vs. Kent State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ball State vs. Kent State | Total | team_h84_s8_m2 | Sep 26, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Alabama vs. Kentucky | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 08:45:00 PT | — | archived pregame-input replay |
| South Alabama vs. Kentucky | Winner | forecast-only preseason stack | Sep 26, 09:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Alabama vs. Kentucky | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 09:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Alabama vs. Kentucky | Total | team_h84_s8_m2 | Sep 26, 09:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Lindenwood vs. Eastern Michigan | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 09:00:00 PT | — | archived pregame-input replay |
| Lindenwood vs. Eastern Michigan | Winner | forecast-only preseason stack | Sep 26, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Lindenwood vs. Eastern Michigan | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 09:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Lindenwood vs. Eastern Michigan | Total | team_h84_s8_m2 | Sep 26, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UCLA vs. Maryland | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 09:30:00 PT | — | archived pregame-input replay |
| UCLA vs. Maryland | Winner | forecast-only preseason stack | Sep 26, 10:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UCLA vs. Maryland | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 10:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UCLA vs. Maryland | Total | team_h84_s8_m2 | Sep 26, 10:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Notre Dame vs. Purdue | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 10:00:00 PT | — | archived pregame-input replay |
| Notre Dame vs. Purdue | Winner | forecast-only preseason stack | Sep 26, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Notre Dame vs. Purdue | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Notre Dame vs. Purdue | Total | team_h84_s8_m2 | Sep 26, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northern Illinois vs. Georgia State | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 10:00:00 PT | — | archived pregame-input replay |
| Northern Illinois vs. Georgia State | Winner | forecast-only preseason stack | Sep 26, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northern Illinois vs. Georgia State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northern Illinois vs. Georgia State | Total | team_h84_s8_m2 | Sep 26, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Central Arkansas vs. Florida State | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 11:00:00 PT | — | archived pregame-input replay |
| Central Arkansas vs. Florida State | Winner | — | — | — | Market-wide exact proof open |
| Central Arkansas vs. Florida State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Central Arkansas vs. Florida State | Total | team_h84_s8_m2 | Sep 26, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Hawai&#x27;i vs. Wyoming | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 11:00:00 PT | — | archived pregame-input replay |
| Hawai&#x27;i vs. Wyoming | Winner | forecast-only preseason stack | Sep 26, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Hawai&#x27;i vs. Wyoming | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Hawai&#x27;i vs. Wyoming | Total | team_h84_s8_m2 | Sep 26, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ole Miss vs. Florida | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 11:30:00 PT | — | archived pregame-input replay |
| Ole Miss vs. Florida | Winner | forecast-only preseason stack | Sep 26, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ole Miss vs. Florida | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Ole Miss vs. Florida | Total | team_h84_s8_m2 | Sep 26, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Oklahoma vs. Georgia | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 11:30:00 PT | — | archived pregame-input replay |
| Oklahoma vs. Georgia | Winner | forecast-only preseason stack | Sep 26, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oklahoma vs. Georgia | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oklahoma vs. Georgia | Total | team_h84_s8_m2 | Sep 26, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| TCU vs. UCF | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 11:30:00 PT | — | archived pregame-input replay |
| TCU vs. UCF | Winner | forecast-only preseason stack | Sep 26, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| TCU vs. UCF | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| TCU vs. UCF | Total | team_h84_s8_m2 | Sep 26, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Utah vs. Iowa State | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 11:30:00 PT | — | archived pregame-input replay |
| Utah vs. Iowa State | Winner | forecast-only preseason stack | Sep 26, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Utah vs. Iowa State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Utah vs. Iowa State | Total | team_h84_s8_m2 | Sep 26, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| William &amp; Mary vs. Duke | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 11:30:00 PT | — | archived pregame-input replay |
| William &amp; Mary vs. Duke | Winner | forecast-only preseason stack | Sep 26, 12:10:08 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| William &amp; Mary vs. Duke | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| William &amp; Mary vs. Duke | Total | team_h84_s8_m2 | Sep 26, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Iowa vs. Michigan | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 11:30:00 PT | — | archived pregame-input replay |
| Iowa vs. Michigan | Winner | forecast-only preseason stack | Sep 26, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Iowa vs. Michigan | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Iowa vs. Michigan | Total | team_h84_s8_m2 | Sep 26, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Boise State vs. Western Michigan | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 11:30:00 PT | — | archived pregame-input replay |
| Boise State vs. Western Michigan | Winner | forecast-only preseason stack | Sep 26, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Boise State vs. Western Michigan | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Boise State vs. Western Michigan | Total | team_h84_s8_m2 | Sep 26, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| UConn vs. Miami (OH) | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 11:30:00 PT | — | archived pregame-input replay |
| UConn vs. Miami (OH) | Winner | forecast-only preseason stack | Sep 26, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UConn vs. Miami (OH) | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| UConn vs. Miami (OH) | Total | team_h84_s8_m2 | Sep 26, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Mexico vs. New Mexico State | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 11:30:00 PT | — | archived pregame-input replay |
| New Mexico vs. New Mexico State | Winner | forecast-only preseason stack | Sep 26, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Mexico vs. New Mexico State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Mexico vs. New Mexico State | Total | team_h84_s8_m2 | Sep 26, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Robert Morris vs. Buffalo | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 11:30:00 PT | — | archived pregame-input replay |
| Robert Morris vs. Buffalo | Winner | forecast-only preseason stack | Sep 26, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Robert Morris vs. Buffalo | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Robert Morris vs. Buffalo | Total | team_h84_s8_m2 | Sep 26, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Stonehill vs. Ohio | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 11:30:00 PT | — | archived pregame-input replay |
| Stonehill vs. Ohio | Winner | forecast-only preseason stack | Sep 26, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Stonehill vs. Ohio | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Stonehill vs. Ohio | Total | team_h84_s8_m2 | Sep 26, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Gardner-Webb vs. Marshall | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 11:30:00 PT | — | archived pregame-input replay |
| Gardner-Webb vs. Marshall | Winner | forecast-only preseason stack | Sep 26, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Gardner-Webb vs. Marshall | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Gardner-Webb vs. Marshall | Total | team_h84_s8_m2 | Sep 26, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Houston vs. Georgia Southern | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 12:00:00 PT | — | archived pregame-input replay |
| Houston vs. Georgia Southern | Winner | forecast-only preseason stack | Sep 26, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Houston vs. Georgia Southern | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Houston vs. Georgia Southern | Total | team_h84_s8_m2 | Sep 26, 12:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| North Carolina Central vs. East Carolina | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 12:00:00 PT | — | archived pregame-input replay |
| North Carolina Central vs. East Carolina | Winner | forecast-only preseason stack | Sep 26, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Carolina Central vs. East Carolina | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 12:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| North Carolina Central vs. East Carolina | Total | team_h84_s8_m2 | Sep 26, 12:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Vanderbilt vs. Auburn | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 12:15:00 PT | — | archived pregame-input replay |
| Vanderbilt vs. Auburn | Winner | forecast-only preseason stack | Sep 26, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Vanderbilt vs. Auburn | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Vanderbilt vs. Auburn | Total | team_h84_s8_m2 | Sep 26, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Nebraska vs. Michigan State | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 13:00:00 PT | — | archived pregame-input replay |
| Nebraska vs. Michigan State | Winner | forecast-only preseason stack | Sep 26, 13:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Nebraska vs. Michigan State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 13:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Nebraska vs. Michigan State | Total | team_h84_s8_m2 | Sep 26, 13:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wisconsin vs. Penn State | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 13:00:00 PT | — | archived pregame-input replay |
| Wisconsin vs. Penn State | Winner | forecast-only preseason stack | Sep 26, 13:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wisconsin vs. Penn State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 13:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wisconsin vs. Penn State | Total | team_h84_s8_m2 | Sep 26, 13:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Florida vs. Bowling Green | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 13:00:00 PT | — | archived pregame-input replay |
| South Florida vs. Bowling Green | Winner | forecast-only preseason stack | Sep 26, 13:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Florida vs. Bowling Green | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 13:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Florida vs. Bowling Green | Total | team_h84_s8_m2 | Sep 26, 13:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Delaware vs. Virginia | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 14:00:00 PT | — | archived pregame-input replay |
| Delaware vs. Virginia | Winner | forecast-only preseason stack | Sep 26, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Delaware vs. Virginia | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Delaware vs. Virginia | Total | team_h84_s8_m2 | Sep 26, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Incarnate Word vs. Texas State | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 14:00:00 PT | — | archived pregame-input replay |
| Incarnate Word vs. Texas State | Winner | forecast-only preseason stack | Sep 26, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Incarnate Word vs. Texas State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Incarnate Word vs. Texas State | Total | team_h84_s8_m2 | Sep 26, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Long Island University vs. Florida International | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 14:00:00 PT | — | archived pregame-input replay |
| Long Island University vs. Florida International | Winner | forecast-only preseason stack | Sep 26, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Long Island University vs. Florida International | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Long Island University vs. Florida International | Total | team_h84_s8_m2 | Sep 26, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| James Madison vs. Old Dominion | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 14:00:00 PT | — | archived pregame-input replay |
| James Madison vs. Old Dominion | Winner | forecast-only preseason stack | Sep 26, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| James Madison vs. Old Dominion | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| James Madison vs. Old Dominion | Total | team_h84_s8_m2 | Sep 26, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Central Michigan vs. Miami | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 14:30:00 PT | — | archived pregame-input replay |
| Central Michigan vs. Miami | Winner | forecast-only preseason stack | Sep 26, 15:10:34 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Central Michigan vs. Miami | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 15:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Central Michigan vs. Miami | Total | team_h84_s8_m2 | Sep 26, 15:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisiana vs. Charlotte | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 14:30:00 PT | — | archived pregame-input replay |
| Louisiana vs. Charlotte | Winner | forecast-only preseason stack | Sep 26, 15:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisiana vs. Charlotte | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 15:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisiana vs. Charlotte | Total | team_h84_s8_m2 | Sep 26, 15:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| South Carolina vs. Alabama | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 15:00:00 PT | — | archived pregame-input replay |
| South Carolina vs. Alabama | Winner | forecast-only preseason stack | Sep 26, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Carolina vs. Alabama | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Carolina vs. Alabama | Total | team_h84_s8_m2 | Sep 26, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kansas State vs. Cincinnati | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 15:00:00 PT | — | archived pregame-input replay |
| Kansas State vs. Cincinnati | Winner | forecast-only preseason stack | Sep 26, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kansas State vs. Cincinnati | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kansas State vs. Cincinnati | Total | team_h84_s8_m2 | Sep 26, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oklahoma State vs. West Virginia | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 15:00:00 PT | — | archived pregame-input replay |
| Oklahoma State vs. West Virginia | Winner | forecast-only preseason stack | Sep 26, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oklahoma State vs. West Virginia | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oklahoma State vs. West Virginia | Total | team_h84_s8_m2 | Sep 26, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Southern Miss vs. Tulane | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 15:00:00 PT | — | archived pregame-input replay |
| Southern Miss vs. Tulane | Winner | forecast-only preseason stack | Sep 26, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Southern Miss vs. Tulane | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Southern Miss vs. Tulane | Total | team_h84_s8_m2 | Sep 26, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kennesaw State vs. Arkansas State | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 15:00:00 PT | — | archived pregame-input replay |
| Kennesaw State vs. Arkansas State | Winner | forecast-only preseason stack | Sep 26, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kennesaw State vs. Arkansas State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kennesaw State vs. Arkansas State | Total | team_h84_s8_m2 | Sep 26, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Mercyhurst vs. Western Kentucky | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 15:00:00 PT | — | archived pregame-input replay |
| Mercyhurst vs. Western Kentucky | Winner | forecast-only preseason stack | Sep 26, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Mercyhurst vs. Western Kentucky | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Mercyhurst vs. Western Kentucky | Total | team_h84_s8_m2 | Sep 26, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Middle Tennessee vs. Jacksonville State | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 15:00:00 PT | — | archived pregame-input replay |
| Middle Tennessee vs. Jacksonville State | Winner | forecast-only preseason stack | Sep 26, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Middle Tennessee vs. Jacksonville State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Middle Tennessee vs. Jacksonville State | Total | team_h84_s8_m2 | Sep 26, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas A&amp;M vs. LSU | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 15:30:00 PT | — | archived pregame-input replay |
| Texas A&amp;M vs. LSU | Winner | forecast-only preseason stack | Sep 26, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas A&amp;M vs. LSU | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas A&amp;M vs. LSU | Total | team_h84_s8_m2 | Sep 26, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arizona vs. Washington State | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 15:30:00 PT | — | archived pregame-input replay |
| Arizona vs. Washington State | Winner | forecast-only preseason stack | Sep 26, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arizona vs. Washington State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Arizona vs. Washington State | Total | team_h84_s8_m2 | Sep 26, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oregon vs. USC | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 15:30:00 PT | — | archived pregame-input replay |
| Oregon vs. USC | Winner | forecast-only preseason stack | Sep 26, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oregon vs. USC | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oregon vs. USC | Total | team_h84_s8_m2 | Sep 26, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Troy vs. Utah State | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 15:30:00 PT | — | archived pregame-input replay |
| Troy vs. Utah State | Winner | forecast-only preseason stack | Sep 26, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Troy vs. Utah State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Troy vs. Utah State | Total | team_h84_s8_m2 | Sep 26, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Houston Christian vs. North Texas | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 15:30:00 PT | — | archived pregame-input replay |
| Houston Christian vs. North Texas | Winner | forecast-only preseason stack | Sep 26, 16:10:17 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Houston Christian vs. North Texas | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 16:14:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| Houston Christian vs. North Texas | Total | team_h84_s8_m2 | Sep 26, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| App State vs. NC State | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 15:30:00 PT | — | archived pregame-input replay |
| App State vs. NC State | Winner | forecast-only preseason stack | Sep 26, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| App State vs. NC State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| App State vs. NC State | Total | team_h84_s8_m2 | Sep 26, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Missouri vs. Mississippi State | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 15:45:00 PT | — | archived pregame-input replay |
| Missouri vs. Mississippi State | Winner | forecast-only preseason stack | Sep 26, 16:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Missouri vs. Mississippi State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 16:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Missouri vs. Mississippi State | Total | team_h84_s8_m2 | Sep 26, 16:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tulsa vs. Arkansas | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 16:00:00 PT | — | archived pregame-input replay |
| Tulsa vs. Arkansas | Winner | forecast-only preseason stack | Sep 26, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tulsa vs. Arkansas | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tulsa vs. Arkansas | Total | team_h84_s8_m2 | Sep 26, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida Atlantic vs. UL Monroe | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 16:00:00 PT | — | archived pregame-input replay |
| Florida Atlantic vs. UL Monroe | Winner | forecast-only preseason stack | Sep 26, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida Atlantic vs. UL Monroe | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 16:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Florida Atlantic vs. UL Monroe | Total | team_h84_s8_m2 | Sep 26, 16:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Missouri State vs. SMU | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 17:00:00 PT | — | archived pregame-input replay |
| Missouri State vs. SMU | Winner | forecast-only preseason stack | Sep 26, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Missouri State vs. SMU | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Missouri State vs. SMU | Total | team_h84_s8_m2 | Sep 26, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oregon State vs. UTEP | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 17:00:00 PT | — | archived pregame-input replay |
| Oregon State vs. UTEP | Winner | forecast-only preseason stack | Sep 26, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oregon State vs. UTEP | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oregon State vs. UTEP | Total | team_h84_s8_m2 | Sep 26, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Massachusetts vs. Sacramento State | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 17:00:00 PT | — | archived pregame-input replay |
| Massachusetts vs. Sacramento State | Winner | forecast-only preseason stack | Sep 26, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Massachusetts vs. Sacramento State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Massachusetts vs. Sacramento State | Total | team_h84_s8_m2 | Sep 26, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Rice vs. Fresno State | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 18:00:00 PT | — | archived pregame-input replay |
| Rice vs. Fresno State | Winner | forecast-only preseason stack | Sep 26, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Rice vs. Fresno State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Rice vs. Fresno State | Total | team_h84_s8_m2 | Sep 26, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia Tech vs. Stanford | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 18:30:00 PT | — | archived pregame-input replay |
| Georgia Tech vs. Stanford | Winner | forecast-only preseason stack | Sep 26, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia Tech vs. Stanford | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Georgia Tech vs. Stanford | Total | team_h84_s8_m2 | Sep 26, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Air Force vs. Nevada | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 18:30:00 PT | — | archived pregame-input replay |
| Air Force vs. Nevada | Winner | forecast-only preseason stack | Sep 26, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Air Force vs. Nevada | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Air Force vs. Nevada | Total | team_h84_s8_m2 | Sep 26, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Minnesota vs. Washington | Score forecast | V148 football ridge, local score distribution | Input Sep 26, 19:00:00 PT | — | archived pregame-input replay |
| Minnesota vs. Washington | Winner | forecast-only preseason stack | Sep 26, 19:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Minnesota vs. Washington | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 26, 19:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Minnesota vs. Washington | Total | team_h84_s8_m2 | Sep 26, 19:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |

| Liberty vs. Coastal Carolina | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 24, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Army vs. Temple | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 25, 12:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Howard vs. Rutgers | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 25, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Navy vs. UAB | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 25, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Northwestern vs. Indiana | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 25, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Clemson vs. California | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 25, 18:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Texas vs. Tennessee | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Sam Houston vs. Texas Tech | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Colorado vs. Baylor | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Bucknell vs. Pittsburgh | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Virginia Tech vs. Boston College | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Wake Forest vs. Louisville | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Illinois vs. Ohio State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| San Diego State vs. Toledo | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Colorado State vs. UTSA | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UNLV vs. Akron | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Ball State vs. Kent State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| South Alabama vs. Kentucky | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 08:45:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Lindenwood vs. Eastern Michigan | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 09:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UCLA vs. Maryland | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 09:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Notre Dame vs. Purdue | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 10:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Northern Illinois vs. Georgia State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 10:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Central Arkansas vs. Florida State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 11:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Hawai&#x27;i vs. Wyoming | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 11:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Ole Miss vs. Florida | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Oklahoma vs. Georgia | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| TCU vs. UCF | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Utah vs. Iowa State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| William &amp; Mary vs. Duke | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Iowa vs. Michigan | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Boise State vs. Western Michigan | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UConn vs. Miami (OH) | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| New Mexico vs. New Mexico State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Robert Morris vs. Buffalo | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Stonehill vs. Ohio | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Gardner-Webb vs. Marshall | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Houston vs. Georgia Southern | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 12:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| North Carolina Central vs. East Carolina | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 12:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Vanderbilt vs. Auburn | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 12:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Nebraska vs. Michigan State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 13:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Wisconsin vs. Penn State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 13:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| South Florida vs. Bowling Green | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 13:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Delaware vs. Virginia | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 14:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Incarnate Word vs. Texas State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 14:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Long Island University vs. Florida International | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 14:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| James Madison vs. Old Dominion | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 14:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Central Michigan vs. Miami | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 14:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Louisiana vs. Charlotte | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 14:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| South Carolina vs. Alabama | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Kansas State vs. Cincinnati | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Oklahoma State vs. West Virginia | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Southern Miss vs. Tulane | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Kennesaw State vs. Arkansas State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Mercyhurst vs. Western Kentucky | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Middle Tennessee vs. Jacksonville State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Texas A&amp;M vs. LSU | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Arizona vs. Washington State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Oregon vs. USC | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Troy vs. Utah State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Houston Christian vs. North Texas | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| App State vs. NC State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Missouri vs. Mississippi State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 15:45:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Tulsa vs. Arkansas | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Florida Atlantic vs. UL Monroe | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Missouri State vs. SMU | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 17:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Oregon State vs. UTEP | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 17:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Massachusetts vs. Sacramento State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 17:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Rice vs. Fresno State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 18:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Georgia Tech vs. Stanford | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 18:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Air Force vs. Nevada | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 18:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Minnesota vs. Washington | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 26, 19:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |

</details>

Selected model and Kalshi each choose a side on the same contract. The projected scores use the score source shown in the clock table. A missing pair remains in the fixture count.

[All weeks](README.md) · [Previous week](week-03.md) · [Next week](week-05.md)

</details>
