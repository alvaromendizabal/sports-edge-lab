# Week 12 · Regular season

[Open the live cutoff dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Top five with features and decision rules](horizon-top-five.csv) · [Every contract, issue and coverage gap](horizon-fixtures.csv)

| Forecast cutoff | Market | Season-selected policy | Correct / graded | Accuracy | Matched Kalshi | Missing finals | More correct for 70% |
|---|---|---|---:|---:|---:|---:|---:|
| T−5 days | Winner | interactions ExtraTrees from 2020 · 25% football blend | 48/61 | 78.69% | 47/61 | 9 | 0 |
| T−5 days | Spread | book and form ridge from 2020 · 51.5% confidence gate | 37/58 | 63.79% | 38/58 | 12 | 4 |
| T−5 days | Total | book and form ridge from 2020 · score means | 38/63 | 60.32% | 30/63 | 7 | 7 |
| T−1 day | Winner | Joint score law with current and earlier prices | 54/69 | 78.26% | 53/69 | 1 | 0 |
| T−1 day | Spread | Earlier-week native-price gradient boosting · 50% residual correction | 33/60 | 55.00% | 31/60 | 10 | 9 |
| T−1 day | Total | book and form ExtraTrees from 2020 · reverse local curve | 28/69 | 40.58% | 31/69 | 1 | 21 |
| T−1 hour | Winner | football ExtraTrees from 2020 · 55% confidence gate | 54/69 | 78.26% | 51/69 | 1 | 0 |
| T−1 hour | Spread | interactions ExtraTrees from 2020 · global settlement probability | 26/60 | 43.33% | 32/60 | 10 | 16 |
| T−1 hour | Total | book and form ridge from 2020 · 51.5% confidence gate | 42/69 | 60.87% | 37/69 | 1 | 7 |
| Just before T−15 | Winner | forecast-only preseason stack | 55/70 | 78.57% | 52/70 | 0 | 0 |
| Just before T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 34/70 | 48.57% | 38/70 | 0 | 15 |
| Just before T−15 | Total | team_h84_s8_m2 | 29/70 | 41.43% | 35/70 | 0 | 20 |
| Exact T−15 | Winner | forecast-only preseason stack | 51/66 | 77.27% | 48/66 | 4 | 0 |
| Exact T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 26/51 | 50.98% | 29/51 | 19 | 10 |
| Exact T−15 | Total | earlier_season/pooled_opponents/ridge_2016 | 26/45 | 57.78% | 23/45 | 25 | 6 |

Season-selected rules stay fixed across weeks. The top-five file also ranks the policies on each week’s own contracts. Each total uses graded 2026 games and a matched Kalshi reference. Historical model choices are retrospective.

<details><summary>Earlier T−15 release and fixture evidence</summary>

[All weeks](README.md) · [Previous week](week-11.md) · [Next week](week-13.md)

2026-11-17 through 2026-11-21 Pacific · 70 fixtures · 70 finals · NCAA schedule.

| Market, same saved model | Latest at or before T−15 | Matched Kalshi | Exact T−15 | Matched Kalshi |
|---|---:|---:|---:|---:|
| Winner · Preseason winner stack | 55/70 | 52/70 | 51/66 | 48/66 |
| Spread · Confidence-gated joint margin | 37/70 | 38/70 | 28/51 | 29/51 |
| Total · Team scoring residual | 29/70 | 35/70 | 19/45 | 23/45 |


## Registered top five

<details><summary>Latest at or before T−15</summary>

| Market | Rank | Model and policy | Correct / graded | Accuracy | Matched Kalshi |
|---|---:|---|---:|---:|---:|
| Winner | 1 | Joint margin model · <code>joint_margin_7efd6068396f</code> | 57/70 | 81.4% | 52/70 |
| Winner | 1 | Archived football probability · <code>select_2025_conf</code> | 57/70 | 81.4% | 52/70 |
| Winner | 1 | Confidence-gated football ridge model · <code>conf_0600_curve__v153_qual_mask_joint148_football_ridge_since_2016_mask_graph_form</code> | 57/70 | 81.4% | 52/70 |
| Winner | 1 | Confidence-gated football ridge model · <code>conf_0600_curve__v153_qual_mask_joint148_football_ridge_since_2020_mask_graph</code> | 57/70 | 81.4% | 52/70 |
| Winner | 1 | Confidence-gated football ridge model · <code>conf_0600_curve__v153_qual_ridge_margin_2020_controls</code> | 57/70 | 81.4% | 52/70 |
| Spread | 1 | Football tree ensemble · <code>v098/T60/B_FOOTBALL_GROUPS/extra_trees/margin/combined/without_cross_team_interactions/raw</code> | 49/70 | 70.0% | 38/70 |
| Spread | 2 | Football tree ensemble · <code>v090/B_FOOTBALL_GROUPS/extra_trees/margin/combined/without_cross_team_interactions/raw</code> | 48/70 | 68.6% | 38/70 |
| Spread | 2 | Archived football probability · <code>v100/T60/A_SOURCE_ABLATIONS/tensorflow/margin/combined/without_gtbets/calibrated</code> | 48/70 | 68.6% | 38/70 |
| Spread | 2 | Archived football probability · <code>v104/T60/score_frontier/linear/margin/combined/add_venue_contrasts/raw</code> | 48/70 | 68.6% | 38/70 |
| Spread | 2 | Archived football probability · <code>v104/T60/score_frontier/linear/margin/combined/all_without_volatility_support/raw</code> | 48/70 | 68.6% | 38/70 |
| Total | 1 | Archived football probability · <code>v100/T60/A_SOURCE_ABLATIONS/tensorflow/total/combined/without_mybookieag/calibrated</code> | 48/70 | 68.6% | 35/70 |
| Total | 1 | Archived football probability · <code>v100/T60/A_SOURCE_ABLATIONS/tensorflow/total/combined/without_mybookieag/raw</code> | 48/70 | 68.6% | 35/70 |
| Total | 1 | Archived football probability · <code>bowl4_defense_only</code> | 48/70 | 68.6% | 35/70 |
| Total | 4 | Archived football probability · <code>v098/T60/B_FOOTBALL_GROUPS/catboost/total/combined/without_cross_team_interactions/calibrated</code> | 46/70 | 65.7% | 35/70 |
| Total | 4 | Archived football probability · <code>v100/T60/A_SOURCE_ABLATIONS/tensorflow/total/combined/without_gtbets/raw</code> | 46/70 | 65.7% | 35/70 |

</details>

<details><summary>Verified exact T−15</summary>

| Market | Rank | Model and policy | Correct / graded | Accuracy | Matched Kalshi |
|---|---:|---|---:|---:|---:|
| Winner | 1 | Archived football probability · <code>bowl4_defense_only</code> | 54/66 | 81.8% | 48/66 |
| Winner | 1 | Earlier-settled model election · <code>weekly_from_settlements</code> | 54/66 | 81.8% | 48/66 |
| Winner | 3 | Joint margin model · <code>joint_margin_7efd6068396f</code> | 53/66 | 80.3% | 48/66 |
| Winner | 3 | Archived football probability · <code>select_2025_conf</code> | 53/66 | 80.3% | 48/66 |
| Winner | 3 | Confidence-gated football ridge model · <code>conf_0600_curve__v153_qual_mask_joint148_football_ridge_since_2016_mask_graph_form</code> | 53/66 | 80.3% | 48/66 |
| Spread | 1 | Archived football probability · <code>v104/T60/score_frontier/linear/margin/combined/add_venue_contrasts/raw</code> | 38/51 | 74.5% | 29/51 |
| Spread | 2 | Archived football probability · <code>v104/T60/score_frontier/linear/margin/combined/all_five/raw</code> | 37/51 | 72.5% | 29/51 |
| Spread | 2 | Archived football probability · <code>v104/T60/score_frontier/linear/margin/combined/all_without_volatility_support/raw</code> | 37/51 | 72.5% | 29/51 |
| Spread | 4 | Football tree ensemble · <code>v098/T60/B_FOOTBALL_GROUPS/extra_trees/margin/combined/without_cross_team_interactions/raw</code> | 36/51 | 70.6% | 29/51 |
| Spread | 4 | Archived football probability · <code>v104/T60/score_frontier/catboost/margin/market_free/all_without_rest_congestion/raw</code> | 36/51 | 70.6% | 29/51 |
| Total | 1 | Football tree ensemble · <code>v090/A_SOURCE_ABLATIONS/extra_trees/total/combined/without_betrivers/raw</code> | 32/45 | 71.1% | 23/45 |
| Total | 1 | Archived football probability · <code>bowl4_defense_only</code> | 32/45 | 71.1% | 23/45 |
| Total | 1 | Archived football probability · <code>bowl4_defense_only</code> | 32/45 | 71.1% | 23/45 |
| Total | 4 | Football tree ensemble · <code>v090/A_SOURCE_ABLATIONS/extra_trees/total/combined/without_lowvig/raw</code> | 31/45 | 68.9% | 23/45 |
| Total | 4 | Archived football probability · <code>v090/B_FOOTBALL_GROUPS/catboost/total/combined/without_venue/calibrated</code> | 31/45 | 68.9% | 23/45 |

</details>

Each entry represents a distinct full-season set of signed calls. The dashboard gives input features, policy rules, registration aliases and the number tied at fifth. Scores use held 2026 outcomes. [Live FBS dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Whole-season top five](top-five.csv)

## All games

| Game and kickoff | Final score or status | Reviewed spread-model points and earlier forecast | Winner pick | Signed spread pick | Total pick |
|---|---|---|---|---|---|
| Eastern Michigan vs. Western Michigan · Nov 17, 15:00:00 PT | 27–34 (away–home) | Eastern Michigan 15.8 · Western Michigan 32.1 · <details><summary>Earlier score forecast</summary>Eastern Michigan 16.6 · Western Michigan 31.6 · Western Michigan 83.2% · Earlier score model · V148 football ridge, local score distribution</details> | Western Michigan · correct | Eastern Michigan +17.5 · correct | Under 45.5 · wrong |
| Ball State vs. Ohio · Nov 17, 16:00:00 PT | 28–35 (away–home) | Ball State 20.3 · Ohio 30.9 · <details><summary>Earlier score forecast</summary>Ball State 17.7 · Ohio 36.6 · Ohio 89.4% · Earlier score model · V148 football ridge, local score distribution</details> | Ohio · correct | Ohio -10.5 · wrong | Over 50.5 · correct |
| Miami (OH) vs. Kent State · Nov 17, 16:00:00 PT | 20–3 (away–home) | Miami (OH) 27.8 · Kent State 19.3 · <details><summary>Earlier score forecast</summary>Miami (OH) 32.2 · Kent State 16.5 · Miami (OH) 83.2% · Earlier score model · V148 football ridge, local score distribution</details> | Miami (OH) · correct | Kent State +9.5 · wrong | Over 45.5 · wrong |
| Akron vs. Massachusetts · Nov 18, 16:00:00 PT | 34–33 (away–home) | Akron 22.2 · Massachusetts 26.9 · <details><summary>Earlier score forecast</summary>Akron 23.2 · Massachusetts 27.9 · Massachusetts 60.6% · Earlier score model · V148 football ridge, local score distribution</details> | Massachusetts · wrong | Akron +3.5 · correct | Over 46.5 · correct |
| Central Michigan vs. Buffalo · Nov 18, 16:30:00 PT | 21–40 (away–home) | Central Michigan 22.3 · Buffalo 25.4 · <details><summary>Earlier score forecast</summary>Central Michigan 23.2 · Buffalo 25.8 · Buffalo 61.5% · Earlier score model · V148 football ridge, local score distribution</details> | Buffalo · correct | Buffalo -2.5 · correct | Under 46.5 · wrong |
| Rice vs. Temple · Nov 19, 16:30:00 PT | 31–27 (away–home) | Rice 24.6 · Temple 28.2 · <details><summary>Earlier score forecast</summary>Rice 23.5 · Temple 29.1 · Temple 60.9% · Earlier score model · V148 football ridge, local score distribution</details> | Temple · wrong | Temple -2.5 · wrong | Under 51.5 · wrong |
| Iowa State vs. UCF · Nov 20, 15:00:00 PT | 17–48 (away–home) | Iowa State 26.6 · UCF 25.2 · <details><summary>Earlier score forecast</summary>Iowa State 26.3 · UCF 28.0 · Iowa State 52.8% · Earlier score model · V148 football ridge, local score distribution</details> | UCF · correct | UCF +1.5 · correct | Over 49.5 · correct |
| Clemson vs. Duke · Nov 20, 16:30:00 PT | 20–10 (away–home) | Clemson 15.5 · Duke 27.4 · <details><summary>Earlier score forecast</summary>Clemson 18.3 · Duke 27.6 · Duke 73.3% · Earlier score model · V148 football ridge, local score distribution</details> | Duke · wrong | Duke -11.5 · wrong | Under 42.5 · correct |
| Bowling Green vs. Toledo · Nov 20, 16:30:00 PT | 0–19 (away–home) | Bowling Green 14.3 · Toledo 32.5 · <details><summary>Earlier score forecast</summary>Bowling Green 17.8 · Toledo 34.0 · Toledo 85.4% · Earlier score model · V148 football ridge, local score distribution</details> | Toledo · correct | Toledo -16.5 · correct | Over 45.5 · wrong |
| Oregon vs. Michigan State · Nov 20, 17:00:00 PT | 45–7 (away–home) | Oregon 30.6 · Michigan State 13.4 · <details><summary>Earlier score forecast</summary>Oregon 33.4 · Michigan State 16.2 · Oregon 85.4% · Earlier score model · V148 football ridge, local score distribution</details> | Oregon · correct | Michigan State +17.5 · wrong | Under 42.5 · wrong |
| UTEP vs. Air Force · Nov 20, 17:00:00 PT | 3–52 (away–home) | UTEP 13.3 · Air Force 37.1 · <details><summary>Earlier score forecast</summary>UTEP 14.3 · Air Force 36.7 · Air Force 92.5% · Earlier score model · V148 football ridge, local score distribution</details> | Air Force · correct | Air Force -21.5 · correct | Under 48.5 · wrong |
| New Mexico vs. Wyoming · Nov 20, 18:00:00 PT | 24–17 (away–home) | New Mexico 23.8 · Wyoming 15.1 · <details><summary>Earlier score forecast</summary>New Mexico 28.8 · Wyoming 17.9 · New Mexico 74.8% · Earlier score model · V148 football ridge, local score distribution</details> | New Mexico · correct | Wyoming +9.5 · correct | Under 37.5 · wrong |
| Vanderbilt vs. Florida · Nov 21, 09:00:00 PT | 27–34 (away–home) | Vanderbilt 17.3 · Florida 31.1 · <details><summary>Earlier score forecast</summary>Vanderbilt 22.7 · Florida 31.3 · Florida 67.1% · Earlier score model · V148 football ridge, local score distribution</details> | Florida · correct | Florida -13.5 · wrong | Under 47.5 · wrong |
| Wofford vs. Ole Miss · Nov 21, 09:00:00 PT | 17–59 (away–home) | Wofford 6.8 · Ole Miss 57.6 · <details><summary>Earlier score forecast</summary>Wofford 2.1 · Ole Miss 57.5 · Ole Miss 99.7% · Earlier score model · V148 football ridge, local score distribution</details> | Ole Miss · correct | Ole Miss -49.5 · wrong | Over 58.5 · correct |
| BYU vs. Kansas · Nov 21, 09:00:00 PT | 31–29 (away–home) | BYU 26.1 · Kansas 21.1 · <details><summary>Earlier score forecast</summary>BYU 27.9 · Kansas 23.2 · BYU 59.9% · Earlier score model · V148 football ridge, local score distribution</details> | BYU · correct | BYU -4.5 · wrong | Over 46.5 · correct |
| Colorado vs. Cincinnati · Nov 21, 09:00:00 PT | 28–35 (away–home) | Colorado 26.4 · Cincinnati 29.7 · <details><summary>Earlier score forecast</summary>Colorado 21.4 · Cincinnati 31.4 · Cincinnati 68.6% · Earlier score model · V148 football ridge, local score distribution</details> | Cincinnati · correct | Colorado +3.5 · wrong | Over 56.5 · correct |
| Syracuse vs. Boston College · Nov 21, 09:00:00 PT | 15–27 (away–home) | Syracuse 28.0 · Boston College 24.9 · <details><summary>Earlier score forecast</summary>Syracuse 26.6 · Boston College 25.1 · Syracuse 59.9% · Earlier score model · V148 football ridge, local score distribution</details> | Syracuse · wrong | Syracuse -1.5 · wrong | Under 52.5 · correct |
| Wake Forest vs. Georgia Tech · Nov 21, 09:00:00 PT | 50–29 (away–home) | Wake Forest 38.0 · Georgia Tech 17.1 · <details><summary>Earlier score forecast</summary>Wake Forest 36.9 · Georgia Tech 20.8 · Wake Forest 87.6% · Earlier score model · V148 football ridge, local score distribution</details> | Wake Forest · correct | Georgia Tech +21.5 · correct | Under 56.5 · wrong |
| Northwestern vs. Minnesota · Nov 21, 09:00:00 PT | 17–20 (away–home) | Northwestern 22.8 · Minnesota 19.7 · <details><summary>Earlier score forecast</summary>Northwestern 25.7 · Minnesota 21.8 · Northwestern 55.9% · Earlier score model · V148 football ridge, local score distribution</details> | Northwestern · wrong | Northwestern -2.5 · wrong | Over 42.5 · wrong |
| Ohio State vs. Nebraska · Nov 21, 09:00:00 PT | 28–31 (away–home) | Ohio State 30.4 · Nebraska 25.7 · <details><summary>Earlier score forecast</summary>Ohio State 29.2 · Nebraska 18.4 · Ohio State 73.6% · Earlier score model · V148 football ridge, local score distribution</details> | Ohio State · wrong | Ohio State -3.5 · wrong | Under 42.5 · wrong |
| Wisconsin vs. Purdue · Nov 21, 09:00:00 PT | 42–10 (away–home) | Wisconsin 25.7 · Purdue 22.3 · <details><summary>Earlier score forecast</summary>Wisconsin 28.5 · Purdue 20.7 · Wisconsin 66.1% · Earlier score model · V148 football ridge, local score distribution</details> | Wisconsin · correct | Purdue +4.5 · wrong | Over 45.5 · correct |
| East Carolina vs. Army · Nov 21, 09:00:00 PT | 10–6 (away–home) | East Carolina 20.1 · Army 26.9 · <details><summary>Earlier score forecast</summary>East Carolina 21.6 · Army 27.9 · Army 68.0% · Earlier score model · V148 football ridge, local score distribution</details> | Army · wrong | Army -4.5 · wrong | Under 45.5 · correct |
| Memphis vs. Navy · Nov 21, 09:00:00 PT | 34–38 (away–home) | Memphis 35.0 · Navy 33.2 · <details><summary>Earlier score forecast</summary>Memphis 31.1 · Navy 28.1 · Memphis 59.3% · Earlier score model · V148 football ridge, local score distribution</details> | Memphis · wrong | Navy +2.5 · correct | Over 67.5 · correct |
| North Texas vs. Tulane · Nov 21, 09:00:00 PT | 24–28 (away–home) | North Texas 31.3 · Tulane 24.0 · <details><summary>Earlier score forecast</summary>North Texas 35.6 · Tulane 26.9 · North Texas 73.9% · Earlier score model · V148 football ridge, local score distribution</details> | North Texas · wrong | Tulane +7.5 · correct | Over 56.5 · wrong |
| North Carolina vs. Virginia · Nov 21, 09:30:00 PT | 24–41 (away–home) | North Carolina 22.1 · Virginia 20.7 · <details><summary>Earlier score forecast</summary>North Carolina 23.7 · Virginia 24.5 · Virginia 53.7% · Earlier score model · V148 football ridge, local score distribution</details> | Virginia · correct | North Carolina +1.5 · wrong | Under 41.5 · wrong |
| Tennessee Tech vs. Mississippi State · Nov 21, 10:00:00 PT | 16–34 (away–home) | Tennessee Tech 17.4 · Mississippi State 49.2 · <details><summary>Earlier score forecast</summary>Tennessee Tech 11.6 · Mississippi State 45.5 · Mississippi State 98.4% · Earlier score model · V148 football ridge, local score distribution</details> | Mississippi State · correct | Tennessee Tech +30.5 · correct | Under 57.5 · correct |
| Houston vs. West Virginia · Nov 21, 10:00:00 PT | 34–31 (away–home) | Houston 38.5 · West Virginia 33.5 · <details><summary>Earlier score forecast</summary>Houston 33.6 · West Virginia 28.2 · Houston 64.6% · Earlier score model · V148 football ridge, local score distribution</details> | Houston · correct | West Virginia +6.5 · correct | Over 71.5 · wrong |
| Western Kentucky vs. Liberty · Nov 21, 10:00:00 PT | 14–45 (away–home) | Western Kentucky 17.9 · Liberty 36.2 · <details><summary>Earlier score forecast</summary>Western Kentucky 17.1 · Liberty 35.1 · Liberty 88.8% · Earlier score model · V148 football ridge, local score distribution</details> | Liberty · correct | Liberty -17.5 · correct | Under 53.5 · wrong |
| Chattanooga vs. Alabama · Nov 21, 11:00:00 PT | 0–47 (away–home) | Chattanooga 5.6 · Alabama 56.7 · <details><summary>Earlier score forecast</summary>Chattanooga 0.6 · Alabama 56.9 · Alabama 99.7% · Earlier score model · V148 football ridge, local score distribution</details> | Alabama · correct | Alabama -48.5 · wrong | Under 56.5 · correct |
| Charlotte vs. Tulsa · Nov 21, 11:00:00 PT | 14–42 (away–home) | Charlotte 14.4 · Tulsa 38.0 · <details><summary>Earlier score forecast</summary>Charlotte 16.4 · Tulsa 39.0 · Tulsa 93.5% · Earlier score model · V148 football ridge, local score distribution</details> | Tulsa · correct | Tulsa -21.5 · correct | Over 50.5 · correct |
| Missouri State vs. Jacksonville State · Nov 21, 11:00:00 PT | 20–25 (away–home) | Missouri State 20.5 · Jacksonville State 32.9 · <details><summary>Earlier score forecast</summary>Missouri State 18.5 · Jacksonville State 36.0 · Jacksonville State 87.6% · Earlier score model · V148 football ridge, local score distribution</details> | Jacksonville State · correct | Jacksonville State -11.5 · wrong | Under 52.5 · correct |
| Middle Tennessee vs. Sam Houston · Nov 21, 11:00:00 PT | 31–28 (away–home) | Middle Tennessee 27.1 · Sam Houston 22.0 · <details><summary>Earlier score forecast</summary>Middle Tennessee 26.1 · Sam Houston 26.2 · Middle Tennessee 60.2% · Earlier score model · V148 football ridge, local score distribution</details> | Middle Tennessee · correct | Sam Houston +5.5 · correct | Over 29.5 · correct |
| Iowa vs. Illinois · Nov 21, 11:30:00 PT | 34–17 (away–home) | Iowa 24.8 · Illinois 17.2 · <details><summary>Earlier score forecast</summary>Iowa 25.5 · Illinois 19.6 · Iowa 58.1% · Earlier score model · V148 football ridge, local score distribution</details> | Iowa · correct | Iowa -7.5 · correct | Under 42.5 · wrong |
| South Florida vs. Florida Atlantic · Nov 21, 11:30:00 PT | 14–35 (away–home) | South Florida 31.8 · Florida Atlantic 31.8 · <details><summary>Earlier score forecast</summary>South Florida 32.7 · Florida Atlantic 28.7 · South Florida 60.9% · Earlier score model · V148 football ridge, local score distribution</details> | South Florida · wrong | Florida Atlantic +1.5 · correct | Over 63.5 · wrong |
| UL Monroe vs. App State · Nov 21, 11:30:00 PT | 16–17 (away–home) | UL Monroe 18.5 · App State 33.4 · <details><summary>Earlier score forecast</summary>UL Monroe 18.5 · App State 32.4 · App State 81.7% · Earlier score model · V148 football ridge, local score distribution</details> | App State · correct | App State -9.5 · wrong | Over 50.5 · wrong |
| Coastal Carolina vs. Louisiana · Nov 21, 12:00:00 PT | 24–38 (away–home) | Coastal Carolina 19.8 · Louisiana 31.0 · <details><summary>Earlier score forecast</summary>Coastal Carolina 21.3 · Louisiana 30.0 · Louisiana 70.5% · Earlier score model · V148 football ridge, local score distribution</details> | Louisiana · correct | Louisiana +4.5 · correct | Under 49.5 · wrong |
| Delaware vs. New Mexico State · Nov 21, 12:00:00 PT | 42–30 (away–home) | Delaware 28.2 · New Mexico State 25.9 · <details><summary>Earlier score forecast</summary>Delaware 27.6 · New Mexico State 28.1 · Delaware 55.6% · Earlier score model · V148 football ridge, local score distribution</details> | Delaware · correct | New Mexico State +2.5 · wrong | Under 53.5 · wrong |
| Florida International vs. Kennesaw State · Nov 21, 12:00:00 PT | 24–35 (away–home) | Florida International 21.3 · Kennesaw State 24.9 · <details><summary>Earlier score forecast</summary>Florida International 22.3 · Kennesaw State 25.3 · Kennesaw State 64.9% · Earlier score model · V148 football ridge, local score distribution</details> | Kennesaw State · correct | Kennesaw State -2.5 · correct | Under 45.5 · wrong |
| Samford vs. Auburn · Nov 21, 12:30:00 PT | 17–59 (away–home) | Samford 6.8 · Auburn 56.4 · <details><summary>Earlier score forecast</summary>Samford 6.0 · Auburn 46.2 · Auburn 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Auburn · correct | Auburn -48.5 · wrong | Under 59.5 · wrong |
| LSU vs. Tennessee · Nov 21, 12:30:00 PT | 13–27 (away–home) | LSU 23.6 · Tennessee 22.6 · <details><summary>Earlier score forecast</summary>LSU 23.6 · Tennessee 27.9 · Tennessee 59.0% · Earlier score model · V148 football ridge, local score distribution</details> | Tennessee · correct | Tennessee +1.5 · correct | Under 45.5 · correct |
| Arkansas vs. Texas · Nov 21, 12:30:00 PT | 3–45 (away–home) | Arkansas 14.3 · Texas 33.3 · <details><summary>Earlier score forecast</summary>Arkansas 14.8 · Texas 35.2 · Texas 93.2% · Earlier score model · V148 football ridge, local score distribution</details> | Texas · correct | Texas -17.5 · correct | Under 46.5 · wrong |
| Texas Tech vs. Baylor · Nov 21, 12:30:00 PT | 20–10 (away–home) | Texas Tech 30.4 · Baylor 26.3 · <details><summary>Earlier score forecast</summary>Texas Tech 28.5 · Baylor 28.5 · Texas Tech 55.0% · Earlier score model · V148 football ridge, local score distribution</details> | Texas Tech · correct | Baylor +5.5 · wrong | Over 57.5 · wrong |
| NC State vs. Florida State · Nov 21, 12:30:00 PT | 28–10 (away–home) | NC State 22.2 · Florida State 34.1 · <details><summary>Earlier score forecast</summary>NC State 23.7 · Florida State 32.6 · Florida State 66.5% · Earlier score model · V148 football ridge, local score distribution</details> | Florida State · wrong | Florida State -10.5 · wrong | Over 56.5 · wrong |
| UCLA vs. Michigan · Nov 21, 12:30:00 PT | 16–18 (away–home) | UCLA 20.2 · Michigan 17.3 · <details><summary>Earlier score forecast</summary>UCLA 21.7 · Michigan 21.0 · Michigan 52.2% · Earlier score model · V148 football ridge, local score distribution</details> | UCLA · wrong | Michigan +3.5 · correct | Under 36.5 · correct |
| Rutgers vs. Penn State · Nov 21, 12:30:00 PT | 25–24 (away–home) | Rutgers 11.8 · Penn State 38.0 · <details><summary>Earlier score forecast</summary>Rutgers 17.4 · Penn State 37.1 · Penn State 90.4% · Earlier score model · V148 football ridge, local score distribution</details> | Penn State · wrong | Penn State -24.5 · wrong | Under 49.5 · correct |
| Indiana vs. Washington · Nov 21, 12:30:00 PT | 24–27 (away–home) | Indiana 27.1 · Washington 18.4 · <details><summary>Earlier score forecast</summary>Indiana 29.0 · Washington 18.3 · Indiana 74.5% · Earlier score model · V148 football ridge, local score distribution</details> | Indiana · wrong | Washington +9.5 · correct | Under 44.5 · wrong |
| Old Dominion vs. UConn · Nov 21, 12:30:00 PT | 21–29 (away–home) | Old Dominion 17.2 · UConn 32.5 · <details><summary>Earlier score forecast</summary>Old Dominion 22.0 · UConn 28.9 · UConn 67.7% · Earlier score model · V148 football ridge, local score distribution</details> | UConn · correct | UConn -13.5 · wrong | Under 47.5 · wrong |
| Texas A&amp;M vs. Oklahoma · Nov 21, 12:45:00 PT | 7–28 (away–home) | Texas A&amp;M 15.1 · Oklahoma 23.0 · <details><summary>Earlier score forecast</summary>Texas A&amp;M 20.2 · Oklahoma 21.5 · Oklahoma 59.3% · Earlier score model · V148 football ridge, local score distribution</details> | Oklahoma · correct | Oklahoma -6.5 · correct | Under 37.5 · correct |
| Northern Illinois vs. North Dakota State · Nov 21, 13:00:00 PT | 25–31 (away–home) | Northern Illinois 10.1 · North Dakota State 36.5 · <details><summary>Earlier score forecast</summary>Northern Illinois 10.5 · North Dakota State 32.6 · North Dakota State 94.7% · Earlier score model · V148 football ridge, local score distribution</details> | North Dakota State · correct | North Dakota State -25.5 · wrong | Under 46.5 · wrong |
| Georgia Southern vs. Troy · Nov 21, 13:00:00 PT | 45–7 (away–home) | Georgia Southern 29.1 · Troy 19.8 · <details><summary>Earlier score forecast</summary>Georgia Southern 26.5 · Troy 23.1 · Georgia Southern 60.9% · Earlier score model · V148 football ridge, local score distribution</details> | Georgia Southern · correct | Georgia Southern -8.5 · correct | Under 45.5 · wrong |
| Georgia State vs. Marshall · Nov 21, 13:00:00 PT | 27–28 (away–home) | Georgia State 26.4 · Marshall 29.3 · <details><summary>Earlier score forecast</summary>Georgia State 29.4 · Marshall 29.4 · Georgia State 55.3% · Earlier score model · V148 football ridge, local score distribution</details> | Marshall · correct | Marshall -2.5 · wrong | Under 56.5 · correct |
| South Alabama vs. Southern Miss · Nov 21, 13:00:00 PT | 40–35 (away–home) | South Alabama 34.5 · Southern Miss 30.6 · <details><summary>Earlier score forecast</summary>South Alabama 34.0 · Southern Miss 28.5 · South Alabama 66.5% · Earlier score model · V148 football ridge, local score distribution</details> | South Alabama · correct | Southern Miss +4.5 · wrong | Over 64.5 · correct |
| Washington State vs. Texas State · Nov 21, 15:00:00 PT | 14–42 (away–home) | Washington State 23.0 · Texas State 37.9 · <details><summary>Earlier score forecast</summary>Washington State 22.1 · Texas State 34.6 · Texas State 80.1% · Earlier score model · V148 football ridge, local score distribution</details> | Texas State · correct | Texas State -14.5 · correct | Over 61.5 · wrong |
| Maryland vs. USC · Nov 21, 15:15:00 PT | 21–35 (away–home) | Maryland 19.3 · USC 37.9 · <details><summary>Earlier score forecast</summary>Maryland 20.3 · USC 38.0 · USC 88.2% · Earlier score model · V148 football ridge, local score distribution</details> | USC · correct | Maryland +20.5 · correct | Over 57.5 · wrong |
| Arizona vs. Kansas State · Nov 21, 16:00:00 PT | 35–28 (away–home) | Arizona 31.8 · Kansas State 22.1 · <details><summary>Earlier score forecast</summary>Arizona 30.5 · Kansas State 24.8 · Arizona 61.8% · Earlier score model · V148 football ridge, local score distribution</details> | Arizona · correct | Kansas State +10.5 · correct | Over 54.5 · correct |
| Virginia Tech vs. Miami · Nov 21, 16:00:00 PT | 20–28 (away–home) | Virginia Tech 19.2 · Miami 41.3 · <details><summary>Earlier score forecast</summary>Virginia Tech 17.3 · Miami 42.2 · Miami 95.7% · Earlier score model · V148 football ridge, local score distribution</details> | Miami · correct | Miami -21.5 · wrong | Over 61.5 · wrong |
| UNLV vs. San José State · Nov 21, 16:00:00 PT | 24–22 (away–home) | UNLV 27.4 · San José State 21.6 · <details><summary>Earlier score forecast</summary>UNLV 27.5 · San José State 23.4 · UNLV 59.0% · Earlier score model · V148 football ridge, local score distribution</details> | UNLV · correct | UNLV -5.5 · wrong | Under 47.5 · correct |
| Arkansas State vs. Louisiana Tech · Nov 21, 16:00:00 PT | 3–48 (away–home) | Arkansas State 19.9 · Louisiana Tech 35.2 · <details><summary>Earlier score forecast</summary>Arkansas State 18.6 · Louisiana Tech 33.6 · Louisiana Tech 83.5% · Earlier score model · V148 football ridge, local score distribution</details> | Louisiana Tech · correct | Louisiana Tech -14.5 · correct | Over 54.5 · wrong |
| Kentucky vs. Missouri · Nov 21, 16:30:00 PT | 14–28 (away–home) | Kentucky 23.1 · Missouri 27.8 · <details><summary>Earlier score forecast</summary>Kentucky 20.9 · Missouri 29.0 · Missouri 69.9% · Earlier score model · V148 football ridge, local score distribution</details> | Missouri · correct | Missouri -4.5 · correct | Under 49.5 · correct |
| Georgia vs. South Carolina · Nov 21, 16:30:00 PT | 34–6 (away–home) | Georgia 33.3 · South Carolina 19.5 · <details><summary>Earlier score forecast</summary>Georgia 32.2 · South Carolina 22.2 · Georgia 81.4% · Earlier score model · V148 football ridge, local score distribution</details> | Georgia · correct | South Carolina +15.5 · wrong | Over 51.5 · wrong |
| Pittsburgh vs. Louisville · Nov 21, 16:30:00 PT | 10–42 (away–home) | Pittsburgh 20.0 · Louisville 32.0 · <details><summary>Earlier score forecast</summary>Pittsburgh 23.6 · Louisville 34.3 · Louisville 73.0% · Earlier score model · V148 football ridge, local score distribution</details> | Louisville · correct | Louisville -10.5 · correct | Over 50.5 · correct |
| SMU vs. Notre Dame · Nov 21, 16:30:00 PT | 3–24 (away–home) | SMU 16.9 · Notre Dame 39.4 · <details><summary>Earlier score forecast</summary>SMU 19.9 · Notre Dame 37.3 · Notre Dame 87.6% · Earlier score model · V148 football ridge, local score distribution</details> | Notre Dame · correct | Notre Dame -20.5 · correct | Over 55.5 · wrong |
| Stanford vs. California · Nov 21, 16:30:00 PT | 44–28 (away–home) | Stanford 29.0 · California 27.1 · <details><summary>Earlier score forecast</summary>Stanford 23.2 · California 29.9 · California 59.6% · Earlier score model · V148 football ridge, local score distribution</details> | Stanford · correct | California +2.5 · wrong | Under 57.5 · wrong |
| Colorado State vs. Fresno State · Nov 21, 16:30:00 PT | 42–49 (away–home) | Colorado State 23.2 · Fresno State 43.8 · <details><summary>Earlier score forecast</summary>Colorado State 21.8 · Fresno State 38.6 · Fresno State 88.8% · Earlier score model · V148 football ridge, local score distribution</details> | Fresno State · correct | Colorado State +20.5 · correct | Over 68.5 · correct |
| UTSA vs. UAB · Nov 21, 17:00:00 PT | 19–17 (away–home) | UTSA 27.1 · UAB 23.5 · <details><summary>Earlier score forecast</summary>UTSA 31.3 · UAB 24.2 · UTSA 65.5% · Earlier score model · V148 football ridge, local score distribution</details> | UTSA · correct | UTSA -3.5 · wrong | Under 48.5 · correct |
| Utah vs. TCU · Nov 21, 18:00:00 PT | 38–17 (away–home) | Utah 27.9 · TCU 19.6 · <details><summary>Earlier score forecast</summary>Utah 26.8 · TCU 20.6 · Utah 60.9% · Earlier score model · V148 football ridge, local score distribution</details> | Utah · correct | Utah -7.5 · correct | Under 46.5 · wrong |
| San Diego State vs. Boise State · Nov 21, 18:30:00 PT | 22–20 (away–home) | San Diego State 19.0 · Boise State 40.8 · <details><summary>Earlier score forecast</summary>San Diego State 19.0 · Boise State 39.7 · Boise State 92.2% · Earlier score model · V148 football ridge, local score distribution</details> | Boise State · wrong | Boise State -20.5 · wrong | Over 60.5 · wrong |
| Oklahoma State vs. Arizona State · Nov 21, 19:15:00 PT | 30–27 (away–home) | Oklahoma State 31.2 · Arizona State 29.0 · <details><summary>Earlier score forecast</summary>Oklahoma State 32.1 · Arizona State 30.2 · Oklahoma State 58.1% · Earlier score model · V148 football ridge, local score distribution</details> | Oklahoma State · correct | Arizona State +3.5 · correct | Over 60.5 · wrong |
| Utah State vs. Oregon State · Nov 21, 19:30:00 PT | 24–31 (away–home) | Utah State 22.3 · Oregon State 30.7 · <details><summary>Earlier score forecast</summary>Utah State 21.3 · Oregon State 30.2 · Oregon State 69.6% · Earlier score model · V148 football ridge, local score distribution</details> | Oregon State · correct | Oregon State -6.5 · correct | Under 51.5 · wrong |
| Hawai&#x27;i vs. Nevada · Nov 21, 19:30:00 PT | 8–16 (away–home) | Hawai&#x27;i 17.1 · Nevada 24.9 · <details><summary>Earlier score forecast</summary>Hawai&#x27;i 22.4 · Nevada 22.5 · Nevada 54.0% · Earlier score model · V148 football ridge, local score distribution</details> | Nevada · correct | Nevada -6.5 · correct | Under 40.5 · correct |

<details><summary>Forecast clocks, market quote and issue times, model IDs and exact-pair proof for each game</summary>

| Game | Market | Policy / score source | Quote, PT | Issued, PT | Market evidence |
|---|---|---|---|---|---|
| Eastern Michigan vs. Western Michigan | Score forecast | V148 football ridge, local score distribution | Input Nov 17, 14:00:00 PT | — | archived pregame-input replay |
| Eastern Michigan vs. Western Michigan | Winner | forecast-only preseason stack | Nov 17, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Eastern Michigan vs. Western Michigan | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 17, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Eastern Michigan vs. Western Michigan | Total | team_h84_s8_m2 | Nov 17, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ball State vs. Ohio | Score forecast | V148 football ridge, local score distribution | Input Nov 17, 15:00:00 PT | — | archived pregame-input replay |
| Ball State vs. Ohio | Winner | forecast-only preseason stack | Nov 17, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ball State vs. Ohio | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 17, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ball State vs. Ohio | Total | team_h84_s8_m2 | Nov 17, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Miami (OH) vs. Kent State | Score forecast | V148 football ridge, local score distribution | Input Nov 17, 15:00:00 PT | — | archived pregame-input replay |
| Miami (OH) vs. Kent State | Winner | forecast-only preseason stack | Nov 17, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Miami (OH) vs. Kent State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 17, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Miami (OH) vs. Kent State | Total | team_h84_s8_m2 | Nov 17, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Akron vs. Massachusetts | Score forecast | V148 football ridge, local score distribution | Input Nov 18, 15:00:00 PT | — | archived pregame-input replay |
| Akron vs. Massachusetts | Winner | forecast-only preseason stack | Nov 18, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Akron vs. Massachusetts | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 18, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Akron vs. Massachusetts | Total | team_h84_s8_m2 | Nov 18, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Central Michigan vs. Buffalo | Score forecast | V148 football ridge, local score distribution | Input Nov 18, 15:30:00 PT | — | archived pregame-input replay |
| Central Michigan vs. Buffalo | Winner | forecast-only preseason stack | Nov 18, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Central Michigan vs. Buffalo | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 18, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Central Michigan vs. Buffalo | Total | team_h84_s8_m2 | Nov 18, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Rice vs. Temple | Score forecast | V148 football ridge, local score distribution | Input Nov 19, 15:30:00 PT | — | archived pregame-input replay |
| Rice vs. Temple | Winner | forecast-only preseason stack | Nov 19, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Rice vs. Temple | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 19, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Rice vs. Temple | Total | team_h84_s8_m2 | Nov 19, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Iowa State vs. UCF | Score forecast | V148 football ridge, local score distribution | Input Nov 20, 14:00:00 PT | — | archived pregame-input replay |
| Iowa State vs. UCF | Winner | forecast-only preseason stack | Nov 20, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Iowa State vs. UCF | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 20, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Iowa State vs. UCF | Total | team_h84_s8_m2 | Nov 20, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Clemson vs. Duke | Score forecast | V148 football ridge, local score distribution | Input Nov 20, 15:30:00 PT | — | archived pregame-input replay |
| Clemson vs. Duke | Winner | forecast-only preseason stack | Nov 20, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Clemson vs. Duke | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 20, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Clemson vs. Duke | Total | team_h84_s8_m2 | Nov 20, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Bowling Green vs. Toledo | Score forecast | V148 football ridge, local score distribution | Input Nov 20, 15:30:00 PT | — | archived pregame-input replay |
| Bowling Green vs. Toledo | Winner | forecast-only preseason stack | Nov 20, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Bowling Green vs. Toledo | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 20, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Bowling Green vs. Toledo | Total | team_h84_s8_m2 | Nov 20, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oregon vs. Michigan State | Score forecast | V148 football ridge, local score distribution | Input Nov 20, 16:00:00 PT | — | archived pregame-input replay |
| Oregon vs. Michigan State | Winner | forecast-only preseason stack | Nov 20, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oregon vs. Michigan State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 20, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oregon vs. Michigan State | Total | team_h84_s8_m2 | Nov 20, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UTEP vs. Air Force | Score forecast | V148 football ridge, local score distribution | Input Nov 20, 16:00:00 PT | — | archived pregame-input replay |
| UTEP vs. Air Force | Winner | forecast-only preseason stack | Nov 20, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UTEP vs. Air Force | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 20, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UTEP vs. Air Force | Total | team_h84_s8_m2 | Nov 20, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Mexico vs. Wyoming | Score forecast | V148 football ridge, local score distribution | Input Nov 20, 17:00:00 PT | — | archived pregame-input replay |
| New Mexico vs. Wyoming | Winner | forecast-only preseason stack | Nov 20, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Mexico vs. Wyoming | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 20, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Mexico vs. Wyoming | Total | team_h84_s8_m2 | Nov 20, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Vanderbilt vs. Florida | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 08:00:00 PT | — | archived pregame-input replay |
| Vanderbilt vs. Florida | Winner | forecast-only preseason stack | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Vanderbilt vs. Florida | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Vanderbilt vs. Florida | Total | team_h84_s8_m2 | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wofford vs. Ole Miss | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 08:00:00 PT | — | archived pregame-input replay |
| Wofford vs. Ole Miss | Winner | forecast-only preseason stack | Nov 21, 08:40:30 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Wofford vs. Ole Miss | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wofford vs. Ole Miss | Total | team_h84_s8_m2 | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| BYU vs. Kansas | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 08:00:00 PT | — | archived pregame-input replay |
| BYU vs. Kansas | Winner | forecast-only preseason stack | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| BYU vs. Kansas | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| BYU vs. Kansas | Total | team_h84_s8_m2 | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Colorado vs. Cincinnati | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 08:00:00 PT | — | archived pregame-input replay |
| Colorado vs. Cincinnati | Winner | forecast-only preseason stack | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Colorado vs. Cincinnati | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Colorado vs. Cincinnati | Total | team_h84_s8_m2 | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Syracuse vs. Boston College | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 08:00:00 PT | — | archived pregame-input replay |
| Syracuse vs. Boston College | Winner | forecast-only preseason stack | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Syracuse vs. Boston College | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Syracuse vs. Boston College | Total | team_h84_s8_m2 | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wake Forest vs. Georgia Tech | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 08:00:00 PT | — | archived pregame-input replay |
| Wake Forest vs. Georgia Tech | Winner | forecast-only preseason stack | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wake Forest vs. Georgia Tech | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wake Forest vs. Georgia Tech | Total | team_h84_s8_m2 | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northwestern vs. Minnesota | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 08:00:00 PT | — | archived pregame-input replay |
| Northwestern vs. Minnesota | Winner | forecast-only preseason stack | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northwestern vs. Minnesota | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northwestern vs. Minnesota | Total | team_h84_s8_m2 | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ohio State vs. Nebraska | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 08:00:00 PT | — | archived pregame-input replay |
| Ohio State vs. Nebraska | Winner | forecast-only preseason stack | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ohio State vs. Nebraska | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ohio State vs. Nebraska | Total | team_h84_s8_m2 | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wisconsin vs. Purdue | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 08:00:00 PT | — | archived pregame-input replay |
| Wisconsin vs. Purdue | Winner | forecast-only preseason stack | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wisconsin vs. Purdue | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wisconsin vs. Purdue | Total | team_h84_s8_m2 | Nov 21, 08:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| East Carolina vs. Army | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 08:00:00 PT | — | archived pregame-input replay |
| East Carolina vs. Army | Winner | forecast-only preseason stack | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| East Carolina vs. Army | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| East Carolina vs. Army | Total | team_h84_s8_m2 | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Memphis vs. Navy | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 08:00:00 PT | — | archived pregame-input replay |
| Memphis vs. Navy | Winner | forecast-only preseason stack | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Memphis vs. Navy | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Memphis vs. Navy | Total | team_h84_s8_m2 | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Texas vs. Tulane | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 08:00:00 PT | — | archived pregame-input replay |
| North Texas vs. Tulane | Winner | forecast-only preseason stack | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Texas vs. Tulane | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Texas vs. Tulane | Total | team_h84_s8_m2 | Nov 21, 08:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| North Carolina vs. Virginia | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 08:30:00 PT | — | archived pregame-input replay |
| North Carolina vs. Virginia | Winner | forecast-only preseason stack | Nov 21, 09:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Carolina vs. Virginia | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 09:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| North Carolina vs. Virginia | Total | team_h84_s8_m2 | Nov 21, 09:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tennessee Tech vs. Mississippi State | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 09:00:00 PT | — | archived pregame-input replay |
| Tennessee Tech vs. Mississippi State | Winner | forecast-only preseason stack | Nov 21, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tennessee Tech vs. Mississippi State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tennessee Tech vs. Mississippi State | Total | team_h84_s8_m2 | Nov 21, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Houston vs. West Virginia | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 09:00:00 PT | — | archived pregame-input replay |
| Houston vs. West Virginia | Winner | forecast-only preseason stack | Nov 21, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Houston vs. West Virginia | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Houston vs. West Virginia | Total | team_h84_s8_m2 | Nov 21, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Western Kentucky vs. Liberty | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 09:00:00 PT | — | archived pregame-input replay |
| Western Kentucky vs. Liberty | Winner | forecast-only preseason stack | Nov 21, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Western Kentucky vs. Liberty | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Western Kentucky vs. Liberty | Total | team_h84_s8_m2 | Nov 21, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Chattanooga vs. Alabama | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 10:00:00 PT | — | archived pregame-input replay |
| Chattanooga vs. Alabama | Winner | forecast-only preseason stack | Nov 21, 10:40:31 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Chattanooga vs. Alabama | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Chattanooga vs. Alabama | Total | team_h84_s8_m2 | Nov 21, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Charlotte vs. Tulsa | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 10:00:00 PT | — | archived pregame-input replay |
| Charlotte vs. Tulsa | Winner | forecast-only preseason stack | Nov 21, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Charlotte vs. Tulsa | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Charlotte vs. Tulsa | Total | team_h84_s8_m2 | Nov 21, 10:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Missouri State vs. Jacksonville State | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 10:00:00 PT | — | archived pregame-input replay |
| Missouri State vs. Jacksonville State | Winner | forecast-only preseason stack | Nov 21, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Missouri State vs. Jacksonville State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Missouri State vs. Jacksonville State | Total | team_h84_s8_m2 | Nov 21, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Middle Tennessee vs. Sam Houston | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 10:00:00 PT | — | archived pregame-input replay |
| Middle Tennessee vs. Sam Houston | Winner | forecast-only preseason stack | Nov 21, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Middle Tennessee vs. Sam Houston | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Middle Tennessee vs. Sam Houston | Total | team_h84_s8_m2 | Nov 21, 10:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Iowa vs. Illinois | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 10:30:00 PT | — | archived pregame-input replay |
| Iowa vs. Illinois | Winner | forecast-only preseason stack | Nov 21, 11:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Iowa vs. Illinois | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 11:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Iowa vs. Illinois | Total | team_h84_s8_m2 | Nov 21, 11:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| South Florida vs. Florida Atlantic | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 10:30:00 PT | — | archived pregame-input replay |
| South Florida vs. Florida Atlantic | Winner | forecast-only preseason stack | Nov 21, 11:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Florida vs. Florida Atlantic | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 11:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| South Florida vs. Florida Atlantic | Total | team_h84_s8_m2 | Nov 21, 11:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| UL Monroe vs. App State | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 10:30:00 PT | — | archived pregame-input replay |
| UL Monroe vs. App State | Winner | forecast-only preseason stack | Nov 21, 11:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UL Monroe vs. App State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 11:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| UL Monroe vs. App State | Total | team_h84_s8_m2 | Nov 21, 11:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Coastal Carolina vs. Louisiana | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 11:00:00 PT | — | archived pregame-input replay |
| Coastal Carolina vs. Louisiana | Winner | forecast-only preseason stack | Nov 21, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Coastal Carolina vs. Louisiana | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 11:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Coastal Carolina vs. Louisiana | Total | team_h84_s8_m2 | Nov 21, 11:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Delaware vs. New Mexico State | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 11:00:00 PT | — | archived pregame-input replay |
| Delaware vs. New Mexico State | Winner | forecast-only preseason stack | Nov 21, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Delaware vs. New Mexico State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Delaware vs. New Mexico State | Total | team_h84_s8_m2 | Nov 21, 11:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Florida International vs. Kennesaw State | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 11:00:00 PT | — | archived pregame-input replay |
| Florida International vs. Kennesaw State | Winner | forecast-only preseason stack | Nov 21, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida International vs. Kennesaw State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 11:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Florida International vs. Kennesaw State | Total | team_h84_s8_m2 | Nov 21, 11:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Samford vs. Auburn | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 11:30:00 PT | — | archived pregame-input replay |
| Samford vs. Auburn | Winner | forecast-only preseason stack | Nov 21, 12:10:02 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Samford vs. Auburn | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Samford vs. Auburn | Total | team_h84_s8_m2 | Nov 21, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| LSU vs. Tennessee | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 11:30:00 PT | — | archived pregame-input replay |
| LSU vs. Tennessee | Winner | forecast-only preseason stack | Nov 21, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| LSU vs. Tennessee | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| LSU vs. Tennessee | Total | team_h84_s8_m2 | Nov 21, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas vs. Texas | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 11:30:00 PT | — | archived pregame-input replay |
| Arkansas vs. Texas | Winner | forecast-only preseason stack | Nov 21, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas vs. Texas | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas vs. Texas | Total | team_h84_s8_m2 | Nov 21, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas Tech vs. Baylor | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 11:30:00 PT | — | archived pregame-input replay |
| Texas Tech vs. Baylor | Winner | forecast-only preseason stack | Nov 21, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas Tech vs. Baylor | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Texas Tech vs. Baylor | Total | team_h84_s8_m2 | Nov 21, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| NC State vs. Florida State | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 11:30:00 PT | — | archived pregame-input replay |
| NC State vs. Florida State | Winner | forecast-only preseason stack | Nov 21, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| NC State vs. Florida State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| NC State vs. Florida State | Total | team_h84_s8_m2 | Nov 21, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UCLA vs. Michigan | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 11:30:00 PT | — | archived pregame-input replay |
| UCLA vs. Michigan | Winner | forecast-only preseason stack | Nov 21, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UCLA vs. Michigan | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UCLA vs. Michigan | Total | team_h84_s8_m2 | Nov 21, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Rutgers vs. Penn State | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 11:30:00 PT | — | archived pregame-input replay |
| Rutgers vs. Penn State | Winner | forecast-only preseason stack | Nov 21, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Rutgers vs. Penn State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Rutgers vs. Penn State | Total | team_h84_s8_m2 | Nov 21, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Indiana vs. Washington | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 11:30:00 PT | — | archived pregame-input replay |
| Indiana vs. Washington | Winner | forecast-only preseason stack | Nov 21, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Indiana vs. Washington | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Indiana vs. Washington | Total | team_h84_s8_m2 | Nov 21, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Old Dominion vs. UConn | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 11:30:00 PT | — | archived pregame-input replay |
| Old Dominion vs. UConn | Winner | forecast-only preseason stack | Nov 21, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| Old Dominion vs. UConn | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Old Dominion vs. UConn | Total | team_h84_s8_m2 | Nov 21, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Texas A&amp;M vs. Oklahoma | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 11:45:00 PT | — | archived pregame-input replay |
| Texas A&amp;M vs. Oklahoma | Winner | forecast-only preseason stack | Nov 21, 12:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas A&amp;M vs. Oklahoma | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 12:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas A&amp;M vs. Oklahoma | Total | team_h84_s8_m2 | Nov 21, 12:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northern Illinois vs. North Dakota State | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 12:00:00 PT | — | archived pregame-input replay |
| Northern Illinois vs. North Dakota State | Winner | forecast-only preseason stack | Nov 21, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northern Illinois vs. North Dakota State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northern Illinois vs. North Dakota State | Total | team_h84_s8_m2 | Nov 21, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia Southern vs. Troy | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 12:00:00 PT | — | archived pregame-input replay |
| Georgia Southern vs. Troy | Winner | forecast-only preseason stack | Nov 21, 12:44:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| Georgia Southern vs. Troy | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia Southern vs. Troy | Total | team_h84_s8_m2 | Nov 21, 12:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Georgia State vs. Marshall | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 12:00:00 PT | — | archived pregame-input replay |
| Georgia State vs. Marshall | Winner | forecast-only preseason stack | Nov 21, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia State vs. Marshall | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia State vs. Marshall | Total | team_h84_s8_m2 | Nov 21, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Alabama vs. Southern Miss | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 12:00:00 PT | — | archived pregame-input replay |
| South Alabama vs. Southern Miss | Winner | forecast-only preseason stack | Nov 21, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Alabama vs. Southern Miss | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Alabama vs. Southern Miss | Total | team_h84_s8_m2 | Nov 21, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Washington State vs. Texas State | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 14:00:00 PT | — | archived pregame-input replay |
| Washington State vs. Texas State | Winner | forecast-only preseason stack | Nov 21, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Washington State vs. Texas State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Washington State vs. Texas State | Total | team_h84_s8_m2 | Nov 21, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Maryland vs. USC | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 14:15:00 PT | — | archived pregame-input replay |
| Maryland vs. USC | Winner | forecast-only preseason stack | Nov 21, 15:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Maryland vs. USC | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 15:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Maryland vs. USC | Total | team_h84_s8_m2 | Nov 21, 15:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arizona vs. Kansas State | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 15:00:00 PT | — | archived pregame-input replay |
| Arizona vs. Kansas State | Winner | forecast-only preseason stack | Nov 21, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arizona vs. Kansas State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arizona vs. Kansas State | Total | team_h84_s8_m2 | Nov 21, 15:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Virginia Tech vs. Miami | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 15:00:00 PT | — | archived pregame-input replay |
| Virginia Tech vs. Miami | Winner | forecast-only preseason stack | Nov 21, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Virginia Tech vs. Miami | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Virginia Tech vs. Miami | Total | team_h84_s8_m2 | Nov 21, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UNLV vs. San José State | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 15:00:00 PT | — | archived pregame-input replay |
| UNLV vs. San José State | Winner | forecast-only preseason stack | Nov 21, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UNLV vs. San José State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UNLV vs. San José State | Total | team_h84_s8_m2 | Nov 21, 15:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Arkansas State vs. Louisiana Tech | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 15:00:00 PT | — | archived pregame-input replay |
| Arkansas State vs. Louisiana Tech | Winner | forecast-only preseason stack | Nov 21, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas State vs. Louisiana Tech | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas State vs. Louisiana Tech | Total | team_h84_s8_m2 | Nov 21, 15:44:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| Kentucky vs. Missouri | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 15:30:00 PT | — | archived pregame-input replay |
| Kentucky vs. Missouri | Winner | forecast-only preseason stack | Nov 21, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kentucky vs. Missouri | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kentucky vs. Missouri | Total | team_h84_s8_m2 | Nov 21, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Georgia vs. South Carolina | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 15:30:00 PT | — | archived pregame-input replay |
| Georgia vs. South Carolina | Winner | forecast-only preseason stack | Nov 21, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia vs. South Carolina | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Georgia vs. South Carolina | Total | team_h84_s8_m2 | Nov 21, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Pittsburgh vs. Louisville | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 15:30:00 PT | — | archived pregame-input replay |
| Pittsburgh vs. Louisville | Winner | forecast-only preseason stack | Nov 21, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Pittsburgh vs. Louisville | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Pittsburgh vs. Louisville | Total | team_h84_s8_m2 | Nov 21, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| SMU vs. Notre Dame | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 15:30:00 PT | — | archived pregame-input replay |
| SMU vs. Notre Dame | Winner | forecast-only preseason stack | Nov 21, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| SMU vs. Notre Dame | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| SMU vs. Notre Dame | Total | team_h84_s8_m2 | Nov 21, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Stanford vs. California | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 15:30:00 PT | — | archived pregame-input replay |
| Stanford vs. California | Winner | forecast-only preseason stack | Nov 21, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Stanford vs. California | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Stanford vs. California | Total | team_h84_s8_m2 | Nov 21, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Colorado State vs. Fresno State | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 15:30:00 PT | — | archived pregame-input replay |
| Colorado State vs. Fresno State | Winner | forecast-only preseason stack | Nov 21, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Colorado State vs. Fresno State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 16:10:18 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Colorado State vs. Fresno State | Total | team_h84_s8_m2 | Nov 21, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| UTSA vs. UAB | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 16:00:00 PT | — | archived pregame-input replay |
| UTSA vs. UAB | Winner | forecast-only preseason stack | Nov 21, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UTSA vs. UAB | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UTSA vs. UAB | Total | team_h84_s8_m2 | Nov 21, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Utah vs. TCU | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 17:00:00 PT | — | archived pregame-input replay |
| Utah vs. TCU | Winner | forecast-only preseason stack | Nov 21, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Utah vs. TCU | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Utah vs. TCU | Total | team_h84_s8_m2 | Nov 21, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| San Diego State vs. Boise State | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 17:30:00 PT | — | archived pregame-input replay |
| San Diego State vs. Boise State | Winner | forecast-only preseason stack | Nov 21, 18:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| San Diego State vs. Boise State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 18:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| San Diego State vs. Boise State | Total | team_h84_s8_m2 | Nov 21, 18:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Oklahoma State vs. Arizona State | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 18:15:00 PT | — | archived pregame-input replay |
| Oklahoma State vs. Arizona State | Winner | forecast-only preseason stack | Nov 21, 19:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oklahoma State vs. Arizona State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 19:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oklahoma State vs. Arizona State | Total | team_h84_s8_m2 | Nov 21, 19:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Utah State vs. Oregon State | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 18:30:00 PT | — | archived pregame-input replay |
| Utah State vs. Oregon State | Winner | forecast-only preseason stack | Nov 21, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Utah State vs. Oregon State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Utah State vs. Oregon State | Total | team_h84_s8_m2 | Nov 21, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Hawai&#x27;i vs. Nevada | Score forecast | V148 football ridge, local score distribution | Input Nov 21, 18:30:00 PT | — | archived pregame-input replay |
| Hawai&#x27;i vs. Nevada | Winner | forecast-only preseason stack | Nov 21, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Hawai&#x27;i vs. Nevada | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 21, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Hawai&#x27;i vs. Nevada | Total | team_h84_s8_m2 | Nov 21, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |

| Eastern Michigan vs. Western Michigan | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 17, 14:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Ball State vs. Ohio | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 17, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Miami (OH) vs. Kent State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 17, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Akron vs. Massachusetts | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 18, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Central Michigan vs. Buffalo | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 18, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Rice vs. Temple | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 19, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Iowa State vs. UCF | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 20, 14:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Clemson vs. Duke | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 20, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Bowling Green vs. Toledo | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 20, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Oregon vs. Michigan State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 20, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UTEP vs. Air Force | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 20, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| New Mexico vs. Wyoming | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 20, 17:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Vanderbilt vs. Florida | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Wofford vs. Ole Miss | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| BYU vs. Kansas | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Colorado vs. Cincinnati | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Syracuse vs. Boston College | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Wake Forest vs. Georgia Tech | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Northwestern vs. Minnesota | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Ohio State vs. Nebraska | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Wisconsin vs. Purdue | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| East Carolina vs. Army | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Memphis vs. Navy | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| North Texas vs. Tulane | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| North Carolina vs. Virginia | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 08:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Tennessee Tech vs. Mississippi State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 09:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Houston vs. West Virginia | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 09:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Western Kentucky vs. Liberty | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 09:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Chattanooga vs. Alabama | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 10:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Charlotte vs. Tulsa | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 10:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Missouri State vs. Jacksonville State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 10:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Middle Tennessee vs. Sam Houston | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 10:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Iowa vs. Illinois | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 10:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| South Florida vs. Florida Atlantic | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 10:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UL Monroe vs. App State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 10:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Coastal Carolina vs. Louisiana | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 11:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Delaware vs. New Mexico State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 11:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Florida International vs. Kennesaw State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 11:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Samford vs. Auburn | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| LSU vs. Tennessee | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Arkansas vs. Texas | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Texas Tech vs. Baylor | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| NC State vs. Florida State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UCLA vs. Michigan | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Rutgers vs. Penn State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Indiana vs. Washington | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Old Dominion vs. UConn | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Texas A&amp;M vs. Oklahoma | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 11:45:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Northern Illinois vs. North Dakota State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 12:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Georgia Southern vs. Troy | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 12:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Georgia State vs. Marshall | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 12:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| South Alabama vs. Southern Miss | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 12:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Washington State vs. Texas State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 14:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Maryland vs. USC | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 14:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Arizona vs. Kansas State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Virginia Tech vs. Miami | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UNLV vs. San José State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Arkansas State vs. Louisiana Tech | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Kentucky vs. Missouri | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Georgia vs. South Carolina | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Pittsburgh vs. Louisville | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| SMU vs. Notre Dame | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Stanford vs. California | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Colorado State vs. Fresno State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UTSA vs. UAB | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Utah vs. TCU | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 17:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| San Diego State vs. Boise State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 17:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Oklahoma State vs. Arizona State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 18:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Utah State vs. Oregon State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 18:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Hawai&#x27;i vs. Nevada | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 21, 18:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |

</details>

Selected model and Kalshi each choose a side on the same contract. The projected scores use the score source shown in the clock table. A missing pair remains in the fixture count.

[All weeks](README.md) · [Previous week](week-11.md) · [Next week](week-13.md)

</details>
