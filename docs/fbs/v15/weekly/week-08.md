# Week 8 · Regular season

[Open the live cutoff dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Top five with features and decision rules](horizon-top-five.csv) · [Every contract, issue and coverage gap](horizon-fixtures.csv)

| Forecast cutoff | Market | Season-selected policy | Correct / graded | Accuracy | Matched Kalshi | Missing finals | More correct for 70% |
|---|---|---|---:|---:|---:|---:|---:|
| T−5 days | Winner | interactions ExtraTrees from 2020 · 25% football blend | 33/52 | 63.46% | 31/52 | 4 | 4 |
| T−5 days | Spread | book and form ridge from 2020 · 51.5% confidence gate | 29/51 | 56.86% | 27/51 | 5 | 7 |
| T−5 days | Total | book and form ridge from 2020 · score means | 27/52 | 51.92% | 24/52 | 4 | 10 |
| T−1 day | Winner | Joint score law with current and earlier prices | 34/55 | 61.82% | 33/55 | 1 | 5 |
| T−1 day | Spread | Earlier-week native-price gradient boosting · 50% residual correction | 33/54 | 61.11% | 23/54 | 2 | 5 |
| T−1 day | Total | book and form ExtraTrees from 2020 · reverse local curve | 30/55 | 54.55% | 21/55 | 1 | 9 |
| T−1 hour | Winner | football ExtraTrees from 2020 · 55% confidence gate | 37/55 | 67.27% | 33/55 | 1 | 2 |
| T−1 hour | Spread | interactions ExtraTrees from 2020 · global settlement probability | 27/54 | 50.00% | 35/54 | 2 | 11 |
| T−1 hour | Total | book and form ridge from 2020 · 51.5% confidence gate | 32/55 | 58.18% | 30/55 | 1 | 7 |
| Just before T−15 | Winner | forecast-only preseason stack | 37/56 | 66.07% | 37/56 | 0 | 3 |
| Just before T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 34/56 | 60.71% | 27/56 | 0 | 6 |
| Just before T−15 | Total | team_h84_s8_m2 | 28/56 | 50.00% | 34/56 | 0 | 12 |
| Exact T−15 | Winner | forecast-only preseason stack | 36/55 | 65.45% | 36/55 | 1 | 3 |
| Exact T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 26/42 | 61.90% | 20/42 | 14 | 4 |
| Exact T−15 | Total | earlier_season/pooled_opponents/ridge_2016 | 21/39 | 53.85% | 23/39 | 17 | 7 |

Season-selected rules stay fixed across weeks. The top-five file also ranks the policies on each week’s own contracts. Each total uses graded 2026 games and a matched Kalshi reference. Historical model choices are retrospective.

<details><summary>Earlier T−15 release and fixture evidence</summary>

[All weeks](README.md) · [Previous week](week-07.md) · [Next week](week-09.md)

2026-10-20 through 2026-10-24 Pacific · 56 fixtures · 56 finals · NCAA schedule.

| Market, same saved model | Latest at or before T−15 | Matched Kalshi | Exact T−15 | Matched Kalshi |
|---|---:|---:|---:|---:|
| Winner · Preseason winner stack | 37/56 | 37/56 | 36/55 | 36/55 |
| Spread · Confidence-gated joint margin | 33/56 | 27/56 | 25/42 | 20/42 |
| Total · Team scoring residual | 28/56 | 34/56 | 17/39 | 23/39 |


## Registered top five

<details><summary>Latest at or before T−15</summary>

| Market | Rank | Model and policy | Correct / graded | Accuracy | Matched Kalshi |
|---|---:|---|---:|---:|---:|
| Winner | 1 | Football ridge model · <code>v153_qual_mask_joint148_football_ridge_since_2016_mask_graph</code> | 40/56 | 71.4% | 37/56 |
| Winner | 1 | Football ridge model · <code>v153_qual_mask_joint148_football_ridge_since_2016_mask_graph_form</code> | 40/56 | 71.4% | 37/56 |
| Winner | 1 | Football ridge model · <code>v153_qual_ridge_margin_2020_controls</code> | 40/56 | 71.4% | 37/56 |
| Winner | 4 | Football ridge model · <code>v153_qual_mask_joint148_football_ridge_since_2020_mask_graph</code> | 39/56 | 69.6% | 37/56 |
| Winner | 4 | Confidence-gated football ridge model · <code>conf_0800_curve__v153_qual_mask_joint148_football_ridge_since_2016_mask_graph</code> | 39/56 | 69.6% | 37/56 |
| Spread | 1 | Archived football probability · <code>s157:3,0,1:9:0:disagree_gross</code> | 35/56 | 62.5% | 27/56 |
| Spread | 1 | Confidence-gated football ridge model · <code>conf_0525_frozen_stack__v153_qual_mask_joint148_football_ridge_since_2016_mask_graph</code> | 35/56 | 62.5% | 27/56 |
| Spread | 1 | Confidence-gated football ridge model · <code>conf_0525_frozen_stack__v153_qual_mask_joint148_football_ridge_since_2016_mask_graph_form</code> | 35/56 | 62.5% | 27/56 |
| Spread | 1 | Confidence-gated football ridge model · <code>conf_0525_frozen_stack__v153_qual_ridge_margin_2020_controls</code> | 35/56 | 62.5% | 27/56 |
| Spread | 1 | Archived football probability · <code>sport_native_42d</code> | 35/56 | 62.5% | 27/56 |
| Total | 1 | Archived football probability · <code>opposite_score_edge</code> | 37/56 | 66.1% | 34/56 |
| Total | 2 | Confidence-gated team points adjustment · <code>conf_0505_curve__v160_points8</code> | 36/56 | 64.3% | 34/56 |
| Total | 2 | Archived football probability · <code>earlier_week/best_opponent/earlier_side_models</code> | 36/56 | 64.3% | 34/56 |
| Total | 4 | Football tree ensemble · <code>fbs_nfl_tree_total_reversed_q45</code> | 35/56 | 62.5% | 34/56 |
| Total | 4 | Football ridge model · <code>ridge2016_global</code> | 35/56 | 62.5% | 34/56 |

</details>

<details><summary>Verified exact T−15</summary>

| Market | Rank | Model and policy | Correct / graded | Accuracy | Matched Kalshi |
|---|---:|---|---:|---:|---:|
| Winner | 1 | Football ridge model · <code>v153_qual_mask_joint148_football_ridge_since_2016_mask_graph</code> | 39/55 | 70.9% | 36/55 |
| Winner | 1 | Football ridge model · <code>v153_qual_mask_joint148_football_ridge_since_2016_mask_graph_form</code> | 39/55 | 70.9% | 36/55 |
| Winner | 1 | Football ridge model · <code>v153_qual_ridge_margin_2020_controls</code> | 39/55 | 70.9% | 36/55 |
| Winner | 1 | Football ridge model · <code>v153_qual_mask_joint148_football_ridge_since_2016_mask_graph</code> | 39/55 | 70.9% | 36/55 |
| Winner | 5 | Football ridge model · <code>v153_qual_mask_joint148_football_ridge_since_2020_mask_graph</code> | 38/55 | 69.1% | 36/55 |
| Spread | 1 | Archived football probability · <code>s157:0,4,0:9:0:linear</code> | 27/42 | 64.3% | 20/42 |
| Spread | 1 | Archived football probability · <code>s157:1,2,1:9:3:linear</code> | 27/42 | 64.3% | 20/42 |
| Spread | 1 | Archived football probability · <code>s157:1,3,0:9:0:linear</code> | 27/42 | 64.3% | 20/42 |
| Spread | 1 | Archived football probability · <code>s157:2,1,1:9:0:linear</code> | 27/42 | 64.3% | 20/42 |
| Spread | 1 | Archived football probability · <code>s157:2,1,1:9:3:linear</code> | 27/42 | 64.3% | 20/42 |
| Total | 1 | Football tree ensemble · <code>fbs_nfl_tree_total_reversed_q45</code> | 26/39 | 66.7% | 23/39 |
| Total | 1 | Football tree ensemble · <code>fbs_nfl_tree_total_reversed_q45</code> | 26/39 | 66.7% | 23/39 |
| Total | 1 | Football tree ensemble · <code>fbs_nfl_tree_total_reversed_q45</code> | 26/39 | 66.7% | 23/39 |
| Total | 4 | Football tree ensemble · <code>fbs_nfl_tree_total_reversed_q45</code> | 25/39 | 64.1% | 23/39 |
| Total | 4 | Confidence-gated team points adjustment · <code>conf_0505_curve__v160_points8</code> | 25/39 | 64.1% | 23/39 |

</details>

Each entry represents a distinct full-season set of signed calls. The dashboard gives input features, policy rules, registration aliases and the number tied at fifth. Scores use held 2026 outcomes. [Live FBS dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Whole-season top five](top-five.csv)

## All games

| Game and kickoff | Final score or status | Reviewed spread-model points and earlier forecast | Winner pick | Signed spread pick | Total pick |
|---|---|---|---|---|---|
| Middle Tennessee vs. Florida International · Oct 20, 16:00:00 PT | 26–23 (away–home) | Middle Tennessee 18.3 · Florida International 29.4 · <details><summary>Earlier score forecast</summary>Middle Tennessee 16.1 · Florida International 29.0 · Florida International 82.6% · Earlier score model · V148 football ridge, local score distribution</details> | Florida International · wrong | Florida International -10.5 · wrong | Under 46.5 · wrong |
| Missouri State vs. Delaware · Oct 20, 16:00:00 PT | 38–61 (away–home) | Missouri State 25.5 · Delaware 28.9 · <details><summary>Earlier score forecast</summary>Missouri State 22.1 · Delaware 31.0 · Delaware 68.0% · Earlier score model · V148 football ridge, local score distribution</details> | Delaware · correct | Delaware -2.5 · correct | Under 54.5 · wrong |
| South Alabama vs. Marshall · Oct 20, 16:30:00 PT | 13–20 (away–home) | South Alabama 32.9 · Marshall 32.0 · <details><summary>Earlier score forecast</summary>South Alabama 32.3 · Marshall 30.3 · South Alabama 57.1% · Earlier score model · V148 football ridge, local score distribution</details> | South Alabama · wrong | Marshall +1.5 · correct | Over 64.5 · wrong |
| New Mexico State vs. Sam Houston · Oct 21, 17:00:00 PT | 30–24 (away–home) | New Mexico State 25.5 · Sam Houston 23.2 · <details><summary>Earlier score forecast</summary>New Mexico State 23.8 · Sam Houston 26.9 · Sam Houston 59.9% · Earlier score model · V148 football ridge, local score distribution</details> | New Mexico State · correct | Sam Houston +3.5 · wrong | Under 46.5 · wrong |
| James Madison vs. App State · Oct 22, 16:00:00 PT | 31–34 (away–home) | James Madison 33.4 · App State 22.3 · <details><summary>Earlier score forecast</summary>James Madison 35.5 · App State 18.1 · James Madison 86.6% · Earlier score model · V148 football ridge, local score distribution</details> | James Madison · wrong | App State +11.5 · correct | Over 56.5 · correct |
| Liberty vs. Kennesaw State · Oct 22, 16:00:00 PT | 34–6 (away–home) | Liberty 30.3 · Kennesaw State 21.7 · <details><summary>Earlier score forecast</summary>Liberty 27.3 · Kennesaw State 20.8 · Liberty 60.6% · Earlier score model · V148 football ridge, local score distribution</details> | Liberty · correct | Kennesaw State +9.5 · wrong | Under 50.5 · correct |
| East Carolina vs. Memphis · Oct 22, 16:30:00 PT | 34–41 (away–home) | East Carolina 22.0 · Memphis 33.5 · <details><summary>Earlier score forecast</summary>East Carolina 21.2 · Memphis 33.8 · Memphis 80.4% · Earlier score model · V148 football ridge, local score distribution</details> | Memphis · correct | Memphis -10.5 · wrong | Under 55.5 · wrong |
| Duke vs. Virginia · Oct 23, 16:00:00 PT | 19–16 (away–home) | Duke 23.2 · Virginia 26.2 · <details><summary>Earlier score forecast</summary>Duke 25.1 · Virginia 26.3 · Duke 54.7% · Earlier score model · V148 football ridge, local score distribution</details> | Virginia · wrong | Virginia -2.5 · wrong | Under 47.5 · correct |
| Massachusetts vs. UConn · Oct 23, 16:00:00 PT | 16–35 (away–home) | Massachusetts 20.7 · UConn 33.7 · <details><summary>Earlier score forecast</summary>Massachusetts 18.2 · UConn 38.8 · UConn 93.5% · Earlier score model · V148 football ridge, local score distribution</details> | UConn · correct | Massachusetts +13.5 · wrong | Over 53.5 · wrong |
| Army vs. Tulsa · Oct 23, 17:30:00 PT | 38–35 (away–home) | Army 26.1 · Tulsa 28.0 · <details><summary>Earlier score forecast</summary>Army 27.2 · Tulsa 22.0 · Army 58.7% · Earlier score model · V148 football ridge, local score distribution</details> | Tulsa · wrong | Tulsa +1.5 · wrong | Over 52.5 · correct |
| Air Force vs. Wyoming · Oct 23, 18:00:00 PT | 14–28 (away–home) | Air Force 26.4 · Wyoming 21.7 · <details><summary>Earlier score forecast</summary>Air Force 22.8 · Wyoming 18.9 · Air Force 51.9% · Earlier score model · V148 football ridge, local score distribution</details> | Air Force · wrong | Wyoming +6.5 · correct | Under 46.5 · correct |
| NC State vs. Stanford · Oct 23, 19:30:00 PT | 28–31 (away–home) | NC State 30.7 · Stanford 23.9 · <details><summary>Earlier score forecast</summary>NC State 34.3 · Stanford 21.5 · NC State 84.2% · Earlier score model · V148 football ridge, local score distribution</details> | NC State · wrong | Stanford +7.5 · correct | Over 54.5 · correct |
| LSU vs. Auburn · Oct 24, 09:00:00 PT | 38–17 (away–home) | LSU 29.6 · Auburn 23.6 · <details><summary>Earlier score forecast</summary>LSU 28.0 · Auburn 21.8 · LSU 62.7% · Earlier score model · V148 football ridge, local score distribution</details> | LSU · correct | Auburn +7.5 · wrong | Under 52.5 · wrong |
| Texas Tech vs. Cincinnati · Oct 24, 09:00:00 PT | 24–37 (away–home) | Texas Tech 33.4 · Cincinnati 23.4 · <details><summary>Earlier score forecast</summary>Texas Tech 31.9 · Cincinnati 22.1 · Texas Tech 80.7% · Earlier score model · V148 football ridge, local score distribution</details> | Texas Tech · wrong | Cincinnati +11.5 · correct | Over 57.5 · correct |
| West Virginia vs. TCU · Oct 24, 09:00:00 PT | 24–20 (away–home) | West Virginia 22.8 · TCU 34.5 · <details><summary>Earlier score forecast</summary>West Virginia 21.5 · TCU 34.6 · TCU 81.7% · Earlier score model · V148 football ridge, local score distribution</details> | TCU · wrong | TCU -10.5 · wrong | Over 58.5 · wrong |
| California vs. SMU · Oct 24, 09:00:00 PT | 20–59 (away–home) | California 18.0 · SMU 37.4 · <details><summary>Earlier score forecast</summary>California 19.3 · SMU 34.3 · SMU 86.6% · Earlier score model · V148 football ridge, local score distribution</details> | SMU · correct | SMU -17.5 · correct | Under 55.5 · wrong |
| Pittsburgh vs. Miami · Oct 24, 09:00:00 PT | 23–52 (away–home) | Pittsburgh 15.1 · Miami 36.6 · <details><summary>Earlier score forecast</summary>Pittsburgh 16.1 · Miami 39.0 · Miami 93.8% · Earlier score model · V148 football ridge, local score distribution</details> | Miami · correct | Miami -20.5 · correct | Over 51.5 · correct |
| Indiana vs. Michigan · Oct 24, 09:00:00 PT | 13–6 (away–home) | Indiana 24.8 · Michigan 18.3 · <details><summary>Earlier score forecast</summary>Indiana 30.0 · Michigan 15.6 · Indiana 79.2% · Earlier score model · V148 football ridge, local score distribution</details> | Indiana · correct | Michigan +7.5 · correct | Under 43.5 · correct |
| Rutgers vs. Northwestern · Oct 24, 09:00:00 PT | 14–42 (away–home) | Rutgers 20.4 · Northwestern 37.1 · <details><summary>Earlier score forecast</summary>Rutgers 18.9 · Northwestern 35.9 · Northwestern 86.3% · Earlier score model · V148 football ridge, local score distribution</details> | Northwestern · correct | Northwestern -14.5 · correct | Over 58.5 · wrong |
| Rice vs. Florida Atlantic · Oct 24, 09:00:00 PT | 49–51 (away–home) | Rice 22.6 · Florida Atlantic 32.4 · <details><summary>Earlier score forecast</summary>Rice 21.9 · Florida Atlantic 33.2 · Florida Atlantic 74.8% · Earlier score model · V148 football ridge, local score distribution</details> | Florida Atlantic · correct | Florida Atlantic -9.5 · wrong | Over 56.5 · correct |
| Western Michigan vs. Toledo · Oct 24, 09:00:00 PT | 38–45 (away–home) | Western Michigan 22.6 · Toledo 26.5 · <details><summary>Earlier score forecast</summary>Western Michigan 22.9 · Toledo 28.2 · Toledo 63.0% · Earlier score model · V148 football ridge, local score distribution</details> | Toledo · correct | Toledo -2.5 · correct | Over 47.5 · correct |
| Baylor vs. Kansas · Oct 24, 10:00:00 PT | 24–25 (away–home) | Baylor 26.4 · Kansas 28.5 · <details><summary>Earlier score forecast</summary>Baylor 26.3 · Kansas 31.1 · Kansas 58.7% · Earlier score model · V148 football ridge, local score distribution</details> | Kansas · correct | Kansas -1.5 · wrong | Over 54.5 · wrong |
| Akron vs. Kent State · Oct 24, 10:00:00 PT | 20–35 (away–home) | Akron 22.5 · Kent State 26.7 · <details><summary>Earlier score forecast</summary>Akron 26.2 · Kent State 24.4 · Akron 57.8% · Earlier score model · V148 football ridge, local score distribution</details> | Kent State · correct | Kent State -2.5 · correct | Over 42.5 · correct |
| Miami (OH) vs. Central Michigan · Oct 24, 10:00:00 PT | 28–27 (away–home) | Miami (OH) 22.3 · Central Michigan 20.1 · <details><summary>Earlier score forecast</summary>Miami (OH) 25.4 · Central Michigan 21.5 · Miami (OH) 55.9% · Earlier score model · V148 football ridge, local score distribution</details> | Miami (OH) · correct | Central Michigan +3.5 · correct | Over 22.5 · correct |
| Oregon vs. Illinois · Oct 24, 12:00:00 PT | 10–21 (away–home) | Oregon 29.4 · Illinois 20.4 · <details><summary>Earlier score forecast</summary>Oregon 34.0 · Illinois 23.0 · Oregon 82.6% · Earlier score model · V148 football ridge, local score distribution</details> | Oregon · wrong | Illinois +10.5 · correct | Over 49.5 · wrong |
| Texas A&amp;M vs. Alabama · Oct 24, 12:30:00 PT | 20–31 (away–home) | Texas A&amp;M 17.9 · Alabama 33.1 · <details><summary>Earlier score forecast</summary>Texas A&amp;M 17.9 · Alabama 34.8 · Alabama 86.3% · Earlier score model · V148 football ridge, local score distribution</details> | Alabama · correct | Alabama -13.5 · wrong | Under 49.5 · wrong |
| Oklahoma vs. Mississippi State · Oct 24, 12:30:00 PT | 23–15 (away–home) | Oklahoma 25.8 · Mississippi State 25.5 · <details><summary>Earlier score forecast</summary>Oklahoma 27.4 · Mississippi State 26.4 · Oklahoma 63.0% · Earlier score model · V148 football ridge, local score distribution</details> | Oklahoma · correct | Mississippi State +1.5 · wrong | Under 48.5 · correct |
| Tennessee vs. South Carolina · Oct 24, 12:30:00 PT | 24–27 (away–home) | Tennessee 24.1 · South Carolina 27.4 · <details><summary>Earlier score forecast</summary>Tennessee 27.7 · South Carolina 27.3 · Tennessee 59.0% · Earlier score model · V148 football ridge, local score distribution</details> | South Carolina · correct | South Carolina -2.5 · correct | Under 50.5 · wrong |
| BYU vs. UCF · Oct 24, 12:30:00 PT | 31–39 (away–home) | BYU 25.4 · UCF 19.3 · <details><summary>Earlier score forecast</summary>BYU 25.4 · UCF 23.2 · BYU 59.6% · Earlier score model · V148 football ridge, local score distribution</details> | BYU · wrong | UCF +7.5 · correct | Over 43.5 · correct |
| Boston College vs. Georgia Tech · Oct 24, 12:30:00 PT | 49–27 (away–home) | Boston College 22.5 · Georgia Tech 29.4 · <details><summary>Earlier score forecast</summary>Boston College 19.1 · Georgia Tech 30.1 · Georgia Tech 75.5% · Earlier score model · V148 football ridge, local score distribution</details> | Georgia Tech · wrong | Georgia Tech -6.5 · wrong | Under 50.5 · wrong |
| Iowa vs. Minnesota · Oct 24, 12:30:00 PT | 10–13 (away–home) | Iowa 23.9 · Minnesota 17.6 · <details><summary>Earlier score forecast</summary>Iowa 26.9 · Minnesota 18.0 · Iowa 65.5% · Earlier score model · V148 football ridge, local score distribution</details> | Iowa · wrong | Minnesota +7.5 · correct | Under 40.5 · correct |
| Michigan State vs. UCLA · Oct 24, 12:30:00 PT | 10–28 (away–home) | Michigan State 13.3 · UCLA 30.8 · <details><summary>Earlier score forecast</summary>Michigan State 16.5 · UCLA 34.0 · UCLA 87.6% · Earlier score model · V148 football ridge, local score distribution</details> | UCLA · correct | UCLA -16.5 · correct | Under 42.5 · correct |
| North Texas vs. Navy · Oct 24, 12:30:00 PT | 49–39 (away–home) | North Texas 30.1 · Navy 28.7 · <details><summary>Earlier score forecast</summary>North Texas 32.1 · Navy 30.7 · North Texas 55.0% · Earlier score model · V148 football ridge, local score distribution</details> | North Texas · correct | Navy +3.5 · wrong | Over 60.5 · correct |
| Hawai&#x27;i vs. Northern Illinois · Oct 24, 12:30:00 PT | 56–21 (away–home) | Hawai&#x27;i 26.0 · Northern Illinois 23.9 · <details><summary>Earlier score forecast</summary>Hawai&#x27;i 22.5 · Northern Illinois 21.4 · Hawai&#x27;i 50.6% · Earlier score model · V148 football ridge, local score distribution</details> | Hawai&#x27;i · correct | Hawai&#x27;i -2.5 · correct | Under 49.5 · wrong |
| Sacramento State vs. Ball State · Oct 24, 12:30:00 PT | 17–34 (away–home) | Sacramento State 18.5 · Ball State 33.8 · <details><summary>Earlier score forecast</summary>Sacramento State 19.8 · Ball State 34.4 · Ball State 87.3% · Earlier score model · V148 football ridge, local score distribution</details> | Ball State · correct | Ball State -14.5 · correct | Over 51.5 · wrong |
| Bowling Green vs. Buffalo · Oct 24, 12:30:00 PT | 24–31 (away–home) | Bowling Green 20.6 · Buffalo 25.3 · <details><summary>Earlier score forecast</summary>Bowling Green 20.7 · Buffalo 26.1 · Buffalo 70.8% · Earlier score model · V148 football ridge, local score distribution</details> | Buffalo · correct | Buffalo -2.5 · correct | Over 43.5 · correct |
| Kansas State vs. Arizona State · Oct 24, 12:45:00 PT | 17–28 (away–home) | Kansas State 27.1 · Arizona State 25.8 · <details><summary>Earlier score forecast</summary>Kansas State 28.9 · Arizona State 27.7 · Kansas State 57.1% · Earlier score model · V148 football ridge, local score distribution</details> | Arizona State · correct | Kansas State +1.5 · wrong | Over 51.5 · wrong |
| Eastern Michigan vs. Ohio · Oct 24, 13:00:00 PT | 20–24 (away–home) | Eastern Michigan 20.6 · Ohio 31.3 · <details><summary>Earlier score forecast</summary>Eastern Michigan 18.6 · Ohio 31.8 · Ohio 79.8% · Earlier score model · V148 football ridge, local score distribution</details> | Ohio · correct | Ohio -10.5 · wrong | Over 47.5 · wrong |
| UL Monroe vs. Troy · Oct 24, 13:00:00 PT | 21–14 (away–home) | UL Monroe 19.1 · Troy 33.3 · <details><summary>Earlier score forecast</summary>UL Monroe 16.8 · Troy 36.6 · Troy 90.1% · Earlier score model · V148 football ridge, local score distribution</details> | Troy · wrong | Troy -13.5 · wrong | Under 49.5 · correct |
| San José State vs. Nevada · Oct 24, 14:00:00 PT | 13–28 (away–home) | San José State 20.3 · Nevada 26.9 · <details><summary>Earlier score forecast</summary>San José State 22.4 · Nevada 26.8 · Nevada 62.4% · Earlier score model · V148 football ridge, local score distribution</details> | Nevada · correct | Nevada -5.5 · correct | Under 48.5 · correct |
| Louisiana vs. Southern Miss · Oct 24, 14:00:00 PT | 31–35 (away–home) | Louisiana 31.5 · Southern Miss 21.9 · <details><summary>Earlier score forecast</summary>Louisiana 30.8 · Southern Miss 25.5 · Louisiana 62.1% · Earlier score model · V148 football ridge, local score distribution</details> | Louisiana · wrong | Southern Miss +11.5 · correct | Under 52.5 · wrong |
| Old Dominion vs. Louisiana Tech · Oct 24, 14:00:00 PT | 0–26 (away–home) | Old Dominion 15.4 · Louisiana Tech 29.9 · <details><summary>Earlier score forecast</summary>Old Dominion 23.2 · Louisiana Tech 28.4 · Louisiana Tech 63.0% · Earlier score model · V148 football ridge, local score distribution</details> | Louisiana Tech · correct | Louisiana Tech -13.5 · correct | Under 43.5 · correct |
| Boise State vs. Washington State · Oct 24, 15:00:00 PT | 31–10 (away–home) | Boise State 34.2 · Washington State 19.8 · <details><summary>Earlier score forecast</summary>Boise State 29.2 · Washington State 20.7 · Boise State 68.3% · Earlier score model · V148 football ridge, local score distribution</details> | Boise State · correct | Washington State +14.5 · wrong | Over 52.5 · wrong |
| San Diego State vs. Colorado State · Oct 24, 15:30:00 PT | 49–56 (away–home) | San Diego State 29.8 · Colorado State 29.3 · <details><summary>Earlier score forecast</summary>San Diego State 29.9 · Colorado State 29.7 · San Diego State 50.9% · Earlier score model · V148 football ridge, local score distribution</details> | Colorado State · correct | Colorado State +1.5 · correct | Over 57.5 · correct |
| Colorado vs. Oklahoma State · Oct 24, 16:00:00 PT | 24–57 (away–home) | Colorado 20.9 · Oklahoma State 34.4 · <details><summary>Earlier score forecast</summary>Colorado 20.7 · Oklahoma State 30.7 · Oklahoma State 71.7% · Earlier score model · V148 football ridge, local score distribution</details> | Oklahoma State · correct | Oklahoma State -13.5 · correct | Over 55.5 · correct |
| Virginia Tech vs. Clemson · Oct 24, 16:00:00 PT | 20–16 (away–home) | Virginia Tech 23.6 · Clemson 27.5 · <details><summary>Earlier score forecast</summary>Virginia Tech 24.3 · Clemson 26.2 · Clemson 56.2% · Earlier score model · V148 football ridge, local score distribution</details> | Clemson · wrong | Clemson -2.5 · wrong | Over 50.5 · wrong |
| Georgia State vs. Arkansas State · Oct 24, 16:00:00 PT | 32–38 (away–home) | Georgia State 29.6 · Arkansas State 27.9 · <details><summary>Earlier score forecast</summary>Georgia State 28.6 · Arkansas State 30.3 · Arkansas State 50.9% · Earlier score model · V148 football ridge, local score distribution</details> | Georgia State · wrong | Arkansas State +2.5 · correct | Over 55.5 · correct |
| Vanderbilt vs. Kentucky · Oct 24, 16:30:00 PT | 17–34 (away–home) | Vanderbilt 20.5 · Kentucky 32.1 · <details><summary>Earlier score forecast</summary>Vanderbilt 23.5 · Kentucky 30.9 · Kentucky 65.5% · Earlier score model · V148 football ridge, local score distribution</details> | Kentucky · correct | Kentucky -10.5 · correct | Over 51.5 · wrong |
| Ole Miss vs. Texas · Oct 24, 16:30:00 PT | 27–34 (away–home) | Ole Miss 25.4 · Texas 29.4 · <details><summary>Earlier score forecast</summary>Ole Miss 25.2 · Texas 30.1 · Texas 60.6% · Earlier score model · V148 football ridge, local score distribution</details> | Texas · correct | Ole Miss +3.5 · wrong | Under 54.5 · wrong |
| Iowa State vs. Arizona · Oct 24, 16:30:00 PT | 3–39 (away–home) | Iowa State 19.3 · Arizona 33.2 · <details><summary>Earlier score forecast</summary>Iowa State 21.4 · Arizona 30.5 · Arizona 68.9% · Earlier score model · V148 football ridge, local score distribution</details> | Arizona · correct | Arizona -11.5 · correct | Under 52.5 · correct |
| Syracuse vs. North Carolina · Oct 24, 16:30:00 PT | 31–30 (away–home) | Syracuse 20.1 · North Carolina 30.7 · <details><summary>Earlier score forecast</summary>Syracuse 22.9 · North Carolina 28.9 · North Carolina 64.0% · Earlier score model · V148 football ridge, local score distribution</details> | North Carolina · wrong | North Carolina -7.5 · wrong | Over 48.5 · correct |
| USC vs. Wisconsin · Oct 24, 16:30:00 PT | 7–24 (away–home) | USC 26.4 · Wisconsin 25.0 · <details><summary>Earlier score forecast</summary>USC 26.9 · Wisconsin 25.8 · USC 59.0% · Earlier score model · V148 football ridge, local score distribution</details> | USC · wrong | Wisconsin +2.5 · correct | Over 50.5 · wrong |
| Utah State vs. Texas State · Oct 24, 16:30:00 PT | 17–20 (away–home) | Utah State 21.6 · Texas State 36.7 · <details><summary>Earlier score forecast</summary>Utah State 23.2 · Texas State 33.9 · Texas State 73.0% · Earlier score model · V148 football ridge, local score distribution</details> | Texas State · correct | Texas State -14.5 · wrong | Over 59.5 · wrong |
| UTSA vs. Tulane · Oct 24, 17:00:00 PT | 42–19 (away–home) | UTSA 27.1 · Tulane 25.2 · <details><summary>Earlier score forecast</summary>UTSA 23.2 · Tulane 26.2 · Tulane 61.2% · Earlier score model · V148 football ridge, local score distribution</details> | UTSA · correct | UTSA -2.5 · correct | Under 54.5 · wrong |
| North Dakota State vs. New Mexico · Oct 24, 19:00:00 PT | 16–21 (away–home) | North Dakota State 18.3 · New Mexico 23.2 · <details><summary>Earlier score forecast</summary>North Dakota State 18.4 · New Mexico 32.3 · New Mexico 82.0% · Earlier score model · V148 football ridge, local score distribution</details> | New Mexico · correct | New Mexico -4.5 · correct | Under 40.5 · correct |
| Houston vs. Utah · Oct 24, 19:15:00 PT | 13–21 (away–home) | Houston 24.3 · Utah 31.9 · <details><summary>Earlier score forecast</summary>Houston 22.9 · Utah 33.4 · Utah 73.0% · Earlier score model · V148 football ridge, local score distribution</details> | Utah · correct | Utah -6.5 · correct | Over 57.5 · wrong |

<details><summary>Forecast clocks, market quote and issue times, model IDs and exact-pair proof for each game</summary>

| Game | Market | Policy / score source | Quote, PT | Issued, PT | Market evidence |
|---|---|---|---|---|---|
| Middle Tennessee vs. Florida International | Score forecast | V148 football ridge, local score distribution | Input Oct 20, 15:00:00 PT | — | archived pregame-input replay |
| Middle Tennessee vs. Florida International | Winner | forecast-only preseason stack | Oct 20, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Middle Tennessee vs. Florida International | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 20, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Middle Tennessee vs. Florida International | Total | team_h84_s8_m2 | Oct 20, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Missouri State vs. Delaware | Score forecast | V148 football ridge, local score distribution | Input Oct 20, 15:00:00 PT | — | archived pregame-input replay |
| Missouri State vs. Delaware | Winner | forecast-only preseason stack | Oct 20, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Missouri State vs. Delaware | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 20, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Missouri State vs. Delaware | Total | team_h84_s8_m2 | Oct 20, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Alabama vs. Marshall | Score forecast | V148 football ridge, local score distribution | Input Oct 20, 15:30:00 PT | — | archived pregame-input replay |
| South Alabama vs. Marshall | Winner | forecast-only preseason stack | Oct 20, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Alabama vs. Marshall | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 20, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Alabama vs. Marshall | Total | team_h84_s8_m2 | Oct 20, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| New Mexico State vs. Sam Houston | Score forecast | V148 football ridge, local score distribution | Input Oct 21, 16:00:00 PT | — | archived pregame-input replay |
| New Mexico State vs. Sam Houston | Winner | forecast-only preseason stack | Oct 21, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Mexico State vs. Sam Houston | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 21, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Mexico State vs. Sam Houston | Total | team_h84_s8_m2 | Oct 21, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| James Madison vs. App State | Score forecast | V148 football ridge, local score distribution | Input Oct 22, 15:00:00 PT | — | archived pregame-input replay |
| James Madison vs. App State | Winner | forecast-only preseason stack | Oct 22, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| James Madison vs. App State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 22, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| James Madison vs. App State | Total | team_h84_s8_m2 | Oct 22, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Liberty vs. Kennesaw State | Score forecast | V148 football ridge, local score distribution | Input Oct 22, 15:00:00 PT | — | archived pregame-input replay |
| Liberty vs. Kennesaw State | Winner | forecast-only preseason stack | Oct 22, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Liberty vs. Kennesaw State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 22, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Liberty vs. Kennesaw State | Total | team_h84_s8_m2 | Oct 22, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| East Carolina vs. Memphis | Score forecast | V148 football ridge, local score distribution | Input Oct 22, 15:30:00 PT | — | archived pregame-input replay |
| East Carolina vs. Memphis | Winner | forecast-only preseason stack | Oct 22, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| East Carolina vs. Memphis | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 22, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| East Carolina vs. Memphis | Total | team_h84_s8_m2 | Oct 22, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Duke vs. Virginia | Score forecast | V148 football ridge, local score distribution | Input Oct 23, 15:00:00 PT | — | archived pregame-input replay |
| Duke vs. Virginia | Winner | forecast-only preseason stack | Oct 23, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Duke vs. Virginia | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 23, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Duke vs. Virginia | Total | team_h84_s8_m2 | Oct 23, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Massachusetts vs. UConn | Score forecast | V148 football ridge, local score distribution | Input Oct 23, 15:00:00 PT | — | archived pregame-input replay |
| Massachusetts vs. UConn | Winner | forecast-only preseason stack | Oct 23, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Massachusetts vs. UConn | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 23, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Massachusetts vs. UConn | Total | team_h84_s8_m2 | Oct 23, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Army vs. Tulsa | Score forecast | V148 football ridge, local score distribution | Input Oct 23, 16:30:00 PT | — | archived pregame-input replay |
| Army vs. Tulsa | Winner | forecast-only preseason stack | Oct 23, 17:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Army vs. Tulsa | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 23, 17:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Army vs. Tulsa | Total | team_h84_s8_m2 | Oct 23, 17:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Air Force vs. Wyoming | Score forecast | V148 football ridge, local score distribution | Input Oct 23, 17:00:00 PT | — | archived pregame-input replay |
| Air Force vs. Wyoming | Winner | forecast-only preseason stack | Oct 23, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Air Force vs. Wyoming | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 23, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Air Force vs. Wyoming | Total | team_h84_s8_m2 | Oct 23, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| NC State vs. Stanford | Score forecast | V148 football ridge, local score distribution | Input Oct 23, 18:30:00 PT | — | archived pregame-input replay |
| NC State vs. Stanford | Winner | forecast-only preseason stack | Oct 23, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| NC State vs. Stanford | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 23, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| NC State vs. Stanford | Total | team_h84_s8_m2 | Oct 23, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| LSU vs. Auburn | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 08:00:00 PT | — | archived pregame-input replay |
| LSU vs. Auburn | Winner | forecast-only preseason stack | Oct 24, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| LSU vs. Auburn | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| LSU vs. Auburn | Total | team_h84_s8_m2 | Oct 24, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas Tech vs. Cincinnati | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 08:00:00 PT | — | archived pregame-input replay |
| Texas Tech vs. Cincinnati | Winner | forecast-only preseason stack | Oct 24, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas Tech vs. Cincinnati | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas Tech vs. Cincinnati | Total | team_h84_s8_m2 | Oct 24, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| West Virginia vs. TCU | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 08:00:00 PT | — | archived pregame-input replay |
| West Virginia vs. TCU | Winner | forecast-only preseason stack | Oct 24, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| West Virginia vs. TCU | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| West Virginia vs. TCU | Total | team_h84_s8_m2 | Oct 24, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| California vs. SMU | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 08:00:00 PT | — | archived pregame-input replay |
| California vs. SMU | Winner | forecast-only preseason stack | Oct 24, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| California vs. SMU | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| California vs. SMU | Total | team_h84_s8_m2 | Oct 24, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Pittsburgh vs. Miami | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 08:00:00 PT | — | archived pregame-input replay |
| Pittsburgh vs. Miami | Winner | forecast-only preseason stack | Oct 24, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Pittsburgh vs. Miami | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Pittsburgh vs. Miami | Total | team_h84_s8_m2 | Oct 24, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Indiana vs. Michigan | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 08:00:00 PT | — | archived pregame-input replay |
| Indiana vs. Michigan | Winner | forecast-only preseason stack | Oct 24, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Indiana vs. Michigan | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Indiana vs. Michigan | Total | team_h84_s8_m2 | Oct 24, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Rutgers vs. Northwestern | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 08:00:00 PT | — | archived pregame-input replay |
| Rutgers vs. Northwestern | Winner | forecast-only preseason stack | Oct 24, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Rutgers vs. Northwestern | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Rutgers vs. Northwestern | Total | team_h84_s8_m2 | Oct 24, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Rice vs. Florida Atlantic | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 08:00:00 PT | — | archived pregame-input replay |
| Rice vs. Florida Atlantic | Winner | forecast-only preseason stack | Oct 24, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Rice vs. Florida Atlantic | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Rice vs. Florida Atlantic | Total | team_h84_s8_m2 | Oct 24, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Western Michigan vs. Toledo | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 08:00:00 PT | — | archived pregame-input replay |
| Western Michigan vs. Toledo | Winner | forecast-only preseason stack | Oct 24, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Western Michigan vs. Toledo | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Western Michigan vs. Toledo | Total | team_h84_s8_m2 | Oct 24, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Baylor vs. Kansas | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 09:00:00 PT | — | archived pregame-input replay |
| Baylor vs. Kansas | Winner | forecast-only preseason stack | Oct 24, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Baylor vs. Kansas | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Baylor vs. Kansas | Total | team_h84_s8_m2 | Oct 24, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Akron vs. Kent State | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 09:00:00 PT | — | archived pregame-input replay |
| Akron vs. Kent State | Winner | forecast-only preseason stack | Oct 24, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Akron vs. Kent State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Akron vs. Kent State | Total | team_h84_s8_m2 | Oct 24, 09:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Miami (OH) vs. Central Michigan | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 09:00:00 PT | — | archived pregame-input replay |
| Miami (OH) vs. Central Michigan | Winner | forecast-only preseason stack | Oct 24, 09:44:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| Miami (OH) vs. Central Michigan | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Miami (OH) vs. Central Michigan | Total | team_h84_s8_m2 | Oct 24, 09:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Oregon vs. Illinois | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 11:00:00 PT | — | archived pregame-input replay |
| Oregon vs. Illinois | Winner | forecast-only preseason stack | Oct 24, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oregon vs. Illinois | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oregon vs. Illinois | Total | team_h84_s8_m2 | Oct 24, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas A&amp;M vs. Alabama | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 11:30:00 PT | — | archived pregame-input replay |
| Texas A&amp;M vs. Alabama | Winner | forecast-only preseason stack | Oct 24, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas A&amp;M vs. Alabama | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Texas A&amp;M vs. Alabama | Total | team_h84_s8_m2 | Oct 24, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oklahoma vs. Mississippi State | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 11:30:00 PT | — | archived pregame-input replay |
| Oklahoma vs. Mississippi State | Winner | forecast-only preseason stack | Oct 24, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oklahoma vs. Mississippi State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Oklahoma vs. Mississippi State | Total | team_h84_s8_m2 | Oct 24, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Tennessee vs. South Carolina | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 11:30:00 PT | — | archived pregame-input replay |
| Tennessee vs. South Carolina | Winner | forecast-only preseason stack | Oct 24, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tennessee vs. South Carolina | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tennessee vs. South Carolina | Total | team_h84_s8_m2 | Oct 24, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| BYU vs. UCF | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 11:30:00 PT | — | archived pregame-input replay |
| BYU vs. UCF | Winner | forecast-only preseason stack | Oct 24, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| BYU vs. UCF | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| BYU vs. UCF | Total | team_h84_s8_m2 | Oct 24, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Boston College vs. Georgia Tech | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 11:30:00 PT | — | archived pregame-input replay |
| Boston College vs. Georgia Tech | Winner | forecast-only preseason stack | Oct 24, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Boston College vs. Georgia Tech | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Boston College vs. Georgia Tech | Total | team_h84_s8_m2 | Oct 24, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Iowa vs. Minnesota | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 11:30:00 PT | — | archived pregame-input replay |
| Iowa vs. Minnesota | Winner | forecast-only preseason stack | Oct 24, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Iowa vs. Minnesota | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Iowa vs. Minnesota | Total | team_h84_s8_m2 | Oct 24, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Michigan State vs. UCLA | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 11:30:00 PT | — | archived pregame-input replay |
| Michigan State vs. UCLA | Winner | forecast-only preseason stack | Oct 24, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Michigan State vs. UCLA | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Michigan State vs. UCLA | Total | team_h84_s8_m2 | Oct 24, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Texas vs. Navy | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 11:30:00 PT | — | archived pregame-input replay |
| North Texas vs. Navy | Winner | forecast-only preseason stack | Oct 24, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| North Texas vs. Navy | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| North Texas vs. Navy | Total | team_h84_s8_m2 | Oct 24, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Hawai&#x27;i vs. Northern Illinois | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 11:30:00 PT | — | archived pregame-input replay |
| Hawai&#x27;i vs. Northern Illinois | Winner | forecast-only preseason stack | Oct 24, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Hawai&#x27;i vs. Northern Illinois | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Hawai&#x27;i vs. Northern Illinois | Total | team_h84_s8_m2 | Oct 24, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Sacramento State vs. Ball State | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 11:30:00 PT | — | archived pregame-input replay |
| Sacramento State vs. Ball State | Winner | forecast-only preseason stack | Oct 24, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Sacramento State vs. Ball State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Sacramento State vs. Ball State | Total | team_h84_s8_m2 | Oct 24, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Bowling Green vs. Buffalo | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 11:30:00 PT | — | archived pregame-input replay |
| Bowling Green vs. Buffalo | Winner | forecast-only preseason stack | Oct 24, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Bowling Green vs. Buffalo | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Bowling Green vs. Buffalo | Total | team_h84_s8_m2 | Oct 24, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Kansas State vs. Arizona State | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 11:45:00 PT | — | archived pregame-input replay |
| Kansas State vs. Arizona State | Winner | forecast-only preseason stack | Oct 24, 12:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kansas State vs. Arizona State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 12:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kansas State vs. Arizona State | Total | team_h84_s8_m2 | Oct 24, 12:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Eastern Michigan vs. Ohio | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 12:00:00 PT | — | archived pregame-input replay |
| Eastern Michigan vs. Ohio | Winner | forecast-only preseason stack | Oct 24, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Eastern Michigan vs. Ohio | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Eastern Michigan vs. Ohio | Total | team_h84_s8_m2 | Oct 24, 12:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| UL Monroe vs. Troy | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 12:00:00 PT | — | archived pregame-input replay |
| UL Monroe vs. Troy | Winner | forecast-only preseason stack | Oct 24, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UL Monroe vs. Troy | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UL Monroe vs. Troy | Total | team_h84_s8_m2 | Oct 24, 12:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| San José State vs. Nevada | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 13:00:00 PT | — | archived pregame-input replay |
| San José State vs. Nevada | Winner | forecast-only preseason stack | Oct 24, 13:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| San José State vs. Nevada | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 13:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| San José State vs. Nevada | Total | team_h84_s8_m2 | Oct 24, 13:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Louisiana vs. Southern Miss | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 13:00:00 PT | — | archived pregame-input replay |
| Louisiana vs. Southern Miss | Winner | forecast-only preseason stack | Oct 24, 13:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisiana vs. Southern Miss | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 13:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Louisiana vs. Southern Miss | Total | team_h84_s8_m2 | Oct 24, 13:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Old Dominion vs. Louisiana Tech | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 13:00:00 PT | — | archived pregame-input replay |
| Old Dominion vs. Louisiana Tech | Winner | forecast-only preseason stack | Oct 24, 13:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Old Dominion vs. Louisiana Tech | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 13:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Old Dominion vs. Louisiana Tech | Total | team_h84_s8_m2 | Oct 24, 13:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Boise State vs. Washington State | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 14:00:00 PT | — | archived pregame-input replay |
| Boise State vs. Washington State | Winner | forecast-only preseason stack | Oct 24, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Boise State vs. Washington State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Boise State vs. Washington State | Total | team_h84_s8_m2 | Oct 24, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| San Diego State vs. Colorado State | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 14:30:00 PT | — | archived pregame-input replay |
| San Diego State vs. Colorado State | Winner | forecast-only preseason stack | Oct 24, 15:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| San Diego State vs. Colorado State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 15:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| San Diego State vs. Colorado State | Total | team_h84_s8_m2 | Oct 24, 15:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Colorado vs. Oklahoma State | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 15:00:00 PT | — | archived pregame-input replay |
| Colorado vs. Oklahoma State | Winner | forecast-only preseason stack | Oct 24, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Colorado vs. Oklahoma State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Colorado vs. Oklahoma State | Total | team_h84_s8_m2 | Oct 24, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Virginia Tech vs. Clemson | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 15:00:00 PT | — | archived pregame-input replay |
| Virginia Tech vs. Clemson | Winner | forecast-only preseason stack | Oct 24, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Virginia Tech vs. Clemson | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Virginia Tech vs. Clemson | Total | team_h84_s8_m2 | Oct 24, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia State vs. Arkansas State | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 15:00:00 PT | — | archived pregame-input replay |
| Georgia State vs. Arkansas State | Winner | forecast-only preseason stack | Oct 24, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia State vs. Arkansas State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia State vs. Arkansas State | Total | team_h84_s8_m2 | Oct 24, 15:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Vanderbilt vs. Kentucky | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 15:30:00 PT | — | archived pregame-input replay |
| Vanderbilt vs. Kentucky | Winner | forecast-only preseason stack | Oct 24, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Vanderbilt vs. Kentucky | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Vanderbilt vs. Kentucky | Total | team_h84_s8_m2 | Oct 24, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ole Miss vs. Texas | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 15:30:00 PT | — | archived pregame-input replay |
| Ole Miss vs. Texas | Winner | forecast-only preseason stack | Oct 24, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ole Miss vs. Texas | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ole Miss vs. Texas | Total | team_h84_s8_m2 | Oct 24, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Iowa State vs. Arizona | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 15:30:00 PT | — | archived pregame-input replay |
| Iowa State vs. Arizona | Winner | forecast-only preseason stack | Oct 24, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Iowa State vs. Arizona | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Iowa State vs. Arizona | Total | team_h84_s8_m2 | Oct 24, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Syracuse vs. North Carolina | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 15:30:00 PT | — | archived pregame-input replay |
| Syracuse vs. North Carolina | Winner | forecast-only preseason stack | Oct 24, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Syracuse vs. North Carolina | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Syracuse vs. North Carolina | Total | team_h84_s8_m2 | Oct 24, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| USC vs. Wisconsin | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 15:30:00 PT | — | archived pregame-input replay |
| USC vs. Wisconsin | Winner | forecast-only preseason stack | Oct 24, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| USC vs. Wisconsin | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| USC vs. Wisconsin | Total | team_h84_s8_m2 | Oct 24, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Utah State vs. Texas State | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 15:30:00 PT | — | archived pregame-input replay |
| Utah State vs. Texas State | Winner | forecast-only preseason stack | Oct 24, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| Utah State vs. Texas State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Utah State vs. Texas State | Total | team_h84_s8_m2 | Oct 24, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UTSA vs. Tulane | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 16:00:00 PT | — | archived pregame-input replay |
| UTSA vs. Tulane | Winner | forecast-only preseason stack | Oct 24, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UTSA vs. Tulane | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UTSA vs. Tulane | Total | team_h84_s8_m2 | Oct 24, 16:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| North Dakota State vs. New Mexico | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 18:00:00 PT | — | archived pregame-input replay |
| North Dakota State vs. New Mexico | Winner | forecast-only preseason stack | Oct 24, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Dakota State vs. New Mexico | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Dakota State vs. New Mexico | Total | team_h84_s8_m2 | Oct 24, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Houston vs. Utah | Score forecast | V148 football ridge, local score distribution | Input Oct 24, 18:15:00 PT | — | archived pregame-input replay |
| Houston vs. Utah | Winner | forecast-only preseason stack | Oct 24, 19:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Houston vs. Utah | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 24, 19:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Houston vs. Utah | Total | team_h84_s8_m2 | Oct 24, 19:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |

| Middle Tennessee vs. Florida International | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 20, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Missouri State vs. Delaware | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 20, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| South Alabama vs. Marshall | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 20, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| New Mexico State vs. Sam Houston | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 21, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| James Madison vs. App State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 22, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Liberty vs. Kennesaw State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 22, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| East Carolina vs. Memphis | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 22, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Duke vs. Virginia | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 23, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Massachusetts vs. UConn | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 23, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Army vs. Tulsa | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 23, 16:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Air Force vs. Wyoming | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 23, 17:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| NC State vs. Stanford | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 23, 18:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| LSU vs. Auburn | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Texas Tech vs. Cincinnati | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| West Virginia vs. TCU | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| California vs. SMU | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Pittsburgh vs. Miami | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Indiana vs. Michigan | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Rutgers vs. Northwestern | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Rice vs. Florida Atlantic | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Western Michigan vs. Toledo | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Baylor vs. Kansas | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 09:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Akron vs. Kent State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 09:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Miami (OH) vs. Central Michigan | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 09:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Oregon vs. Illinois | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 11:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Texas A&amp;M vs. Alabama | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Oklahoma vs. Mississippi State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Tennessee vs. South Carolina | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| BYU vs. UCF | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Boston College vs. Georgia Tech | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Iowa vs. Minnesota | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Michigan State vs. UCLA | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| North Texas vs. Navy | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Hawai&#x27;i vs. Northern Illinois | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Sacramento State vs. Ball State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Bowling Green vs. Buffalo | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Kansas State vs. Arizona State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 11:45:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Eastern Michigan vs. Ohio | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 12:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UL Monroe vs. Troy | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 12:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| San José State vs. Nevada | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 13:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Louisiana vs. Southern Miss | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 13:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Old Dominion vs. Louisiana Tech | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 13:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Boise State vs. Washington State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 14:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| San Diego State vs. Colorado State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 14:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Colorado vs. Oklahoma State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Virginia Tech vs. Clemson | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Georgia State vs. Arkansas State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Vanderbilt vs. Kentucky | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Ole Miss vs. Texas | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Iowa State vs. Arizona | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Syracuse vs. North Carolina | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| USC vs. Wisconsin | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Utah State vs. Texas State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UTSA vs. Tulane | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| North Dakota State vs. New Mexico | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 18:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Houston vs. Utah | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 24, 18:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |

</details>

Selected model and Kalshi each choose a side on the same contract. The projected scores use the score source shown in the clock table. A missing pair remains in the fixture count.

[All weeks](README.md) · [Previous week](week-07.md) · [Next week](week-09.md)

</details>
