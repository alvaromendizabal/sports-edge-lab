# Week 1 · Opening weeks

[Open the live cutoff dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Top five with features and decision rules](horizon-top-five.csv) · [Every contract, issue and coverage gap](horizon-fixtures.csv)

| Forecast cutoff | Market | Season-selected policy | Correct / graded | Accuracy | Matched Kalshi | Missing finals | More correct for 70% |
|---|---|---|---:|---:|---:|---:|---:|
| T−5 days | Winner | interactions ExtraTrees from 2020 · 25% football blend | 46/51 | 90.20% | 47/51 | 48 | 0 |
| T−5 days | Spread | book and form ridge from 2020 · 51.5% confidence gate | 7/13 | 53.85% | 7/13 | 86 | 3 |
| T−5 days | Total | book and form ridge from 2020 · score means | 24/40 | 60.00% | 17/40 | 59 | 4 |
| T−1 day | Winner | Joint score law with current and earlier prices | 49/54 | 90.74% | 49/54 | 45 | 0 |
| T−1 day | Spread | Earlier-week native-price gradient boosting · 50% residual correction | 13/21 | 61.90% | 13/21 | 78 | 2 |
| T−1 day | Total | book and form ExtraTrees from 2020 · reverse local curve | 26/54 | 48.15% | 28/54 | 45 | 12 |
| T−1 hour | Winner | football ExtraTrees from 2020 · 55% confidence gate | 50/55 | 90.91% | 50/55 | 44 | 0 |
| T−1 hour | Spread | interactions ExtraTrees from 2020 · global settlement probability | 13/22 | 59.09% | 12/22 | 77 | 3 |
| T−1 hour | Total | book and form ridge from 2020 · 51.5% confidence gate | 27/55 | 49.09% | 26/55 | 44 | 12 |
| Just before T−15 | Winner | forecast-only preseason stack | 79/88 | 89.77% | 79/88 | 11 | 0 |
| Just before T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 53/99 | 53.54% | 49/99 | 0 | 17 |
| Just before T−15 | Total | team_h84_s8_m2 | 54/99 | 54.55% | 52/99 | 0 | 16 |
| Exact T−15 | Winner | forecast-only preseason stack | 64/73 | 87.67% | 64/73 | 26 | 0 |
| Exact T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 43/75 | 57.33% | 41/75 | 24 | 10 |
| Exact T−15 | Total | earlier_season/pooled_opponents/ridge_2016 | 40/71 | 56.34% | 34/71 | 28 | 10 |

Season-selected rules stay fixed across weeks. The top-five file also ranks the policies on each week’s own contracts. Each total uses graded 2026 games and a matched Kalshi reference. Historical model choices are retrospective.

<details><summary>Earlier T−15 release and fixture evidence</summary>

[All weeks](README.md) · [Next week](week-02.md)

2026-08-29 through 2026-09-07 Pacific · 99 fixtures · 99 finals · NCAA schedule.

| Market, same saved model | Latest at or before T−15 | Matched Kalshi | Exact T−15 | Matched Kalshi |
|---|---:|---:|---:|---:|
| Winner · Preseason winner stack | 87/96 | 87/96 | 64/73 | 64/73 |
| Spread · Confidence-gated joint margin | 55/99 | 49/99 | 47/75 | 41/75 |
| Total · Team scoring residual | 54/99 | 52/99 | 34/71 | 34/71 |


## Registered top five

<details><summary>Latest at or before T−15</summary>

| Market | Rank | Model and policy | Correct / graded | Accuracy | Matched Kalshi |
|---|---:|---|---:|---:|---:|
| Winner | 1 | Joint margin model · <code>joint_margin_99c2a395ee6c</code> | 88/96 | 91.7% | 87/96 |
| Winner | 1 | Football tree ensemble · <code>fbs_nfl_tree_total_original_q45</code> | 88/96 | 91.7% | 87/96 |
| Winner | 1 | Football tree ensemble · <code>fbs_nfl_tree_total_original_q45</code> | 88/96 | 91.7% | 87/96 |
| Winner | 4 | Recorded By 120 Minutes / Forecast-Only Preseason Stack · <code>recorded by 120 minutes / forecast-only preseason stack</code> | 87/96 | 90.6% | 87/96 |
| Winner | 4 | Archived football probability · <code>chronological T120 / three pure sport families</code> | 87/96 | 90.6% | 87/96 |
| Spread | 1 | Archived football probability · <code>chronological at 120 minutes / fixed 2025 design</code> | 59/99 | 59.6% | 49/99 |
| Spread | 1 | Earlier-settled model election · <code>chronological at 120 minutes / weekly design</code> | 59/99 | 59.6% | 49/99 |
| Spread | 1 | Archived football probability · <code>recorded by 120 minutes / fixed 2025 design</code> | 59/99 | 59.6% | 49/99 |
| Spread | 1 | Earlier-settled model election · <code>recorded by 120 minutes / weekly design</code> | 59/99 | 59.6% | 49/99 |
| Spread | 1 | Full Preseason Stack · <code>full preseason stack</code> | 59/99 | 59.6% | 49/99 |
| Total | 1 | Football tree ensemble · <code>fbs_nfl_tree_total_reversed_q45</code> | 61/99 | 61.6% | 52/99 |
| Total | 1 | Football tree ensemble · <code>fbs_nfl_tree_total_reversed_q45</code> | 61/99 | 61.6% | 52/99 |
| Total | 3 | Football tree ensemble · <code>fbs_nfl_tree_total_reversed_q45</code> | 60/99 | 60.6% | 52/99 |
| Total | 4 | Confidence-gated team points adjustment · <code>conf_0505_curve__v160_points8</code> | 58/99 | 58.6% | 52/99 |
| Total | 4 | Football tree ensemble · <code>earlier_week/best_opponent/trees_2020</code> | 58/99 | 58.6% | 52/99 |

</details>

<details><summary>Verified exact T−15</summary>

| Market | Rank | Model and policy | Correct / graded | Accuracy | Matched Kalshi |
|---|---:|---|---:|---:|---:|
| Winner | 1 | Joint margin model · <code>joint_margin_99c2a395ee6c</code> | 65/73 | 89.0% | 64/73 |
| Winner | 1 | Football tree ensemble · <code>fbs_nfl_tree_total_original_q45</code> | 65/73 | 89.0% | 64/73 |
| Winner | 1 | Football tree ensemble · <code>fbs_nfl_tree_total_original_q45</code> | 65/73 | 89.0% | 64/73 |
| Winner | 4 | Recorded By 120 Minutes / Forecast-Only Preseason Stack · <code>recorded by 120 minutes / forecast-only preseason stack</code> | 64/73 | 87.7% | 64/73 |
| Winner | 4 | Archived football probability · <code>chronological T120 / three pure sport families</code> | 64/73 | 87.7% | 64/73 |
| Spread | 1 | Joint margin model · <code>joint_margin_a57b871ec2a9</code> | 48/75 | 64.0% | 41/75 |
| Spread | 1 | Joint margin model · <code>joint_margin_a57b871ec2a9</code> | 48/75 | 64.0% | 41/75 |
| Spread | 1 | Confidence-gated joint margin model · <code>conf_0550_curve__joint_margin_a57b871ec2a9</code> | 48/75 | 64.0% | 41/75 |
| Spread | 1 | Confidence-gated joint margin model · <code>conf_0550_frozen_stack__joint_margin_a57b871ec2a9</code> | 48/75 | 64.0% | 41/75 |
| Spread | 1 | Confidence-gated joint margin model · <code>conf_0550_kalshi__joint_margin_a57b871ec2a9</code> | 48/75 | 64.0% | 41/75 |
| Total | 1 | Football tree ensemble · <code>fbs_nfl_tree_total_reversed_q45</code> | 45/71 | 63.4% | 34/71 |
| Total | 1 | Football tree ensemble · <code>fbs_nfl_tree_total_reversed_q45</code> | 45/71 | 63.4% | 34/71 |
| Total | 1 | Football tree ensemble · <code>fbs_nfl_tree_total_reversed_q45</code> | 45/71 | 63.4% | 34/71 |
| Total | 4 | Confidence-gated team points adjustment · <code>conf_0505_curve__v160_points8</code> | 41/71 | 57.7% | 34/71 |
| Total | 5 | Confidence-gated eight-game team score law · <code>conf_0550_curve__v160_team8</code> | 40/71 | 56.3% | 34/71 |

</details>

Each entry represents a distinct full-season set of signed calls. The dashboard gives input features, policy rules, registration aliases and the number tied at fifth. Scores use held 2026 outcomes. [Live FBS dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Whole-season top five](top-five.csv)

## All games

| Game and kickoff | Final score or status | Reviewed spread-model points and earlier forecast | Winner pick | Signed spread pick | Total pick |
|---|---|---|---|---|---|
| North Carolina vs. TCU · Aug 29, 09:00:00 PT | 15–10 (away–home) | North Carolina 19.9 · TCU 26.2 · <details><summary>Earlier score forecast</summary>North Carolina 18.0 · TCU 30.9 · TCU 79.8% · Earlier score model · V148 football ridge, local score distribution</details> | TCU · wrong | North Carolina +7.5 · correct | Over 46.5 · wrong |
| San José State vs. USC · Aug 29, 12:00:00 PT | 26–42 (away–home) | San José State 10.6 · USC 49.0 · <details><summary>Earlier score forecast</summary>San José State 15.4 · USC 40.9 · USC 96.0% · Earlier score model · V148 football ridge, local score distribution</details> | USC · correct | San José State +38.5 · correct | Under 61.5 · wrong |
| NC State vs. Virginia · Aug 29, 12:30:00 PT | 8–34 (away–home) | NC State 23.2 · Virginia 27.1 · <details><summary>Earlier score forecast</summary>NC State 20.7 · Virginia 30.1 · Virginia 70.8% · Earlier score model · V148 football ridge, local score distribution</details> | Virginia · correct | Virginia -3.5 · correct | Under 51.5 · correct |
| Jacksonville State vs. North Dakota State · Aug 29, 14:30:00 PT | 7–33 (away–home) | Jacksonville State 19.9 · North Dakota State 25.8 · <details><summary>Earlier score forecast</summary>Jacksonville State 22.7 · North Dakota State 28.1 · North Dakota State 64.3% · Earlier score model · V148 football ridge, local score distribution</details> | North Dakota State · correct | North Dakota State -6.5 · correct | Over 46.5 · wrong |
| Sacramento State vs. Eastern Michigan · Aug 29, 15:30:00 PT | 17–28 (away–home) | Sacramento State 21.8 · Eastern Michigan 30.4 · <details><summary>Earlier score forecast</summary>Sacramento State 19.1 · Eastern Michigan 34.9 · Eastern Michigan 87.3% · Earlier score model · V148 football ridge, local score distribution</details> | Eastern Michigan · correct | Eastern Michigan -8.5 · correct | Over 52.5 · wrong |
| Hawai&#x27;i vs. Stanford · Aug 29, 16:00:00 PT | 27–37 (away–home) | Hawai&#x27;i 22.6 · Stanford 25.7 · <details><summary>Earlier score forecast</summary>Hawai&#x27;i 22.7 · Stanford 27.3 · Stanford 61.8% · Earlier score model · V148 football ridge, local score distribution</details> | Stanford · correct | Hawai&#x27;i +4.5 · wrong | Over 48.5 · correct |
| New Mexico State vs. Florida State · Aug 29, 16:00:00 PT | 17–34 (away–home) | New Mexico State 11.1 · Florida State 41.8 · <details><summary>Earlier score forecast</summary>New Mexico State 14.6 · Florida State 36.4 · Florida State 91.9% · Earlier score model · V148 football ridge, local score distribution</details> | Florida State · correct | New Mexico State +31.5 · correct | Under 54.5 · correct |
| Memphis vs. UNLV · Aug 29, 19:00:00 PT | 27–21 (away–home) | Memphis 25.0 · UNLV 29.4 · <details><summary>Earlier score forecast</summary>Memphis 24.4 · UNLV 32.9 · UNLV 60.6% · Earlier score model · V148 football ridge, local score distribution</details> | UNLV · wrong | Memphis +4.5 · correct | Under 55.5 · correct |
| Massachusetts vs. Rutgers · Sep 3, 15:00:00 PT | 37–21 (away–home) | Massachusetts 11.8 · Rutgers 41.7 · <details><summary>Earlier score forecast</summary>Massachusetts 13.1 · Rutgers 42.1 · Rutgers 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Rutgers · wrong | Massachusetts +30.5 · correct | Over 54.5 · correct |
| Bethune-Cookman vs. UCF · Sep 3, 16:00:00 PT | 6–73 (away–home) | Bethune-Cookman 8.3 · UCF 52.4 · <details><summary>Earlier score forecast</summary>Bethune-Cookman 9.2 · UCF 44.2 · UCF 98.8% · Earlier score model · V148 football ridge, local score distribution</details> | UCF · correct | Bethune-Cookman +45.5 · wrong | Over 58.5 · correct |
| Akron vs. Wake Forest · Sep 3, 16:00:00 PT | 16–38 (away–home) | Akron 11.4 · Wake Forest 36.9 · <details><summary>Earlier score forecast</summary>Akron 16.0 · Wake Forest 35.8 · Wake Forest 91.9% · Earlier score model · V148 football ridge, local score distribution</details> | Wake Forest · correct | Akron +27.5 · correct | Over 50.5 · correct |
| Merrimack vs. Delaware · Sep 3, 16:00:00 PT | 7–42 (away–home) | Merrimack 12.9 · Delaware 43.6 · <details><summary>Earlier score forecast</summary>Merrimack 14.7 · Delaware 41.3 · Delaware 97.5% · Earlier score model · V148 football ridge, local score distribution</details> | Delaware · correct | Merrimack +33.5 · wrong | Under 56.5 · correct |
| West Georgia vs. Kennesaw State · Sep 3, 16:00:00 PT | 0–47 (away–home) | West Georgia 14.5 · Kennesaw State 36.5 · <details><summary>Earlier score forecast</summary>West Georgia 17.8 · Kennesaw State 35.8 · Kennesaw State 88.8% · Earlier score model · V148 football ridge, local score distribution</details> | Kennesaw State · correct | Kennesaw State -21.5 · correct | Over 49.5 · wrong |
| UAlbany vs. Buffalo · Sep 3, 16:00:00 PT | 17–21 (away–home) | UAlbany 13.3 · Buffalo 38.6 · <details><summary>Earlier score forecast</summary>UAlbany 14.7 · Buffalo 38.3 · Buffalo 94.4% · Earlier score model · V148 football ridge, local score distribution</details> | Buffalo · correct | Buffalo -17.5 · wrong | Under 47.5 · correct |
| Arkansas-Pine Bluff vs. Missouri · Sep 3, 17:00:00 PT | 14–54 (away–home) | Arkansas-Pine Bluff 3.0 · Missouri 59.6 · <details><summary>Earlier score forecast</summary>Arkansas-Pine Bluff 4.6 · Missouri 50.2 · Missouri 99.7% · Earlier score model · V148 football ridge, local score distribution</details> | Missouri · correct | Missouri -54.5 · wrong | Over 61.5 · correct |
| Colorado vs. Georgia Tech · Sep 3, 17:00:00 PT | 14–13 (away–home) | Colorado 22.8 · Georgia Tech 29.8 · <details><summary>Earlier score forecast</summary>Colorado 18.1 · Georgia Tech 35.5 · Georgia Tech 86.6% · Earlier score model · V148 football ridge, local score distribution</details> | Georgia Tech · wrong | Georgia Tech -6.5 · wrong | Over 52.5 · wrong |
| Eastern Illinois vs. Minnesota · Sep 3, 17:00:00 PT | 7–59 (away–home) | Eastern Illinois 5.7 · Minnesota 49.3 · <details><summary>Earlier score forecast</summary>Eastern Illinois 8.1 · Minnesota 43.9 · Minnesota 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Minnesota · correct | Minnesota -43.5 · correct | Over 52.5 · correct |
| Idaho vs. Utah · Sep 3, 18:00:00 PT | 14–66 (away–home) | Idaho 12.0 · Utah 49.1 · <details><summary>Earlier score forecast</summary>Idaho 11.0 · Utah 43.2 · Utah 98.8% · Earlier score model · V148 football ridge, local score distribution</details> | Utah · correct | Utah -35.5 · correct | Over 60.5 · correct |
| UAB vs. Illinois · Sep 3, 18:00:00 PT | 23–42 (away–home) | UAB 14.5 · Illinois 40.0 · <details><summary>Earlier score forecast</summary>UAB 15.9 · Illinois 38.9 · Illinois 93.2% · Earlier score model · V148 football ridge, local score distribution</details> | Illinois · correct | Illinois -24.5 · wrong | Under 54.5 · wrong |
| San José State vs. Eastern Michigan · Sep 4, 15:30:00 PT | 27–21 (away–home) | San José State 26.1 · Eastern Michigan 27.3 · <details><summary>Earlier score forecast</summary>San José State 22.1 · Eastern Michigan 31.0 · Eastern Michigan 67.7% · Earlier score model · V148 football ridge, local score distribution</details> | Eastern Michigan · wrong | San José State +1.5 · correct | Over 54.5 · wrong |
| Indiana State vs. Purdue · Sep 4, 16:00:00 PT | 19–44 (away–home) | Indiana State 11.2 · Purdue 47.3 · <details><summary>Earlier score forecast</summary>Indiana State 12.3 · Purdue 43.0 · Purdue 98.4% · Earlier score model · V148 football ridge, local score distribution</details> | Purdue · correct | Purdue -34.5 · wrong | Under 56.5 · wrong |
| North Carolina A&amp;T vs. Georgia State · Sep 4, 16:00:00 PT | 10–59 (away–home) | North Carolina A&amp;T 14.6 · Georgia State 43.8 · <details><summary>Earlier score forecast</summary>North Carolina A&amp;T 16.1 · Georgia State 41.1 · Georgia State 96.0% · Earlier score model · V148 football ridge, local score distribution</details> | Georgia State · correct | Georgia State -28.5 · correct | Over 55.5 · correct |
| UTEP vs. Oklahoma · Sep 4, 17:00:00 PT | 0–51 (away–home) | UTEP 5.1 · Oklahoma 47.3 · <details><summary>Earlier score forecast</summary>UTEP 10.9 · Oklahoma 37.9 · Oklahoma 97.5% · Earlier score model · V148 football ridge, local score distribution</details> | Oklahoma · correct | Oklahoma -41.5 · correct | Under 51.5 · correct |
| Long Island University vs. Kansas · Sep 4, 17:00:00 PT | 6–51 (away–home) | Long Island University 10.2 · Kansas 45.2 · <details><summary>Earlier score forecast</summary>Long Island University 9.9 · Kansas 45.6 · Kansas 98.8% · Earlier score model · V148 football ridge, local score distribution</details> | Kansas · correct | Long Island University +45.5 · correct | Under 56.5 · wrong |
| Toledo vs. Michigan State · Sep 4, 17:00:00 PT | 20–30 (away–home) | Toledo 18.8 · Michigan State 29.4 · <details><summary>Earlier score forecast</summary>Toledo 25.0 · Michigan State 23.6 · Toledo 55.3% · Earlier score model · V148 football ridge, local score distribution</details> | Michigan State · correct | Michigan State -9.5 · correct | Under 48.5 · wrong |
| Miami vs. Stanford · Sep 4, 18:00:00 PT | 45–6 (away–home) | Miami 35.1 · Stanford 11.7 · <details><summary>Earlier score forecast</summary>Miami 30.5 · Stanford 16.9 · Miami 78.0% · Earlier score model · V148 football ridge, local score distribution</details> | Miami · correct | Stanford +24.5 · wrong | Over 47.5 · correct |
| Fresno State vs. USC · Sep 4, 18:00:00 PT | 0–39 (away–home) | Fresno State 14.8 · USC 36.2 · <details><summary>Earlier score forecast</summary>Fresno State 18.1 · USC 34.1 · USC 83.9% · Earlier score model · V148 football ridge, local score distribution</details> | USC · correct | Fresno State +21.5 · wrong | Over 51.5 · wrong |
| East Carolina vs. Alabama · Sep 5, 09:00:00 PT | 10–48 (away–home) | East Carolina 12.0 · Alabama 40.4 · <details><summary>Earlier score forecast</summary>East Carolina 16.9 · Alabama 33.2 · Alabama 84.2% · Earlier score model · V148 football ridge, local score distribution</details> | Alabama · correct | Alabama -27.5 · correct | Under 52.5 · wrong |
| Oregon State vs. Houston · Sep 5, 09:00:00 PT | 20–33 (away–home) | Oregon State 14.3 · Houston 36.3 · <details><summary>Earlier score forecast</summary>Oregon State 16.8 · Houston 32.5 · Houston 82.3% · Earlier score model · V148 football ridge, local score distribution</details> | Houston · correct | Houston -21.5 · wrong | Over 50.5 · correct |
| Coastal Carolina vs. West Virginia · Sep 5, 09:00:00 PT | 24–31 (away–home) | Coastal Carolina 15.9 · West Virginia 37.9 · <details><summary>Earlier score forecast</summary>Coastal Carolina 20.2 · West Virginia 33.1 · West Virginia 81.1% · Earlier score model · V148 football ridge, local score distribution</details> | West Virginia · correct | West Virginia -20.5 · wrong | Over 54.5 · correct |
| New Hampshire vs. Syracuse · Sep 5, 09:00:00 PT | 3–66 (away–home) | New Hampshire 9.7 · Syracuse 47.9 · <details><summary>Earlier score forecast</summary>New Hampshire 16.8 · Syracuse 38.2 · Syracuse 92.2% · Earlier score model · V148 football ridge, local score distribution</details> | Syracuse · correct | Syracuse -35.5 · correct | Over 56.5 · correct |
| North Texas vs. Indiana · Sep 5, 09:00:00 PT | 16–52 (away–home) | North Texas 6.8 · Indiana 49.0 · <details><summary>Earlier score forecast</summary>North Texas 19.3 · Indiana 43.9 · Indiana 95.0% · Earlier score model · V148 football ridge, local score distribution</details> | Indiana · correct | Indiana -40.5 · wrong | Over 56.5 · correct |
| Ohio vs. Nebraska · Sep 5, 09:00:00 PT | 21–49 (away–home) | Ohio 11.0 · Nebraska 36.1 · <details><summary>Earlier score forecast</summary>Ohio 21.2 · Nebraska 27.6 · Nebraska 71.1% · Earlier score model · V148 football ridge, local score distribution</details> | Nebraska · correct | Nebraska -23.5 · correct | Under 47.5 · wrong |
| Lafayette vs. UConn · Sep 5, 09:00:00 PT | 7–56 (away–home) | Lafayette 16.1 · UConn 37.3 · <details><summary>Earlier score forecast</summary>Lafayette 11.9 · UConn 45.8 · UConn 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | UConn · correct | Lafayette +21.5 · wrong | Over 50.5 · correct |
| Bryant vs. Army · Sep 5, 09:00:00 PT | 3–59 (away–home) | Bryant 7.2 · Army 46.8 · <details><summary>Earlier score forecast</summary>Bryant 8.2 · Army 40.9 · Army 98.4% · Earlier score model · V148 football ridge, local score distribution</details> | Army · correct | Army -36.5 · correct | Under 51.5 · wrong |
| Tarleton State vs. Bowling Green · Sep 5, 09:00:00 PT | 20–13 (away–home) | Tarleton State 22.9 · Bowling Green 26.8 · <details><summary>Earlier score forecast</summary>Tarleton State 16.0 · Bowling Green 34.8 · Bowling Green 91.6% · Earlier score model · V148 football ridge, local score distribution</details> | Bowling Green · wrong | Bowling Green -2.5 · wrong | Under 49.5 · correct |
| Liberty vs. James Madison · Sep 5, 09:00:00 PT | 13–20 (away–home) | Liberty 22.1 · James Madison 28.2 · <details><summary>Earlier score forecast</summary>Liberty 15.7 · James Madison 38.7 · James Madison 93.5% · Earlier score model · V148 football ridge, local score distribution</details> | James Madison · correct | Liberty +6.5 · wrong | Over 50.5 · wrong |
| Miami (OH) vs. Pittsburgh · Sep 5, 09:30:00 PT | 14–59 (away–home) | Miami (OH) 22.8 · Pittsburgh 30.9 · <details><summary>Earlier score forecast</summary>Miami (OH) 19.8 · Pittsburgh 30.9 · Pittsburgh 73.6% · Earlier score model · V148 football ridge, local score distribution</details> | Pittsburgh · correct | Miami (OH) +16.5 · wrong | Under 47.5 · wrong |
| Ball State vs. Ohio State · Sep 5, 09:30:00 PT | 3–56 (away–home) | Ball State 2.7 · Ohio State 53.2 · <details><summary>Earlier score forecast</summary>Ball State 3.6 · Ohio State 44.8 · Ohio State 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Pair unavailable | Ball State +50.5 · wrong | Under 55.5 · wrong |
| Kent State vs. South Carolina · Sep 5, 09:45:00 PT | 0–57 (away–home) | Kent State 8.1 · South Carolina 46.1 · <details><summary>Earlier score forecast</summary>Kent State 11.8 · South Carolina 39.3 · South Carolina 97.8% · Earlier score model · V148 football ridge, local score distribution</details> | South Carolina · correct | South Carolina -35.5 · correct | Over 53.5 · correct |
| Youngstown State vs. Kentucky · Sep 5, 10:00:00 PT | 13–45 (away–home) | Youngstown State 12.7 · Kentucky 40.7 · <details><summary>Earlier score forecast</summary>Youngstown State 12.6 · Kentucky 39.6 · Kentucky 97.2% · Earlier score model · V148 football ridge, local score distribution</details> | Kentucky · correct | Kentucky -23.5 · correct | Over 54.5 · correct |
| Southeast Missouri State vs. Iowa State · Sep 5, 10:00:00 PT | 10–38 (away–home) | Southeast Missouri State 11.1 · Iowa State 41.5 · <details><summary>Earlier score forecast</summary>Southeast Missouri State 9.7 · Iowa State 42.9 · Iowa State 98.4% · Earlier score model · V148 football ridge, local score distribution</details> | Iowa State · correct | Southeast Missouri State +30.5 · correct | Over 48.5 · wrong |
| Duquesne vs. Air Force · Sep 5, 10:00:00 PT | 0–34 (away–home) | Duquesne 12.5 · Air Force 44.6 · <details><summary>Earlier score forecast</summary>Duquesne 8.6 · Air Force 49.5 · Air Force 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Air Force · correct | Duquesne +38.5 · correct | Under 56.5 · correct |
| Rhode Island vs. Temple · Sep 5, 11:00:00 PT | 14–38 (away–home) | Rhode Island 17.9 · Temple 33.3 · <details><summary>Earlier score forecast</summary>Rhode Island 16.0 · Temple 40.8 · Temple 96.0% · Earlier score model · V148 football ridge, local score distribution</details> | Temple · correct | Temple -14.5 · correct | Over 50.5 · correct |
| Tennessee State vs. Georgia · Sep 5, 12:00:00 PT | 3–63 (away–home) | Tennessee State 3.6 · Georgia 54.0 · <details><summary>Earlier score forecast</summary>Tennessee State 6.7 · Georgia 47.3 · Georgia 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Pair unavailable | Georgia -48.5 · correct | Under 55.5 · wrong |
| Baylor vs. Auburn · Sep 5, 12:30:00 PT | 16–17 (away–home) | Baylor 24.3 · Auburn 31.8 · <details><summary>Earlier score forecast</summary>Baylor 20.2 · Auburn 29.5 · Auburn 73.0% · Earlier score model · V148 football ridge, local score distribution</details> | Auburn · correct | Auburn -6.5 · wrong | Under 58.5 · correct |
| Furman vs. Tennessee · Sep 5, 12:30:00 PT | 9–56 (away–home) | Furman 8.6 · Tennessee 55.2 · <details><summary>Earlier score forecast</summary>Furman 9.2 · Tennessee 51.5 · Tennessee 99.4% · Earlier score model · V148 football ridge, local score distribution</details> | Tennessee · correct | Tennessee -48.5 · wrong | Under 66.5 · correct |
| Texas State vs. Texas · Sep 5, 12:30:00 PT | 7–59 (away–home) | Texas State 14.3 · Texas 44.0 · <details><summary>Earlier score forecast</summary>Texas State 19.2 · Texas 37.5 · Texas 88.2% · Earlier score model · V148 football ridge, local score distribution</details> | Texas · correct | Texas State +30.5 · wrong | Under 61.5 · wrong |
| Boston College vs. Cincinnati · Sep 5, 12:30:00 PT | 15–34 (away–home) | Boston College 22.7 · Cincinnati 28.8 · <details><summary>Earlier score forecast</summary>Boston College 19.7 · Cincinnati 33.0 · Cincinnati 82.6% · Earlier score model · V148 football ridge, local score distribution</details> | Cincinnati · correct | Boston College +7.5 · wrong | Under 51.5 · correct |
| Tulane vs. Duke · Sep 5, 12:30:00 PT | 3–17 (away–home) | Tulane 21.6 · Duke 29.4 · <details><summary>Earlier score forecast</summary>Tulane 23.6 · Duke 31.0 · Duke 63.0% · Earlier score model · V148 football ridge, local score distribution</details> | Duke · correct | Tulane +9.5 · wrong | Under 52.5 · correct |
| Boise State vs. Oregon · Sep 5, 12:30:00 PT | 27–34 (away–home) | Boise State 13.1 · Oregon 36.8 · <details><summary>Earlier score forecast</summary>Boise State 17.3 · Oregon 37.0 · Oregon 91.3% · Earlier score model · V148 football ridge, local score distribution</details> | Oregon · correct | Boise State +24.5 · correct | Under 52.5 · wrong |
| Marshall vs. Penn State · Sep 5, 12:30:00 PT | 0–45 (away–home) | Marshall 14.5 · Penn State 37.0 · <details><summary>Earlier score forecast</summary>Marshall 15.6 · Penn State 36.8 · Penn State 94.1% · Earlier score model · V148 football ridge, local score distribution</details> | Penn State · correct | Marshall +23.5 · wrong | Under 53.5 · correct |
| The Citadel vs. Charlotte · Sep 5, 12:30:00 PT | 43–41 (away–home) | The Citadel 13.8 · Charlotte 37.8 · <details><summary>Earlier score forecast</summary>The Citadel 16.3 · Charlotte 36.1 · Charlotte 92.2% · Earlier score model · V148 football ridge, local score distribution</details> | Charlotte · wrong | Charlotte -20.5 · wrong | Over 48.5 · correct |
| Towson vs. Navy · Sep 5, 12:30:00 PT | 15–42 (away–home) | Towson 9.9 · Navy 42.7 · <details><summary>Earlier score forecast</summary>Towson 11.5 · Navy 43.9 · Navy 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Navy · correct | Navy -30.5 · wrong | Under 51.5 · wrong |
| UT Rio Grande Valley vs. UTSA · Sep 5, 12:30:00 PT | 16–45 (away–home) | UT Rio Grande Valley 15.3 · UTSA 43.5 · <details><summary>Earlier score forecast</summary>UT Rio Grande Valley 15.7 · UTSA 43.4 · UTSA 97.8% · Earlier score model · V148 football ridge, local score distribution</details> | UTSA · correct | UT Rio Grande Valley +28.5 · wrong | Over 60.5 · correct |
| Fordham vs. North Dakota State · Sep 5, 12:30:00 PT | 0–38 (away–home) | Fordham 6.7 · North Dakota State 50.2 · <details><summary>Earlier score forecast</summary>Fordham 13.8 · North Dakota State 41.1 · North Dakota State 97.5% · Earlier score model · V148 football ridge, local score distribution</details> | North Dakota State · correct | North Dakota State -41.5 · wrong | Under 54.5 · correct |
| Maine vs. App State · Sep 5, 12:30:00 PT | 3–55 (away–home) | Maine 16.9 · App State 38.3 · <details><summary>Earlier score forecast</summary>Maine 14.1 · App State 41.0 · App State 97.2% · Earlier score model · V148 football ridge, local score distribution</details> | App State · correct | Maine +21.5 · wrong | Over 52.5 · correct |
| Oklahoma State vs. Tulsa · Sep 5, 12:45:00 PT | 10–24 (away–home) | Oklahoma State 35.3 · Tulsa 22.2 · <details><summary>Earlier score forecast</summary>Oklahoma State 21.0 · Tulsa 30.6 · Tulsa 69.9% · Earlier score model · V148 football ridge, local score distribution</details> | Oklahoma State · wrong | Tulsa +13.5 · correct | Under 58.5 · correct |
| North Alabama vs. Arkansas · Sep 5, 13:15:00 PT | 14–31 (away–home) | North Alabama 10.6 · Arkansas 51.7 · <details><summary>Earlier score forecast</summary>North Alabama 10.3 · Arkansas 50.0 · Arkansas 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Arkansas · correct | Arkansas -40.5 · wrong | Over 62.5 · wrong |
| Northern Illinois vs. Iowa · Sep 5, 13:15:00 PT | 0–40 (away–home) | Northern Illinois 6.3 · Iowa 38.5 · <details><summary>Earlier score forecast</summary>Northern Illinois 11.1 · Iowa 33.5 · Iowa 93.8% · Earlier score model · V148 football ridge, local score distribution</details> | Iowa · correct | Iowa -31.5 · correct | Over 44.5 · wrong |
| Alcorn State vs. Southern Miss · Sep 5, 14:00:00 PT | 3–49 (away–home) | Alcorn State 16.0 · Southern Miss 36.5 · <details><summary>Earlier score forecast</summary>Alcorn State 10.7 · Southern Miss 47.0 · Southern Miss 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Southern Miss · correct | Alcorn State +21.5 · wrong | Under 51.5 · wrong |
| Wyoming vs. Colorado State · Sep 5, 15:00:00 PT | 13–35 (away–home) | Wyoming 22.2 · Colorado State 23.6 · <details><summary>Earlier score forecast</summary>Wyoming 19.8 · Colorado State 24.5 · Colorado State 67.1% · Earlier score model · V148 football ridge, local score distribution</details> | Colorado State · correct | Wyoming +2.5 · wrong | Over 45.5 · correct |
| Norfolk State vs. Old Dominion · Sep 5, 15:00:00 PT | 10–31 (away–home) | Norfolk State 6.4 · Old Dominion 48.1 · <details><summary>Earlier score forecast</summary>Norfolk State 7.1 · Old Dominion 48.4 · Old Dominion 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Old Dominion · correct | Norfolk State +51.5 · correct | Under 53.5 · correct |
| Missouri State vs. Texas A&amp;M · Sep 5, 16:00:00 PT | 0–50 (away–home) | Missouri State 6.6 · Texas A&amp;M 47.8 · <details><summary>Earlier score forecast</summary>Missouri State 12.5 · Texas A&amp;M 41.4 · Texas A&amp;M 98.1% · Earlier score model · V148 football ridge, local score distribution</details> | Pair unavailable | Texas A&amp;M -38.5 · correct | Over 53.5 · wrong |
| Austin Peay vs. Vanderbilt · Sep 5, 16:00:00 PT | 9–28 (away–home) | Austin Peay 15.3 · Vanderbilt 42.8 · <details><summary>Earlier score forecast</summary>Austin Peay 12.4 · Vanderbilt 44.3 · Vanderbilt 98.8% · Earlier score model · V148 football ridge, local score distribution</details> | Vanderbilt · correct | Austin Peay +30.5 · correct | Over 56.5 · wrong |
| Abilene Christian vs. Texas Tech · Sep 5, 16:00:00 PT | 10–33 (away–home) | Abilene Christian 8.8 · Texas Tech 52.6 · <details><summary>Earlier score forecast</summary>Abilene Christian 8.2 · Texas Tech 48.0 · Texas Tech 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Texas Tech · correct | Abilene Christian +45.5 · correct | Under 60.5 · correct |
| Nicholls vs. Kansas State · Sep 5, 16:00:00 PT | 3–71 (away–home) | Nicholls 6.9 · Kansas State 49.8 · <details><summary>Earlier score forecast</summary>Nicholls 9.6 · Kansas State 45.2 · Kansas State 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Kansas State · correct | Kansas State -41.5 · correct | Under 55.5 · wrong |
| Idaho State vs. Utah State · Sep 5, 16:00:00 PT | 29–17 (away–home) | Idaho State 21.8 · Utah State 37.3 · <details><summary>Earlier score forecast</summary>Idaho State 18.2 · Utah State 40.9 · Utah State 92.5% · Earlier score model · V148 football ridge, local score distribution</details> | Utah State · wrong | Utah State -14.5 · wrong | Over 58.5 · wrong |
| Arkansas State vs. Memphis · Sep 5, 16:00:00 PT | 24–42 (away–home) | Arkansas State 21.3 · Memphis 30.0 · <details><summary>Earlier score forecast</summary>Arkansas State 17.6 · Memphis 36.6 · Memphis 90.1% · Earlier score model · V148 football ridge, local score distribution</details> | Memphis · correct | Arkansas State +10.5 · wrong | Under 53.5 · wrong |
| Houston Christian vs. Rice · Sep 5, 16:00:00 PT | 3–31 (away–home) | Houston Christian 13.9 · Rice 37.9 · <details><summary>Earlier score forecast</summary>Houston Christian 14.3 · Rice 39.8 · Rice 95.3% · Earlier score model · V148 football ridge, local score distribution</details> | Rice · correct | Rice -23.5 · correct | Under 47.5 · correct |
| Florida International vs. South Florida · Sep 5, 16:00:00 PT | 9–19 (away–home) | Florida International 19.1 · South Florida 31.9 · <details><summary>Earlier score forecast</summary>Florida International 19.2 · South Florida 41.0 · South Florida 92.5% · Earlier score model · V148 football ridge, local score distribution</details> | South Florida · correct | Florida International +14.5 · correct | Over 52.5 · wrong |
| Murray State vs. Middle Tennessee · Sep 5, 16:00:00 PT | 14–38 (away–home) | Murray State 16.6 · Middle Tennessee 38.9 · <details><summary>Earlier score forecast</summary>Murray State 14.6 · Middle Tennessee 41.3 · Middle Tennessee 97.5% · Earlier score model · V148 football ridge, local score distribution</details> | Middle Tennessee · correct | Middle Tennessee -21.5 · correct | Over 54.5 · wrong |
| Eastern Kentucky vs. Jacksonville State · Sep 5, 16:00:00 PT | 7–49 (away–home) | Eastern Kentucky 15.0 · Jacksonville State 36.5 · <details><summary>Earlier score forecast</summary>Eastern Kentucky 11.7 · Jacksonville State 44.6 · Jacksonville State 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Jacksonville State · correct | Eastern Kentucky +23.5 · wrong | Under 52.5 · wrong |
| Charleston Southern vs. Georgia Southern · Sep 5, 16:00:00 PT | 0–31 (away–home) | Charleston Southern 12.0 · Georgia Southern 39.0 · <details><summary>Earlier score forecast</summary>Charleston Southern 11.6 · Georgia Southern 44.2 · Georgia Southern 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Georgia Southern · correct | Charleston Southern +30.5 · wrong | Over 51.5 · wrong |
| SE Louisiana vs. South Alabama · Sep 5, 16:00:00 PT | 14–39 (away–home) | SE Louisiana 10.3 · South Alabama 44.2 · <details><summary>Earlier score forecast</summary>SE Louisiana 10.2 · South Alabama 45.6 · South Alabama 98.8% · Earlier score model · V148 football ridge, local score distribution</details> | South Alabama · correct | South Alabama -13.5 · correct | Over 53.5 · wrong |
| Sam Houston vs. Troy · Sep 5, 16:00:00 PT | 21–24 (away–home) | Sam Houston 18.3 · Troy 32.8 · <details><summary>Earlier score forecast</summary>Sam Houston 15.2 · Troy 34.2 · Troy 91.3% · Earlier score model · V148 football ridge, local score distribution</details> | Troy · correct | Sam Houston +16.5 · correct | Under 53.5 · correct |
| Clemson vs. LSU · Sep 5, 16:30:00 PT | 10–51 (away–home) | Clemson 19.5 · LSU 29.6 · <details><summary>Earlier score forecast</summary>Clemson 20.4 · LSU 26.6 · LSU 72.4% · Earlier score model · V148 football ridge, local score distribution</details> | LSU · correct | LSU -9.5 · correct | Under 49.5 · wrong |
| UL Monroe vs. Mississippi State · Sep 5, 16:30:00 PT | 13–62 (away–home) | UL Monroe 13.2 · Mississippi State 41.8 · <details><summary>Earlier score forecast</summary>UL Monroe 16.6 · Mississippi State 37.2 · Mississippi State 92.5% · Earlier score model · V148 football ridge, local score distribution</details> | Mississippi State · correct | Mississippi State -28.5 · correct | Over 52.5 · correct |
| VMI vs. Virginia Tech · Sep 5, 16:30:00 PT | 3–73 (away–home) | VMI 3.2 · Virginia Tech 58.9 · <details><summary>Earlier score forecast</summary>VMI 10.8 · Virginia Tech 43.3 · Virginia Tech 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Virginia Tech · correct | Virginia Tech -54.5 · correct | Under 60.5 · wrong |
| Western Michigan vs. Michigan · Sep 5, 16:30:00 PT | 12–13 (away–home) | Western Michigan 23.1 · Michigan 30.3 · <details><summary>Earlier score forecast</summary>Western Michigan 15.7 · Michigan 32.1 · Michigan 85.1% · Earlier score model · V148 football ridge, local score distribution</details> | Michigan · correct | Western Michigan +27.5 · correct | Over 49.5 · wrong |
| Northwestern State vs. Louisiana Tech · Sep 5, 16:30:00 PT | 6–80 (away–home) | Northwestern State 6.6 · Louisiana Tech 52.7 · <details><summary>Earlier score forecast</summary>Northwestern State 6.9 · Louisiana Tech 51.6 · Louisiana Tech 99.7% · Earlier score model · V148 football ridge, local score distribution</details> | Louisiana Tech · correct | Louisiana Tech -44.5 · correct | Over 56.5 · correct |
| Florida Atlantic vs. Florida · Sep 5, 16:45:00 PT | 21–66 (away–home) | Florida Atlantic 15.6 · Florida 42.0 · <details><summary>Earlier score forecast</summary>Florida Atlantic 16.8 · Florida 35.1 · Florida 89.8% · Earlier score model · V148 football ridge, local score distribution</details> | Florida · correct | Florida Atlantic +26.5 · wrong | Under 59.5 · wrong |
| Utah Tech vs. BYU · Sep 5, 17:00:00 PT | 7–63 (away–home) | Utah Tech 5.2 · BYU 57.0 · <details><summary>Earlier score forecast</summary>Utah Tech 9.1 · BYU 45.7 · BYU 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | BYU · correct | BYU -51.5 · correct | Under 61.5 · wrong |
| Hampton vs. Maryland · Sep 5, 17:00:00 PT | 0–62 (away–home) | Hampton 5.4 · Maryland 52.7 · <details><summary>Earlier score forecast</summary>Hampton 15.8 · Maryland 36.5 · Maryland 92.5% · Earlier score model · V148 football ridge, local score distribution</details> | Maryland · correct | Maryland -45.5 · correct | Under 56.5 · wrong |
| South Dakota State vs. Northwestern · Sep 5, 17:00:00 PT | 18–34 (away–home) | South Dakota State 17.2 · Northwestern 31.0 · <details><summary>Earlier score forecast</summary>South Dakota State 12.1 · Northwestern 38.8 · Northwestern 96.0% · Earlier score model · V148 football ridge, local score distribution</details> | Northwestern · correct | Northwestern -13.5 · correct | Over 49.5 · correct |
| Lamar vs. Louisiana · Sep 5, 17:00:00 PT | 7–38 (away–home) | Lamar 13.9 · Louisiana 34.0 · <details><summary>Earlier score forecast</summary>Lamar 12.3 · Louisiana 42.9 · Louisiana 98.4% · Earlier score model · V148 football ridge, local score distribution</details> | Louisiana · correct | Lamar +20.5 · wrong | Under 48.5 · correct |
| Mercyhurst vs. New Mexico State · Sep 5, 18:00:00 PT | 14–51 (away–home) | Mercyhurst 11.4 · New Mexico State 40.2 · <details><summary>Earlier score forecast</summary>Mercyhurst 19.0 · New Mexico State 33.4 · New Mexico State 84.2% · Earlier score model · V148 football ridge, local score distribution</details> | New Mexico State · correct | Mercyhurst +30.5 · wrong | Under 52.5 · wrong |
| Northern Arizona vs. Arizona · Sep 5, 18:30:00 PT | 7–35 (away–home) | Northern Arizona 13.8 · Arizona 47.2 · <details><summary>Earlier score forecast</summary>Northern Arizona 10.9 · Arizona 42.6 · Arizona 98.4% · Earlier score model · V148 football ridge, local score distribution</details> | Arizona · correct | Northern Arizona +33.5 · correct | Under 59.5 · correct |
| Portland State vs. San Diego State · Sep 5, 18:30:00 PT | 20–53 (away–home) | Portland State 10.9 · San Diego State 50.5 · <details><summary>Earlier score forecast</summary>Portland State 7.6 · San Diego State 45.5 · San Diego State 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | San Diego State · correct | San Diego State -38.5 · wrong | Over 60.5 · correct |
| Morgan State vs. Arizona State · Sep 5, 19:00:00 PT | 7–70 (away–home) | Morgan State 5.5 · Arizona State 49.7 · <details><summary>Earlier score forecast</summary>Morgan State 9.2 · Arizona State 44.9 · Arizona State 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Arizona State · correct | Arizona State -43.5 · correct | Over 52.5 · correct |
| UNLV vs. Hawai&#x27;i · Sep 5, 19:00:00 PT | 21–6 (away–home) | UNLV 28.1 · Hawai&#x27;i 25.5 · <details><summary>Earlier score forecast</summary>UNLV 26.7 · Hawai&#x27;i 28.6 · UNLV 51.9% · Earlier score model · V148 football ridge, local score distribution</details> | UNLV · correct | UNLV -2.5 · correct | Over 54.5 · wrong |
| Central Michigan vs. New Mexico · Sep 5, 19:00:00 PT | 7–38 (away–home) | Central Michigan 18.7 · New Mexico 27.9 · <details><summary>Earlier score forecast</summary>Central Michigan 18.8 · New Mexico 32.0 · New Mexico 79.8% · Earlier score model · V148 football ridge, local score distribution</details> | New Mexico · correct | Central Michigan +11.5 · wrong | Under 47.5 · correct |
| Mississippi Valley State vs. Sacramento State · Sep 5, 19:00:00 PT | 0–52 (away–home) | Mississippi Valley State 9.6 · Sacramento State 48.6 · <details><summary>Earlier score forecast</summary>Mississippi Valley State 17.1 · Sacramento State 35.1 · Sacramento State 88.8% · Earlier score model · V148 football ridge, local score distribution</details> | Sacramento State · correct | Sacramento State -38.5 · correct | Under 55.5 · correct |
| UCLA vs. California · Sep 5, 19:30:00 PT | 45–24 (away–home) | UCLA 28.2 · California 25.7 · <details><summary>Earlier score forecast</summary>UCLA 19.2 · California 30.5 · California 75.2% · Earlier score model · V148 football ridge, local score distribution</details> | UCLA · correct | California +2.5 · wrong | Over 53.5 · correct |
| Western Kentucky vs. Nevada · Sep 5, 19:30:00 PT | 14–49 (away–home) | Western Kentucky 25.8 · Nevada 24.9 · <details><summary>Earlier score forecast</summary>Western Kentucky 24.8 · Nevada 23.5 · Western Kentucky 55.3% · Earlier score model · V148 football ridge, local score distribution</details> | Nevada · correct | Western Kentucky +1.5 · wrong | Over 50.5 · correct |
| Washington State vs. Washington · Sep 6, 13:00:00 PT | 10–24 (away–home) | Washington State 14.2 · Washington 37.1 · <details><summary>Earlier score forecast</summary>Washington State 17.4 · Washington 33.2 · Washington 82.9% · Earlier score model · V148 football ridge, local score distribution</details> | Washington · correct | Washington State +23.5 · correct | Under 51.5 · correct |
| Louisville vs. Ole Miss · Sep 6, 16:30:00 PT | 38–41 (away–home) | Louisville 23.7 · Ole Miss 29.3 · <details><summary>Earlier score forecast</summary>Louisville 20.2 · Ole Miss 31.3 · Ole Miss 74.5% · Earlier score model · V148 football ridge, local score distribution</details> | Ole Miss · correct | Louisville +6.5 · correct | Over 54.5 · correct |
| Wisconsin vs. Notre Dame · Sep 6, 16:30:00 PT | 13–41 (away–home) | Wisconsin 12.9 · Notre Dame 32.8 · <details><summary>Earlier score forecast</summary>Wisconsin 10.6 · Notre Dame 35.0 · Notre Dame 94.4% · Earlier score model · V148 football ridge, local score distribution</details> | Notre Dame · correct | Wisconsin +21.5 · wrong | Under 46.5 · wrong |
| SMU vs. Florida State · Sep 7, 16:30:00 PT | 27–24 (away–home) | SMU 28.3 · Florida State 25.2 · <details><summary>Earlier score forecast</summary>SMU 24.9 · Florida State 27.8 · Florida State 52.2% · Earlier score model · V148 football ridge, local score distribution</details> | SMU · correct | SMU -2.5 · correct | Under 54.5 · correct |

<details><summary>Forecast clocks, market quote and issue times, model IDs and exact-pair proof for each game</summary>

| Game | Market | Policy / score source | Quote, PT | Issued, PT | Market evidence |
|---|---|---|---|---|---|
| North Carolina vs. TCU | Score forecast | V148 football ridge, local score distribution | Input Aug 29, 08:00:00 PT | — | archived pregame-input replay |
| North Carolina vs. TCU | Winner | forecast-only preseason stack | Aug 29, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Carolina vs. TCU | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Aug 29, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Carolina vs. TCU | Total | team_h84_s8_m2 | Aug 29, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| San José State vs. USC | Score forecast | V148 football ridge, local score distribution | Input Aug 29, 11:00:00 PT | — | archived pregame-input replay |
| San José State vs. USC | Winner | forecast-only preseason stack | Aug 29, 09:00:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| San José State vs. USC | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Aug 29, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| San José State vs. USC | Total | team_h84_s8_m2 | Aug 29, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| NC State vs. Virginia | Score forecast | V148 football ridge, local score distribution | Input Aug 29, 11:30:00 PT | — | archived pregame-input replay |
| NC State vs. Virginia | Winner | forecast-only preseason stack | Aug 29, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| NC State vs. Virginia | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Aug 29, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| NC State vs. Virginia | Total | team_h84_s8_m2 | Aug 29, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Jacksonville State vs. North Dakota State | Score forecast | V148 football ridge, local score distribution | Input Aug 29, 13:30:00 PT | — | archived pregame-input replay |
| Jacksonville State vs. North Dakota State | Winner | forecast-only preseason stack | Aug 29, 14:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Jacksonville State vs. North Dakota State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Aug 29, 14:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Jacksonville State vs. North Dakota State | Total | team_h84_s8_m2 | Aug 29, 14:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Sacramento State vs. Eastern Michigan | Score forecast | V148 football ridge, local score distribution | Input Aug 29, 14:30:00 PT | — | archived pregame-input replay |
| Sacramento State vs. Eastern Michigan | Winner | forecast-only preseason stack | Aug 29, 15:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Sacramento State vs. Eastern Michigan | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Aug 29, 15:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Sacramento State vs. Eastern Michigan | Total | team_h84_s8_m2 | Aug 29, 15:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Hawai&#x27;i vs. Stanford | Score forecast | V148 football ridge, local score distribution | Input Aug 29, 15:00:00 PT | — | archived pregame-input replay |
| Hawai&#x27;i vs. Stanford | Winner | forecast-only preseason stack | Aug 29, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Hawai&#x27;i vs. Stanford | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Aug 29, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Hawai&#x27;i vs. Stanford | Total | team_h84_s8_m2 | Aug 29, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Mexico State vs. Florida State | Score forecast | V148 football ridge, local score distribution | Input Aug 29, 15:00:00 PT | — | archived pregame-input replay |
| New Mexico State vs. Florida State | Winner | forecast-only preseason stack | Aug 29, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Mexico State vs. Florida State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Aug 29, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Mexico State vs. Florida State | Total | team_h84_s8_m2 | Aug 29, 15:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Memphis vs. UNLV | Score forecast | V148 football ridge, local score distribution | Input Aug 29, 18:00:00 PT | — | archived pregame-input replay |
| Memphis vs. UNLV | Winner | forecast-only preseason stack | Aug 29, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Memphis vs. UNLV | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Aug 29, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Memphis vs. UNLV | Total | team_h84_s8_m2 | Aug 29, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Massachusetts vs. Rutgers | Score forecast | V148 football ridge, local score distribution | Input Sep 3, 14:00:00 PT | — | archived pregame-input replay |
| Massachusetts vs. Rutgers | Winner | forecast-only preseason stack | Sep 3, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Massachusetts vs. Rutgers | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 3, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Massachusetts vs. Rutgers | Total | team_h84_s8_m2 | Sep 3, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Bethune-Cookman vs. UCF | Score forecast | V148 football ridge, local score distribution | Input Sep 3, 15:00:00 PT | — | archived pregame-input replay |
| Bethune-Cookman vs. UCF | Winner | forecast-only preseason stack | Sep 3, 15:40:29 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Bethune-Cookman vs. UCF | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 3, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Bethune-Cookman vs. UCF | Total | team_h84_s8_m2 | Sep 3, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Akron vs. Wake Forest | Score forecast | V148 football ridge, local score distribution | Input Sep 3, 15:00:00 PT | — | archived pregame-input replay |
| Akron vs. Wake Forest | Winner | forecast-only preseason stack | Sep 3, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Akron vs. Wake Forest | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 3, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Akron vs. Wake Forest | Total | team_h84_s8_m2 | Sep 3, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Merrimack vs. Delaware | Score forecast | V148 football ridge, local score distribution | Input Sep 3, 15:00:00 PT | — | archived pregame-input replay |
| Merrimack vs. Delaware | Winner | forecast-only preseason stack | Sep 3, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Merrimack vs. Delaware | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 3, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Merrimack vs. Delaware | Total | team_h84_s8_m2 | Sep 3, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| West Georgia vs. Kennesaw State | Score forecast | V148 football ridge, local score distribution | Input Sep 3, 15:00:00 PT | — | archived pregame-input replay |
| West Georgia vs. Kennesaw State | Winner | forecast-only preseason stack | Sep 3, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| West Georgia vs. Kennesaw State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 3, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| West Georgia vs. Kennesaw State | Total | team_h84_s8_m2 | Sep 3, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UAlbany vs. Buffalo | Score forecast | V148 football ridge, local score distribution | Input Sep 3, 15:00:00 PT | — | archived pregame-input replay |
| UAlbany vs. Buffalo | Winner | forecast-only preseason stack | Sep 3, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UAlbany vs. Buffalo | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 3, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UAlbany vs. Buffalo | Total | team_h84_s8_m2 | Sep 3, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas-Pine Bluff vs. Missouri | Score forecast | V148 football ridge, local score distribution | Input Sep 3, 16:00:00 PT | — | archived pregame-input replay |
| Arkansas-Pine Bluff vs. Missouri | Winner | forecast-only preseason stack | Sep 3, 16:40:17 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Arkansas-Pine Bluff vs. Missouri | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 3, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas-Pine Bluff vs. Missouri | Total | team_h84_s8_m2 | Sep 3, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Colorado vs. Georgia Tech | Score forecast | V148 football ridge, local score distribution | Input Sep 3, 16:00:00 PT | — | archived pregame-input replay |
| Colorado vs. Georgia Tech | Winner | forecast-only preseason stack | Sep 3, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Colorado vs. Georgia Tech | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 3, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Colorado vs. Georgia Tech | Total | team_h84_s8_m2 | Sep 3, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Eastern Illinois vs. Minnesota | Score forecast | V148 football ridge, local score distribution | Input Sep 3, 16:00:00 PT | — | archived pregame-input replay |
| Eastern Illinois vs. Minnesota | Winner | forecast-only preseason stack | Sep 3, 16:40:17 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Eastern Illinois vs. Minnesota | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 3, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Eastern Illinois vs. Minnesota | Total | team_h84_s8_m2 | Sep 3, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Idaho vs. Utah | Score forecast | V148 football ridge, local score distribution | Input Sep 3, 17:00:00 PT | — | archived pregame-input replay |
| Idaho vs. Utah | Winner | forecast-only preseason stack | Sep 3, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Idaho vs. Utah | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 3, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Idaho vs. Utah | Total | team_h84_s8_m2 | Sep 3, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UAB vs. Illinois | Score forecast | V148 football ridge, local score distribution | Input Sep 3, 17:00:00 PT | — | archived pregame-input replay |
| UAB vs. Illinois | Winner | forecast-only preseason stack | Sep 3, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UAB vs. Illinois | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 3, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UAB vs. Illinois | Total | team_h84_s8_m2 | Sep 3, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| San José State vs. Eastern Michigan | Score forecast | V148 football ridge, local score distribution | Input Sep 4, 14:30:00 PT | — | archived pregame-input replay |
| San José State vs. Eastern Michigan | Winner | forecast-only preseason stack | Sep 4, 15:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| San José State vs. Eastern Michigan | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 4, 15:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| San José State vs. Eastern Michigan | Total | team_h84_s8_m2 | Sep 4, 15:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Indiana State vs. Purdue | Score forecast | V148 football ridge, local score distribution | Input Sep 4, 15:00:00 PT | — | archived pregame-input replay |
| Indiana State vs. Purdue | Winner | forecast-only preseason stack | Sep 4, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Indiana State vs. Purdue | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 4, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Indiana State vs. Purdue | Total | team_h84_s8_m2 | Sep 4, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Carolina A&amp;T vs. Georgia State | Score forecast | V148 football ridge, local score distribution | Input Sep 4, 15:00:00 PT | — | archived pregame-input replay |
| North Carolina A&amp;T vs. Georgia State | Winner | forecast-only preseason stack | Sep 4, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Carolina A&amp;T vs. Georgia State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 4, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Carolina A&amp;T vs. Georgia State | Total | team_h84_s8_m2 | Sep 4, 15:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| UTEP vs. Oklahoma | Score forecast | V148 football ridge, local score distribution | Input Sep 4, 16:00:00 PT | — | archived pregame-input replay |
| UTEP vs. Oklahoma | Winner | forecast-only preseason stack | Sep 4, 16:40:05 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| UTEP vs. Oklahoma | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 4, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UTEP vs. Oklahoma | Total | team_h84_s8_m2 | Sep 4, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Long Island University vs. Kansas | Score forecast | V148 football ridge, local score distribution | Input Sep 4, 16:00:00 PT | — | archived pregame-input replay |
| Long Island University vs. Kansas | Winner | forecast-only preseason stack | Sep 4, 16:40:05 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Long Island University vs. Kansas | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 4, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Long Island University vs. Kansas | Total | team_h84_s8_m2 | Sep 4, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Toledo vs. Michigan State | Score forecast | V148 football ridge, local score distribution | Input Sep 4, 16:00:00 PT | — | archived pregame-input replay |
| Toledo vs. Michigan State | Winner | forecast-only preseason stack | Sep 4, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Toledo vs. Michigan State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 4, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Toledo vs. Michigan State | Total | team_h84_s8_m2 | Sep 4, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Miami vs. Stanford | Score forecast | V148 football ridge, local score distribution | Input Sep 4, 17:00:00 PT | — | archived pregame-input replay |
| Miami vs. Stanford | Winner | forecast-only preseason stack | Sep 4, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Miami vs. Stanford | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 4, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Miami vs. Stanford | Total | team_h84_s8_m2 | Sep 4, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Fresno State vs. USC | Score forecast | V148 football ridge, local score distribution | Input Sep 4, 17:00:00 PT | — | archived pregame-input replay |
| Fresno State vs. USC | Winner | forecast-only preseason stack | Sep 4, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Fresno State vs. USC | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 4, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Fresno State vs. USC | Total | team_h84_s8_m2 | Sep 4, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| East Carolina vs. Alabama | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 08:00:00 PT | — | archived pregame-input replay |
| East Carolina vs. Alabama | Winner | forecast-only preseason stack | Sep 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| East Carolina vs. Alabama | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| East Carolina vs. Alabama | Total | team_h84_s8_m2 | Sep 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oregon State vs. Houston | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 08:00:00 PT | — | archived pregame-input replay |
| Oregon State vs. Houston | Winner | forecast-only preseason stack | Sep 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oregon State vs. Houston | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oregon State vs. Houston | Total | team_h84_s8_m2 | Sep 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Coastal Carolina vs. West Virginia | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 08:00:00 PT | — | archived pregame-input replay |
| Coastal Carolina vs. West Virginia | Winner | forecast-only preseason stack | Sep 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Coastal Carolina vs. West Virginia | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Coastal Carolina vs. West Virginia | Total | team_h84_s8_m2 | Sep 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Hampshire vs. Syracuse | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 08:00:00 PT | — | archived pregame-input replay |
| New Hampshire vs. Syracuse | Winner | forecast-only preseason stack | Sep 5, 08:40:12 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| New Hampshire vs. Syracuse | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Hampshire vs. Syracuse | Total | team_h84_s8_m2 | Sep 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Texas vs. Indiana | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 08:00:00 PT | — | archived pregame-input replay |
| North Texas vs. Indiana | Winner | forecast-only preseason stack | Sep 5, 08:40:12 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| North Texas vs. Indiana | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Texas vs. Indiana | Total | team_h84_s8_m2 | Sep 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ohio vs. Nebraska | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 08:00:00 PT | — | archived pregame-input replay |
| Ohio vs. Nebraska | Winner | forecast-only preseason stack | Sep 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ohio vs. Nebraska | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ohio vs. Nebraska | Total | team_h84_s8_m2 | Sep 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Lafayette vs. UConn | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 08:00:00 PT | — | archived pregame-input replay |
| Lafayette vs. UConn | Winner | forecast-only preseason stack | Sep 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| Lafayette vs. UConn | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Lafayette vs. UConn | Total | team_h84_s8_m2 | Sep 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Bryant vs. Army | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 08:00:00 PT | — | archived pregame-input replay |
| Bryant vs. Army | Winner | forecast-only preseason stack | Sep 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Bryant vs. Army | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Bryant vs. Army | Total | team_h84_s8_m2 | Sep 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tarleton State vs. Bowling Green | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 08:00:00 PT | — | archived pregame-input replay |
| Tarleton State vs. Bowling Green | Winner | forecast-only preseason stack | Sep 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tarleton State vs. Bowling Green | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tarleton State vs. Bowling Green | Total | team_h84_s8_m2 | Sep 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Liberty vs. James Madison | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 08:00:00 PT | — | archived pregame-input replay |
| Liberty vs. James Madison | Winner | forecast-only preseason stack | Sep 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Liberty vs. James Madison | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Liberty vs. James Madison | Total | team_h84_s8_m2 | Sep 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Miami (OH) vs. Pittsburgh | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 08:30:00 PT | — | archived pregame-input replay |
| Miami (OH) vs. Pittsburgh | Winner | forecast-only preseason stack | Sep 5, 09:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Miami (OH) vs. Pittsburgh | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 09:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Miami (OH) vs. Pittsburgh | Total | team_h84_s8_m2 | Sep 5, 09:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Ball State vs. Ohio State | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 08:30:00 PT | — | archived pregame-input replay |
| Ball State vs. Ohio State | Winner | — | — | — | Market-wide exact proof open |
| Ball State vs. Ohio State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 09:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Ball State vs. Ohio State | Total | team_h84_s8_m2 | Sep 5, 09:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kent State vs. South Carolina | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 08:45:00 PT | — | archived pregame-input replay |
| Kent State vs. South Carolina | Winner | forecast-only preseason stack | Sep 5, 09:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kent State vs. South Carolina | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 09:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kent State vs. South Carolina | Total | team_h84_s8_m2 | Sep 5, 09:30:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Youngstown State vs. Kentucky | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 09:00:00 PT | — | archived pregame-input replay |
| Youngstown State vs. Kentucky | Winner | forecast-only preseason stack | Sep 5, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Youngstown State vs. Kentucky | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Youngstown State vs. Kentucky | Total | team_h84_s8_m2 | Sep 5, 09:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Southeast Missouri State vs. Iowa State | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 09:00:00 PT | — | archived pregame-input replay |
| Southeast Missouri State vs. Iowa State | Winner | forecast-only preseason stack | Sep 5, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| Southeast Missouri State vs. Iowa State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Southeast Missouri State vs. Iowa State | Total | team_h84_s8_m2 | Sep 5, 09:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Duquesne vs. Air Force | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 09:00:00 PT | — | archived pregame-input replay |
| Duquesne vs. Air Force | Winner | forecast-only preseason stack | Sep 5, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Duquesne vs. Air Force | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 09:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Duquesne vs. Air Force | Total | team_h84_s8_m2 | Sep 5, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Rhode Island vs. Temple | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 10:00:00 PT | — | archived pregame-input replay |
| Rhode Island vs. Temple | Winner | forecast-only preseason stack | Sep 5, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Rhode Island vs. Temple | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Rhode Island vs. Temple | Total | team_h84_s8_m2 | Sep 5, 10:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Tennessee State vs. Georgia | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 11:00:00 PT | — | archived pregame-input replay |
| Tennessee State vs. Georgia | Winner | — | — | — | Market-wide exact proof open |
| Tennessee State vs. Georgia | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tennessee State vs. Georgia | Total | team_h84_s8_m2 | Sep 5, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Baylor vs. Auburn | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 11:30:00 PT | — | archived pregame-input replay |
| Baylor vs. Auburn | Winner | forecast-only preseason stack | Sep 5, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Baylor vs. Auburn | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Baylor vs. Auburn | Total | team_h84_s8_m2 | Sep 5, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Furman vs. Tennessee | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 11:30:00 PT | — | archived pregame-input replay |
| Furman vs. Tennessee | Winner | forecast-only preseason stack | Sep 5, 12:10:16 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Furman vs. Tennessee | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Furman vs. Tennessee | Total | team_h84_s8_m2 | Sep 5, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Texas State vs. Texas | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 11:30:00 PT | — | archived pregame-input replay |
| Texas State vs. Texas | Winner | forecast-only preseason stack | Sep 5, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas State vs. Texas | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Texas State vs. Texas | Total | team_h84_s8_m2 | Sep 5, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Boston College vs. Cincinnati | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 11:30:00 PT | — | archived pregame-input replay |
| Boston College vs. Cincinnati | Winner | forecast-only preseason stack | Sep 5, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Boston College vs. Cincinnati | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Boston College vs. Cincinnati | Total | team_h84_s8_m2 | Sep 5, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Tulane vs. Duke | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 11:30:00 PT | — | archived pregame-input replay |
| Tulane vs. Duke | Winner | forecast-only preseason stack | Sep 5, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tulane vs. Duke | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tulane vs. Duke | Total | team_h84_s8_m2 | Sep 5, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Boise State vs. Oregon | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 11:30:00 PT | — | archived pregame-input replay |
| Boise State vs. Oregon | Winner | forecast-only preseason stack | Sep 5, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Boise State vs. Oregon | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Boise State vs. Oregon | Total | team_h84_s8_m2 | Sep 5, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Marshall vs. Penn State | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 11:30:00 PT | — | archived pregame-input replay |
| Marshall vs. Penn State | Winner | forecast-only preseason stack | Sep 5, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Marshall vs. Penn State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Marshall vs. Penn State | Total | team_h84_s8_m2 | Sep 5, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| The Citadel vs. Charlotte | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 11:30:00 PT | — | archived pregame-input replay |
| The Citadel vs. Charlotte | Winner | forecast-only preseason stack | Sep 5, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| The Citadel vs. Charlotte | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| The Citadel vs. Charlotte | Total | team_h84_s8_m2 | Sep 5, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Towson vs. Navy | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 11:30:00 PT | — | archived pregame-input replay |
| Towson vs. Navy | Winner | forecast-only preseason stack | Sep 5, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Towson vs. Navy | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Towson vs. Navy | Total | team_h84_s8_m2 | Sep 5, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| UT Rio Grande Valley vs. UTSA | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 11:30:00 PT | — | archived pregame-input replay |
| UT Rio Grande Valley vs. UTSA | Winner | forecast-only preseason stack | Sep 5, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UT Rio Grande Valley vs. UTSA | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| UT Rio Grande Valley vs. UTSA | Total | team_h84_s8_m2 | Sep 5, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Fordham vs. North Dakota State | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 11:30:00 PT | — | archived pregame-input replay |
| Fordham vs. North Dakota State | Winner | forecast-only preseason stack | Sep 4, 20:00:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| Fordham vs. North Dakota State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Fordham vs. North Dakota State | Total | team_h84_s8_m2 | Sep 5, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Maine vs. App State | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 11:30:00 PT | — | archived pregame-input replay |
| Maine vs. App State | Winner | forecast-only preseason stack | Sep 5, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Maine vs. App State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Maine vs. App State | Total | team_h84_s8_m2 | Sep 5, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Oklahoma State vs. Tulsa | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 11:45:00 PT | — | archived pregame-input replay |
| Oklahoma State vs. Tulsa | Winner | forecast-only preseason stack | Sep 5, 12:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oklahoma State vs. Tulsa | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 12:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oklahoma State vs. Tulsa | Total | team_h84_s8_m2 | Sep 5, 12:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Alabama vs. Arkansas | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 12:15:00 PT | — | archived pregame-input replay |
| North Alabama vs. Arkansas | Winner | forecast-only preseason stack | Sep 5, 12:55:22 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| North Alabama vs. Arkansas | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Alabama vs. Arkansas | Total | team_h84_s8_m2 | Sep 5, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northern Illinois vs. Iowa | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 12:15:00 PT | — | archived pregame-input replay |
| Northern Illinois vs. Iowa | Winner | forecast-only preseason stack | Sep 5, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northern Illinois vs. Iowa | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northern Illinois vs. Iowa | Total | team_h84_s8_m2 | Sep 5, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Alcorn State vs. Southern Miss | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 13:00:00 PT | — | archived pregame-input replay |
| Alcorn State vs. Southern Miss | Winner | forecast-only preseason stack | Sep 5, 13:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Alcorn State vs. Southern Miss | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 13:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Alcorn State vs. Southern Miss | Total | team_h84_s8_m2 | Sep 5, 13:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wyoming vs. Colorado State | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 14:00:00 PT | — | archived pregame-input replay |
| Wyoming vs. Colorado State | Winner | forecast-only preseason stack | Sep 5, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wyoming vs. Colorado State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wyoming vs. Colorado State | Total | team_h84_s8_m2 | Sep 5, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Norfolk State vs. Old Dominion | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 14:00:00 PT | — | archived pregame-input replay |
| Norfolk State vs. Old Dominion | Winner | forecast-only preseason stack | Sep 5, 12:00:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| Norfolk State vs. Old Dominion | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 14:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Norfolk State vs. Old Dominion | Total | team_h84_s8_m2 | Sep 5, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Missouri State vs. Texas A&amp;M | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 15:00:00 PT | — | archived pregame-input replay |
| Missouri State vs. Texas A&amp;M | Winner | — | — | — | Market-wide exact proof open |
| Missouri State vs. Texas A&amp;M | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Missouri State vs. Texas A&amp;M | Total | team_h84_s8_m2 | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Austin Peay vs. Vanderbilt | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 15:00:00 PT | — | archived pregame-input replay |
| Austin Peay vs. Vanderbilt | Winner | forecast-only preseason stack | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| Austin Peay vs. Vanderbilt | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Austin Peay vs. Vanderbilt | Total | team_h84_s8_m2 | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Abilene Christian vs. Texas Tech | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 15:00:00 PT | — | archived pregame-input replay |
| Abilene Christian vs. Texas Tech | Winner | forecast-only preseason stack | Sep 5, 15:40:21 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Abilene Christian vs. Texas Tech | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Abilene Christian vs. Texas Tech | Total | team_h84_s8_m2 | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Nicholls vs. Kansas State | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 15:00:00 PT | — | archived pregame-input replay |
| Nicholls vs. Kansas State | Winner | forecast-only preseason stack | Sep 5, 12:00:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| Nicholls vs. Kansas State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Nicholls vs. Kansas State | Total | team_h84_s8_m2 | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Idaho State vs. Utah State | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 15:00:00 PT | — | archived pregame-input replay |
| Idaho State vs. Utah State | Winner | forecast-only preseason stack | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Idaho State vs. Utah State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Idaho State vs. Utah State | Total | team_h84_s8_m2 | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas State vs. Memphis | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 15:00:00 PT | — | archived pregame-input replay |
| Arkansas State vs. Memphis | Winner | forecast-only preseason stack | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas State vs. Memphis | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas State vs. Memphis | Total | team_h84_s8_m2 | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Houston Christian vs. Rice | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 15:00:00 PT | — | archived pregame-input replay |
| Houston Christian vs. Rice | Winner | forecast-only preseason stack | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Houston Christian vs. Rice | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Houston Christian vs. Rice | Total | team_h84_s8_m2 | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida International vs. South Florida | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 15:00:00 PT | — | archived pregame-input replay |
| Florida International vs. South Florida | Winner | forecast-only preseason stack | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida International vs. South Florida | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida International vs. South Florida | Total | team_h84_s8_m2 | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Murray State vs. Middle Tennessee | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 15:00:00 PT | — | archived pregame-input replay |
| Murray State vs. Middle Tennessee | Winner | forecast-only preseason stack | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| Murray State vs. Middle Tennessee | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Murray State vs. Middle Tennessee | Total | team_h84_s8_m2 | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Eastern Kentucky vs. Jacksonville State | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 15:00:00 PT | — | archived pregame-input replay |
| Eastern Kentucky vs. Jacksonville State | Winner | forecast-only preseason stack | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Eastern Kentucky vs. Jacksonville State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 15:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Eastern Kentucky vs. Jacksonville State | Total | team_h84_s8_m2 | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Charleston Southern vs. Georgia Southern | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 15:00:00 PT | — | archived pregame-input replay |
| Charleston Southern vs. Georgia Southern | Winner | forecast-only preseason stack | Sep 5, 15:40:21 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Charleston Southern vs. Georgia Southern | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Charleston Southern vs. Georgia Southern | Total | team_h84_s8_m2 | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| SE Louisiana vs. South Alabama | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 15:00:00 PT | — | archived pregame-input replay |
| SE Louisiana vs. South Alabama | Winner | forecast-only preseason stack | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| SE Louisiana vs. South Alabama | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| SE Louisiana vs. South Alabama | Total | team_h84_s8_m2 | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Sam Houston vs. Troy | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 15:00:00 PT | — | archived pregame-input replay |
| Sam Houston vs. Troy | Winner | forecast-only preseason stack | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Sam Houston vs. Troy | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Sam Houston vs. Troy | Total | team_h84_s8_m2 | Sep 5, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Clemson vs. LSU | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 15:30:00 PT | — | archived pregame-input replay |
| Clemson vs. LSU | Winner | forecast-only preseason stack | Sep 5, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Clemson vs. LSU | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Clemson vs. LSU | Total | team_h84_s8_m2 | Sep 5, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UL Monroe vs. Mississippi State | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 15:30:00 PT | — | archived pregame-input replay |
| UL Monroe vs. Mississippi State | Winner | forecast-only preseason stack | Sep 5, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UL Monroe vs. Mississippi State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| UL Monroe vs. Mississippi State | Total | team_h84_s8_m2 | Sep 5, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| VMI vs. Virginia Tech | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 15:30:00 PT | — | archived pregame-input replay |
| VMI vs. Virginia Tech | Winner | forecast-only preseason stack | Sep 5, 16:10:29 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| VMI vs. Virginia Tech | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| VMI vs. Virginia Tech | Total | team_h84_s8_m2 | Sep 5, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Western Michigan vs. Michigan | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 15:30:00 PT | — | archived pregame-input replay |
| Western Michigan vs. Michigan | Winner | forecast-only preseason stack | Sep 5, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Western Michigan vs. Michigan | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Western Michigan vs. Michigan | Total | team_h84_s8_m2 | Sep 5, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northwestern State vs. Louisiana Tech | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 15:30:00 PT | — | archived pregame-input replay |
| Northwestern State vs. Louisiana Tech | Winner | forecast-only preseason stack | Sep 3, 16:00:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| Northwestern State vs. Louisiana Tech | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Northwestern State vs. Louisiana Tech | Total | team_h84_s8_m2 | Sep 5, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Florida Atlantic vs. Florida | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 15:45:00 PT | — | archived pregame-input replay |
| Florida Atlantic vs. Florida | Winner | forecast-only preseason stack | Sep 5, 16:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida Atlantic vs. Florida | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 16:30:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Florida Atlantic vs. Florida | Total | team_h84_s8_m2 | Sep 5, 16:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Utah Tech vs. BYU | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 16:00:00 PT | — | archived pregame-input replay |
| Utah Tech vs. BYU | Winner | forecast-only preseason stack | Sep 5, 16:40:25 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Utah Tech vs. BYU | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Utah Tech vs. BYU | Total | team_h84_s8_m2 | Sep 5, 16:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Hampton vs. Maryland | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 16:00:00 PT | — | archived pregame-input replay |
| Hampton vs. Maryland | Winner | forecast-only preseason stack | Sep 5, 16:40:25 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Hampton vs. Maryland | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Hampton vs. Maryland | Total | team_h84_s8_m2 | Sep 5, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Dakota State vs. Northwestern | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 16:00:00 PT | — | archived pregame-input replay |
| South Dakota State vs. Northwestern | Winner | forecast-only preseason stack | Sep 5, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Dakota State vs. Northwestern | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Dakota State vs. Northwestern | Total | team_h84_s8_m2 | Sep 5, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Lamar vs. Louisiana | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 16:00:00 PT | — | archived pregame-input replay |
| Lamar vs. Louisiana | Winner | forecast-only preseason stack | Sep 5, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Lamar vs. Louisiana | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Lamar vs. Louisiana | Total | team_h84_s8_m2 | Sep 5, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Mercyhurst vs. New Mexico State | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 17:00:00 PT | — | archived pregame-input replay |
| Mercyhurst vs. New Mexico State | Winner | forecast-only preseason stack | Sep 5, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Mercyhurst vs. New Mexico State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 17:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Mercyhurst vs. New Mexico State | Total | team_h84_s8_m2 | Sep 5, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northern Arizona vs. Arizona | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 17:30:00 PT | — | archived pregame-input replay |
| Northern Arizona vs. Arizona | Winner | forecast-only preseason stack | Sep 5, 18:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northern Arizona vs. Arizona | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 18:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northern Arizona vs. Arizona | Total | team_h84_s8_m2 | Sep 5, 18:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Portland State vs. San Diego State | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 17:30:00 PT | — | archived pregame-input replay |
| Portland State vs. San Diego State | Winner | forecast-only preseason stack | Sep 5, 12:00:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| Portland State vs. San Diego State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 18:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Portland State vs. San Diego State | Total | team_h84_s8_m2 | Sep 5, 18:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Morgan State vs. Arizona State | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 18:00:00 PT | — | archived pregame-input replay |
| Morgan State vs. Arizona State | Winner | forecast-only preseason stack | Sep 3, 16:00:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| Morgan State vs. Arizona State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Morgan State vs. Arizona State | Total | team_h84_s8_m2 | Sep 5, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UNLV vs. Hawai&#x27;i | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 18:00:00 PT | — | archived pregame-input replay |
| UNLV vs. Hawai&#x27;i | Winner | forecast-only preseason stack | Sep 5, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UNLV vs. Hawai&#x27;i | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UNLV vs. Hawai&#x27;i | Total | team_h84_s8_m2 | Sep 5, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Central Michigan vs. New Mexico | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 18:00:00 PT | — | archived pregame-input replay |
| Central Michigan vs. New Mexico | Winner | forecast-only preseason stack | Sep 5, 18:44:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| Central Michigan vs. New Mexico | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 18:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Central Michigan vs. New Mexico | Total | team_h84_s8_m2 | Sep 5, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Mississippi Valley State vs. Sacramento State | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 18:00:00 PT | — | archived pregame-input replay |
| Mississippi Valley State vs. Sacramento State | Winner | forecast-only preseason stack | Sep 5, 12:00:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| Mississippi Valley State vs. Sacramento State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Mississippi Valley State vs. Sacramento State | Total | team_h84_s8_m2 | Sep 5, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UCLA vs. California | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 18:30:00 PT | — | archived pregame-input replay |
| UCLA vs. California | Winner | forecast-only preseason stack | Sep 5, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UCLA vs. California | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UCLA vs. California | Total | team_h84_s8_m2 | Sep 5, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Western Kentucky vs. Nevada | Score forecast | V148 football ridge, local score distribution | Input Sep 5, 18:30:00 PT | — | archived pregame-input replay |
| Western Kentucky vs. Nevada | Winner | forecast-only preseason stack | Sep 5, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Western Kentucky vs. Nevada | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 5, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Western Kentucky vs. Nevada | Total | team_h84_s8_m2 | Sep 5, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Washington State vs. Washington | Score forecast | V148 football ridge, local score distribution | Input Sep 6, 12:00:00 PT | — | archived pregame-input replay |
| Washington State vs. Washington | Winner | forecast-only preseason stack | Sep 6, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Washington State vs. Washington | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 6, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Washington State vs. Washington | Total | team_h84_s8_m2 | Sep 6, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisville vs. Ole Miss | Score forecast | V148 football ridge, local score distribution | Input Sep 6, 15:30:00 PT | — | archived pregame-input replay |
| Louisville vs. Ole Miss | Winner | forecast-only preseason stack | Sep 6, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisville vs. Ole Miss | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 6, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Louisville vs. Ole Miss | Total | team_h84_s8_m2 | Sep 6, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wisconsin vs. Notre Dame | Score forecast | V148 football ridge, local score distribution | Input Sep 6, 15:30:00 PT | — | archived pregame-input replay |
| Wisconsin vs. Notre Dame | Winner | forecast-only preseason stack | Sep 6, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wisconsin vs. Notre Dame | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 6, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wisconsin vs. Notre Dame | Total | team_h84_s8_m2 | Sep 6, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| SMU vs. Florida State | Score forecast | V148 football ridge, local score distribution | Input Sep 7, 15:30:00 PT | — | archived pregame-input replay |
| SMU vs. Florida State | Winner | forecast-only preseason stack | Sep 7, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| SMU vs. Florida State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 7, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| SMU vs. Florida State | Total | team_h84_s8_m2 | Sep 7, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |

| North Carolina vs. TCU | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Aug 29, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| San José State vs. USC | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Aug 29, 11:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| NC State vs. Virginia | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Aug 29, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Jacksonville State vs. North Dakota State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Aug 29, 13:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Sacramento State vs. Eastern Michigan | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Aug 29, 14:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Hawai&#x27;i vs. Stanford | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Aug 29, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| New Mexico State vs. Florida State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Aug 29, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Memphis vs. UNLV | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Aug 29, 18:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Massachusetts vs. Rutgers | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 3, 14:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Bethune-Cookman vs. UCF | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 3, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Akron vs. Wake Forest | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 3, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Merrimack vs. Delaware | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 3, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| West Georgia vs. Kennesaw State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 3, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UAlbany vs. Buffalo | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 3, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Arkansas-Pine Bluff vs. Missouri | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 3, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Colorado vs. Georgia Tech | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 3, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Eastern Illinois vs. Minnesota | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 3, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Idaho vs. Utah | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 3, 17:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UAB vs. Illinois | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 3, 17:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| San José State vs. Eastern Michigan | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 4, 14:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Indiana State vs. Purdue | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 4, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| North Carolina A&amp;T vs. Georgia State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 4, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UTEP vs. Oklahoma | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 4, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Long Island University vs. Kansas | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 4, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Toledo vs. Michigan State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 4, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Miami vs. Stanford | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 4, 17:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Fresno State vs. USC | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 4, 17:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| East Carolina vs. Alabama | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Oregon State vs. Houston | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Coastal Carolina vs. West Virginia | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| New Hampshire vs. Syracuse | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| North Texas vs. Indiana | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Ohio vs. Nebraska | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Lafayette vs. UConn | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Bryant vs. Army | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Tarleton State vs. Bowling Green | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Liberty vs. James Madison | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Miami (OH) vs. Pittsburgh | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 08:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Ball State vs. Ohio State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 08:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Kent State vs. South Carolina | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 08:45:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Youngstown State vs. Kentucky | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 09:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Southeast Missouri State vs. Iowa State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 09:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Duquesne vs. Air Force | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 09:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Rhode Island vs. Temple | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 10:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Tennessee State vs. Georgia | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 11:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Baylor vs. Auburn | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Furman vs. Tennessee | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Texas State vs. Texas | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Boston College vs. Cincinnati | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Tulane vs. Duke | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Boise State vs. Oregon | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Marshall vs. Penn State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| The Citadel vs. Charlotte | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Towson vs. Navy | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UT Rio Grande Valley vs. UTSA | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Fordham vs. North Dakota State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Maine vs. App State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Oklahoma State vs. Tulsa | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 11:45:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| North Alabama vs. Arkansas | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 12:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Northern Illinois vs. Iowa | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 12:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Alcorn State vs. Southern Miss | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 13:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Wyoming vs. Colorado State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 14:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Norfolk State vs. Old Dominion | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 14:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Missouri State vs. Texas A&amp;M | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Austin Peay vs. Vanderbilt | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Abilene Christian vs. Texas Tech | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Nicholls vs. Kansas State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Idaho State vs. Utah State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Arkansas State vs. Memphis | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Houston Christian vs. Rice | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Florida International vs. South Florida | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Murray State vs. Middle Tennessee | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Eastern Kentucky vs. Jacksonville State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Charleston Southern vs. Georgia Southern | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| SE Louisiana vs. South Alabama | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Sam Houston vs. Troy | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Clemson vs. LSU | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UL Monroe vs. Mississippi State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| VMI vs. Virginia Tech | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Western Michigan vs. Michigan | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Northwestern State vs. Louisiana Tech | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Florida Atlantic vs. Florida | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 15:45:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Utah Tech vs. BYU | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Hampton vs. Maryland | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| South Dakota State vs. Northwestern | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Lamar vs. Louisiana | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Mercyhurst vs. New Mexico State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 17:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Northern Arizona vs. Arizona | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 17:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Portland State vs. San Diego State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 17:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Morgan State vs. Arizona State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 18:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UNLV vs. Hawai&#x27;i | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 18:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Central Michigan vs. New Mexico | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 18:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Mississippi Valley State vs. Sacramento State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 18:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UCLA vs. California | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 18:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Western Kentucky vs. Nevada | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 5, 18:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Washington State vs. Washington | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 6, 12:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Louisville vs. Ole Miss | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 6, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Wisconsin vs. Notre Dame | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 6, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| SMU vs. Florida State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 7, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |

</details>

Selected model and Kalshi each choose a side on the same contract. The projected scores use the score source shown in the clock table. A missing pair remains in the fixture count.

[All weeks](README.md) · [Next week](week-02.md)

</details>
