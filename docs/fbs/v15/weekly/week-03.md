# Week 3 · Regular season

[Open the live cutoff dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Top five with features and decision rules](horizon-top-five.csv) · [Every contract, issue and coverage gap](horizon-fixtures.csv)

| Forecast cutoff | Market | Season-selected policy | Correct / graded | Accuracy | Matched Kalshi | Missing finals | More correct for 70% |
|---|---|---|---:|---:|---:|---:|---:|
| T−5 days | Winner | interactions ExtraTrees from 2020 · 25% football blend | 39/45 | 86.67% | 38/45 | 30 | 0 |
| T−5 days | Spread | book and form ridge from 2020 · 51.5% confidence gate | 17/28 | 60.71% | 14/28 | 47 | 3 |
| T−5 days | Total | book and form ridge from 2020 · score means | 28/44 | 63.64% | 24/44 | 31 | 3 |
| T−1 day | Winner | Joint score law with current and earlier prices | 39/46 | 84.78% | 38/46 | 29 | 0 |
| T−1 day | Spread | Earlier-week native-price gradient boosting · 50% residual correction | 7/28 | 25.00% | 7/28 | 47 | 13 |
| T−1 day | Total | book and form ExtraTrees from 2020 · reverse local curve | 17/46 | 36.96% | 21/46 | 29 | 16 |
| T−1 hour | Winner | football ExtraTrees from 2020 · 55% confidence gate | 39/46 | 84.78% | 38/46 | 29 | 0 |
| T−1 hour | Spread | interactions ExtraTrees from 2020 · global settlement probability | 13/28 | 46.43% | 12/28 | 47 | 7 |
| T−1 hour | Total | book and form ridge from 2020 · 51.5% confidence gate | 24/46 | 52.17% | 23/46 | 29 | 9 |
| Just before T−15 | Winner | forecast-only preseason stack | 60/69 | 86.96% | 60/69 | 6 | 0 |
| Just before T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 42/75 | 56.00% | 40/75 | 0 | 11 |
| Just before T−15 | Total | team_h84_s8_m2 | 36/75 | 48.00% | 36/75 | 0 | 17 |
| Exact T−15 | Winner | forecast-only preseason stack | 49/58 | 84.48% | 49/58 | 17 | 0 |
| Exact T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 28/53 | 52.83% | 25/53 | 22 | 10 |
| Exact T−15 | Total | earlier_season/pooled_opponents/ridge_2016 | 24/42 | 57.14% | 21/42 | 33 | 6 |

Season-selected rules stay fixed across weeks. The top-five file also ranks the policies on each week’s own contracts. Each total uses graded 2026 games and a matched Kalshi reference. Historical model choices are retrospective.

<details><summary>Earlier T−15 release and fixture evidence</summary>

[All weeks](README.md) · [Previous week](week-02.md) · [Next week](week-04.md)

2026-09-17 through 2026-09-19 Pacific · 75 fixtures · 75 finals · NCAA schedule.

| Market, same saved model | Latest at or before T−15 | Matched Kalshi | Exact T−15 | Matched Kalshi |
|---|---:|---:|---:|---:|
| Winner · Preseason winner stack | 61/70 | 61/70 | 49/58 | 49/58 |
| Spread · Confidence-gated joint margin | 43/75 | 40/75 | 27/53 | 25/53 |
| Total · Team scoring residual | 36/75 | 36/75 | 20/42 | 21/42 |


## Registered top five

<details><summary>Latest at or before T−15</summary>

| Market | Rank | Model and policy | Correct / graded | Accuracy | Matched Kalshi |
|---|---:|---|---:|---:|---:|
| Winner | 1 | Confidence-gated joint margin model · <code>conf_0600_curve__joint_margin_bc97fb324779</code> | 64/70 | 91.4% | 61/70 |
| Winner | 1 | Confidence-gated joint margin model · <code>conf_0650_curve__joint_margin_bc97fb324779</code> | 64/70 | 91.4% | 61/70 |
| Winner | 1 | Football ridge model · <code>ridge2016/drop_conference/192</code> | 64/70 | 91.4% | 61/70 |
| Winner | 1 | Football ridge model · <code>ridge2020/drop_favorite/192</code> | 64/70 | 91.4% | 61/70 |
| Winner | 5 | Archived football probability · <code>chronological / fixed family majority</code> | 63/70 | 90.0% | 61/70 |
| Spread | 1 | Confidence-gated joint margin model · <code>conf_0515_frozen_stack__joint_margin_bc97fb324779</code> | 53/75 | 70.7% | 40/75 |
| Spread | 2 | Joint margin model · <code>joint_margin_bc97fb324779</code> | 51/75 | 68.0% | 40/75 |
| Spread | 2 | Joint margin model · <code>joint_margin_bc97fb324779</code> | 51/75 | 68.0% | 40/75 |
| Spread | 2 | Confidence-gated football ridge model · <code>conf_0515_frozen_stack__v153_qual_ridge_margin_2020_controls_graph</code> | 51/75 | 68.0% | 40/75 |
| Spread | 2 | Confidence-gated joint margin model · <code>conf_0525_curve__joint_margin_bc97fb324779</code> | 51/75 | 68.0% | 40/75 |
| Total | 1 | Football tree ensemble · <code>trees2020/drop_sportsbook/192</code> | 45/75 | 60.0% | 36/75 |
| Total | 1 | Football tree ensemble · <code>trees2020/score_only/64</code> | 45/75 | 60.0% | 36/75 |
| Total | 1 | Archived football probability · <code>disagreement</code> | 45/75 | 60.0% | 36/75 |
| Total | 1 | Archived football probability · <code>bowl4_defense_only</code> | 45/75 | 60.0% | 36/75 |
| Total | 5 | Football tree ensemble · <code>trees2020/drop_disagreement/64</code> | 44/75 | 58.7% | 36/75 |

</details>

<details><summary>Verified exact T−15</summary>

| Market | Rank | Model and policy | Correct / graded | Accuracy | Matched Kalshi |
|---|---:|---|---:|---:|---:|
| Winner | 1 | Confidence-gated joint margin model · <code>conf_0600_curve__joint_margin_bc97fb324779</code> | 52/58 | 89.7% | 49/58 |
| Winner | 1 | Confidence-gated joint margin model · <code>conf_0650_curve__joint_margin_bc97fb324779</code> | 52/58 | 89.7% | 49/58 |
| Winner | 1 | Football ridge model · <code>ridge2016/drop_conference/192</code> | 52/58 | 89.7% | 49/58 |
| Winner | 1 | Football ridge model · <code>ridge2020/drop_favorite/192</code> | 52/58 | 89.7% | 49/58 |
| Winner | 5 | Archived football probability · <code>chronological / fixed family majority</code> | 51/58 | 87.9% | 49/58 |
| Spread | 1 | Confidence-gated joint margin model · <code>conf_0515_frozen_stack__joint_margin_bc97fb324779</code> | 35/53 | 66.0% | 25/53 |
| Spread | 1 | Confidence-gated football ridge model · <code>conf_0515_frozen_stack__v153_qual_ridge_margin_2020_controls_graph</code> | 35/53 | 66.0% | 25/53 |
| Spread | 3 | Confidence-gated football ridge model · <code>conf_0515_frozen_stack__v153_qual_mask_joint148_football_ridge_since_2020_mask_form</code> | 34/53 | 64.2% | 25/53 |
| Spread | 3 | Confidence-gated football ridge model · <code>conf_0515_frozen_stack__v153_qual_mask_joint148_football_ridge_since_2020_mask_graph</code> | 34/53 | 64.2% | 25/53 |
| Spread | 3 | Confidence-gated football ridge model · <code>conf_0515_frozen_stack__v153_qual_ridge_margin_2020_controls_graph_common_opponents</code> | 34/53 | 64.2% | 25/53 |
| Total | 1 | Archived football probability · <code>disagreement</code> | 28/42 | 66.7% | 21/42 |
| Total | 2 | Team points adjustment · <code>points_s2_clip14_center1_m2</code> | 27/42 | 64.3% | 21/42 |
| Total | 2 | Team points adjustment · <code>points_s8_clip14_center1_m2</code> | 27/42 | 64.3% | 21/42 |
| Total | 2 | Archived football probability · <code>adjacent_increment</code> | 27/42 | 64.3% | 21/42 |
| Total | 5 | Team points adjustment · <code>points_s24_clip14_center1_m2</code> | 26/42 | 61.9% | 21/42 |

</details>

Each entry represents a distinct full-season set of signed calls. The dashboard gives input features, policy rules, registration aliases and the number tied at fifth. Scores use held 2026 outcomes. [Live FBS dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Whole-season top five](top-five.csv)

## All games

| Game and kickoff | Final score or status | Reviewed spread-model points and earlier forecast | Winner pick | Signed spread pick | Total pick |
|---|---|---|---|---|---|
| Syracuse vs. Pittsburgh · Sep 17, 16:30:00 PT | 13–27 (away–home) | Syracuse 21.1 · Pittsburgh 31.6 · <details><summary>Earlier score forecast</summary>Syracuse 24.8 · Pittsburgh 36.3 · Pittsburgh 77.3% · Earlier score model · V148 football ridge, local score distribution</details> | Pittsburgh · correct | Syracuse +10.5 · wrong | Under 51.5 · correct |
| Miami vs. Wake Forest · Sep 18, 16:30:00 PT | 33–20 (away–home) | Miami 37.4 · Wake Forest 18.1 · <details><summary>Earlier score forecast</summary>Miami 32.0 · Wake Forest 19.3 · Miami 81.4% · Earlier score model · V148 football ridge, local score distribution</details> | Miami · correct | Wake Forest +20.5 · correct | Over 55.5 · wrong |
| Houston vs. Texas Tech · Sep 18, 17:00:00 PT | 26–28 (away–home) | Houston 22.8 · Texas Tech 30.9 · <details><summary>Earlier score forecast</summary>Houston 17.1 · Texas Tech 34.5 · Texas Tech 85.7% · Earlier score model · V148 football ridge, local score distribution</details> | Texas Tech · correct | Texas Tech -7.5 · wrong | Over 52.5 · correct |
| Portland State vs. Oregon · Sep 18, 19:30:00 PT | 0–84 (away–home) | Portland State 8.2 · Oregon 68.2 · <details><summary>Earlier score forecast</summary>Portland State 7.9 · Oregon 55.2 · Oregon 99.7% · Earlier score model · V148 football ridge, local score distribution</details> | Pair unavailable | Oregon -58.5 · correct | Over 72.5 · correct |
| Coastal Carolina vs. Delaware · Sep 19, 08:30:00 PT | 14–22 (away–home) | Coastal Carolina 25.4 · Delaware 30.8 · <details><summary>Earlier score forecast</summary>Coastal Carolina 24.0 · Delaware 33.2 · Delaware 64.9% · Earlier score model · V148 football ridge, local score distribution</details> | Delaware · correct | Coastal Carolina +5.5 · wrong | Over 56.5 · wrong |
| Georgia vs. Arkansas · Sep 19, 09:00:00 PT | 45–17 (away–home) | Georgia 28.1 · Arkansas 29.1 · <details><summary>Earlier score forecast</summary>Georgia 33.0 · Arkansas 21.7 · Georgia 83.2% · Earlier score model · V148 football ridge, local score distribution</details> | Georgia · correct | Arkansas +24.5 · wrong | Under 54.5 · wrong |
| Tulane vs. Kansas State · Sep 19, 09:00:00 PT | 20–31 (away–home) | Tulane 15.3 · Kansas State 36.4 · <details><summary>Earlier score forecast</summary>Tulane 20.4 · Kansas State 32.4 · Kansas State 74.5% · Earlier score model · V148 football ridge, local score distribution</details> | Kansas State · correct | Kansas State -20.5 · wrong | Under 50.5 · wrong |
| Bowling Green vs. Iowa State · Sep 19, 09:00:00 PT | 7–55 (away–home) | Bowling Green 10.5 · Iowa State 35.0 · <details><summary>Earlier score forecast</summary>Bowling Green 13.9 · Iowa State 32.4 · Iowa State 89.1% · Earlier score model · V148 football ridge, local score distribution</details> | Iowa State · correct | Iowa State -23.5 · correct | Under 42.5 · wrong |
| Arizona State vs. Kansas · Sep 19, 09:00:00 PT | 24–17 (away–home) | Arizona State 27.2 · Kansas 29.2 · <details><summary>Earlier score forecast</summary>Arizona State 28.2 · Kansas 26.1 · Arizona State 59.9% · Earlier score model · V148 football ridge, local score distribution</details> | Arizona State · correct | Kansas +5.5 · wrong | Over 51.5 · wrong |
| Mercer vs. Georgia Tech · Sep 19, 09:00:00 PT | 11–44 (away–home) | Mercer 10.8 · Georgia Tech 52.2 · <details><summary>Earlier score forecast</summary>Mercer 11.6 · Georgia Tech 44.0 · Georgia Tech 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Georgia Tech · correct | Georgia Tech -38.5 · wrong | Under 58.5 · correct |
| North Carolina vs. Clemson · Sep 19, 09:00:00 PT | 20–28 (away–home) | North Carolina 21.2 · Clemson 25.2 · <details><summary>Earlier score forecast</summary>North Carolina 19.8 · Clemson 28.8 · Clemson 71.4% · Earlier score model · V148 football ridge, local score distribution</details> | Clemson · correct | Clemson -2.5 · correct | Under 45.5 · wrong |
| Akron vs. Minnesota · Sep 19, 09:00:00 PT | 7–41 (away–home) | Akron 14.0 · Minnesota 36.9 · <details><summary>Earlier score forecast</summary>Akron 16.4 · Minnesota 36.2 · Minnesota 90.4% · Earlier score model · V148 football ridge, local score distribution</details> | Minnesota · correct | Akron +23.5 · wrong | Over 48.5 · wrong |
| Kent State vs. Ohio State · Sep 19, 09:00:00 PT | 3–59 (away–home) | Kent State 3.1 · Ohio State 56.9 · <details><summary>Earlier score forecast</summary>Kent State 3.7 · Ohio State 50.7 · Ohio State 99.7% · Earlier score model · V148 football ridge, local score distribution</details> | Pair unavailable | Ohio State -52.5 · correct | Over 58.5 · correct |
| Buffalo vs. Penn State · Sep 19, 09:00:00 PT | 13–55 (away–home) | Buffalo 4.9 · Penn State 45.5 · <details><summary>Earlier score forecast</summary>Buffalo 11.3 · Penn State 38.3 · Penn State 97.2% · Earlier score model · V148 football ridge, local score distribution</details> | Pair unavailable | Penn State -39.5 · correct | Under 48.5 · wrong |
| North Texas vs. Texas State · Sep 19, 09:00:00 PT | 35–49 (away–home) | North Texas 28.8 · Texas State 32.4 · <details><summary>Earlier score forecast</summary>North Texas 33.9 · Texas State 32.3 · North Texas 54.7% · Earlier score model · V148 football ridge, local score distribution</details> | Texas State · correct | Texas State -2.5 · correct | Over 62.5 · correct |
| Eastern Michigan vs. Wisconsin · Sep 19, 09:30:00 PT | 10–54 (away–home) | Eastern Michigan 10.8 · Wisconsin 35.6 · <details><summary>Earlier score forecast</summary>Eastern Michigan 18.5 · Wisconsin 27.8 · Wisconsin 72.0% · Earlier score model · V148 football ridge, local score distribution</details> | Wisconsin · correct | Wisconsin -23.5 · correct | Under 45.5 · wrong |
| NC State vs. Vanderbilt · Sep 19, 09:45:00 PT | 31–35 (away–home) | NC State 24.5 · Vanderbilt 28.1 · <details><summary>Earlier score forecast</summary>NC State 20.6 · Vanderbilt 33.1 · Vanderbilt 79.5% · Earlier score model · V148 football ridge, local score distribution</details> | Vanderbilt · correct | NC State +3.5 · wrong | Over 50.5 · correct |
| Wyoming vs. Central Michigan · Sep 19, 10:00:00 PT | 10–24 (away–home) | Wyoming 21.1 · Central Michigan 21.0 · <details><summary>Earlier score forecast</summary>Wyoming 21.0 · Central Michigan 23.6 · Central Michigan 64.3% · Earlier score model · V148 football ridge, local score distribution</details> | Central Michigan · correct | Central Michigan +1.5 · correct | Under 40.5 · correct |
| Maine vs. Boston College · Sep 19, 11:00:00 PT | 16–22 (away–home) | Maine 9.7 · Boston College 48.1 · <details><summary>Earlier score forecast</summary>Maine 10.5 · Boston College 44.7 · Boston College 98.4% · Earlier score model · V148 football ridge, local score distribution</details> | Boston College · correct | Maine +39.5 · correct | Under 54.5 · correct |
| Southern Illinois vs. Illinois · Sep 19, 11:00:00 PT | 10–48 (away–home) | Southern Illinois 11.6 · Illinois 50.4 · <details><summary>Earlier score forecast</summary>Southern Illinois 12.3 · Illinois 43.3 · Illinois 98.4% · Earlier score model · V148 football ridge, local score distribution</details> | Illinois · correct | Southern Illinois +35.5 · wrong | Over 55.5 · correct |
| Temple vs. Toledo · Sep 19, 12:00:00 PT | 48–49 (away–home) | Temple 22.1 · Toledo 28.7 · <details><summary>Earlier score forecast</summary>Temple 18.5 · Toledo 33.5 · Toledo 84.2% · Earlier score model · V148 football ridge, local score distribution</details> | Toledo · correct | Temple +5.5 · correct | Over 49.5 · correct |
| Florida State vs. Alabama · Sep 19, 12:30:00 PT | 36–50 (away–home) | Florida State 16.2 · Alabama 35.1 · <details><summary>Earlier score forecast</summary>Florida State 17.6 · Alabama 33.8 · Alabama 84.8% · Earlier score model · V148 football ridge, local score distribution</details> | Alabama · correct | Alabama -17.5 · wrong | Under 50.5 · wrong |
| Kentucky vs. Texas A&amp;M · Sep 19, 12:30:00 PT | 31–21 (away–home) | Kentucky 17.4 · Texas A&amp;M 33.8 · <details><summary>Earlier score forecast</summary>Kentucky 17.3 · Texas A&amp;M 33.2 · Texas A&amp;M 82.9% · Earlier score model · V148 football ridge, local score distribution</details> | Texas A&amp;M · wrong | Texas A&amp;M -15.5 · wrong | Over 48.5 · correct |
| Miami (OH) vs. Cincinnati · Sep 19, 12:30:00 PT | 31–35 (away–home) | Miami (OH) 18.7 · Cincinnati 33.1 · <details><summary>Earlier score forecast</summary>Miami (OH) 21.3 · Cincinnati 29.4 · Cincinnati 72.0% · Earlier score model · V148 football ridge, local score distribution</details> | Cincinnati · correct | Miami (OH) +14.5 · correct | Over 49.5 · correct |
| Utah State vs. Utah · Sep 19, 12:30:00 PT | 0–33 (away–home) | Utah State 13.9 · Utah 41.4 · <details><summary>Earlier score forecast</summary>Utah State 17.3 · Utah 44.7 · Utah 97.5% · Earlier score model · V148 football ridge, local score distribution</details> | Utah · correct | Utah -26.5 · correct | Under 55.5 · correct |
| SMU vs. Louisville · Sep 19, 12:30:00 PT | 31–41 (away–home) | SMU 27.4 · Louisville 30.4 · <details><summary>Earlier score forecast</summary>SMU 24.9 · Louisville 32.2 · Louisville 60.6% · Earlier score model · V148 football ridge, local score distribution</details> | Louisville · correct | Louisville -2.5 · correct | Over 57.5 · correct |
| Wagner vs. California · Sep 19, 12:30:00 PT | 7–49 (away–home) | Wagner 5.3 · California 65.2 · <details><summary>Earlier score forecast</summary>Wagner 11.6 · California 46.1 · California 98.8% · Earlier score model · V148 football ridge, local score distribution</details> | California · correct | California -38.5 · correct | Over 64.5 · wrong |
| UTEP vs. Michigan · Sep 19, 12:30:00 PT | 17–52 (away–home) | UTEP 7.3 · Michigan 42.8 · <details><summary>Earlier score forecast</summary>UTEP 11.4 · Michigan 35.8 · Michigan 95.0% · Earlier score model · V148 football ridge, local score distribution</details> | Michigan · correct | Michigan -33.5 · correct | Under 48.5 · wrong |
| USC vs. Rutgers · Sep 19, 12:30:00 PT | 42–35 (away–home) | USC 38.2 · Rutgers 17.6 · <details><summary>Earlier score forecast</summary>USC 33.8 · Rutgers 21.8 · USC 83.2% · Earlier score model · V148 football ridge, local score distribution</details> | USC · correct | Rutgers +21.5 · correct | Over 58.5 · correct |
| Duquesne vs. Washington State · Sep 19, 12:30:00 PT | 7–48 (away–home) | Duquesne 8.2 · Washington State 47.6 · <details><summary>Earlier score forecast</summary>Duquesne 3.4 · Washington State 47.5 · Washington State 99.7% · Earlier score model · V148 football ridge, local score distribution</details> | Washington State · correct | Washington State -38.5 · correct | Under 51.5 · wrong |
| Stonehill vs. Massachusetts · Sep 19, 12:30:00 PT | 14–36 (away–home) | Stonehill 11.8 · Massachusetts 44.4 · <details><summary>Earlier score forecast</summary>Stonehill 23.2 · Massachusetts 33.0 · Massachusetts 69.6% · Earlier score model · V148 football ridge, local score distribution</details> | Massachusetts · correct | Stonehill +41.5 · correct | Over 48.5 · correct |
| Stanford vs. Duke · Sep 19, 13:00:00 PT | 7–35 (away–home) | Stanford 21.1 · Duke 31.7 · <details><summary>Earlier score forecast</summary>Stanford 16.1 · Duke 36.1 · Duke 92.9% · Earlier score model · V148 football ridge, local score distribution</details> | Duke · correct | Duke -9.5 · correct | Over 50.5 · wrong |
| Western Kentucky vs. Indiana · Sep 19, 13:00:00 PT | 0–38 (away–home) | Western Kentucky 7.3 · Indiana 52.2 · <details><summary>Earlier score forecast</summary>Western Kentucky 13.6 · Indiana 43.9 · Indiana 98.4% · Earlier score model · V148 football ridge, local score distribution</details> | Indiana · correct | Indiana -44.5 · wrong | Over 59.5 · wrong |
| Northern Iowa vs. Iowa · Sep 19, 13:00:00 PT | 0–55 (away–home) | Northern Iowa 7.4 · Iowa 47.9 · <details><summary>Earlier score forecast</summary>Northern Iowa 3.5 · Iowa 48.0 · Iowa 99.7% · Earlier score model · V148 football ridge, local score distribution</details> | Iowa · correct | Northern Iowa +38.5 · wrong | Under 48.5 · wrong |
| Ball State vs. Liberty · Sep 19, 13:00:00 PT | 15–51 (away–home) | Ball State 18.1 · Liberty 33.0 · <details><summary>Earlier score forecast</summary>Ball State 15.7 · Liberty 35.2 · Liberty 92.2% · Earlier score model · V148 football ridge, local score distribution</details> | Liberty · correct | Liberty -14.5 · correct | Under 55.5 · wrong |
| Louisiana Tech vs. Baylor · Sep 19, 13:00:00 PT | 19–36 (away–home) | Louisiana Tech 16.2 · Baylor 35.9 · <details><summary>Earlier score forecast</summary>Louisiana Tech 28.7 · Baylor 28.6 · Louisiana Tech 56.2% · Earlier score model · V148 football ridge, local score distribution</details> | Baylor · correct | Louisiana Tech +20.5 · correct | Under 65.5 · correct |
| Mississippi State vs. South Carolina · Sep 19, 13:15:00 PT | 41–34 (away–home) | Mississippi State 26.9 · South Carolina 31.8 · <details><summary>Earlier score forecast</summary>Mississippi State 23.1 · South Carolina 33.1 · South Carolina 70.2% · Earlier score model · V148 football ridge, local score distribution</details> | South Carolina · wrong | South Carolina -3.5 · wrong | Over 58.5 · correct |
| SE Louisiana vs. UL Monroe · Sep 19, 13:30:00 PT | 38–35 (away–home) | SE Louisiana 15.0 · UL Monroe 38.8 · <details><summary>Earlier score forecast</summary>SE Louisiana 19.6 · UL Monroe 35.1 · UL Monroe 87.3% · Earlier score model · V148 football ridge, local score distribution</details> | UL Monroe · wrong | UL Monroe -9.5 · wrong | Under 48.5 · wrong |
| East Carolina vs. Old Dominion · Sep 19, 15:00:00 PT | 20–17 (away–home) | East Carolina 24.1 · Old Dominion 26.9 · <details><summary>Earlier score forecast</summary>East Carolina 21.7 · Old Dominion 28.5 · Old Dominion 67.7% · Earlier score model · V148 football ridge, local score distribution</details> | Old Dominion · wrong | Old Dominion -2.5 · wrong | Over 48.5 · wrong |
| Florida International vs. Florida Atlantic · Sep 19, 15:00:00 PT | 10–16 (away–home) | Florida International 27.8 · Florida Atlantic 34.6 · <details><summary>Earlier score forecast</summary>Florida International 30.0 · Florida Atlantic 29.1 · Florida International 55.0% · Earlier score model · V148 football ridge, local score distribution</details> | Florida Atlantic · correct | Florida Atlantic -4.5 · correct | Over 62.5 · wrong |
| Charlotte vs. App State · Sep 19, 15:00:00 PT | 21–26 (away–home) | Charlotte 17.6 · App State 35.9 · <details><summary>Earlier score forecast</summary>Charlotte 19.8 · App State 38.3 · App State 89.8% · Earlier score model · V148 football ridge, local score distribution</details> | App State · correct | App State -16.5 · wrong | Over 52.5 · wrong |
| Marshall vs. Missouri State · Sep 19, 15:30:00 PT | 30–24 (away–home) | Marshall 28.7 · Missouri State 24.9 · <details><summary>Earlier score forecast</summary>Marshall 26.4 · Missouri State 25.1 · Marshall 59.9% · Earlier score model · V148 football ridge, local score distribution</details> | Marshall · correct | Marshall -3.5 · correct | Under 54.5 · correct |
| Florida vs. Auburn · Sep 19, 16:00:00 PT | 44–39 (away–home) | Florida 27.7 · Auburn 24.7 · <details><summary>Earlier score forecast</summary>Florida 24.5 · Auburn 25.1 · Auburn 50.9% · Earlier score model · V148 football ridge, local score distribution</details> | Florida · correct | Florida -2.5 · correct | Under 53.5 · wrong |
| Troy vs. Missouri · Sep 19, 16:00:00 PT | 17–27 (away–home) | Troy 11.8 · Missouri 39.1 · <details><summary>Earlier score forecast</summary>Troy 16.5 · Missouri 33.1 · Missouri 85.7% · Earlier score model · V148 football ridge, local score distribution</details> | Missouri · correct | Troy +27.5 · correct | Over 49.5 · wrong |
| Georgia State vs. UCF · Sep 19, 16:00:00 PT | 30–44 (away–home) | Georgia State 17.0 · UCF 34.4 · <details><summary>Earlier score forecast</summary>Georgia State 20.6 · UCF 39.1 · UCF 91.3% · Earlier score model · V148 football ridge, local score distribution</details> | UCF · correct | Georgia State +17.5 · correct | Under 50.5 · wrong |
| Murray State vs. Oklahoma State · Sep 19, 16:00:00 PT | 0–59 (away–home) | Murray State 8.4 · Oklahoma State 65.9 · <details><summary>Earlier score forecast</summary>Murray State 13.7 · Oklahoma State 37.9 · Oklahoma State 94.7% · Earlier score model · V148 football ridge, local score distribution</details> | Pair unavailable | Oklahoma State -54.5 · correct | Under 70.5 · correct |
| UConn vs. Southern Miss · Sep 19, 16:00:00 PT | 48–20 (away–home) | UConn 28.8 · Southern Miss 25.5 · <details><summary>Earlier score forecast</summary>UConn 30.4 · Southern Miss 27.8 · UConn 56.2% · Earlier score model · V148 football ridge, local score distribution</details> | UConn · correct | Southern Miss +3.5 · wrong | Under 54.5 · wrong |
| UT Martin vs. Memphis · Sep 19, 16:00:00 PT | 21–45 (away–home) | UT Martin 14.4 · Memphis 49.3 · <details><summary>Earlier score forecast</summary>UT Martin 8.3 · Memphis 49.8 · Memphis 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Memphis · correct | Memphis -33.5 · wrong | Under 58.5 · wrong |
| Western Michigan vs. Rice · Sep 19, 16:00:00 PT | 28–21 (away–home) | Western Michigan 26.7 · Rice 18.3 · <details><summary>Earlier score forecast</summary>Western Michigan 25.3 · Rice 19.9 · Western Michigan 56.8% · Earlier score model · V148 football ridge, local score distribution</details> | Western Michigan · correct | Rice +9.5 · correct | Under 47.5 · wrong |
| Delaware State vs. South Florida · Sep 19, 16:00:00 PT | 17–59 (away–home) | Delaware State 14.9 · South Florida 53.7 · <details><summary>Earlier score forecast</summary>Delaware State 9.9 · South Florida 46.9 · South Florida 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Pair unavailable | South Florida -37.5 · correct | Under 60.5 · wrong |
| Nevada vs. Middle Tennessee · Sep 19, 16:00:00 PT | 20–27 (away–home) | Nevada 27.4 · Middle Tennessee 24.2 · <details><summary>Earlier score forecast</summary>Nevada 25.9 · Middle Tennessee 27.0 · Nevada 56.2% · Earlier score model · V148 football ridge, local score distribution</details> | Nevada · wrong | Middle Tennessee +3.5 · correct | Under 50.5 · correct |
| Ohio vs. South Alabama · Sep 19, 16:00:00 PT | 36–41 (away–home) | Ohio 21.0 · South Alabama 28.3 · <details><summary>Earlier score forecast</summary>Ohio 25.6 · South Alabama 28.1 · Ohio 50.6% · Earlier score model · V148 football ridge, local score distribution</details> | South Alabama · correct | South Alabama -6.5 · wrong | Over 51.5 · correct |
| Georgia Southern vs. Jacksonville State · Sep 19, 16:00:00 PT | 27–31 (away–home) | Georgia Southern 24.5 · Jacksonville State 28.3 · <details><summary>Earlier score forecast</summary>Georgia Southern 22.2 · Jacksonville State 32.0 · Jacksonville State 70.5% · Earlier score model · V148 football ridge, local score distribution</details> | Jacksonville State · correct | Jacksonville State -3.5 · correct | Under 51.5 · wrong |
| Nicholls vs. Sam Houston · Sep 19, 16:00:00 PT | 0–59 (away–home) | Nicholls 15.5 · Sam Houston 37.5 · <details><summary>Earlier score forecast</summary>Nicholls 14.0 · Sam Houston 43.6 · Sam Houston 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Sam Houston · correct | Sam Houston -18.5 · correct | Under 50.5 · wrong |
| North Dakota vs. Nebraska · Sep 19, 16:15:00 PT | 7–34 (away–home) | North Dakota 14.3 · Nebraska 44.2 · <details><summary>Earlier score forecast</summary>North Dakota 16.7 · Nebraska 39.8 · Nebraska 93.5% · Earlier score model · V148 football ridge, local score distribution</details> | Nebraska · correct | Nebraska -27.5 · wrong | Over 56.5 · wrong |
| Eastern Washington vs. Washington · Sep 19, 16:15:00 PT | 16–48 (away–home) | Eastern Washington 9.5 · Washington 54.8 · <details><summary>Earlier score forecast</summary>Eastern Washington 8.5 · Washington 46.3 · Washington 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Washington · correct | Washington -41.5 · wrong | Under 58.5 · wrong |
| LSU vs. Ole Miss · Sep 19, 16:30:00 PT | 24–32 (away–home) | LSU 29.9 · Ole Miss 27.4 · <details><summary>Earlier score forecast</summary>LSU 24.8 · Ole Miss 34.1 · Ole Miss 64.9% · Earlier score model · V148 football ridge, local score distribution</details> | LSU · wrong | Ole Miss +2.5 · correct | Over 58.5 · wrong |
| New Mexico vs. Oklahoma · Sep 19, 16:30:00 PT | 6–14 (away–home) | New Mexico 12.4 · Oklahoma 34.8 · <details><summary>Earlier score forecast</summary>New Mexico 17.1 · Oklahoma 33.4 · Oklahoma 83.2% · Earlier score model · V148 football ridge, local score distribution</details> | Oklahoma · correct | Oklahoma -21.5 · wrong | Under 44.5 · correct |
| BYU vs. Colorado State · Sep 19, 16:30:00 PT | 41–23 (away–home) | BYU 34.9 · Colorado State 17.8 · <details><summary>Earlier score forecast</summary>BYU 34.1 · Colorado State 18.0 · BYU 85.1% · Earlier score model · V148 football ridge, local score distribution</details> | BYU · correct | Colorado State +17.5 · wrong | Over 54.5 · correct |
| Colorado vs. Northwestern · Sep 19, 16:30:00 PT | 7–41 (away–home) | Colorado 23.0 · Northwestern 26.4 · <details><summary>Earlier score forecast</summary>Colorado 20.1 · Northwestern 27.7 · Northwestern 71.4% · Earlier score model · V148 football ridge, local score distribution</details> | Northwestern · correct | Colorado +3.5 · wrong | Over 47.5 · correct |
| West Virginia vs. Virginia · Sep 19, 16:30:00 PT | 38–27 (away–home) | West Virginia 26.3 · Virginia 28.1 · <details><summary>Earlier score forecast</summary>West Virginia 19.6 · Virginia 28.1 · Virginia 70.5% · Earlier score model · V148 football ridge, local score distribution</details> | Virginia · wrong | West Virginia +10.5 · correct | Under 51.5 · wrong |
| Virginia Tech vs. Maryland · Sep 19, 16:30:00 PT | 35–26 (away–home) | Virginia Tech 28.4 · Maryland 25.5 · <details><summary>Earlier score forecast</summary>Virginia Tech 26.3 · Maryland 30.1 · Maryland 57.5% · Earlier score model · V148 football ridge, local score distribution</details> | Maryland · wrong | Virginia Tech -2.5 · correct | Over 52.5 · correct |
| Michigan State vs. Notre Dame · Sep 19, 16:30:00 PT | 10–27 (away–home) | Michigan State 11.7 · Notre Dame 40.7 · <details><summary>Earlier score forecast</summary>Michigan State 14.6 · Notre Dame 42.8 · Notre Dame 98.4% · Earlier score model · V148 football ridge, local score distribution</details> | Notre Dame · correct | Michigan State +29.5 · correct | Under 51.5 · correct |
| Kennesaw State vs. Tennessee · Sep 19, 16:45:00 PT | 9–42 (away–home) | Kennesaw State 11.9 · Tennessee 48.8 · <details><summary>Earlier score forecast</summary>Kennesaw State 19.3 · Tennessee 40.2 · Tennessee 93.5% · Earlier score model · V148 football ridge, local score distribution</details> | Tennessee · correct | Tennessee -35.5 · wrong | Under 60.5 · correct |
| UTSA vs. Texas · Sep 19, 17:00:00 PT | 6–30 (away–home) | UTSA 13.0 · Texas 44.9 · <details><summary>Earlier score forecast</summary>UTSA 21.5 · Texas 38.1 · Texas 88.5% · Earlier score model · V148 football ridge, local score distribution</details> | Texas · correct | Texas -29.5 · wrong | Over 58.5 · wrong |
| Arkansas State vs. TCU · Sep 19, 17:00:00 PT | 7–31 (away–home) | Arkansas State 18.4 · TCU 38.1 · <details><summary>Earlier score forecast</summary>Arkansas State 20.1 · TCU 34.5 · TCU 87.0% · Earlier score model · V148 football ridge, local score distribution</details> | TCU · correct | TCU -17.5 · correct | Over 55.5 · wrong |
| East Texas A&amp;M vs. Tulsa · Sep 19, 17:00:00 PT | 0–42 (away–home) | East Texas A&amp;M 8.7 · Tulsa 53.0 · <details><summary>Earlier score forecast</summary>East Texas A&amp;M 15.0 · Tulsa 40.7 · Tulsa 96.0% · Earlier score model · V148 football ridge, local score distribution</details> | Tulsa · correct | East Texas A&amp;M +42.5 · correct | Under 56.5 · correct |
| UAB vs. Louisiana · Sep 19, 17:00:00 PT | 14–21 (away–home) | UAB 24.1 · Louisiana 32.1 · <details><summary>Earlier score forecast</summary>UAB 22.4 · Louisiana 35.4 · Louisiana 82.0% · Earlier score model · V148 football ridge, local score distribution</details> | Louisiana · correct | Louisiana -6.5 · correct | Under 55.5 · correct |
| South Dakota vs. Boise State · Sep 19, 19:00:00 PT | 24–38 (away–home) | South Dakota 17.7 · Boise State 49.0 · <details><summary>Earlier score forecast</summary>South Dakota 10.6 · Boise State 47.6 · Boise State 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Boise State · correct | Boise State -27.5 · wrong | Over 60.5 · correct |
| James Madison vs. San Diego State · Sep 19, 19:00:00 PT | 26–13 (away–home) | James Madison 22.6 · San Diego State 26.0 · <details><summary>Earlier score forecast</summary>James Madison 26.3 · San Diego State 24.3 · James Madison 59.0% · Earlier score model · V148 football ridge, local score distribution</details> | San Diego State · wrong | San Diego State -2.5 · wrong | Over 46.5 · wrong |
| Northern Illinois vs. Arizona · Sep 19, 19:30:00 PT | 17–42 (away–home) | Northern Illinois 7.9 · Arizona 43.1 · <details><summary>Earlier score forecast</summary>Northern Illinois 13.7 · Arizona 33.2 · Arizona 91.0% · Earlier score model · V148 football ridge, local score distribution</details> | Arizona · correct | Arizona -10.5 · correct | Under 50.5 · wrong |
| North Dakota State vs. Sacramento State · Sep 19, 19:30:00 PT | 31–10 (away–home) | North Dakota State 40.0 · Sacramento State 13.8 · <details><summary>Earlier score forecast</summary>North Dakota State 18.7 · Sacramento State 28.6 · Sacramento State 73.6% · Earlier score model · V148 football ridge, local score distribution</details> | North Dakota State · correct | North Dakota State -24.5 · wrong | Under 51.5 · correct |
| Purdue vs. UCLA · Sep 19, 20:00:00 PT | 38–52 (away–home) | Purdue 19.6 · UCLA 34.0 · <details><summary>Earlier score forecast</summary>Purdue 20.9 · UCLA 34.3 · UCLA 83.5% · Earlier score model · V148 football ridge, local score distribution</details> | UCLA · correct | UCLA -13.5 · correct | Over 52.5 · correct |
| Montana vs. Oregon State · Sep 19, 20:00:00 PT | 17–52 (away–home) | Montana 19.1 · Oregon State 38.5 · <details><summary>Earlier score forecast</summary>Montana 17.4 · Oregon State 35.5 · Oregon State 88.2% · Earlier score model · V148 football ridge, local score distribution</details> | Oregon State · correct | Oregon State -17.5 · correct | Over 56.5 · correct |
| Fresno State vs. San José State · Sep 19, 20:00:00 PT | 26–10 (away–home) | Fresno State 26.4 · San José State 23.0 · <details><summary>Earlier score forecast</summary>Fresno State 23.7 · San José State 26.6 · San José State 60.2% · Earlier score model · V148 football ridge, local score distribution</details> | Fresno State · correct | San José State +4.5 · wrong | Under 48.5 · correct |

<details><summary>Forecast clocks, market quote and issue times, model IDs and exact-pair proof for each game</summary>

| Game | Market | Policy / score source | Quote, PT | Issued, PT | Market evidence |
|---|---|---|---|---|---|
| Syracuse vs. Pittsburgh | Score forecast | V148 football ridge, local score distribution | Input Sep 17, 15:30:00 PT | — | archived pregame-input replay |
| Syracuse vs. Pittsburgh | Winner | forecast-only preseason stack | Sep 17, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Syracuse vs. Pittsburgh | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 17, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Syracuse vs. Pittsburgh | Total | team_h84_s8_m2 | Sep 17, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Miami vs. Wake Forest | Score forecast | V148 football ridge, local score distribution | Input Sep 18, 15:30:00 PT | — | archived pregame-input replay |
| Miami vs. Wake Forest | Winner | forecast-only preseason stack | Sep 18, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Miami vs. Wake Forest | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 18, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Miami vs. Wake Forest | Total | team_h84_s8_m2 | Sep 18, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Houston vs. Texas Tech | Score forecast | V148 football ridge, local score distribution | Input Sep 18, 16:00:00 PT | — | archived pregame-input replay |
| Houston vs. Texas Tech | Winner | forecast-only preseason stack | Sep 18, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Houston vs. Texas Tech | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 18, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Houston vs. Texas Tech | Total | team_h84_s8_m2 | Sep 18, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Portland State vs. Oregon | Score forecast | V148 football ridge, local score distribution | Input Sep 18, 18:30:00 PT | — | archived pregame-input replay |
| Portland State vs. Oregon | Winner | — | — | — | Market-wide exact proof open |
| Portland State vs. Oregon | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 18, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Portland State vs. Oregon | Total | team_h84_s8_m2 | Sep 18, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Coastal Carolina vs. Delaware | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 07:30:00 PT | — | archived pregame-input replay |
| Coastal Carolina vs. Delaware | Winner | forecast-only preseason stack | Sep 19, 08:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Coastal Carolina vs. Delaware | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 08:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Coastal Carolina vs. Delaware | Total | team_h84_s8_m2 | Sep 19, 08:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Georgia vs. Arkansas | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 08:00:00 PT | — | archived pregame-input replay |
| Georgia vs. Arkansas | Winner | forecast-only preseason stack | Sep 19, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia vs. Arkansas | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia vs. Arkansas | Total | team_h84_s8_m2 | Sep 19, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tulane vs. Kansas State | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 08:00:00 PT | — | archived pregame-input replay |
| Tulane vs. Kansas State | Winner | forecast-only preseason stack | Sep 19, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tulane vs. Kansas State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tulane vs. Kansas State | Total | team_h84_s8_m2 | Sep 19, 08:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Bowling Green vs. Iowa State | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 08:00:00 PT | — | archived pregame-input replay |
| Bowling Green vs. Iowa State | Winner | forecast-only preseason stack | Sep 19, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Bowling Green vs. Iowa State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Bowling Green vs. Iowa State | Total | team_h84_s8_m2 | Sep 19, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arizona State vs. Kansas | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 08:00:00 PT | — | archived pregame-input replay |
| Arizona State vs. Kansas | Winner | forecast-only preseason stack | Sep 19, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arizona State vs. Kansas | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arizona State vs. Kansas | Total | team_h84_s8_m2 | Sep 19, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Mercer vs. Georgia Tech | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 08:00:00 PT | — | archived pregame-input replay |
| Mercer vs. Georgia Tech | Winner | forecast-only preseason stack | Sep 19, 08:40:10 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Mercer vs. Georgia Tech | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Mercer vs. Georgia Tech | Total | team_h84_s8_m2 | Sep 19, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Carolina vs. Clemson | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 08:00:00 PT | — | archived pregame-input replay |
| North Carolina vs. Clemson | Winner | forecast-only preseason stack | Sep 19, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Carolina vs. Clemson | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Carolina vs. Clemson | Total | team_h84_s8_m2 | Sep 19, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Akron vs. Minnesota | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 08:00:00 PT | — | archived pregame-input replay |
| Akron vs. Minnesota | Winner | forecast-only preseason stack | Sep 19, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Akron vs. Minnesota | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Akron vs. Minnesota | Total | team_h84_s8_m2 | Sep 19, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kent State vs. Ohio State | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 08:00:00 PT | — | archived pregame-input replay |
| Kent State vs. Ohio State | Winner | — | — | — | Market-wide exact proof open |
| Kent State vs. Ohio State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kent State vs. Ohio State | Total | team_h84_s8_m2 | Sep 19, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Buffalo vs. Penn State | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 08:00:00 PT | — | archived pregame-input replay |
| Buffalo vs. Penn State | Winner | — | — | — | Market-wide exact proof open |
| Buffalo vs. Penn State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Buffalo vs. Penn State | Total | team_h84_s8_m2 | Sep 19, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Texas vs. Texas State | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 08:00:00 PT | — | archived pregame-input replay |
| North Texas vs. Texas State | Winner | forecast-only preseason stack | Sep 19, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Texas vs. Texas State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Texas vs. Texas State | Total | team_h84_s8_m2 | Sep 19, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Eastern Michigan vs. Wisconsin | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 08:30:00 PT | — | archived pregame-input replay |
| Eastern Michigan vs. Wisconsin | Winner | forecast-only preseason stack | Sep 19, 09:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Eastern Michigan vs. Wisconsin | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 09:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Eastern Michigan vs. Wisconsin | Total | team_h84_s8_m2 | Sep 19, 09:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| NC State vs. Vanderbilt | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 08:45:00 PT | — | archived pregame-input replay |
| NC State vs. Vanderbilt | Winner | forecast-only preseason stack | Sep 19, 09:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| NC State vs. Vanderbilt | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 09:30:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| NC State vs. Vanderbilt | Total | team_h84_s8_m2 | Sep 19, 09:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wyoming vs. Central Michigan | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 09:00:00 PT | — | archived pregame-input replay |
| Wyoming vs. Central Michigan | Winner | forecast-only preseason stack | Sep 19, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wyoming vs. Central Michigan | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wyoming vs. Central Michigan | Total | team_h84_s8_m2 | Sep 19, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Maine vs. Boston College | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 10:00:00 PT | — | archived pregame-input replay |
| Maine vs. Boston College | Winner | forecast-only preseason stack | Sep 19, 10:40:14 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Maine vs. Boston College | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 10:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Maine vs. Boston College | Total | team_h84_s8_m2 | Sep 19, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Southern Illinois vs. Illinois | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 10:00:00 PT | — | archived pregame-input replay |
| Southern Illinois vs. Illinois | Winner | forecast-only preseason stack | Sep 19, 10:40:14 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Southern Illinois vs. Illinois | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 10:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Southern Illinois vs. Illinois | Total | team_h84_s8_m2 | Sep 19, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Temple vs. Toledo | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 11:00:00 PT | — | archived pregame-input replay |
| Temple vs. Toledo | Winner | forecast-only preseason stack | Sep 19, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Temple vs. Toledo | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 11:40:30 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Temple vs. Toledo | Total | team_h84_s8_m2 | Sep 19, 11:40:30 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Florida State vs. Alabama | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 11:30:00 PT | — | archived pregame-input replay |
| Florida State vs. Alabama | Winner | forecast-only preseason stack | Sep 19, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida State vs. Alabama | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida State vs. Alabama | Total | team_h84_s8_m2 | Sep 19, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kentucky vs. Texas A&amp;M | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 11:30:00 PT | — | archived pregame-input replay |
| Kentucky vs. Texas A&amp;M | Winner | forecast-only preseason stack | Sep 19, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kentucky vs. Texas A&amp;M | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Kentucky vs. Texas A&amp;M | Total | team_h84_s8_m2 | Sep 19, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Miami (OH) vs. Cincinnati | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 11:30:00 PT | — | archived pregame-input replay |
| Miami (OH) vs. Cincinnati | Winner | forecast-only preseason stack | Sep 19, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Miami (OH) vs. Cincinnati | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Miami (OH) vs. Cincinnati | Total | team_h84_s8_m2 | Sep 19, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Utah State vs. Utah | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 11:30:00 PT | — | archived pregame-input replay |
| Utah State vs. Utah | Winner | forecast-only preseason stack | Sep 19, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Utah State vs. Utah | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Utah State vs. Utah | Total | team_h84_s8_m2 | Sep 19, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| SMU vs. Louisville | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 11:30:00 PT | — | archived pregame-input replay |
| SMU vs. Louisville | Winner | forecast-only preseason stack | Sep 19, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| SMU vs. Louisville | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| SMU vs. Louisville | Total | team_h84_s8_m2 | Sep 19, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Wagner vs. California | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 11:30:00 PT | — | archived pregame-input replay |
| Wagner vs. California | Winner | forecast-only preseason stack | Sep 19, 12:10:15 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Wagner vs. California | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Wagner vs. California | Total | team_h84_s8_m2 | Sep 19, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| UTEP vs. Michigan | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 11:30:00 PT | — | archived pregame-input replay |
| UTEP vs. Michigan | Winner | forecast-only preseason stack | Sep 19, 12:10:15 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| UTEP vs. Michigan | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| UTEP vs. Michigan | Total | team_h84_s8_m2 | Sep 19, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| USC vs. Rutgers | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 11:30:00 PT | — | archived pregame-input replay |
| USC vs. Rutgers | Winner | forecast-only preseason stack | Sep 19, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| USC vs. Rutgers | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| USC vs. Rutgers | Total | team_h84_s8_m2 | Sep 19, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Duquesne vs. Washington State | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 11:30:00 PT | — | archived pregame-input replay |
| Duquesne vs. Washington State | Winner | forecast-only preseason stack | Sep 19, 12:14:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| Duquesne vs. Washington State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Duquesne vs. Washington State | Total | team_h84_s8_m2 | Sep 19, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Stonehill vs. Massachusetts | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 11:30:00 PT | — | archived pregame-input replay |
| Stonehill vs. Massachusetts | Winner | forecast-only preseason stack | Sep 19, 12:14:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| Stonehill vs. Massachusetts | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Stonehill vs. Massachusetts | Total | team_h84_s8_m2 | Sep 19, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Stanford vs. Duke | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 12:00:00 PT | — | archived pregame-input replay |
| Stanford vs. Duke | Winner | forecast-only preseason stack | Sep 19, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Stanford vs. Duke | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Stanford vs. Duke | Total | team_h84_s8_m2 | Sep 19, 12:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Western Kentucky vs. Indiana | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 12:00:00 PT | — | archived pregame-input replay |
| Western Kentucky vs. Indiana | Winner | forecast-only preseason stack | Sep 19, 12:40:32 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Western Kentucky vs. Indiana | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Western Kentucky vs. Indiana | Total | team_h84_s8_m2 | Sep 19, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northern Iowa vs. Iowa | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 12:00:00 PT | — | archived pregame-input replay |
| Northern Iowa vs. Iowa | Winner | forecast-only preseason stack | Sep 19, 12:40:32 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Northern Iowa vs. Iowa | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northern Iowa vs. Iowa | Total | team_h84_s8_m2 | Sep 19, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ball State vs. Liberty | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 12:00:00 PT | — | archived pregame-input replay |
| Ball State vs. Liberty | Winner | forecast-only preseason stack | Sep 19, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ball State vs. Liberty | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 12:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Ball State vs. Liberty | Total | team_h84_s8_m2 | Sep 19, 12:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Louisiana Tech vs. Baylor | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 12:00:00 PT | — | archived pregame-input replay |
| Louisiana Tech vs. Baylor | Winner | forecast-only preseason stack | Sep 19, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisiana Tech vs. Baylor | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 12:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Louisiana Tech vs. Baylor | Total | team_h84_s8_m2 | Sep 19, 12:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Mississippi State vs. South Carolina | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 12:15:00 PT | — | archived pregame-input replay |
| Mississippi State vs. South Carolina | Winner | forecast-only preseason stack | Sep 19, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Mississippi State vs. South Carolina | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Mississippi State vs. South Carolina | Total | team_h84_s8_m2 | Sep 19, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| SE Louisiana vs. UL Monroe | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 12:30:00 PT | — | archived pregame-input replay |
| SE Louisiana vs. UL Monroe | Winner | forecast-only preseason stack | Sep 19, 13:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| SE Louisiana vs. UL Monroe | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 13:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| SE Louisiana vs. UL Monroe | Total | team_h84_s8_m2 | Sep 19, 13:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| East Carolina vs. Old Dominion | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 14:00:00 PT | — | archived pregame-input replay |
| East Carolina vs. Old Dominion | Winner | forecast-only preseason stack | Sep 19, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| East Carolina vs. Old Dominion | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| East Carolina vs. Old Dominion | Total | team_h84_s8_m2 | Sep 19, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida International vs. Florida Atlantic | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 14:00:00 PT | — | archived pregame-input replay |
| Florida International vs. Florida Atlantic | Winner | forecast-only preseason stack | Sep 19, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida International vs. Florida Atlantic | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida International vs. Florida Atlantic | Total | team_h84_s8_m2 | Sep 19, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Charlotte vs. App State | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 14:00:00 PT | — | archived pregame-input replay |
| Charlotte vs. App State | Winner | forecast-only preseason stack | Sep 19, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Charlotte vs. App State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Charlotte vs. App State | Total | team_h84_s8_m2 | Sep 19, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Marshall vs. Missouri State | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 14:30:00 PT | — | archived pregame-input replay |
| Marshall vs. Missouri State | Winner | forecast-only preseason stack | Sep 19, 15:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Marshall vs. Missouri State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 15:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Marshall vs. Missouri State | Total | team_h84_s8_m2 | Sep 19, 15:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Florida vs. Auburn | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 15:00:00 PT | — | archived pregame-input replay |
| Florida vs. Auburn | Winner | forecast-only preseason stack | Sep 19, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida vs. Auburn | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida vs. Auburn | Total | team_h84_s8_m2 | Sep 19, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Troy vs. Missouri | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 15:00:00 PT | — | archived pregame-input replay |
| Troy vs. Missouri | Winner | forecast-only preseason stack | Sep 19, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Troy vs. Missouri | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Troy vs. Missouri | Total | team_h84_s8_m2 | Sep 19, 15:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Georgia State vs. UCF | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 15:00:00 PT | — | archived pregame-input replay |
| Georgia State vs. UCF | Winner | forecast-only preseason stack | Sep 19, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia State vs. UCF | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia State vs. UCF | Total | team_h84_s8_m2 | Sep 19, 15:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Murray State vs. Oklahoma State | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 15:00:00 PT | — | archived pregame-input replay |
| Murray State vs. Oklahoma State | Winner | — | — | — | Market-wide exact proof open |
| Murray State vs. Oklahoma State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Murray State vs. Oklahoma State | Total | team_h84_s8_m2 | Sep 19, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UConn vs. Southern Miss | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 15:00:00 PT | — | archived pregame-input replay |
| UConn vs. Southern Miss | Winner | forecast-only preseason stack | Sep 19, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UConn vs. Southern Miss | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UConn vs. Southern Miss | Total | team_h84_s8_m2 | Sep 19, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UT Martin vs. Memphis | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 15:00:00 PT | — | archived pregame-input replay |
| UT Martin vs. Memphis | Winner | forecast-only preseason stack | Sep 19, 15:00:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| UT Martin vs. Memphis | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UT Martin vs. Memphis | Total | team_h84_s8_m2 | Sep 19, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Western Michigan vs. Rice | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 15:00:00 PT | — | archived pregame-input replay |
| Western Michigan vs. Rice | Winner | forecast-only preseason stack | Sep 19, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Western Michigan vs. Rice | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Western Michigan vs. Rice | Total | team_h84_s8_m2 | Sep 19, 15:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Delaware State vs. South Florida | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 15:00:00 PT | — | archived pregame-input replay |
| Delaware State vs. South Florida | Winner | — | — | — | Market-wide exact proof open |
| Delaware State vs. South Florida | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Delaware State vs. South Florida | Total | team_h84_s8_m2 | Sep 19, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Nevada vs. Middle Tennessee | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 15:00:00 PT | — | archived pregame-input replay |
| Nevada vs. Middle Tennessee | Winner | forecast-only preseason stack | Sep 19, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| Nevada vs. Middle Tennessee | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Nevada vs. Middle Tennessee | Total | team_h84_s8_m2 | Sep 19, 15:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Ohio vs. South Alabama | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 15:00:00 PT | — | archived pregame-input replay |
| Ohio vs. South Alabama | Winner | forecast-only preseason stack | Sep 19, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ohio vs. South Alabama | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ohio vs. South Alabama | Total | team_h84_s8_m2 | Sep 19, 15:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Georgia Southern vs. Jacksonville State | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 15:00:00 PT | — | archived pregame-input replay |
| Georgia Southern vs. Jacksonville State | Winner | forecast-only preseason stack | Sep 19, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia Southern vs. Jacksonville State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia Southern vs. Jacksonville State | Total | team_h84_s8_m2 | Sep 19, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Nicholls vs. Sam Houston | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 15:00:00 PT | — | archived pregame-input replay |
| Nicholls vs. Sam Houston | Winner | forecast-only preseason stack | Sep 19, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Nicholls vs. Sam Houston | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 15:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Nicholls vs. Sam Houston | Total | team_h84_s8_m2 | Sep 19, 15:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| North Dakota vs. Nebraska | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 15:15:00 PT | — | archived pregame-input replay |
| North Dakota vs. Nebraska | Winner | forecast-only preseason stack | Sep 19, 16:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Dakota vs. Nebraska | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 16:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Dakota vs. Nebraska | Total | team_h84_s8_m2 | Sep 19, 16:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Eastern Washington vs. Washington | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 15:15:00 PT | — | archived pregame-input replay |
| Eastern Washington vs. Washington | Winner | forecast-only preseason stack | Sep 19, 15:55:22 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Eastern Washington vs. Washington | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 16:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Eastern Washington vs. Washington | Total | team_h84_s8_m2 | Sep 19, 16:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| LSU vs. Ole Miss | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 15:30:00 PT | — | archived pregame-input replay |
| LSU vs. Ole Miss | Winner | forecast-only preseason stack | Sep 19, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| LSU vs. Ole Miss | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| LSU vs. Ole Miss | Total | team_h84_s8_m2 | Sep 19, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Mexico vs. Oklahoma | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 15:30:00 PT | — | archived pregame-input replay |
| New Mexico vs. Oklahoma | Winner | forecast-only preseason stack | Sep 19, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Mexico vs. Oklahoma | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| New Mexico vs. Oklahoma | Total | team_h84_s8_m2 | Sep 19, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| BYU vs. Colorado State | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 15:30:00 PT | — | archived pregame-input replay |
| BYU vs. Colorado State | Winner | forecast-only preseason stack | Sep 19, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| BYU vs. Colorado State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| BYU vs. Colorado State | Total | team_h84_s8_m2 | Sep 19, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Colorado vs. Northwestern | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 15:30:00 PT | — | archived pregame-input replay |
| Colorado vs. Northwestern | Winner | forecast-only preseason stack | Sep 19, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Colorado vs. Northwestern | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Colorado vs. Northwestern | Total | team_h84_s8_m2 | Sep 19, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| West Virginia vs. Virginia | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 15:30:00 PT | — | archived pregame-input replay |
| West Virginia vs. Virginia | Winner | forecast-only preseason stack | Sep 19, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| West Virginia vs. Virginia | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| West Virginia vs. Virginia | Total | team_h84_s8_m2 | Sep 19, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Virginia Tech vs. Maryland | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 15:30:00 PT | — | archived pregame-input replay |
| Virginia Tech vs. Maryland | Winner | forecast-only preseason stack | Sep 19, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Virginia Tech vs. Maryland | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Virginia Tech vs. Maryland | Total | team_h84_s8_m2 | Sep 19, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Michigan State vs. Notre Dame | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 15:30:00 PT | — | archived pregame-input replay |
| Michigan State vs. Notre Dame | Winner | forecast-only preseason stack | Sep 19, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Michigan State vs. Notre Dame | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Michigan State vs. Notre Dame | Total | team_h84_s8_m2 | Sep 19, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Kennesaw State vs. Tennessee | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 15:45:00 PT | — | archived pregame-input replay |
| Kennesaw State vs. Tennessee | Winner | forecast-only preseason stack | Sep 19, 16:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kennesaw State vs. Tennessee | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 16:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kennesaw State vs. Tennessee | Total | team_h84_s8_m2 | Sep 19, 16:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UTSA vs. Texas | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 16:00:00 PT | — | archived pregame-input replay |
| UTSA vs. Texas | Winner | forecast-only preseason stack | Sep 19, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UTSA vs. Texas | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UTSA vs. Texas | Total | team_h84_s8_m2 | Sep 19, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas State vs. TCU | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 16:00:00 PT | — | archived pregame-input replay |
| Arkansas State vs. TCU | Winner | forecast-only preseason stack | Sep 19, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas State vs. TCU | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas State vs. TCU | Total | team_h84_s8_m2 | Sep 19, 16:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| East Texas A&amp;M vs. Tulsa | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 16:00:00 PT | — | archived pregame-input replay |
| East Texas A&amp;M vs. Tulsa | Winner | forecast-only preseason stack | Sep 19, 16:40:17 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| East Texas A&amp;M vs. Tulsa | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 16:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| East Texas A&amp;M vs. Tulsa | Total | team_h84_s8_m2 | Sep 19, 16:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| UAB vs. Louisiana | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 16:00:00 PT | — | archived pregame-input replay |
| UAB vs. Louisiana | Winner | forecast-only preseason stack | Sep 19, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UAB vs. Louisiana | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UAB vs. Louisiana | Total | team_h84_s8_m2 | Sep 19, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Dakota vs. Boise State | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 18:00:00 PT | — | archived pregame-input replay |
| South Dakota vs. Boise State | Winner | forecast-only preseason stack | Sep 19, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Dakota vs. Boise State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Dakota vs. Boise State | Total | team_h84_s8_m2 | Sep 19, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| James Madison vs. San Diego State | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 18:00:00 PT | — | archived pregame-input replay |
| James Madison vs. San Diego State | Winner | forecast-only preseason stack | Sep 19, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| James Madison vs. San Diego State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| James Madison vs. San Diego State | Total | team_h84_s8_m2 | Sep 19, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northern Illinois vs. Arizona | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 18:30:00 PT | — | archived pregame-input replay |
| Northern Illinois vs. Arizona | Winner | forecast-only preseason stack | Sep 19, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northern Illinois vs. Arizona | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Northern Illinois vs. Arizona | Total | team_h84_s8_m2 | Sep 19, 19:14:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| North Dakota State vs. Sacramento State | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 18:30:00 PT | — | archived pregame-input replay |
| North Dakota State vs. Sacramento State | Winner | forecast-only preseason stack | Sep 19, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Dakota State vs. Sacramento State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Dakota State vs. Sacramento State | Total | team_h84_s8_m2 | Sep 19, 19:14:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| Purdue vs. UCLA | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 19:00:00 PT | — | archived pregame-input replay |
| Purdue vs. UCLA | Winner | forecast-only preseason stack | Sep 19, 19:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Purdue vs. UCLA | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 19:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Purdue vs. UCLA | Total | team_h84_s8_m2 | Sep 19, 19:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Montana vs. Oregon State | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 19:00:00 PT | — | archived pregame-input replay |
| Montana vs. Oregon State | Winner | forecast-only preseason stack | Sep 19, 19:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Montana vs. Oregon State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 19:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Montana vs. Oregon State | Total | team_h84_s8_m2 | Sep 19, 19:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Fresno State vs. San José State | Score forecast | V148 football ridge, local score distribution | Input Sep 19, 19:00:00 PT | — | archived pregame-input replay |
| Fresno State vs. San José State | Winner | forecast-only preseason stack | Sep 19, 19:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Fresno State vs. San José State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 19, 19:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Fresno State vs. San José State | Total | team_h84_s8_m2 | Sep 19, 19:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |

| Syracuse vs. Pittsburgh | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 17, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Miami vs. Wake Forest | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 18, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Houston vs. Texas Tech | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 18, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Portland State vs. Oregon | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 18, 18:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Coastal Carolina vs. Delaware | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 07:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Georgia vs. Arkansas | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Tulane vs. Kansas State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Bowling Green vs. Iowa State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Arizona State vs. Kansas | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Mercer vs. Georgia Tech | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| North Carolina vs. Clemson | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Akron vs. Minnesota | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Kent State vs. Ohio State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Buffalo vs. Penn State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| North Texas vs. Texas State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Eastern Michigan vs. Wisconsin | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 08:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| NC State vs. Vanderbilt | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 08:45:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Wyoming vs. Central Michigan | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 09:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Maine vs. Boston College | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 10:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Southern Illinois vs. Illinois | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 10:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Temple vs. Toledo | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 11:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Florida State vs. Alabama | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Kentucky vs. Texas A&amp;M | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Miami (OH) vs. Cincinnati | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Utah State vs. Utah | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| SMU vs. Louisville | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Wagner vs. California | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UTEP vs. Michigan | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| USC vs. Rutgers | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Duquesne vs. Washington State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Stonehill vs. Massachusetts | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Stanford vs. Duke | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 12:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Western Kentucky vs. Indiana | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 12:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Northern Iowa vs. Iowa | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 12:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Ball State vs. Liberty | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 12:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Louisiana Tech vs. Baylor | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 12:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Mississippi State vs. South Carolina | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 12:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| SE Louisiana vs. UL Monroe | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 12:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| East Carolina vs. Old Dominion | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 14:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Florida International vs. Florida Atlantic | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 14:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Charlotte vs. App State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 14:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Marshall vs. Missouri State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 14:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Florida vs. Auburn | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Troy vs. Missouri | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Georgia State vs. UCF | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Murray State vs. Oklahoma State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UConn vs. Southern Miss | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UT Martin vs. Memphis | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Western Michigan vs. Rice | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Delaware State vs. South Florida | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Nevada vs. Middle Tennessee | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Ohio vs. South Alabama | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Georgia Southern vs. Jacksonville State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Nicholls vs. Sam Houston | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| North Dakota vs. Nebraska | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 15:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Eastern Washington vs. Washington | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 15:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| LSU vs. Ole Miss | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| New Mexico vs. Oklahoma | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| BYU vs. Colorado State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Colorado vs. Northwestern | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| West Virginia vs. Virginia | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Virginia Tech vs. Maryland | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Michigan State vs. Notre Dame | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Kennesaw State vs. Tennessee | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 15:45:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UTSA vs. Texas | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Arkansas State vs. TCU | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| East Texas A&amp;M vs. Tulsa | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UAB vs. Louisiana | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| South Dakota vs. Boise State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 18:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| James Madison vs. San Diego State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 18:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Northern Illinois vs. Arizona | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 18:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| North Dakota State vs. Sacramento State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 18:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Purdue vs. UCLA | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 19:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Montana vs. Oregon State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 19:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Fresno State vs. San José State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 19, 19:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |

</details>

Selected model and Kalshi each choose a side on the same contract. The projected scores use the score source shown in the clock table. A missing pair remains in the fixture count.

[All weeks](README.md) · [Previous week](week-02.md) · [Next week](week-04.md)

</details>
