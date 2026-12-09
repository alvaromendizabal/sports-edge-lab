# Week 6 · Regular season

[Open the live cutoff dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Top five with features and decision rules](horizon-top-five.csv) · [Every contract, issue and coverage gap](horizon-fixtures.csv)

| Forecast cutoff | Market | Season-selected policy | Correct / graded | Accuracy | Matched Kalshi | Missing finals | More correct for 70% |
|---|---|---|---:|---:|---:|---:|---:|
| T−5 days | Winner | interactions ExtraTrees from 2020 · 25% football blend | 34/51 | 66.67% | 33/51 | 7 | 2 |
| T−5 days | Spread | book and form ridge from 2020 · 51.5% confidence gate | 17/47 | 36.17% | 22/47 | 11 | 16 |
| T−5 days | Total | book and form ridge from 2020 · score means | 26/51 | 50.98% | 26/51 | 7 | 10 |
| T−1 day | Winner | Joint score law with current and earlier prices | 38/56 | 67.86% | 37/56 | 2 | 2 |
| T−1 day | Spread | Earlier-week native-price gradient boosting · 50% residual correction | 29/52 | 55.77% | 25/52 | 6 | 8 |
| T−1 day | Total | book and form ExtraTrees from 2020 · reverse local curve | 31/56 | 55.36% | 29/56 | 2 | 9 |
| T−1 hour | Winner | football ExtraTrees from 2020 · 55% confidence gate | 38/57 | 66.67% | 38/57 | 1 | 2 |
| T−1 hour | Spread | interactions ExtraTrees from 2020 · global settlement probability | 31/53 | 58.49% | 24/53 | 5 | 7 |
| T−1 hour | Total | book and form ridge from 2020 · 51.5% confidence gate | 26/57 | 45.61% | 28/57 | 1 | 14 |
| Just before T−15 | Winner | forecast-only preseason stack | 39/58 | 67.24% | 38/58 | 0 | 2 |
| Just before T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 29/58 | 50.00% | 28/58 | 0 | 12 |
| Just before T−15 | Total | team_h84_s8_m2 | 32/58 | 55.17% | 30/58 | 0 | 9 |
| Exact T−15 | Winner | forecast-only preseason stack | 38/57 | 66.67% | 37/57 | 1 | 2 |
| Exact T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 21/41 | 51.22% | 19/41 | 17 | 8 |
| Exact T−15 | Total | earlier_season/pooled_opponents/ridge_2016 | 22/40 | 55.00% | 21/40 | 18 | 6 |

Season-selected rules stay fixed across weeks. The top-five file also ranks the policies on each week’s own contracts. Each total uses graded 2026 games and a matched Kalshi reference. Historical model choices are retrospective.

<details><summary>Earlier T−15 release and fixture evidence</summary>

[All weeks](README.md) · [Previous week](week-05.md) · [Next week](week-07.md)

2026-10-06 through 2026-10-10 Pacific · 58 fixtures · 58 finals · NCAA schedule.

| Market, same saved model | Latest at or before T−15 | Matched Kalshi | Exact T−15 | Matched Kalshi |
|---|---:|---:|---:|---:|
| Winner · Preseason winner stack | 39/58 | 38/58 | 38/57 | 37/57 |
| Spread · Confidence-gated joint margin | 36/58 | 28/58 | 25/41 | 19/41 |
| Total · Team scoring residual | 32/58 | 30/58 | 24/40 | 21/40 |


## Registered top five

<details><summary>Latest at or before T−15</summary>

| Market | Rank | Model and policy | Correct / graded | Accuracy | Matched Kalshi |
|---|---:|---|---:|---:|---:|
| Winner | 1 | Confidence-gated football ridge model · <code>conf_0600_curve__ridge2016_local160</code> | 43/58 | 74.1% | 38/58 |
| Winner | 1 | Confidence-gated football ridge model · <code>conf_0600_curve__ridge2020_local160</code> | 43/58 | 74.1% | 38/58 |
| Winner | 1 | Joint margin model · <code>joint_margin_14f9034d5b83</code> | 43/58 | 74.1% | 38/58 |
| Winner | 4 | Joint margin model · <code>joint_margin_14f9034d5b83</code> | 42/58 | 72.4% | 38/58 |
| Winner | 4 | Confidence-gated joint margin model · <code>conf_0550_frozen_stack__joint_margin_99c2a395ee6c</code> | 42/58 | 72.4% | 38/58 |
| Spread | 1 | Football ridge model · <code>ridge2016/drop_score/64</code> | 40/58 | 69.0% | 28/58 |
| Spread | 1 | Football ridge model · <code>ridge2020/drop_conference/192</code> | 40/58 | 69.0% | 28/58 |
| Spread | 1 | Archived football probability · <code>bowl4_defense_only</code> | 40/58 | 69.0% | 28/58 |
| Spread | 1 | Earlier-settled model election · <code>weekly_from_settlements</code> | 40/58 | 69.0% | 28/58 |
| Spread | 5 | Archived football probability · <code>s157:0,2,2:4:-3:linear</code> | 39/58 | 67.2% | 28/58 |
| Total | 1 | Football ridge model · <code>earlier_season_ridge_side_classifier</code> | 36/58 | 62.1% | 30/58 |
| Total | 1 | Confidence-gated football ridge model · <code>conf_0550_curve__earlier_season_ridge_side_classifier</code> | 36/58 | 62.1% | 30/58 |
| Total | 1 | Confidence-gated football ridge model · <code>conf_0550_frozen_stack__earlier_season_ridge_side_classifier</code> | 36/58 | 62.1% | 30/58 |
| Total | 1 | Confidence-gated football ridge model · <code>conf_0600_curve__earlier_season_ridge_side_classifier</code> | 36/58 | 62.1% | 30/58 |
| Total | 1 | Confidence-gated football ridge model · <code>conf_0600_frozen_stack__earlier_season_ridge_side_classifier</code> | 36/58 | 62.1% | 30/58 |

</details>

<details><summary>Verified exact T−15</summary>

| Market | Rank | Model and policy | Correct / graded | Accuracy | Matched Kalshi |
|---|---:|---|---:|---:|---:|
| Winner | 1 | Confidence-gated football ridge model · <code>conf_0600_curve__ridge2016_local160</code> | 42/57 | 73.7% | 37/57 |
| Winner | 1 | Confidence-gated football ridge model · <code>conf_0600_curve__ridge2020_local160</code> | 42/57 | 73.7% | 37/57 |
| Winner | 1 | Joint margin model · <code>joint_margin_14f9034d5b83</code> | 42/57 | 73.7% | 37/57 |
| Winner | 4 | Joint margin model · <code>joint_margin_14f9034d5b83</code> | 41/57 | 71.9% | 37/57 |
| Winner | 4 | Confidence-gated joint margin model · <code>conf_0550_frozen_stack__joint_margin_99c2a395ee6c</code> | 41/57 | 71.9% | 37/57 |
| Spread | 1 | Football ridge model · <code>ridge2016/drop_score/64</code> | 29/41 | 70.7% | 19/41 |
| Spread | 1 | Football ridge model · <code>ridge2016/drop_score/64</code> | 29/41 | 70.7% | 19/41 |
| Spread | 3 | Archived football probability · <code>s157:0,2,2:4:-3:linear</code> | 28/41 | 68.3% | 19/41 |
| Spread | 3 | Confidence-gated football ridge model · <code>conf_0515_curve__ridge2016_global</code> | 28/41 | 68.3% | 19/41 |
| Spread | 3 | Confidence-gated football ridge model · <code>conf_0515_kalshi__ridge2016_global</code> | 28/41 | 68.3% | 19/41 |
| Total | 1 | Football ridge model · <code>earlier_season_ridge_side_classifier</code> | 26/40 | 65.0% | 21/40 |
| Total | 1 | Confidence-gated football ridge model · <code>conf_0525_curve__earlier_season_ridge_side_classifier</code> | 26/40 | 65.0% | 21/40 |
| Total | 1 | Confidence-gated football ridge model · <code>conf_0525_frozen_stack__earlier_season_ridge_side_classifier</code> | 26/40 | 65.0% | 21/40 |
| Total | 1 | Confidence-gated football ridge model · <code>conf_0550_curve__earlier_season_ridge_side_classifier</code> | 26/40 | 65.0% | 21/40 |
| Total | 1 | Confidence-gated football ridge model · <code>conf_0550_frozen_stack__earlier_season_ridge_side_classifier</code> | 26/40 | 65.0% | 21/40 |

</details>

Each entry represents a distinct full-season set of signed calls. The dashboard gives input features, policy rules, registration aliases and the number tied at fifth. Scores use held 2026 outcomes. [Live FBS dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Whole-season top five](top-five.csv)

## All games

| Game and kickoff | Final score or status | Reviewed spread-model points and earlier forecast | Winner pick | Signed spread pick | Total pick |
|---|---|---|---|---|---|
| Southern Miss vs. Troy · Oct 6, 17:00:00 PT | 34–55 (away–home) | Southern Miss 20.8 · Troy 31.9 · <details><summary>Earlier score forecast</summary>Southern Miss 18.9 · Troy 29.9 · Troy 75.5% · Earlier score model · V148 football ridge, local score distribution</details> | Troy · correct | Troy -9.5 · correct | Under 51.5 · wrong |
| Jacksonville State vs. Kennesaw State · Oct 7, 16:00:00 PT | 27–26 (away–home) | Jacksonville State 26.8 · Kennesaw State 24.6 · <details><summary>Earlier score forecast</summary>Jacksonville State 25.0 · Kennesaw State 23.6 · Jacksonville State 55.9% · Earlier score model · V148 football ridge, local score distribution</details> | Jacksonville State · correct | Jacksonville State -2.5 · wrong | Under 48.5 · wrong |
| New Mexico State vs. Florida International · Oct 7, 16:30:00 PT | 3–22 (away–home) | New Mexico State 20.1 · Florida International 27.2 · <details><summary>Earlier score forecast</summary>New Mexico State 19.1 · Florida International 28.1 · Florida International 71.4% · Earlier score model · V148 football ridge, local score distribution</details> | Florida International · correct | Florida International -6.5 · correct | Under 45.5 · correct |
| Sam Houston vs. Liberty · Oct 8, 16:00:00 PT | 3–35 (away–home) | Sam Houston 19.6 · Liberty 33.3 · <details><summary>Earlier score forecast</summary>Sam Houston 19.5 · Liberty 34.1 · Liberty 85.1% · Earlier score model · V148 football ridge, local score distribution</details> | Liberty · correct | Liberty -13.5 · correct | Under 52.5 · correct |
| Missouri State vs. Western Kentucky · Oct 8, 16:00:00 PT | 13–34 (away–home) | Missouri State 28.4 · Western Kentucky 27.4 · <details><summary>Earlier score forecast</summary>Missouri State 22.6 · Western Kentucky 34.1 · Western Kentucky 77.3% · Earlier score model · V148 football ridge, local score distribution</details> | Western Kentucky · correct | Western Kentucky +1.5 · correct | Under 56.5 · correct |
| South Florida vs. UTSA · Oct 8, 16:30:00 PT | 24–31 (away–home) | South Florida 21.9 · UTSA 28.6 · <details><summary>Earlier score forecast</summary>South Florida 28.7 · UTSA 31.0 · UTSA 53.4% · Earlier score model · V148 football ridge, local score distribution</details> | UTSA · correct | UTSA -5.5 · correct | Under 49.5 · wrong |
| South Alabama vs. Arkansas State · Oct 8, 16:30:00 PT | 56–49 (away–home) | South Alabama 27.4 · Arkansas State 30.2 · <details><summary>Earlier score forecast</summary>South Alabama 26.7 · Arkansas State 28.5 · South Alabama 52.2% · Earlier score model · V148 football ridge, local score distribution</details> | Arkansas State · wrong | South Alabama +3.5 · correct | Over 59.5 · correct |
| Florida State vs. Louisville · Oct 9, 16:00:00 PT | 20–44 (away–home) | Florida State 27.1 · Louisville 32.8 · <details><summary>Earlier score forecast</summary>Florida State 24.8 · Louisville 32.8 · Louisville 59.3% · Earlier score model · V148 football ridge, local score distribution</details> | Louisville · correct | Louisville -4.5 · correct | Under 60.5 · wrong |
| Iowa vs. Washington · Oct 9, 18:00:00 PT | 41–24 (away–home) | Iowa 18.7 · Washington 23.2 · <details><summary>Earlier score forecast</summary>Iowa 23.8 · Washington 20.1 · Iowa 53.7% · Earlier score model · V148 football ridge, local score distribution</details> | Washington · wrong | Washington -2.5 · wrong | Under 40.5 · wrong |
| Washington State vs. Utah State · Oct 9, 18:00:00 PT | 16–17 (away–home) | Washington State 20.1 · Utah State 25.2 · <details><summary>Earlier score forecast</summary>Washington State 23.3 · Utah State 23.3 · Utah State 50.9% · Earlier score model · V148 football ridge, local score distribution</details> | Utah State · correct | Utah State -3.5 · wrong | Under 44.5 · correct |
| Wyoming vs. San José State · Oct 9, 18:00:00 PT | 16–13 (away–home) | Wyoming 19.3 · San José State 25.6 · <details><summary>Earlier score forecast</summary>Wyoming 20.5 · San José State 23.8 · San José State 68.6% · Earlier score model · V148 football ridge, local score distribution</details> | San José State · wrong | San José State -3.5 · wrong | Under 43.5 · correct |
| Iowa State vs. BYU · Oct 9, 19:15:00 PT | 10–24 (away–home) | Iowa State 18.0 · BYU 30.6 · <details><summary>Earlier score forecast</summary>Iowa State 20.6 · BYU 30.2 · BYU 70.5% · Earlier score model · V148 football ridge, local score distribution</details> | BYU · correct | BYU -11.5 · correct | Over 45.5 · wrong |
| Texas A&amp;M vs. Missouri · Oct 10, 09:00:00 PT | 6–27 (away–home) | Texas A&amp;M 23.6 · Missouri 28.4 · <details><summary>Earlier score forecast</summary>Texas A&amp;M 22.2 · Missouri 28.5 · Missouri 67.4% · Earlier score model · V148 football ridge, local score distribution</details> | Missouri · correct | Missouri -4.5 · correct | Under 50.5 · correct |
| Arizona vs. West Virginia · Oct 10, 09:00:00 PT | 52–31 (away–home) | Arizona 30.5 · West Virginia 28.8 · <details><summary>Earlier score forecast</summary>Arizona 30.7 · West Virginia 26.1 · Arizona 58.1% · Earlier score model · V148 football ridge, local score distribution</details> | Arizona · correct | West Virginia +3.5 · wrong | Over 61.5 · correct |
| UCF vs. Oklahoma State · Oct 10, 09:00:00 PT | 28–42 (away–home) | UCF 21.6 · Oklahoma State 32.5 · <details><summary>Earlier score forecast</summary>UCF 25.8 · Oklahoma State 26.3 · UCF 59.0% · Earlier score model · V148 football ridge, local score distribution</details> | Oklahoma State · correct | Oklahoma State -10.5 · correct | Under 53.5 · wrong |
| North Carolina vs. Pittsburgh · Oct 10, 09:00:00 PT | 21–17 (away–home) | North Carolina 22.0 · Pittsburgh 26.2 · <details><summary>Earlier score forecast</summary>North Carolina 17.6 · Pittsburgh 31.8 · Pittsburgh 81.7% · Earlier score model · V148 football ridge, local score distribution</details> | Pittsburgh · wrong | Pittsburgh -3.5 · wrong | Under 47.5 · correct |
| Wake Forest vs. NC State · Oct 10, 09:00:00 PT | 38–14 (away–home) | Wake Forest 29.0 · NC State 26.5 · <details><summary>Earlier score forecast</summary>Wake Forest 24.3 · NC State 33.3 · NC State 62.7% · Earlier score model · V148 football ridge, local score distribution</details> | Wake Forest · correct | NC State +3.5 · wrong | Over 56.5 · wrong |
| Indiana vs. Nebraska · Oct 10, 09:00:00 PT | 20–17 (away–home) | Indiana 28.8 · Nebraska 21.3 · <details><summary>Earlier score forecast</summary>Indiana 30.2 · Nebraska 22.5 · Indiana 67.4% · Earlier score model · V148 football ridge, local score distribution</details> | Indiana · correct | Nebraska +9.5 · correct | Over 48.5 · wrong |
| Tulane vs. Army · Oct 10, 09:00:00 PT | 17–20 (away–home) | Tulane 22.6 · Army 27.6 · <details><summary>Earlier score forecast</summary>Tulane 18.9 · Army 25.2 · Army 72.7% · Earlier score model · V148 football ridge, local score distribution</details> | Army · correct | Tulane +5.5 · correct | Over 48.5 · wrong |
| Sacramento State vs. Bowling Green · Oct 10, 09:00:00 PT | 10–38 (away–home) | Sacramento State 18.5 · Bowling Green 27.2 · <details><summary>Earlier score forecast</summary>Sacramento State 15.2 · Bowling Green 31.3 · Bowling Green 85.7% · Earlier score model · V148 football ridge, local score distribution</details> | Bowling Green · correct | Sacramento State +9.5 · wrong | Under 41.5 · wrong |
| Ball State vs. Northwestern · Oct 10, 09:30:00 PT | 14–45 (away–home) | Ball State 9.0 · Northwestern 45.5 · <details><summary>Earlier score forecast</summary>Ball State 12.6 · Northwestern 38.5 · Northwestern 96.0% · Earlier score model · V148 football ridge, local score distribution</details> | Northwestern · correct | Northwestern -35.5 · wrong | Over 53.5 · correct |
| South Carolina vs. Florida · Oct 10, 09:45:00 PT | 38–19 (away–home) | South Carolina 23.2 · Florida 35.7 · <details><summary>Earlier score forecast</summary>South Carolina 23.7 · Florida 35.7 · Florida 79.2% · Earlier score model · V148 football ridge, local score distribution</details> | Florida · wrong | Florida -10.5 · wrong | Over 59.5 · wrong |
| Rice vs. East Carolina · Oct 10, 10:00:00 PT | 12–28 (away–home) | Rice 18.0 · East Carolina 29.2 · <details><summary>Earlier score forecast</summary>Rice 15.8 · East Carolina 33.3 · East Carolina 88.5% · Earlier score model · V148 football ridge, local score distribution</details> | East Carolina · correct | East Carolina -9.5 · correct | Under 49.5 · correct |
| Old Dominion vs. App State · Oct 10, 10:00:00 PT | 10–3 (away–home) | Old Dominion 17.9 · App State 29.2 · <details><summary>Earlier score forecast</summary>Old Dominion 24.2 · App State 29.4 · App State 60.2% · Earlier score model · V148 football ridge, local score distribution</details> | App State · wrong | App State -9.5 · wrong | Under 46.5 · correct |
| Miami (OH) vs. Massachusetts · Oct 10, 11:00:00 PT | 20–19 (away–home) | Miami (OH) 26.0 · Massachusetts 20.9 · <details><summary>Earlier score forecast</summary>Miami (OH) 27.2 · Massachusetts 24.3 · Miami (OH) 62.4% · Earlier score model · V148 football ridge, local score distribution</details> | Miami (OH) · correct | Massachusetts +5.5 · correct | Over 44.5 · wrong |
| Texas vs. Oklahoma · Oct 10, 12:30:00 PT | 24–27 (away–home) | Texas 24.5 · Oklahoma 18.5 · <details><summary>Earlier score forecast</summary>Texas 23.1 · Oklahoma 14.7 · Texas 66.5% · Earlier score model · V148 football ridge, local score distribution</details> | Texas · wrong | Oklahoma +7.5 · correct | Under 40.5 · wrong |
| Ole Miss vs. Vanderbilt · Oct 10, 12:30:00 PT | 52–17 (away–home) | Ole Miss 31.7 · Vanderbilt 23.4 · <details><summary>Earlier score forecast</summary>Ole Miss 29.6 · Vanderbilt 27.3 · Ole Miss 58.1% · Earlier score model · V148 football ridge, local score distribution</details> | Ole Miss · correct | Vanderbilt +9.5 · wrong | Over 55.5 · correct |
| Houston vs. Kansas State · Oct 10, 12:30:00 PT | 35–16 (away–home) | Houston 25.7 · Kansas State 28.9 · <details><summary>Earlier score forecast</summary>Houston 26.6 · Kansas State 31.1 · Kansas State 57.1% · Earlier score model · V148 football ridge, local score distribution</details> | Kansas State · wrong | Kansas State -2.5 · wrong | Over 54.5 · wrong |
| Duke vs. Georgia Tech · Oct 10, 12:30:00 PT | 25–28 (away–home) | Duke 25.1 · Georgia Tech 22.1 · <details><summary>Earlier score forecast</summary>Duke 28.6 · Georgia Tech 25.1 · Duke 61.2% · Earlier score model · V148 football ridge, local score distribution</details> | Duke · wrong | Georgia Tech +4.5 · correct | Over 45.5 · correct |
| Stanford vs. Notre Dame · Oct 10, 12:30:00 PT | 7–58 (away–home) | Stanford 7.5 · Notre Dame 47.9 · <details><summary>Earlier score forecast</summary>Stanford 7.2 · Notre Dame 46.6 · Notre Dame 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Notre Dame · correct | Notre Dame -38.5 · correct | Over 55.5 · correct |
| Virginia Tech vs. California · Oct 10, 12:30:00 PT | 20–25 (away–home) | Virginia Tech 31.5 · California 21.9 · <details><summary>Earlier score forecast</summary>Virginia Tech 28.9 · California 23.2 · Virginia Tech 62.4% · Earlier score model · V148 football ridge, local score distribution</details> | Virginia Tech · wrong | Virginia Tech -9.5 · wrong | Over 52.5 · wrong |
| Illinois vs. Michigan State · Oct 10, 12:30:00 PT | 38–37 (away–home) | Illinois 25.5 · Michigan State 24.1 · <details><summary>Earlier score forecast</summary>Illinois 26.3 · Michigan State 22.9 · Illinois 59.9% · Earlier score model · V148 football ridge, local score distribution</details> | Illinois · correct | Michigan State +2.5 · correct | Under 49.5 · wrong |
| UCLA vs. Oregon · Oct 10, 12:30:00 PT | 17–15 (away–home) | UCLA 22.7 · Oregon 34.2 · <details><summary>Earlier score forecast</summary>UCLA 20.9 · Oregon 41.0 · Oregon 93.5% · Earlier score model · V148 football ridge, local score distribution</details> | Oregon · wrong | Oregon -10.5 · wrong | Over 58.5 · wrong |
| Charlotte vs. North Texas · Oct 10, 12:30:00 PT | 10–50 (away–home) | Charlotte 14.4 · North Texas 42.6 · <details><summary>Earlier score forecast</summary>Charlotte 16.3 · North Texas 46.8 · North Texas 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | North Texas · correct | North Texas -27.5 · correct | Over 57.5 · correct |
| Tulsa vs. Navy · Oct 10, 12:30:00 PT | 26–34 (away–home) | Tulsa 22.6 · Navy 26.4 · <details><summary>Earlier score forecast</summary>Tulsa 19.0 · Navy 32.1 · Navy 79.8% · Earlier score model · V148 football ridge, local score distribution</details> | Navy · correct | Navy -2.5 · correct | Under 48.5 · wrong |
| Eastern Michigan vs. Akron · Oct 10, 12:30:00 PT | 25–23 (away–home) | Eastern Michigan 28.8 · Akron 23.9 · <details><summary>Earlier score forecast</summary>Eastern Michigan 23.2 · Akron 27.0 · Akron 61.5% · Earlier score model · V148 football ridge, local score distribution</details> | Eastern Michigan · correct | Akron +5.5 · correct | Under 51.5 · correct |
| Buffalo vs. Toledo · Oct 10, 12:30:00 PT | 23–8 (away–home) | Buffalo 17.7 · Toledo 37.3 · <details><summary>Earlier score forecast</summary>Buffalo 19.0 · Toledo 39.2 · Toledo 92.9% · Earlier score model · V148 football ridge, local score distribution</details> | Toledo · wrong | Buffalo +27.5 · correct | Over 54.5 · wrong |
| Central Michigan vs. Ohio · Oct 10, 12:30:00 PT | 14–31 (away–home) | Central Michigan 21.4 · Ohio 25.4 · <details><summary>Earlier score forecast</summary>Central Michigan 17.4 · Ohio 32.6 · Ohio 83.2% · Earlier score model · V148 football ridge, local score distribution</details> | Ohio · correct | Ohio -2.5 · correct | Over 43.5 · correct |
| Kent State vs. Western Michigan · Oct 10, 12:30:00 PT | 7–38 (away–home) | Kent State 14.8 · Western Michigan 30.0 · <details><summary>Earlier score forecast</summary>Kent State 12.9 · Western Michigan 36.8 · Western Michigan 94.7% · Earlier score model · V148 football ridge, local score distribution</details> | Western Michigan · correct | Western Michigan -13.5 · correct | Over 41.5 · correct |
| UConn vs. Temple · Oct 10, 12:45:00 PT | 34–20 (away–home) | UConn 25.1 · Temple 29.9 · <details><summary>Earlier score forecast</summary>UConn 30.4 · Temple 26.8 · UConn 57.1% · Earlier score model · V148 football ridge, local score distribution</details> | Temple · wrong | Temple -3.5 · wrong | Under 55.5 · correct |
| Tennessee vs. Arkansas · Oct 10, 13:15:00 PT | 24–17 (away–home) | Tennessee 32.5 · Arkansas 19.7 · <details><summary>Earlier score forecast</summary>Tennessee 32.5 · Arkansas 24.0 · Tennessee 74.2% · Earlier score model · V148 football ridge, local score distribution</details> | Tennessee · correct | Arkansas +13.5 · correct | Under 52.5 · correct |
| Maryland vs. Ohio State · Oct 10, 13:15:00 PT | 16–45 (away–home) | Maryland 11.8 · Ohio State 45.0 · <details><summary>Earlier score forecast</summary>Maryland 10.8 · Ohio State 41.9 · Ohio State 98.4% · Earlier score model · V148 football ridge, local score distribution</details> | Ohio State · correct | Maryland +33.5 · correct | Over 56.5 · correct |
| San Diego State vs. Oregon State · Oct 10, 15:00:00 PT | 14–66 (away–home) | San Diego State 18.5 · Oregon State 35.0 · <details><summary>Earlier score forecast</summary>San Diego State 20.6 · Oregon State 26.9 · Oregon State 72.0% · Earlier score model · V148 football ridge, local score distribution</details> | Oregon State · correct | Oregon State -14.5 · correct | Over 52.5 · correct |
| LSU vs. Kentucky · Oct 10, 16:00:00 PT | 34–35 (away–home) | LSU 30.1 · Kentucky 21.6 · <details><summary>Earlier score forecast</summary>LSU 27.8 · Kentucky 22.6 · LSU 61.5% · Earlier score model · V148 football ridge, local score distribution</details> | LSU · wrong | Kentucky +9.5 · correct | Over 50.5 · correct |
| UAB vs. Memphis · Oct 10, 16:00:00 PT | 13–38 (away–home) | UAB 19.4 · Memphis 36.1 · <details><summary>Earlier score forecast</summary>UAB 18.1 · Memphis 39.1 · Memphis 91.6% · Earlier score model · V148 football ridge, local score distribution</details> | Memphis · correct | Memphis -15.5 · correct | Over 53.5 · wrong |
| Nevada vs. UTEP · Oct 10, 16:00:00 PT | 30–13 (away–home) | Nevada 29.5 · UTEP 20.7 · <details><summary>Earlier score forecast</summary>Nevada 28.0 · UTEP 24.7 · Nevada 63.7% · Earlier score model · V148 football ridge, local score distribution</details> | Nevada · correct | UTEP +9.5 · wrong | Over 47.5 · wrong |
| North Dakota State vs. UNLV · Oct 10, 16:00:00 PT | 7–13 (away–home) | North Dakota State 25.7 · UNLV 23.8 · <details><summary>Earlier score forecast</summary>North Dakota State 21.1 · UNLV 29.2 · UNLV 70.8% · Earlier score model · V148 football ridge, local score distribution</details> | North Dakota State · wrong | UNLV +2.5 · correct | Under 47.5 · correct |
| Coastal Carolina vs. Marshall · Oct 10, 16:00:00 PT | 27–21 (away–home) | Coastal Carolina 25.5 · Marshall 31.3 · <details><summary>Earlier score forecast</summary>Coastal Carolina 23.6 · Marshall 30.4 · Marshall 62.1% · Earlier score model · V148 football ridge, local score distribution</details> | Marshall · wrong | Marshall -4.5 · wrong | Under 57.5 · correct |
| Georgia vs. Alabama · Oct 10, 16:30:00 PT | 20–17 (away–home) | Georgia 25.8 · Alabama 28.3 · <details><summary>Earlier score forecast</summary>Georgia 30.4 · Alabama 30.6 · Georgia 50.3% · Earlier score model · V148 football ridge, local score distribution</details> | Alabama · wrong | Georgia +2.5 · correct | Over 51.5 · wrong |
| Syracuse vs. Virginia · Oct 10, 16:30:00 PT | 25–28 (away–home) | Syracuse 19.5 · Virginia 32.5 · <details><summary>Earlier score forecast</summary>Syracuse 18.0 · Virginia 34.7 · Virginia 85.7% · Earlier score model · V148 football ridge, local score distribution</details> | Virginia · correct | Virginia -11.5 · wrong | Under 48.5 · wrong |
| USC vs. Penn State · Oct 10, 16:30:00 PT | 31–23 (away–home) | USC 27.9 · Penn State 27.0 · <details><summary>Earlier score forecast</summary>USC 23.1 · Penn State 32.9 · Penn State 71.1% · Earlier score model · V148 football ridge, local score distribution</details> | Penn State · wrong | USC +1.5 · correct | Under 55.5 · correct |
| Air Force vs. Northern Illinois · Oct 10, 16:30:00 PT | 28–7 (away–home) | Air Force 29.4 · Northern Illinois 22.1 · <details><summary>Earlier score forecast</summary>Air Force 27.9 · Northern Illinois 22.9 · Air Force 60.6% · Earlier score model · V148 football ridge, local score distribution</details> | Air Force · correct | Northern Illinois +7.5 · wrong | Under 47.5 · correct |
| James Madison vs. Georgia Southern · Oct 10, 16:30:00 PT | 27–24 (away–home) | James Madison 30.9 · Georgia Southern 23.2 · <details><summary>Earlier score forecast</summary>James Madison 35.5 · Georgia Southern 19.3 · James Madison 86.6% · Earlier score model · V148 football ridge, local score distribution</details> | James Madison · correct | James Madison -7.5 · wrong | Over 52.5 · wrong |
| Louisiana vs. Louisiana Tech · Oct 10, 16:30:00 PT | 31–32 (away–home) | Louisiana 23.6 · Louisiana Tech 26.3 · <details><summary>Earlier score forecast</summary>Louisiana 25.0 · Louisiana Tech 30.4 · Louisiana Tech 60.2% · Earlier score model · V148 football ridge, local score distribution</details> | Louisiana Tech · correct | Louisiana +3.5 · correct | Under 51.5 · wrong |
| Kansas vs. Utah · Oct 10, 17:00:00 PT | 24–41 (away–home) | Kansas 17.4 · Utah 33.9 · <details><summary>Earlier score forecast</summary>Kansas 15.2 · Utah 40.1 · Utah 95.0% · Earlier score model · V148 football ridge, local score distribution</details> | Utah · correct | Utah -14.5 · correct | Over 49.5 · correct |
| Minnesota vs. Purdue · Oct 10, 17:00:00 PT | 13–41 (away–home) | Minnesota 26.2 · Purdue 24.7 · <details><summary>Earlier score forecast</summary>Minnesota 32.7 · Purdue 23.1 · Minnesota 79.8% · Earlier score model · V148 football ridge, local score distribution</details> | Minnesota · wrong | Purdue +2.5 · correct | Over 49.5 · correct |
| Hawai&#x27;i vs. Arizona State · Oct 10, 19:30:00 PT | 12–30 (away–home) | Hawai&#x27;i 15.6 · Arizona State 37.4 · <details><summary>Earlier score forecast</summary>Hawai&#x27;i 17.5 · Arizona State 36.0 · Arizona State 89.1% · Earlier score model · V148 football ridge, local score distribution</details> | Arizona State · correct | Arizona State -20.5 · wrong | Under 51.5 · correct |
| Boise State vs. Fresno State · Oct 10, 19:30:00 PT | 38–31 (away–home) | Boise State 28.7 · Fresno State 21.4 · <details><summary>Earlier score forecast</summary>Boise State 26.5 · Fresno State 23.1 · Boise State 59.9% · Earlier score model · V148 football ridge, local score distribution</details> | Boise State · correct | Fresno State +9.5 · correct | Over 47.5 · correct |

<details><summary>Forecast clocks, market quote and issue times, model IDs and exact-pair proof for each game</summary>

| Game | Market | Policy / score source | Quote, PT | Issued, PT | Market evidence |
|---|---|---|---|---|---|
| Southern Miss vs. Troy | Score forecast | V148 football ridge, local score distribution | Input Oct 6, 16:00:00 PT | — | archived pregame-input replay |
| Southern Miss vs. Troy | Winner | forecast-only preseason stack | Oct 6, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Southern Miss vs. Troy | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 6, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Southern Miss vs. Troy | Total | team_h84_s8_m2 | Oct 6, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Jacksonville State vs. Kennesaw State | Score forecast | V148 football ridge, local score distribution | Input Oct 7, 15:00:00 PT | — | archived pregame-input replay |
| Jacksonville State vs. Kennesaw State | Winner | forecast-only preseason stack | Oct 7, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Jacksonville State vs. Kennesaw State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 7, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Jacksonville State vs. Kennesaw State | Total | team_h84_s8_m2 | Oct 7, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Mexico State vs. Florida International | Score forecast | V148 football ridge, local score distribution | Input Oct 7, 15:30:00 PT | — | archived pregame-input replay |
| New Mexico State vs. Florida International | Winner | forecast-only preseason stack | Oct 7, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Mexico State vs. Florida International | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 7, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Mexico State vs. Florida International | Total | team_h84_s8_m2 | Oct 7, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Sam Houston vs. Liberty | Score forecast | V148 football ridge, local score distribution | Input Oct 8, 15:00:00 PT | — | archived pregame-input replay |
| Sam Houston vs. Liberty | Winner | forecast-only preseason stack | Oct 8, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Sam Houston vs. Liberty | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 8, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Sam Houston vs. Liberty | Total | team_h84_s8_m2 | Oct 8, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Missouri State vs. Western Kentucky | Score forecast | V148 football ridge, local score distribution | Input Oct 8, 15:00:00 PT | — | archived pregame-input replay |
| Missouri State vs. Western Kentucky | Winner | forecast-only preseason stack | Oct 8, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Missouri State vs. Western Kentucky | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 8, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Missouri State vs. Western Kentucky | Total | team_h84_s8_m2 | Oct 8, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Florida vs. UTSA | Score forecast | V148 football ridge, local score distribution | Input Oct 8, 15:30:00 PT | — | archived pregame-input replay |
| South Florida vs. UTSA | Winner | forecast-only preseason stack | Oct 8, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Florida vs. UTSA | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 8, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| South Florida vs. UTSA | Total | team_h84_s8_m2 | Oct 8, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Alabama vs. Arkansas State | Score forecast | V148 football ridge, local score distribution | Input Oct 8, 15:30:00 PT | — | archived pregame-input replay |
| South Alabama vs. Arkansas State | Winner | forecast-only preseason stack | Oct 8, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Alabama vs. Arkansas State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 8, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| South Alabama vs. Arkansas State | Total | team_h84_s8_m2 | Oct 8, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida State vs. Louisville | Score forecast | V148 football ridge, local score distribution | Input Oct 9, 15:00:00 PT | — | archived pregame-input replay |
| Florida State vs. Louisville | Winner | forecast-only preseason stack | Oct 9, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida State vs. Louisville | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 9, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida State vs. Louisville | Total | team_h84_s8_m2 | Oct 9, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Iowa vs. Washington | Score forecast | V148 football ridge, local score distribution | Input Oct 9, 17:00:00 PT | — | archived pregame-input replay |
| Iowa vs. Washington | Winner | forecast-only preseason stack | Oct 9, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Iowa vs. Washington | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 9, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Iowa vs. Washington | Total | team_h84_s8_m2 | Oct 9, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Washington State vs. Utah State | Score forecast | V148 football ridge, local score distribution | Input Oct 9, 17:00:00 PT | — | archived pregame-input replay |
| Washington State vs. Utah State | Winner | forecast-only preseason stack | Oct 9, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Washington State vs. Utah State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 9, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Washington State vs. Utah State | Total | team_h84_s8_m2 | Oct 9, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wyoming vs. San José State | Score forecast | V148 football ridge, local score distribution | Input Oct 9, 17:00:00 PT | — | archived pregame-input replay |
| Wyoming vs. San José State | Winner | forecast-only preseason stack | Oct 9, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wyoming vs. San José State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 9, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wyoming vs. San José State | Total | team_h84_s8_m2 | Oct 9, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Iowa State vs. BYU | Score forecast | V148 football ridge, local score distribution | Input Oct 9, 18:15:00 PT | — | archived pregame-input replay |
| Iowa State vs. BYU | Winner | forecast-only preseason stack | Oct 9, 19:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Iowa State vs. BYU | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 9, 19:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Iowa State vs. BYU | Total | team_h84_s8_m2 | Oct 9, 19:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas A&amp;M vs. Missouri | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 08:00:00 PT | — | archived pregame-input replay |
| Texas A&amp;M vs. Missouri | Winner | forecast-only preseason stack | Oct 10, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas A&amp;M vs. Missouri | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas A&amp;M vs. Missouri | Total | team_h84_s8_m2 | Oct 10, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arizona vs. West Virginia | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 08:00:00 PT | — | archived pregame-input replay |
| Arizona vs. West Virginia | Winner | forecast-only preseason stack | Oct 10, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arizona vs. West Virginia | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arizona vs. West Virginia | Total | team_h84_s8_m2 | Oct 10, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UCF vs. Oklahoma State | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 08:00:00 PT | — | archived pregame-input replay |
| UCF vs. Oklahoma State | Winner | forecast-only preseason stack | Oct 10, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UCF vs. Oklahoma State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UCF vs. Oklahoma State | Total | team_h84_s8_m2 | Oct 10, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Carolina vs. Pittsburgh | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 08:00:00 PT | — | archived pregame-input replay |
| North Carolina vs. Pittsburgh | Winner | forecast-only preseason stack | Oct 10, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Carolina vs. Pittsburgh | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Carolina vs. Pittsburgh | Total | team_h84_s8_m2 | Oct 10, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wake Forest vs. NC State | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 08:00:00 PT | — | archived pregame-input replay |
| Wake Forest vs. NC State | Winner | forecast-only preseason stack | Oct 10, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wake Forest vs. NC State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wake Forest vs. NC State | Total | team_h84_s8_m2 | Oct 10, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Indiana vs. Nebraska | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 08:00:00 PT | — | archived pregame-input replay |
| Indiana vs. Nebraska | Winner | forecast-only preseason stack | Oct 10, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Indiana vs. Nebraska | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Indiana vs. Nebraska | Total | team_h84_s8_m2 | Oct 10, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tulane vs. Army | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 08:00:00 PT | — | archived pregame-input replay |
| Tulane vs. Army | Winner | forecast-only preseason stack | Oct 10, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tulane vs. Army | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tulane vs. Army | Total | team_h84_s8_m2 | Oct 10, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Sacramento State vs. Bowling Green | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 08:00:00 PT | — | archived pregame-input replay |
| Sacramento State vs. Bowling Green | Winner | forecast-only preseason stack | Oct 10, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Sacramento State vs. Bowling Green | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Sacramento State vs. Bowling Green | Total | team_h84_s8_m2 | Oct 10, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ball State vs. Northwestern | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 08:30:00 PT | — | archived pregame-input replay |
| Ball State vs. Northwestern | Winner | forecast-only preseason stack | Oct 10, 09:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ball State vs. Northwestern | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 09:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Ball State vs. Northwestern | Total | team_h84_s8_m2 | Oct 10, 09:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Carolina vs. Florida | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 08:45:00 PT | — | archived pregame-input replay |
| South Carolina vs. Florida | Winner | forecast-only preseason stack | Oct 10, 09:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Carolina vs. Florida | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 09:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Carolina vs. Florida | Total | team_h84_s8_m2 | Oct 10, 09:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Rice vs. East Carolina | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 09:00:00 PT | — | archived pregame-input replay |
| Rice vs. East Carolina | Winner | forecast-only preseason stack | Oct 10, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Rice vs. East Carolina | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Rice vs. East Carolina | Total | team_h84_s8_m2 | Oct 10, 09:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Old Dominion vs. App State | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 09:00:00 PT | — | archived pregame-input replay |
| Old Dominion vs. App State | Winner | forecast-only preseason stack | Oct 10, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Old Dominion vs. App State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Old Dominion vs. App State | Total | team_h84_s8_m2 | Oct 10, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Miami (OH) vs. Massachusetts | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 10:00:00 PT | — | archived pregame-input replay |
| Miami (OH) vs. Massachusetts | Winner | forecast-only preseason stack | Oct 10, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Miami (OH) vs. Massachusetts | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 10:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Miami (OH) vs. Massachusetts | Total | team_h84_s8_m2 | Oct 10, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas vs. Oklahoma | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 11:30:00 PT | — | archived pregame-input replay |
| Texas vs. Oklahoma | Winner | forecast-only preseason stack | Oct 10, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas vs. Oklahoma | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas vs. Oklahoma | Total | team_h84_s8_m2 | Oct 10, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Ole Miss vs. Vanderbilt | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 11:30:00 PT | — | archived pregame-input replay |
| Ole Miss vs. Vanderbilt | Winner | forecast-only preseason stack | Oct 10, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ole Miss vs. Vanderbilt | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ole Miss vs. Vanderbilt | Total | team_h84_s8_m2 | Oct 10, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Houston vs. Kansas State | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 11:30:00 PT | — | archived pregame-input replay |
| Houston vs. Kansas State | Winner | forecast-only preseason stack | Oct 10, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Houston vs. Kansas State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Houston vs. Kansas State | Total | team_h84_s8_m2 | Oct 10, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Duke vs. Georgia Tech | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 11:30:00 PT | — | archived pregame-input replay |
| Duke vs. Georgia Tech | Winner | forecast-only preseason stack | Oct 10, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Duke vs. Georgia Tech | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Duke vs. Georgia Tech | Total | team_h84_s8_m2 | Oct 10, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Stanford vs. Notre Dame | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 11:30:00 PT | — | archived pregame-input replay |
| Stanford vs. Notre Dame | Winner | forecast-only preseason stack | Oct 10, 12:10:06 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Stanford vs. Notre Dame | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Stanford vs. Notre Dame | Total | team_h84_s8_m2 | Oct 10, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Virginia Tech vs. California | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 11:30:00 PT | — | archived pregame-input replay |
| Virginia Tech vs. California | Winner | forecast-only preseason stack | Oct 10, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Virginia Tech vs. California | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Virginia Tech vs. California | Total | team_h84_s8_m2 | Oct 10, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Illinois vs. Michigan State | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 11:30:00 PT | — | archived pregame-input replay |
| Illinois vs. Michigan State | Winner | forecast-only preseason stack | Oct 10, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Illinois vs. Michigan State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Illinois vs. Michigan State | Total | team_h84_s8_m2 | Oct 10, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| UCLA vs. Oregon | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 11:30:00 PT | — | archived pregame-input replay |
| UCLA vs. Oregon | Winner | forecast-only preseason stack | Oct 10, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UCLA vs. Oregon | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UCLA vs. Oregon | Total | team_h84_s8_m2 | Oct 10, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Charlotte vs. North Texas | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 11:30:00 PT | — | archived pregame-input replay |
| Charlotte vs. North Texas | Winner | forecast-only preseason stack | Oct 10, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Charlotte vs. North Texas | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Charlotte vs. North Texas | Total | team_h84_s8_m2 | Oct 10, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tulsa vs. Navy | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 11:30:00 PT | — | archived pregame-input replay |
| Tulsa vs. Navy | Winner | forecast-only preseason stack | Oct 10, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tulsa vs. Navy | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Tulsa vs. Navy | Total | team_h84_s8_m2 | Oct 10, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Eastern Michigan vs. Akron | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 11:30:00 PT | — | archived pregame-input replay |
| Eastern Michigan vs. Akron | Winner | forecast-only preseason stack | Oct 10, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Eastern Michigan vs. Akron | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Eastern Michigan vs. Akron | Total | team_h84_s8_m2 | Oct 10, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Buffalo vs. Toledo | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 11:30:00 PT | — | archived pregame-input replay |
| Buffalo vs. Toledo | Winner | forecast-only preseason stack | Oct 10, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| Buffalo vs. Toledo | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Buffalo vs. Toledo | Total | team_h84_s8_m2 | Oct 10, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Central Michigan vs. Ohio | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 11:30:00 PT | — | archived pregame-input replay |
| Central Michigan vs. Ohio | Winner | forecast-only preseason stack | Oct 10, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Central Michigan vs. Ohio | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Central Michigan vs. Ohio | Total | team_h84_s8_m2 | Oct 10, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Kent State vs. Western Michigan | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 11:30:00 PT | — | archived pregame-input replay |
| Kent State vs. Western Michigan | Winner | forecast-only preseason stack | Oct 10, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kent State vs. Western Michigan | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Kent State vs. Western Michigan | Total | team_h84_s8_m2 | Oct 10, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| UConn vs. Temple | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 11:45:00 PT | — | archived pregame-input replay |
| UConn vs. Temple | Winner | forecast-only preseason stack | Oct 10, 12:30:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| UConn vs. Temple | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 12:30:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| UConn vs. Temple | Total | team_h84_s8_m2 | Oct 10, 12:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tennessee vs. Arkansas | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 12:15:00 PT | — | archived pregame-input replay |
| Tennessee vs. Arkansas | Winner | forecast-only preseason stack | Oct 10, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tennessee vs. Arkansas | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tennessee vs. Arkansas | Total | team_h84_s8_m2 | Oct 10, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Maryland vs. Ohio State | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 12:15:00 PT | — | archived pregame-input replay |
| Maryland vs. Ohio State | Winner | forecast-only preseason stack | Oct 10, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Maryland vs. Ohio State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Maryland vs. Ohio State | Total | team_h84_s8_m2 | Oct 10, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| San Diego State vs. Oregon State | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 14:00:00 PT | — | archived pregame-input replay |
| San Diego State vs. Oregon State | Winner | forecast-only preseason stack | Oct 10, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| San Diego State vs. Oregon State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| San Diego State vs. Oregon State | Total | team_h84_s8_m2 | Oct 10, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| LSU vs. Kentucky | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 15:00:00 PT | — | archived pregame-input replay |
| LSU vs. Kentucky | Winner | forecast-only preseason stack | Oct 10, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| LSU vs. Kentucky | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| LSU vs. Kentucky | Total | team_h84_s8_m2 | Oct 10, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UAB vs. Memphis | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 15:00:00 PT | — | archived pregame-input replay |
| UAB vs. Memphis | Winner | forecast-only preseason stack | Oct 10, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UAB vs. Memphis | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UAB vs. Memphis | Total | team_h84_s8_m2 | Oct 10, 15:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Nevada vs. UTEP | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 15:00:00 PT | — | archived pregame-input replay |
| Nevada vs. UTEP | Winner | forecast-only preseason stack | Oct 10, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Nevada vs. UTEP | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Nevada vs. UTEP | Total | team_h84_s8_m2 | Oct 10, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Dakota State vs. UNLV | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 15:00:00 PT | — | archived pregame-input replay |
| North Dakota State vs. UNLV | Winner | forecast-only preseason stack | Oct 10, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Dakota State vs. UNLV | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Dakota State vs. UNLV | Total | team_h84_s8_m2 | Oct 10, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Coastal Carolina vs. Marshall | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 15:00:00 PT | — | archived pregame-input replay |
| Coastal Carolina vs. Marshall | Winner | forecast-only preseason stack | Oct 10, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Coastal Carolina vs. Marshall | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Coastal Carolina vs. Marshall | Total | team_h84_s8_m2 | Oct 10, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia vs. Alabama | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 15:30:00 PT | — | archived pregame-input replay |
| Georgia vs. Alabama | Winner | forecast-only preseason stack | Oct 10, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia vs. Alabama | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia vs. Alabama | Total | team_h84_s8_m2 | Oct 10, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Syracuse vs. Virginia | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 15:30:00 PT | — | archived pregame-input replay |
| Syracuse vs. Virginia | Winner | forecast-only preseason stack | Oct 10, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Syracuse vs. Virginia | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Syracuse vs. Virginia | Total | team_h84_s8_m2 | Oct 10, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| USC vs. Penn State | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 15:30:00 PT | — | archived pregame-input replay |
| USC vs. Penn State | Winner | forecast-only preseason stack | Oct 10, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| USC vs. Penn State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| USC vs. Penn State | Total | team_h84_s8_m2 | Oct 10, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Air Force vs. Northern Illinois | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 15:30:00 PT | — | archived pregame-input replay |
| Air Force vs. Northern Illinois | Winner | forecast-only preseason stack | Oct 10, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Air Force vs. Northern Illinois | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Air Force vs. Northern Illinois | Total | team_h84_s8_m2 | Oct 10, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| James Madison vs. Georgia Southern | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 15:30:00 PT | — | archived pregame-input replay |
| James Madison vs. Georgia Southern | Winner | forecast-only preseason stack | Oct 10, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| James Madison vs. Georgia Southern | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| James Madison vs. Georgia Southern | Total | team_h84_s8_m2 | Oct 10, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Louisiana vs. Louisiana Tech | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 15:30:00 PT | — | archived pregame-input replay |
| Louisiana vs. Louisiana Tech | Winner | forecast-only preseason stack | Oct 10, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisiana vs. Louisiana Tech | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Louisiana vs. Louisiana Tech | Total | team_h84_s8_m2 | Oct 10, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Kansas vs. Utah | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 16:00:00 PT | — | archived pregame-input replay |
| Kansas vs. Utah | Winner | forecast-only preseason stack | Oct 10, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kansas vs. Utah | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kansas vs. Utah | Total | team_h84_s8_m2 | Oct 10, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Minnesota vs. Purdue | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 16:00:00 PT | — | archived pregame-input replay |
| Minnesota vs. Purdue | Winner | forecast-only preseason stack | Oct 10, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Minnesota vs. Purdue | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Minnesota vs. Purdue | Total | team_h84_s8_m2 | Oct 10, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Hawai&#x27;i vs. Arizona State | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 18:30:00 PT | — | archived pregame-input replay |
| Hawai&#x27;i vs. Arizona State | Winner | forecast-only preseason stack | Oct 10, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Hawai&#x27;i vs. Arizona State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Hawai&#x27;i vs. Arizona State | Total | team_h84_s8_m2 | Oct 10, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Boise State vs. Fresno State | Score forecast | V148 football ridge, local score distribution | Input Oct 10, 18:30:00 PT | — | archived pregame-input replay |
| Boise State vs. Fresno State | Winner | forecast-only preseason stack | Oct 10, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Boise State vs. Fresno State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Oct 10, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Boise State vs. Fresno State | Total | team_h84_s8_m2 | Oct 10, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |

| Southern Miss vs. Troy | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 6, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Jacksonville State vs. Kennesaw State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 7, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| New Mexico State vs. Florida International | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 7, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Sam Houston vs. Liberty | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 8, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Missouri State vs. Western Kentucky | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 8, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| South Florida vs. UTSA | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 8, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| South Alabama vs. Arkansas State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 8, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Florida State vs. Louisville | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 9, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Iowa vs. Washington | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 9, 17:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Washington State vs. Utah State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 9, 17:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Wyoming vs. San José State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 9, 17:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Iowa State vs. BYU | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 9, 18:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Texas A&amp;M vs. Missouri | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Arizona vs. West Virginia | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UCF vs. Oklahoma State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| North Carolina vs. Pittsburgh | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Wake Forest vs. NC State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Indiana vs. Nebraska | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Tulane vs. Army | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Sacramento State vs. Bowling Green | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Ball State vs. Northwestern | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 08:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| South Carolina vs. Florida | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 08:45:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Rice vs. East Carolina | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 09:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Old Dominion vs. App State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 09:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Miami (OH) vs. Massachusetts | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 10:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Texas vs. Oklahoma | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Ole Miss vs. Vanderbilt | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Houston vs. Kansas State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Duke vs. Georgia Tech | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Stanford vs. Notre Dame | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Virginia Tech vs. California | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Illinois vs. Michigan State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UCLA vs. Oregon | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Charlotte vs. North Texas | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Tulsa vs. Navy | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Eastern Michigan vs. Akron | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Buffalo vs. Toledo | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Central Michigan vs. Ohio | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Kent State vs. Western Michigan | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UConn vs. Temple | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 11:45:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Tennessee vs. Arkansas | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 12:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Maryland vs. Ohio State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 12:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| San Diego State vs. Oregon State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 14:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| LSU vs. Kentucky | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UAB vs. Memphis | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Nevada vs. UTEP | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| North Dakota State vs. UNLV | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Coastal Carolina vs. Marshall | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Georgia vs. Alabama | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Syracuse vs. Virginia | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| USC vs. Penn State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Air Force vs. Northern Illinois | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| James Madison vs. Georgia Southern | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Louisiana vs. Louisiana Tech | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Kansas vs. Utah | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Minnesota vs. Purdue | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Hawai&#x27;i vs. Arizona State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 18:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Boise State vs. Fresno State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Oct 10, 18:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |

</details>

Selected model and Kalshi each choose a side on the same contract. The projected scores use the score source shown in the clock table. A missing pair remains in the fixture count.

[All weeks](README.md) · [Previous week](week-05.md) · [Next week](week-07.md)

</details>
