# Week 7 · Regular season

[Open the live cutoff dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Top five with features and decision rules](horizon-top-five.csv) · [Every contract, issue and coverage gap](horizon-fixtures.csv)

| Forecast cutoff | Market | Season-selected policy | Correct / graded | Accuracy | Matched Kalshi | Missing finals | More correct for 70% |
|---|---|---|---:|---:|---:|---:|---:|
| T−5 days | Winner | interactions ExtraTrees from 2020 · 25% football blend | 40/55 | 72.73% | 40/55 | 7 | 0 |
| T−5 days | Spread | book and form ridge from 2020 · 51.5% confidence gate | 27/45 | 60.00% | 24/45 | 17 | 5 |
| T−5 days | Total | book and form ridge from 2020 · score means | 29/47 | 61.70% | 20/47 | 15 | 4 |
| T−1 day | Winner | Joint score law with current and earlier prices | 45/62 | 72.58% | 43/62 | 0 | 0 |
| T−1 day | Spread | Earlier-week native-price gradient boosting · 50% residual correction | 30/57 | 52.63% | 28/57 | 5 | 10 |
| T−1 day | Total | book and form ExtraTrees from 2020 · reverse local curve | 33/62 | 53.23% | 29/62 | 0 | 11 |
| T−1 hour | Winner | football ExtraTrees from 2020 · 55% confidence gate | 43/62 | 69.35% | 43/62 | 0 | 1 |
| T−1 hour | Spread | interactions ExtraTrees from 2020 · global settlement probability | 31/57 | 54.39% | 25/57 | 5 | 9 |
| T−1 hour | Total | book and form ridge from 2020 · 51.5% confidence gate | 30/62 | 48.39% | 26/62 | 0 | 14 |
| Just before T−15 | Winner | forecast-only preseason stack | 43/62 | 69.35% | 43/62 | 0 | 1 |
| Just before T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 38/62 | 61.29% | 36/62 | 0 | 6 |
| Just before T−15 | Total | team_h84_s8_m2 | 34/62 | 54.84% | 29/62 | 0 | 10 |
| Exact T−15 | Winner | forecast-only preseason stack | 41/60 | 68.33% | 41/60 | 2 | 1 |
| Exact T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 26/40 | 65.00% | 27/40 | 22 | 2 |
| Exact T−15 | Total | earlier_season/pooled_opponents/ridge_2016 | 27/43 | 62.79% | 22/43 | 19 | 4 |

Season-selected rules stay fixed across weeks. The top-five file also ranks the policies on each week’s own contracts. Each total uses graded 2026 games and a matched Kalshi reference. Historical model choices are retrospective.

<details><summary>Earlier T−15 release and fixture evidence</summary>

[All weeks](README.md) · [Previous week](week-06.md) · [Next week](week-08.md)

2026-10-13 through 2026-10-17 Pacific · 62 fixtures · 62 finals · NCAA schedule.

| Market, same saved model | Latest at or before T−15 | Matched Kalshi | Exact T−15 | Matched Kalshi |
|---|---:|---:|---:|---:|
| Winner · Preseason winner stack | 43/62 | 43/62 | 41/60 | 41/60 |
| Spread · Confidence-gated joint margin | 35/62 | 36/62 | 24/40 | 27/40 |
| Total · Team scoring residual | 34/62 | 29/62 | 22/43 | 22/43 |


## Registered top five

<details><summary>Latest at or before T−15</summary>

| Market | Rank | Model and policy | Correct / graded | Accuracy | Matched Kalshi |
|---|---:|---|---:|---:|---:|
| Winner | 1 | Confidence-gated football ridge model · <code>conf_0800_curve__v153_qual_mask_joint148_football_ridge_since_2020_mask_form</code> | 46/62 | 74.2% | 43/62 |
| Winner | 2 | Score and market blend · <code>score_native_blend_75</code> | 45/62 | 72.6% | 43/62 |
| Winner | 2 | Football ridge model · <code>v153_qual_mask_joint148_football_ridge_since_2020_mask_form</code> | 45/62 | 72.6% | 43/62 |
| Winner | 2 | Confidence-gated score and market blend · <code>conf_0600_curve__score_native_blend_75</code> | 45/62 | 72.6% | 43/62 |
| Winner | 2 | Confidence-gated score and market blend · <code>conf_0650_curve__score_native_blend_75</code> | 45/62 | 72.6% | 43/62 |
| Spread | 1 | Earlier-settled model election · <code>weekly_shrunk_brier</code> | 43/62 | 69.4% | 36/62 |
| Spread | 1 | Earlier-settled model election · <code>weekly_shrunk_brier</code> | 43/62 | 69.4% | 36/62 |
| Spread | 3 | Confidence-gated football tree ensemble · <code>conf_0515_frozen_stack__v153_qual_mask_joint148_football_extra_trees_since_2020_mask_graph_form</code> | 42/62 | 67.7% | 36/62 |
| Spread | 3 | Archived football probability · <code>bowl4_all4_equal</code> | 42/62 | 67.7% | 36/62 |
| Spread | 3 | Archived football probability · <code>bowl4_all4_equal</code> | 42/62 | 67.7% | 36/62 |
| Total | 1 | Archived football probability · <code>earlier_season/best_opponent/native_control</code> | 39/62 | 62.9% | 29/62 |
| Total | 1 | Archived football probability · <code>earlier_week/best_opponent/native_control</code> | 39/62 | 62.9% | 29/62 |
| Total | 1 | Archived football probability · <code>earlier_week/best_opponent/nfl_total_transfer</code> | 39/62 | 62.9% | 29/62 |
| Total | 4 | Confidence-gated football tree ensemble · <code>conf_0525_curve__trees2020_point</code> | 38/62 | 61.3% | 29/62 |
| Total | 4 | Confidence-gated football tree ensemble · <code>conf_0525_frozen_stack__trees2020_point</code> | 38/62 | 61.3% | 29/62 |

</details>

<details><summary>Verified exact T−15</summary>

| Market | Rank | Model and policy | Correct / graded | Accuracy | Matched Kalshi |
|---|---:|---|---:|---:|---:|
| Winner | 1 | Confidence-gated football ridge model · <code>conf_0800_curve__v153_qual_mask_joint148_football_ridge_since_2020_mask_form</code> | 44/60 | 73.3% | 41/60 |
| Winner | 2 | Score and market blend · <code>score_native_blend_75</code> | 43/60 | 71.7% | 41/60 |
| Winner | 2 | Football ridge model · <code>v153_qual_mask_joint148_football_ridge_since_2020_mask_form</code> | 43/60 | 71.7% | 41/60 |
| Winner | 2 | Confidence-gated score and market blend · <code>conf_0600_curve__score_native_blend_75</code> | 43/60 | 71.7% | 41/60 |
| Winner | 2 | Confidence-gated score and market blend · <code>conf_0650_curve__score_native_blend_75</code> | 43/60 | 71.7% | 41/60 |
| Spread | 1 | Earlier-settled model election · <code>weekly_shrunk_brier</code> | 30/40 | 75.0% | 27/40 |
| Spread | 1 | Earlier-settled model election · <code>weekly_shrunk_brier</code> | 30/40 | 75.0% | 27/40 |
| Spread | 3 | Archived football probability · <code>bowl4_all4_equal</code> | 29/40 | 72.5% | 27/40 |
| Spread | 3 | Archived football probability · <code>bowl4_all4_equal</code> | 29/40 | 72.5% | 27/40 |
| Spread | 5 | Confidence-gated football ridge model · <code>conf_0515_frozen_stack__v153_qual_mask_joint148_football_ridge_since_2016_mask_graph</code> | 28/40 | 70.0% | 27/40 |
| Total | 1 | Confidence-gated football tree ensemble · <code>conf_0525_curve__trees2020_point</code> | 29/43 | 67.4% | 22/43 |
| Total | 1 | Confidence-gated football tree ensemble · <code>conf_0525_frozen_stack__trees2020_point</code> | 29/43 | 67.4% | 22/43 |
| Total | 1 | Archived football probability · <code>earlier_season/best_opponent/native_control</code> | 29/43 | 67.4% | 22/43 |
| Total | 1 | Archived football probability · <code>earlier_week/best_opponent/native_control</code> | 29/43 | 67.4% | 22/43 |
| Total | 1 | Archived football probability · <code>earlier_week/best_opponent/nfl_total_transfer</code> | 29/43 | 67.4% | 22/43 |

</details>

Each entry represents a distinct full-season set of signed calls. The dashboard gives input features, policy rules, registration aliases and the number tied at fifth. Scores use held 2026 outcomes. [Live FBS dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Whole-season top five](top-five.csv)

## All games

| Game and kickoff | Final score or status | Reviewed spread-model points and earlier forecast | Winner pick | Signed spread pick | Total pick |
|---|---|---|---|---|---|
| Delaware vs. Middle Tennessee · Oct 13, 16:00:00 PT | 30–33 (away–home) | Delaware 26.2 · Middle Tennessee 24.7 · <details><summary>Earlier score forecast</summary>Delaware 23.5 · Middle Tennessee 27.9 · Middle Tennessee 59.6% · Earlier score model · V148 football ridge, local score distribution</details> | Middle Tennessee · correct | Delaware -1.5 · wrong | Under 48.5 · wrong |
| Florida International vs. Jacksonville State · Oct 13, 17:00:00 PT | 24–27 (away–home) | Florida International 20.8 · Jacksonville State 25.0 · <details><summary>Earlier score forecast</summary>Florida International 19.5 · Jacksonville State 29.1 · Jacksonville State 72.0% · Earlier score model · V148 football ridge, local score distribution</details> | Jacksonville State · correct | Jacksonville State -2.5 · correct | Under 44.5 · wrong |
| Kennesaw State vs. Missouri State · Oct 14, 16:30:00 PT | 21–24 (away–home) | Kennesaw State 27.9 · Missouri State 25.4 · <details><summary>Earlier score forecast</summary>Kennesaw State 24.3 · Missouri State 26.7 · Missouri State 55.3% · Earlier score model · V148 football ridge, local score distribution</details> | Kennesaw State · wrong | Missouri State +2.5 · correct | Under 52.5 · correct |
| Western Kentucky vs. Sam Houston · Oct 14, 17:00:00 PT | 16–3 (away–home) | Western Kentucky 27.8 · Sam Houston 26.9 · <details><summary>Earlier score forecast</summary>Western Kentucky 26.1 · Sam Houston 28.0 · Western Kentucky 51.2% · Earlier score model · V148 football ridge, local score distribution</details> | Sam Houston · wrong | Western Kentucky +1.5 · correct | Under 53.5 · correct |
| East Carolina vs. UAB · Oct 15, 16:30:00 PT | 17–30 (away–home) | East Carolina 27.4 · UAB 23.8 · <details><summary>Earlier score forecast</summary>East Carolina 28.2 · UAB 22.3 · East Carolina 62.7% · Earlier score model · V148 football ridge, local score distribution</details> | East Carolina · wrong | UAB +5.5 · correct | Under 50.5 · correct |
| Georgia Southern vs. Old Dominion · Oct 15, 16:30:00 PT | 23–15 (away–home) | Georgia Southern 24.6 · Old Dominion 22.7 · <details><summary>Earlier score forecast</summary>Georgia Southern 24.6 · Old Dominion 27.1 · Old Dominion 51.2% · Earlier score model · V148 football ridge, local score distribution</details> | Georgia Southern · correct | Old Dominion +3.5 · wrong | Under 45.5 · correct |
| Colorado State vs. Texas State · Oct 15, 17:00:00 PT | 27–66 (away–home) | Colorado State 26.2 · Texas State 41.7 · <details><summary>Earlier score forecast</summary>Colorado State 26.8 · Texas State 41.3 · Texas State 84.5% · Earlier score model · V148 football ridge, local score distribution</details> | Texas State · correct | Texas State -14.5 · correct | Over 69.5 · correct |
| Memphis vs. Tulane · Oct 16, 16:30:00 PT | 17–31 (away–home) | Memphis 29.9 · Tulane 24.8 · <details><summary>Earlier score forecast</summary>Memphis 27.4 · Tulane 23.8 · Memphis 60.2% · Earlier score model · V148 football ridge, local score distribution</details> | Memphis · wrong | Tulane +6.5 · correct | Over 55.5 · wrong |
| Washington vs. Purdue · Oct 16, 17:00:00 PT | 38–26 (away–home) | Washington 23.8 · Purdue 27.6 · <details><summary>Earlier score forecast</summary>Washington 30.8 · Purdue 21.8 · Washington 73.9% · Earlier score model · V148 football ridge, local score distribution</details> | Purdue · wrong | Washington +3.5 · correct | Over 50.5 · correct |
| App State vs. Coastal Carolina · Oct 16, 17:00:00 PT | 35–32 (away–home) | App State 25.3 · Coastal Carolina 24.6 · <details><summary>Earlier score forecast</summary>App State 27.5 · Coastal Carolina 27.1 · App State 60.2% · Earlier score model · V148 football ridge, local score distribution</details> | Coastal Carolina · wrong | Coastal Carolina +1.5 · wrong | Under 48.5 · wrong |
| Mississippi State vs. LSU · Oct 17, 09:00:00 PT | 0–31 (away–home) | Mississippi State 17.5 · LSU 37.3 · <details><summary>Earlier score forecast</summary>Mississippi State 21.6 · LSU 37.5 · LSU 87.6% · Earlier score model · V148 football ridge, local score distribution</details> | LSU · correct | LSU -17.5 · correct | Over 57.5 · wrong |
| Florida vs. Texas · Oct 17, 09:00:00 PT | 27–24 (away–home) | Florida 19.8 · Texas 32.1 · <details><summary>Earlier score forecast</summary>Florida 22.0 · Texas 32.3 · Texas 71.4% · Earlier score model · V148 football ridge, local score distribution</details> | Texas · wrong | Texas -11.5 · wrong | Over 51.5 · wrong |
| Cincinnati vs. West Virginia · Oct 17, 09:00:00 PT | 42–45 (away–home) | Cincinnati 29.6 · West Virginia 32.8 · <details><summary>Earlier score forecast</summary>Cincinnati 28.9 · West Virginia 31.9 · West Virginia 53.7% · Earlier score model · V148 football ridge, local score distribution</details> | West Virginia · correct | West Virginia -1.5 · correct | Over 63.5 · correct |
| Kansas vs. Kansas State · Oct 17, 09:00:00 PT | 24–35 (away–home) | Kansas 25.2 · Kansas State 30.2 · <details><summary>Earlier score forecast</summary>Kansas 23.3 · Kansas State 33.3 · Kansas State 68.6% · Earlier score model · V148 football ridge, local score distribution</details> | Kansas State · correct | Kansas State -2.5 · correct | Over 55.5 · correct |
| Charleston Southern vs. Clemson · Oct 17, 09:00:00 PT | 0–37 (away–home) | Charleston Southern 7.5 · Clemson 50.8 · <details><summary>Earlier score forecast</summary>Charleston Southern 1.6 · Clemson 45.2 · Clemson 99.4% · Earlier score model · V148 football ridge, local score distribution</details> | Clemson · correct | Charleston Southern +43.5 · correct | Under 54.5 · correct |
| Pittsburgh vs. Boston College · Oct 17, 09:00:00 PT | 21–27 (away–home) | Pittsburgh 24.2 · Boston College 19.8 · <details><summary>Earlier score forecast</summary>Pittsburgh 29.8 · Boston College 18.5 · Pittsburgh 75.5% · Earlier score model · V148 football ridge, local score distribution</details> | Pittsburgh · wrong | Boston College +6.5 · correct | Under 43.5 · wrong |
| Virginia vs. SMU · Oct 17, 09:00:00 PT | 13–23 (away–home) | Virginia 20.8 · SMU 31.6 · <details><summary>Earlier score forecast</summary>Virginia 22.5 · SMU 30.5 · SMU 65.2% · Earlier score model · V148 football ridge, local score distribution</details> | SMU · correct | SMU -9.5 · correct | Under 52.5 · correct |
| Ohio State vs. Indiana · Oct 17, 09:00:00 PT | 19–15 (away–home) | Ohio State 25.8 · Indiana 24.4 · <details><summary>Earlier score forecast</summary>Ohio State 23.5 · Indiana 27.9 · Indiana 59.3% · Earlier score model · V148 football ridge, local score distribution</details> | Ohio State · correct | Indiana +2.5 · wrong | Over 49.5 · wrong |
| Northwestern vs. Michigan State · Oct 17, 09:00:00 PT | 24–21 (away–home) | Northwestern 28.6 · Michigan State 22.2 · <details><summary>Earlier score forecast</summary>Northwestern 25.6 · Michigan State 19.1 · Northwestern 59.9% · Earlier score model · V148 football ridge, local score distribution</details> | Northwestern · correct | Michigan State +7.5 · correct | Over 49.5 · wrong |
| Florida Atlantic vs. Army · Oct 17, 09:00:00 PT | 24–56 (away–home) | Florida Atlantic 25.8 · Army 29.3 · <details><summary>Earlier score forecast</summary>Florida Atlantic 21.3 · Army 35.2 · Army 83.5% · Earlier score model · V148 football ridge, local score distribution</details> | Army · correct | Army -1.5 · correct | Over 55.5 · correct |
| Ball State vs. Bowling Green · Oct 17, 09:00:00 PT | 32–31 (away–home) | Ball State 20.5 · Bowling Green 27.8 · <details><summary>Earlier score forecast</summary>Ball State 20.0 · Bowling Green 28.1 · Bowling Green 71.7% · Earlier score model · V148 football ridge, local score distribution</details> | Bowling Green · wrong | Bowling Green -6.5 · wrong | Over 45.5 · correct |
| Georgia State vs. James Madison · Oct 17, 09:00:00 PT | 22–49 (away–home) | Georgia State 23.6 · James Madison 33.0 · <details><summary>Earlier score forecast</summary>Georgia State 17.5 · James Madison 42.3 · James Madison 95.3% · Earlier score model · V148 football ridge, local score distribution</details> | James Madison · correct | James Madison -7.5 · correct | Under 57.5 · wrong |
| Rutgers vs. Maryland · Oct 17, 09:30:00 PT | 37–30 (away–home) | Rutgers 24.4 · Maryland 31.1 · <details><summary>Earlier score forecast</summary>Rutgers 25.4 · Maryland 31.9 · Maryland 58.4% · Earlier score model · V148 football ridge, local score distribution</details> | Maryland · wrong | Maryland -5.5 · wrong | Over 56.5 · correct |
| The Citadel vs. Texas A&amp;M · Oct 17, 10:00:00 PT | 0–41 (away–home) | The Citadel 14.7 · Texas A&amp;M 42.9 · <details><summary>Earlier score forecast</summary>The Citadel 10.3 · Texas A&amp;M 47.0 · Texas A&amp;M 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Texas A&amp;M · correct | The Citadel +45.5 · correct | Over 54.5 · wrong |
| Charlotte vs. Temple · Oct 17, 10:00:00 PT | 38–31 (away–home) | Charlotte 14.6 · Temple 32.5 · <details><summary>Earlier score forecast</summary>Charlotte 15.6 · Temple 36.5 · Temple 94.1% · Earlier score model · V148 football ridge, local score distribution</details> | Temple · wrong | Temple -17.5 · wrong | Under 47.5 · wrong |
| Massachusetts vs. Buffalo · Oct 17, 10:00:00 PT | 18–25 (away–home) | Massachusetts 18.6 · Buffalo 25.9 · <details><summary>Earlier score forecast</summary>Massachusetts 23.8 · Buffalo 29.3 · Buffalo 59.9% · Earlier score model · V148 football ridge, local score distribution</details> | Buffalo · correct | Buffalo -6.5 · correct | Over 42.5 · correct |
| Western Michigan vs. Central Michigan · Oct 17, 10:30:00 PT | 21–14 (away–home) | Western Michigan 25.2 · Central Michigan 18.8 · <details><summary>Earlier score forecast</summary>Western Michigan 24.9 · Central Michigan 19.9 · Western Michigan 56.8% · Earlier score model · V148 football ridge, local score distribution</details> | Western Michigan · correct | Central Michigan +7.5 · correct | Under 43.5 · correct |
| Auburn vs. Georgia · Oct 17, 12:30:00 PT | 27–24 (away–home) | Auburn 15.9 · Georgia 36.1 · <details><summary>Earlier score forecast</summary>Auburn 15.3 · Georgia 38.1 · Georgia 92.5% · Earlier score model · V148 football ridge, local score distribution</details> | Georgia · wrong | Georgia -18.5 · wrong | Over 49.5 · correct |
| Missouri vs. Ole Miss · Oct 17, 12:30:00 PT | 3–31 (away–home) | Missouri 26.3 · Ole Miss 31.9 · <details><summary>Earlier score forecast</summary>Missouri 26.5 · Ole Miss 30.3 · Ole Miss 57.1% · Earlier score model · V148 football ridge, local score distribution</details> | Ole Miss · correct | Ole Miss -3.5 · correct | Over 57.5 · wrong |
| Alabama vs. Tennessee · Oct 17, 12:30:00 PT | 10–26 (away–home) | Alabama 29.0 · Tennessee 22.7 · <details><summary>Earlier score forecast</summary>Alabama 31.4 · Tennessee 27.7 · Alabama 58.7% · Earlier score model · V148 football ridge, local score distribution</details> | Alabama · wrong | Tennessee +7.5 · correct | Under 50.5 · correct |
| Arizona State vs. Texas Tech · Oct 17, 12:30:00 PT | 25–53 (away–home) | Arizona State 16.8 · Texas Tech 34.3 · <details><summary>Earlier score forecast</summary>Arizona State 17.3 · Texas Tech 38.0 · Texas Tech 92.2% · Earlier score model · V148 football ridge, local score distribution</details> | Texas Tech · correct | Texas Tech -16.5 · correct | Over 49.5 · correct |
| Georgia Tech vs. Virginia Tech · Oct 17, 12:30:00 PT | 24–34 (away–home) | Georgia Tech 22.8 · Virginia Tech 32.8 · <details><summary>Earlier score forecast</summary>Georgia Tech 22.4 · Virginia Tech 33.2 · Virginia Tech 73.0% · Earlier score model · V148 football ridge, local score distribution</details> | Virginia Tech · correct | Virginia Tech -9.5 · correct | Over 55.5 · correct |
| North Carolina vs. Duke · Oct 17, 12:30:00 PT | 24–20 (away–home) | North Carolina 22.1 · Duke 26.0 · <details><summary>Earlier score forecast</summary>North Carolina 18.9 · Duke 32.2 · Duke 80.4% · Earlier score model · V148 football ridge, local score distribution</details> | Duke · wrong | Duke -2.5 · wrong | Over 46.5 · wrong |
| Penn State vs. Michigan · Oct 17, 12:30:00 PT | 18–21 (away–home) | Penn State 18.8 · Michigan 26.1 · <details><summary>Earlier score forecast</summary>Penn State 24.0 · Michigan 20.9 · Penn State 53.7% · Earlier score model · V148 football ridge, local score distribution</details> | Michigan · correct | Michigan -5.5 · wrong | Under 43.5 · correct |
| Northern Illinois vs. Wyoming · Oct 17, 12:30:00 PT | 23–41 (away–home) | Northern Illinois 17.1 · Wyoming 26.0 · <details><summary>Earlier score forecast</summary>Northern Illinois 17.1 · Wyoming 22.2 · Wyoming 71.1% · Earlier score model · V148 football ridge, local score distribution</details> | Wyoming · correct | Wyoming -7.5 · correct | Under 52.5 · wrong |
| UNLV vs. Air Force · Oct 17, 12:30:00 PT | 31–41 (away–home) | UNLV 25.1 · Air Force 25.2 · <details><summary>Earlier score forecast</summary>UNLV 26.2 · Air Force 25.7 · UNLV 60.2% · Earlier score model · V148 football ridge, local score distribution</details> | Air Force · correct | Air Force +1.5 · correct | Under 48.5 · wrong |
| Toledo vs. Eastern Michigan · Oct 17, 12:30:00 PT | 34–14 (away–home) | Toledo 29.5 · Eastern Michigan 23.7 · <details><summary>Earlier score forecast</summary>Toledo 34.0 · Eastern Michigan 22.0 · Toledo 84.2% · Earlier score model · V148 football ridge, local score distribution</details> | Toledo · correct | Eastern Michigan +7.5 · wrong | Over 51.5 · wrong |
| Akron vs. Miami (OH) · Oct 17, 12:30:00 PT | 14–34 (away–home) | Akron 19.1 · Miami (OH) 29.9 · <details><summary>Earlier score forecast</summary>Akron 18.7 · Miami (OH) 32.7 · Miami (OH) 80.4% · Earlier score model · V148 football ridge, local score distribution</details> | Miami (OH) · correct | Miami (OH) -7.5 · correct | Over 47.5 · correct |
| Tulsa vs. Rice · Oct 17, 13:30:00 PT | 38–17 (away–home) | Tulsa 25.7 · Rice 22.4 · <details><summary>Earlier score forecast</summary>Tulsa 25.1 · Rice 23.6 · Tulsa 55.9% · Earlier score model · V148 football ridge, local score distribution</details> | Tulsa · correct | Rice +4.5 · wrong | Under 46.5 · wrong |
| Troy vs. Louisiana · Oct 17, 14:00:00 PT | 6–33 (away–home) | Troy 23.0 · Louisiana 27.0 · <details><summary>Earlier score forecast</summary>Troy 21.0 · Louisiana 25.6 · Louisiana 68.0% · Earlier score model · V148 football ridge, local score distribution</details> | Louisiana · correct | Troy +3.5 · wrong | Under 49.5 · correct |
| Washington State vs. Oregon State · Oct 17, 15:00:00 PT | 30–48 (away–home) | Washington State 17.1 · Oregon State 36.4 · <details><summary>Earlier score forecast</summary>Washington State 20.1 · Oregon State 29.6 · Oregon State 71.4% · Earlier score model · V148 football ridge, local score distribution</details> | Oregon State · correct | Oregon State -17.5 · correct | Over 52.5 · correct |
| Arkansas vs. Vanderbilt · Oct 17, 16:00:00 PT | 31–21 (away–home) | Arkansas 21.6 · Vanderbilt 28.3 · <details><summary>Earlier score forecast</summary>Arkansas 20.6 · Vanderbilt 32.3 · Vanderbilt 71.7% · Earlier score model · V148 football ridge, local score distribution</details> | Vanderbilt · wrong | Vanderbilt -5.5 · wrong | Under 49.5 · wrong |
| TCU vs. Baylor · Oct 17, 16:00:00 PT | 17–6 (away–home) | TCU 23.0 · Baylor 28.9 · <details><summary>Earlier score forecast</summary>TCU 22.6 · Baylor 29.0 · Baylor 67.4% · Earlier score model · V148 football ridge, local score distribution</details> | Baylor · wrong | Baylor -3.5 · wrong | Under 50.5 · correct |
| Florida State vs. Miami · Oct 17, 16:00:00 PT | 35–43 (away–home) | Florida State 17.3 · Miami 38.0 · <details><summary>Earlier score forecast</summary>Florida State 14.9 · Miami 39.6 · Miami 94.4% · Earlier score model · V148 football ridge, local score distribution</details> | Miami · correct | Miami -20.5 · wrong | Over 56.5 · correct |
| Kent State vs. South Florida · Oct 17, 16:00:00 PT | 2–29 (away–home) | Kent State 13.2 · South Florida 34.3 · <details><summary>Earlier score forecast</summary>Kent State 9.5 · South Florida 40.7 · South Florida 98.4% · Earlier score model · V148 football ridge, local score distribution</details> | South Florida · correct | South Florida -20.5 · correct | Over 46.5 · wrong |
| Nevada vs. North Dakota State · Oct 17, 16:00:00 PT | 17–31 (away–home) | Nevada 14.3 · North Dakota State 29.7 · <details><summary>Earlier score forecast</summary>Nevada 11.2 · North Dakota State 34.8 · North Dakota State 93.5% · Earlier score model · V148 football ridge, local score distribution</details> | North Dakota State · correct | North Dakota State -13.5 · correct | Under 41.5 · wrong |
| Arkansas State vs. Southern Miss · Oct 17, 16:00:00 PT | 23–13 (away–home) | Arkansas State 32.4 · Southern Miss 27.7 · <details><summary>Earlier score forecast</summary>Arkansas State 27.1 · Southern Miss 25.6 · Arkansas State 58.7% · Earlier score model · V148 football ridge, local score distribution</details> | Arkansas State · correct | Southern Miss +5.5 · wrong | Over 61.5 · wrong |
| Kentucky vs. Oklahoma · Oct 17, 16:30:00 PT | 21–13 (away–home) | Kentucky 19.2 · Oklahoma 26.1 · <details><summary>Earlier score forecast</summary>Kentucky 18.1 · Oklahoma 26.7 · Oklahoma 74.8% · Earlier score model · V148 football ridge, local score distribution</details> | Oklahoma · wrong | Oklahoma -6.5 · wrong | Over 43.5 · wrong |
| Notre Dame vs. BYU · Oct 17, 16:30:00 PT | 24–28 (away–home) | Notre Dame 29.6 · BYU 19.8 · <details><summary>Earlier score forecast</summary>Notre Dame 29.1 · BYU 24.2 · Notre Dame 61.5% · Earlier score model · V148 football ridge, local score distribution</details> | Notre Dame · wrong | BYU +10.5 · correct | Over 47.5 · correct |
| Oklahoma State vs. Houston · Oct 17, 16:30:00 PT | 32–35 (away–home) | Oklahoma State 28.7 · Houston 33.1 · <details><summary>Earlier score forecast</summary>Oklahoma State 19.8 · Houston 36.2 · Houston 86.6% · Earlier score model · V148 football ridge, local score distribution</details> | Houston · correct | Houston -3.5 · wrong | Over 62.5 · correct |
| Elon vs. Stanford · Oct 17, 16:30:00 PT | 7–34 (away–home) | Elon 11.7 · Stanford 49.1 · <details><summary>Earlier score forecast</summary>Elon 19.3 · Stanford 35.3 · Stanford 86.3% · Earlier score model · V148 football ridge, local score distribution</details> | Stanford · correct | Stanford -33.5 · wrong | Over 56.5 · wrong |
| Louisville vs. Syracuse · Oct 17, 16:30:00 PT | 34–26 (away–home) | Louisville 34.9 · Syracuse 21.5 · <details><summary>Earlier score forecast</summary>Louisville 31.4 · Syracuse 27.0 · Louisville 60.2% · Earlier score model · V148 football ridge, local score distribution</details> | Louisville · correct | Syracuse +14.5 · correct | Over 57.5 · correct |
| Wisconsin vs. UCLA · Oct 17, 16:30:00 PT | 7–17 (away–home) | Wisconsin 21.2 · UCLA 23.1 · <details><summary>Earlier score forecast</summary>Wisconsin 23.1 · UCLA 28.8 · UCLA 63.0% · Earlier score model · V148 football ridge, local score distribution</details> | UCLA · correct | UCLA -1.5 · correct | Over 42.5 · wrong |
| Navy vs. UTSA · Oct 17, 17:00:00 PT | 34–38 (away–home) | Navy 24.4 · UTSA 30.6 · <details><summary>Earlier score forecast</summary>Navy 23.7 · UTSA 30.3 · UTSA 60.6% · Earlier score model · V148 football ridge, local score distribution</details> | UTSA · correct | UTSA -5.5 · wrong | Over 54.5 · correct |
| Louisiana Tech vs. UL Monroe · Oct 17, 17:00:00 PT | 24–0 (away–home) | Louisiana Tech 34.5 · UL Monroe 21.5 · <details><summary>Earlier score forecast</summary>Louisiana Tech 36.3 · UL Monroe 21.4 · Louisiana Tech 85.4% · Earlier score model · V148 football ridge, local score distribution</details> | Louisiana Tech · correct | UL Monroe +13.5 · wrong | Over 55.5 · wrong |
| San José State vs. UTEP · Oct 17, 18:00:00 PT | 24–11 (away–home) | San José State 26.4 · UTEP 20.8 · <details><summary>Earlier score forecast</summary>San José State 30.9 · UTEP 23.3 · San José State 69.9% · Earlier score model · V148 football ridge, local score distribution</details> | San José State · correct | UTEP +7.5 · wrong | Under 45.5 · correct |
| Ohio vs. Sacramento State · Oct 17, 19:00:00 PT | 48–7 (away–home) | Ohio 32.0 · Sacramento State 16.8 · <details><summary>Earlier score forecast</summary>Ohio 31.5 · Sacramento State 16.0 · Ohio 83.2% · Earlier score model · V148 football ridge, local score distribution</details> | Ohio · correct | Sacramento State +17.5 · wrong | Over 47.5 · correct |
| Utah vs. Colorado · Oct 17, 19:15:00 PT | 27–24 (away–home) | Utah 32.6 · Colorado 18.1 · <details><summary>Earlier score forecast</summary>Utah 32.6 · Colorado 16.3 · Utah 83.9% · Earlier score model · V148 football ridge, local score distribution</details> | Utah · correct | Colorado +15.5 · correct | Over 49.5 · correct |
| Wake Forest vs. California · Oct 17, 19:30:00 PT | 41–7 (away–home) | Wake Forest 31.6 · California 22.6 · <details><summary>Earlier score forecast</summary>Wake Forest 28.9 · California 24.8 · Wake Forest 60.6% · Earlier score model · V148 football ridge, local score distribution</details> | Wake Forest · correct | California +10.5 · wrong | Under 53.5 · correct |
| Fresno State vs. San Diego State · Oct 17, 19:30:00 PT | 23–26 (away–home) | Fresno State 27.1 · San Diego State 20.9 · <details><summary>Earlier score forecast</summary>Fresno State 24.2 · San Diego State 20.4 · Fresno State 55.3% · Earlier score model · V148 football ridge, local score distribution</details> | Fresno State · wrong | San Diego State +6.5 · correct | Under 46.5 · wrong |
| New Mexico vs. Hawai&#x27;i · Oct 17, 19:30:00 PT | 21–10 (away–home) | New Mexico 30.7 · Hawai&#x27;i 17.2 · <details><summary>Earlier score forecast</summary>New Mexico 32.7 · Hawai&#x27;i 18.7 · New Mexico 84.5% · Earlier score model · V148 football ridge, local score distribution</details> | New Mexico · correct | Hawai&#x27;i +14.5 · correct | Under 44.5 · correct |
| Nebraska vs. Oregon · Oct 17, 20:00:00 PT | 14–17 (away–home) | Nebraska 22.4 · Oregon 29.9 · <details><summary>Earlier score forecast</summary>Nebraska 22.6 · Oregon 38.7 · Oregon 87.3% · Earlier score model · V148 football ridge, local score distribution</details> | Oregon · correct | Oregon -6.5 · wrong | Over 51.5 · wrong |

<details><summary>Forecast clocks, market quote and issue times, model IDs and exact-pair proof for each game</summary>

| Game | Market | Policy / score source | Quote, PT | Issued, PT | Market evidence |
|---|---|---|---|---|---|
| Delaware vs. Middle Tennessee | Score forecast | V148 football ridge, local score distribution | Input Oct 13, 15:00:00 PT | — | archived pregame-input replay |
| Delaware vs. Middle Tennessee | Winner | forecast-only preseason stack | Oct 13, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Delaware vs. Middle Tennessee | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 13, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Delaware vs. Middle Tennessee | Total | team_h84_s8_m2 | Oct 13, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida International vs. Jacksonville State | Score forecast | V148 football ridge, local score distribution | Input Oct 13, 16:00:00 PT | — | archived pregame-input replay |
| Florida International vs. Jacksonville State | Winner | forecast-only preseason stack | Oct 13, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida International vs. Jacksonville State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 13, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida International vs. Jacksonville State | Total | team_h84_s8_m2 | Oct 13, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kennesaw State vs. Missouri State | Score forecast | V148 football ridge, local score distribution | Input Oct 14, 15:30:00 PT | — | archived pregame-input replay |
| Kennesaw State vs. Missouri State | Winner | forecast-only preseason stack | Oct 14, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kennesaw State vs. Missouri State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 14, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kennesaw State vs. Missouri State | Total | team_h84_s8_m2 | Oct 14, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Western Kentucky vs. Sam Houston | Score forecast | V148 football ridge, local score distribution | Input Oct 14, 16:00:00 PT | — | archived pregame-input replay |
| Western Kentucky vs. Sam Houston | Winner | forecast-only preseason stack | Oct 14, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Western Kentucky vs. Sam Houston | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 14, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Western Kentucky vs. Sam Houston | Total | team_h84_s8_m2 | Oct 14, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| East Carolina vs. UAB | Score forecast | V148 football ridge, local score distribution | Input Oct 15, 15:30:00 PT | — | archived pregame-input replay |
| East Carolina vs. UAB | Winner | forecast-only preseason stack | Oct 15, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| East Carolina vs. UAB | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 15, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| East Carolina vs. UAB | Total | team_h84_s8_m2 | Oct 15, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Georgia Southern vs. Old Dominion | Score forecast | V148 football ridge, local score distribution | Input Oct 15, 15:30:00 PT | — | archived pregame-input replay |
| Georgia Southern vs. Old Dominion | Winner | forecast-only preseason stack | Oct 15, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia Southern vs. Old Dominion | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 15, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Georgia Southern vs. Old Dominion | Total | team_h84_s8_m2 | Oct 15, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Colorado State vs. Texas State | Score forecast | V148 football ridge, local score distribution | Input Oct 15, 16:00:00 PT | — | archived pregame-input replay |
| Colorado State vs. Texas State | Winner | forecast-only preseason stack | Oct 15, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Colorado State vs. Texas State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 15, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Colorado State vs. Texas State | Total | team_h84_s8_m2 | Oct 15, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Memphis vs. Tulane | Score forecast | V148 football ridge, local score distribution | Input Oct 16, 15:30:00 PT | — | archived pregame-input replay |
| Memphis vs. Tulane | Winner | forecast-only preseason stack | Oct 16, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Memphis vs. Tulane | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 16, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Memphis vs. Tulane | Total | team_h84_s8_m2 | Oct 16, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Washington vs. Purdue | Score forecast | V148 football ridge, local score distribution | Input Oct 16, 16:00:00 PT | — | archived pregame-input replay |
| Washington vs. Purdue | Winner | forecast-only preseason stack | Oct 16, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Washington vs. Purdue | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 16, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Washington vs. Purdue | Total | team_h84_s8_m2 | Oct 16, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| App State vs. Coastal Carolina | Score forecast | V148 football ridge, local score distribution | Input Oct 16, 16:00:00 PT | — | archived pregame-input replay |
| App State vs. Coastal Carolina | Winner | forecast-only preseason stack | Oct 16, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| App State vs. Coastal Carolina | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 16, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| App State vs. Coastal Carolina | Total | team_h84_s8_m2 | Oct 16, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Mississippi State vs. LSU | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 08:00:00 PT | — | archived pregame-input replay |
| Mississippi State vs. LSU | Winner | forecast-only preseason stack | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Mississippi State vs. LSU | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Mississippi State vs. LSU | Total | team_h84_s8_m2 | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida vs. Texas | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 08:00:00 PT | — | archived pregame-input replay |
| Florida vs. Texas | Winner | forecast-only preseason stack | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida vs. Texas | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida vs. Texas | Total | team_h84_s8_m2 | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Cincinnati vs. West Virginia | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 08:00:00 PT | — | archived pregame-input replay |
| Cincinnati vs. West Virginia | Winner | forecast-only preseason stack | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Cincinnati vs. West Virginia | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Cincinnati vs. West Virginia | Total | team_h84_s8_m2 | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kansas vs. Kansas State | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 08:00:00 PT | — | archived pregame-input replay |
| Kansas vs. Kansas State | Winner | forecast-only preseason stack | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kansas vs. Kansas State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kansas vs. Kansas State | Total | team_h84_s8_m2 | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Charleston Southern vs. Clemson | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 08:00:00 PT | — | archived pregame-input replay |
| Charleston Southern vs. Clemson | Winner | forecast-only preseason stack | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Charleston Southern vs. Clemson | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Charleston Southern vs. Clemson | Total | team_h84_s8_m2 | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Pittsburgh vs. Boston College | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 08:00:00 PT | — | archived pregame-input replay |
| Pittsburgh vs. Boston College | Winner | forecast-only preseason stack | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Pittsburgh vs. Boston College | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Pittsburgh vs. Boston College | Total | team_h84_s8_m2 | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Virginia vs. SMU | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 08:00:00 PT | — | archived pregame-input replay |
| Virginia vs. SMU | Winner | forecast-only preseason stack | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Virginia vs. SMU | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Virginia vs. SMU | Total | team_h84_s8_m2 | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ohio State vs. Indiana | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 08:00:00 PT | — | archived pregame-input replay |
| Ohio State vs. Indiana | Winner | forecast-only preseason stack | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ohio State vs. Indiana | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ohio State vs. Indiana | Total | team_h84_s8_m2 | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northwestern vs. Michigan State | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 08:00:00 PT | — | archived pregame-input replay |
| Northwestern vs. Michigan State | Winner | forecast-only preseason stack | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northwestern vs. Michigan State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northwestern vs. Michigan State | Total | team_h84_s8_m2 | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida Atlantic vs. Army | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 08:00:00 PT | — | archived pregame-input replay |
| Florida Atlantic vs. Army | Winner | forecast-only preseason stack | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida Atlantic vs. Army | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida Atlantic vs. Army | Total | team_h84_s8_m2 | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ball State vs. Bowling Green | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 08:00:00 PT | — | archived pregame-input replay |
| Ball State vs. Bowling Green | Winner | forecast-only preseason stack | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ball State vs. Bowling Green | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 08:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Ball State vs. Bowling Green | Total | team_h84_s8_m2 | Oct 17, 08:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Georgia State vs. James Madison | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 08:00:00 PT | — | archived pregame-input replay |
| Georgia State vs. James Madison | Winner | forecast-only preseason stack | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia State vs. James Madison | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia State vs. James Madison | Total | team_h84_s8_m2 | Oct 17, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Rutgers vs. Maryland | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 08:30:00 PT | — | archived pregame-input replay |
| Rutgers vs. Maryland | Winner | forecast-only preseason stack | Oct 17, 09:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Rutgers vs. Maryland | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 09:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Rutgers vs. Maryland | Total | team_h84_s8_m2 | Oct 17, 09:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| The Citadel vs. Texas A&amp;M | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 09:00:00 PT | — | archived pregame-input replay |
| The Citadel vs. Texas A&amp;M | Winner | forecast-only preseason stack | Oct 17, 09:40:25 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| The Citadel vs. Texas A&amp;M | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| The Citadel vs. Texas A&amp;M | Total | team_h84_s8_m2 | Oct 17, 09:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Charlotte vs. Temple | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 09:00:00 PT | — | archived pregame-input replay |
| Charlotte vs. Temple | Winner | forecast-only preseason stack | Oct 17, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Charlotte vs. Temple | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Charlotte vs. Temple | Total | team_h84_s8_m2 | Oct 17, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Massachusetts vs. Buffalo | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 09:00:00 PT | — | archived pregame-input replay |
| Massachusetts vs. Buffalo | Winner | forecast-only preseason stack | Oct 17, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Massachusetts vs. Buffalo | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Massachusetts vs. Buffalo | Total | team_h84_s8_m2 | Oct 17, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Western Michigan vs. Central Michigan | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 09:30:00 PT | — | archived pregame-input replay |
| Western Michigan vs. Central Michigan | Winner | forecast-only preseason stack | Oct 17, 10:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Western Michigan vs. Central Michigan | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 10:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Western Michigan vs. Central Michigan | Total | team_h84_s8_m2 | Oct 17, 10:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Auburn vs. Georgia | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 11:30:00 PT | — | archived pregame-input replay |
| Auburn vs. Georgia | Winner | forecast-only preseason stack | Oct 17, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Auburn vs. Georgia | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Auburn vs. Georgia | Total | team_h84_s8_m2 | Oct 17, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Missouri vs. Ole Miss | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 11:30:00 PT | — | archived pregame-input replay |
| Missouri vs. Ole Miss | Winner | forecast-only preseason stack | Oct 17, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Missouri vs. Ole Miss | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Missouri vs. Ole Miss | Total | team_h84_s8_m2 | Oct 17, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Alabama vs. Tennessee | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 11:30:00 PT | — | archived pregame-input replay |
| Alabama vs. Tennessee | Winner | forecast-only preseason stack | Oct 17, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Alabama vs. Tennessee | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Alabama vs. Tennessee | Total | team_h84_s8_m2 | Oct 17, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Arizona State vs. Texas Tech | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 11:30:00 PT | — | archived pregame-input replay |
| Arizona State vs. Texas Tech | Winner | forecast-only preseason stack | Oct 17, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arizona State vs. Texas Tech | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Arizona State vs. Texas Tech | Total | team_h84_s8_m2 | Oct 17, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Georgia Tech vs. Virginia Tech | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 11:30:00 PT | — | archived pregame-input replay |
| Georgia Tech vs. Virginia Tech | Winner | forecast-only preseason stack | Oct 17, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia Tech vs. Virginia Tech | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Georgia Tech vs. Virginia Tech | Total | team_h84_s8_m2 | Oct 17, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Carolina vs. Duke | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 11:30:00 PT | — | archived pregame-input replay |
| North Carolina vs. Duke | Winner | forecast-only preseason stack | Oct 17, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Carolina vs. Duke | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| North Carolina vs. Duke | Total | team_h84_s8_m2 | Oct 17, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Penn State vs. Michigan | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 11:30:00 PT | — | archived pregame-input replay |
| Penn State vs. Michigan | Winner | forecast-only preseason stack | Oct 17, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Penn State vs. Michigan | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Penn State vs. Michigan | Total | team_h84_s8_m2 | Oct 17, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Northern Illinois vs. Wyoming | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 11:30:00 PT | — | archived pregame-input replay |
| Northern Illinois vs. Wyoming | Winner | forecast-only preseason stack | Oct 17, 12:14:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| Northern Illinois vs. Wyoming | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Northern Illinois vs. Wyoming | Total | team_h84_s8_m2 | Oct 17, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| UNLV vs. Air Force | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 11:30:00 PT | — | archived pregame-input replay |
| UNLV vs. Air Force | Winner | forecast-only preseason stack | Oct 17, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UNLV vs. Air Force | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UNLV vs. Air Force | Total | team_h84_s8_m2 | Oct 17, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Toledo vs. Eastern Michigan | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 11:30:00 PT | — | archived pregame-input replay |
| Toledo vs. Eastern Michigan | Winner | forecast-only preseason stack | Oct 17, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Toledo vs. Eastern Michigan | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Toledo vs. Eastern Michigan | Total | team_h84_s8_m2 | Oct 17, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Akron vs. Miami (OH) | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 11:30:00 PT | — | archived pregame-input replay |
| Akron vs. Miami (OH) | Winner | forecast-only preseason stack | Oct 17, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Akron vs. Miami (OH) | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Akron vs. Miami (OH) | Total | team_h84_s8_m2 | Oct 17, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Tulsa vs. Rice | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 12:30:00 PT | — | archived pregame-input replay |
| Tulsa vs. Rice | Winner | forecast-only preseason stack | Oct 17, 13:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tulsa vs. Rice | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 13:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Tulsa vs. Rice | Total | team_h84_s8_m2 | Oct 17, 13:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Troy vs. Louisiana | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 13:00:00 PT | — | archived pregame-input replay |
| Troy vs. Louisiana | Winner | forecast-only preseason stack | Oct 17, 13:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Troy vs. Louisiana | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 13:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Troy vs. Louisiana | Total | team_h84_s8_m2 | Oct 17, 13:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Washington State vs. Oregon State | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 14:00:00 PT | — | archived pregame-input replay |
| Washington State vs. Oregon State | Winner | forecast-only preseason stack | Oct 17, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Washington State vs. Oregon State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Washington State vs. Oregon State | Total | team_h84_s8_m2 | Oct 17, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas vs. Vanderbilt | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 15:00:00 PT | — | archived pregame-input replay |
| Arkansas vs. Vanderbilt | Winner | forecast-only preseason stack | Oct 17, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas vs. Vanderbilt | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas vs. Vanderbilt | Total | team_h84_s8_m2 | Oct 17, 15:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| TCU vs. Baylor | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 15:00:00 PT | — | archived pregame-input replay |
| TCU vs. Baylor | Winner | forecast-only preseason stack | Oct 17, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| TCU vs. Baylor | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| TCU vs. Baylor | Total | team_h84_s8_m2 | Oct 17, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida State vs. Miami | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 15:00:00 PT | — | archived pregame-input replay |
| Florida State vs. Miami | Winner | forecast-only preseason stack | Oct 17, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida State vs. Miami | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida State vs. Miami | Total | team_h84_s8_m2 | Oct 17, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kent State vs. South Florida | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 15:00:00 PT | — | archived pregame-input replay |
| Kent State vs. South Florida | Winner | forecast-only preseason stack | Oct 17, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kent State vs. South Florida | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kent State vs. South Florida | Total | team_h84_s8_m2 | Oct 17, 15:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Nevada vs. North Dakota State | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 15:00:00 PT | — | archived pregame-input replay |
| Nevada vs. North Dakota State | Winner | forecast-only preseason stack | Oct 17, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Nevada vs. North Dakota State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Nevada vs. North Dakota State | Total | team_h84_s8_m2 | Oct 17, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas State vs. Southern Miss | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 15:00:00 PT | — | archived pregame-input replay |
| Arkansas State vs. Southern Miss | Winner | forecast-only preseason stack | Oct 17, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas State vs. Southern Miss | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas State vs. Southern Miss | Total | team_h84_s8_m2 | Oct 17, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kentucky vs. Oklahoma | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 15:30:00 PT | — | archived pregame-input replay |
| Kentucky vs. Oklahoma | Winner | forecast-only preseason stack | Oct 17, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kentucky vs. Oklahoma | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kentucky vs. Oklahoma | Total | team_h84_s8_m2 | Oct 17, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Notre Dame vs. BYU | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 15:30:00 PT | — | archived pregame-input replay |
| Notre Dame vs. BYU | Winner | forecast-only preseason stack | Oct 17, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Notre Dame vs. BYU | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Notre Dame vs. BYU | Total | team_h84_s8_m2 | Oct 17, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oklahoma State vs. Houston | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 15:30:00 PT | — | archived pregame-input replay |
| Oklahoma State vs. Houston | Winner | forecast-only preseason stack | Oct 17, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oklahoma State vs. Houston | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Oklahoma State vs. Houston | Total | team_h84_s8_m2 | Oct 17, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Elon vs. Stanford | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 15:30:00 PT | — | archived pregame-input replay |
| Elon vs. Stanford | Winner | forecast-only preseason stack | Oct 17, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| Elon vs. Stanford | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Elon vs. Stanford | Total | team_h84_s8_m2 | Oct 17, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Louisville vs. Syracuse | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 15:30:00 PT | — | archived pregame-input replay |
| Louisville vs. Syracuse | Winner | forecast-only preseason stack | Oct 17, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisville vs. Syracuse | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Louisville vs. Syracuse | Total | team_h84_s8_m2 | Oct 17, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Wisconsin vs. UCLA | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 15:30:00 PT | — | archived pregame-input replay |
| Wisconsin vs. UCLA | Winner | forecast-only preseason stack | Oct 17, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wisconsin vs. UCLA | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Wisconsin vs. UCLA | Total | team_h84_s8_m2 | Oct 17, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Navy vs. UTSA | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 16:00:00 PT | — | archived pregame-input replay |
| Navy vs. UTSA | Winner | forecast-only preseason stack | Oct 17, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Navy vs. UTSA | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Navy vs. UTSA | Total | team_h84_s8_m2 | Oct 17, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisiana Tech vs. UL Monroe | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 16:00:00 PT | — | archived pregame-input replay |
| Louisiana Tech vs. UL Monroe | Winner | forecast-only preseason stack | Oct 17, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisiana Tech vs. UL Monroe | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisiana Tech vs. UL Monroe | Total | team_h84_s8_m2 | Oct 17, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| San José State vs. UTEP | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 17:00:00 PT | — | archived pregame-input replay |
| San José State vs. UTEP | Winner | forecast-only preseason stack | Oct 17, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| San José State vs. UTEP | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 17:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| San José State vs. UTEP | Total | team_h84_s8_m2 | Oct 17, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ohio vs. Sacramento State | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 18:00:00 PT | — | archived pregame-input replay |
| Ohio vs. Sacramento State | Winner | forecast-only preseason stack | Oct 17, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ohio vs. Sacramento State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ohio vs. Sacramento State | Total | team_h84_s8_m2 | Oct 17, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Utah vs. Colorado | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 18:15:00 PT | — | archived pregame-input replay |
| Utah vs. Colorado | Winner | forecast-only preseason stack | Oct 17, 19:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Utah vs. Colorado | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 19:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Utah vs. Colorado | Total | team_h84_s8_m2 | Oct 17, 19:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wake Forest vs. California | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 18:30:00 PT | — | archived pregame-input replay |
| Wake Forest vs. California | Winner | forecast-only preseason stack | Oct 17, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wake Forest vs. California | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wake Forest vs. California | Total | team_h84_s8_m2 | Oct 17, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Fresno State vs. San Diego State | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 18:30:00 PT | — | archived pregame-input replay |
| Fresno State vs. San Diego State | Winner | forecast-only preseason stack | Oct 17, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Fresno State vs. San Diego State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Fresno State vs. San Diego State | Total | team_h84_s8_m2 | Oct 17, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Mexico vs. Hawai&#x27;i | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 18:30:00 PT | — | archived pregame-input replay |
| New Mexico vs. Hawai&#x27;i | Winner | forecast-only preseason stack | Oct 17, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Mexico vs. Hawai&#x27;i | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| New Mexico vs. Hawai&#x27;i | Total | team_h84_s8_m2 | Oct 17, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Nebraska vs. Oregon | Score forecast | V148 football ridge, local score distribution | Input Oct 17, 19:00:00 PT | — | archived pregame-input replay |
| Nebraska vs. Oregon | Winner | forecast-only preseason stack | Oct 17, 19:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Nebraska vs. Oregon | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 17, 19:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Nebraska vs. Oregon | Total | team_h84_s8_m2 | Oct 17, 19:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |

| Delaware vs. Middle Tennessee | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 13, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Florida International vs. Jacksonville State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 13, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Kennesaw State vs. Missouri State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 14, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Western Kentucky vs. Sam Houston | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 14, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| East Carolina vs. UAB | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 15, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Georgia Southern vs. Old Dominion | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 15, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Colorado State vs. Texas State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 15, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Memphis vs. Tulane | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 16, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Washington vs. Purdue | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 16, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| App State vs. Coastal Carolina | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 16, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Mississippi State vs. LSU | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Florida vs. Texas | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Cincinnati vs. West Virginia | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Kansas vs. Kansas State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Charleston Southern vs. Clemson | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Pittsburgh vs. Boston College | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Virginia vs. SMU | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Ohio State vs. Indiana | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Northwestern vs. Michigan State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Florida Atlantic vs. Army | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Ball State vs. Bowling Green | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Georgia State vs. James Madison | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Rutgers vs. Maryland | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 08:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| The Citadel vs. Texas A&amp;M | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 09:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Charlotte vs. Temple | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 09:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Massachusetts vs. Buffalo | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 09:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Western Michigan vs. Central Michigan | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 09:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Auburn vs. Georgia | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Missouri vs. Ole Miss | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Alabama vs. Tennessee | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Arizona State vs. Texas Tech | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Georgia Tech vs. Virginia Tech | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| North Carolina vs. Duke | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Penn State vs. Michigan | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Northern Illinois vs. Wyoming | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UNLV vs. Air Force | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Toledo vs. Eastern Michigan | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Akron vs. Miami (OH) | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Tulsa vs. Rice | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 12:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Troy vs. Louisiana | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 13:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Washington State vs. Oregon State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 14:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Arkansas vs. Vanderbilt | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| TCU vs. Baylor | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Florida State vs. Miami | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Kent State vs. South Florida | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Nevada vs. North Dakota State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Arkansas State vs. Southern Miss | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Kentucky vs. Oklahoma | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Notre Dame vs. BYU | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Oklahoma State vs. Houston | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Elon vs. Stanford | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Louisville vs. Syracuse | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Wisconsin vs. UCLA | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Navy vs. UTSA | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Louisiana Tech vs. UL Monroe | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| San José State vs. UTEP | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 17:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Ohio vs. Sacramento State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 18:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Utah vs. Colorado | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 18:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Wake Forest vs. California | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 18:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Fresno State vs. San Diego State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 18:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| New Mexico vs. Hawai&#x27;i | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 18:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Nebraska vs. Oregon | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 17, 19:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |

</details>

Selected model and Kalshi each choose a side on the same contract. The projected scores use the score source shown in the clock table. A missing pair remains in the fixture count.

[All weeks](README.md) · [Previous week](week-06.md) · [Next week](week-08.md)

</details>
