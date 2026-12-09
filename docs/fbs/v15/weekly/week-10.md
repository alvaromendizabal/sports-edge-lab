# Week 10 · Regular season

[Open the live cutoff dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Top five with features and decision rules](horizon-top-five.csv) · [Every contract, issue and coverage gap](horizon-fixtures.csv)

| Forecast cutoff | Market | Season-selected policy | Correct / graded | Accuracy | Matched Kalshi | Missing finals | More correct for 70% |
|---|---|---|---:|---:|---:|---:|---:|
| T−5 days | Winner | interactions ExtraTrees from 2020 · 25% football blend | 37/59 | 62.71% | 38/59 | 4 | 5 |
| T−5 days | Spread | book and form ridge from 2020 · 51.5% confidence gate | 32/58 | 55.17% | 34/58 | 5 | 9 |
| T−5 days | Total | book and form ridge from 2020 · score means | 27/58 | 46.55% | 29/58 | 5 | 14 |
| T−1 day | Winner | Joint score law with current and earlier prices | 42/62 | 67.74% | 41/62 | 1 | 2 |
| T−1 day | Spread | Earlier-week native-price gradient boosting · 50% residual correction | 37/60 | 61.67% | 36/60 | 3 | 5 |
| T−1 day | Total | book and form ExtraTrees from 2020 · reverse local curve | 39/62 | 62.90% | 34/62 | 1 | 5 |
| T−1 hour | Winner | football ExtraTrees from 2020 · 55% confidence gate | 43/62 | 69.35% | 43/62 | 1 | 1 |
| T−1 hour | Spread | interactions ExtraTrees from 2020 · global settlement probability | 30/60 | 50.00% | 32/60 | 3 | 12 |
| T−1 hour | Total | book and form ridge from 2020 · 51.5% confidence gate | 34/62 | 54.84% | 38/62 | 1 | 10 |
| Just before T−15 | Winner | forecast-only preseason stack | 45/63 | 71.43% | 44/63 | 0 | 0 |
| Just before T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 30/63 | 47.62% | 30/63 | 0 | 15 |
| Just before T−15 | Total | team_h84_s8_m2 | 34/63 | 53.97% | 34/63 | 0 | 11 |
| Exact T−15 | Winner | forecast-only preseason stack | 42/59 | 71.19% | 41/59 | 4 | 0 |
| Exact T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 18/38 | 47.37% | 17/38 | 25 | 9 |
| Exact T−15 | Total | earlier_season/pooled_opponents/ridge_2016 | 25/43 | 58.14% | 23/43 | 20 | 6 |

Season-selected rules stay fixed across weeks. The top-five file also ranks the policies on each week’s own contracts. Each total uses graded 2026 games and a matched Kalshi reference. Historical model choices are retrospective.

<details><summary>Earlier T−15 release and fixture evidence</summary>

[All weeks](README.md) · [Previous week](week-09.md) · [Next week](week-11.md)

2026-11-03 through 2026-11-07 Pacific · 63 fixtures · 63 finals · NCAA schedule.

| Market, same saved model | Latest at or before T−15 | Matched Kalshi | Exact T−15 | Matched Kalshi |
|---|---:|---:|---:|---:|
| Winner · Preseason winner stack | 45/63 | 44/63 | 42/59 | 41/59 |
| Spread · Confidence-gated joint margin | 21/63 | 30/63 | 13/38 | 17/38 |
| Total · Team scoring residual | 34/63 | 34/63 | 23/43 | 23/43 |


## Registered top five

<details><summary>Latest at or before T−15</summary>

| Market | Rank | Model and policy | Correct / graded | Accuracy | Matched Kalshi |
|---|---:|---|---:|---:|---:|
| Winner | 1 | Joint margin model · <code>joint_margin_14f9034d5b83</code> | 46/63 | 73.0% | 44/63 |
| Winner | 2 | Archived football probability · <code>intercept</code> | 45/63 | 71.4% | 44/63 |
| Winner | 2 | Team points adjustment · <code>v160_points8_opponent</code> | 45/63 | 71.4% | 44/63 |
| Winner | 2 | Earlier-settled model election · <code>weekly full</code> | 45/63 | 71.4% | 44/63 |
| Winner | 2 | Preseason winner stack · <code>forecast-only preseason stack</code> | 45/63 | 71.4% | 44/63 |
| Spread | 1 | Confidence-gated joint margin model · <code>conf_0525_kalshi__joint_margin_ac0a39dfd551</code> | 43/63 | 68.3% | 30/63 |
| Spread | 1 | Confidence-gated joint margin model · <code>conf_0550_curve__joint_margin_ac0a39dfd551</code> | 43/63 | 68.3% | 30/63 |
| Spread | 1 | Confidence-gated joint margin model · <code>conf_0550_frozen_stack__joint_margin_ac0a39dfd551</code> | 43/63 | 68.3% | 30/63 |
| Spread | 1 | Confidence-gated joint margin model · <code>conf_0550_kalshi__joint_margin_ac0a39dfd551</code> | 43/63 | 68.3% | 30/63 |
| Spread | 1 | Confidence-gated joint margin model · <code>conf_0600_curve__joint_margin_ac0a39dfd551</code> | 43/63 | 68.3% | 30/63 |
| Total | 1 | Team residual adjustment · <code>team_h28_s24_m2</code> | 43/63 | 68.3% | 34/63 |
| Total | 2 | Team residual adjustment · <code>team residual 28d/24/0.5</code> | 42/63 | 66.7% | 34/63 |
| Total | 2 | Team residual adjustment · <code>team_h28_s24_m1</code> | 42/63 | 66.7% | 34/63 |
| Total | 2 | Team residual adjustment · <code>team_h28_s8_m0.5</code> | 42/63 | 66.7% | 34/63 |
| Total | 5 | Team residual adjustment · <code>team residual 28d/24/1</code> | 41/63 | 65.1% | 34/63 |

</details>

<details><summary>Verified exact T−15</summary>

| Market | Rank | Model and policy | Correct / graded | Accuracy | Matched Kalshi |
|---|---:|---|---:|---:|---:|
| Winner | 1 | Joint margin model · <code>joint_margin_14f9034d5b83</code> | 43/59 | 72.9% | 41/59 |
| Winner | 2 | Archived football probability · <code>intercept</code> | 42/59 | 71.2% | 41/59 |
| Winner | 2 | Earlier-settled model election · <code>weekly full</code> | 42/59 | 71.2% | 41/59 |
| Winner | 2 | Preseason winner stack · <code>forecast-only preseason stack</code> | 42/59 | 71.2% | 41/59 |
| Winner | 2 | Football ridge model · <code>earlier_season_ridge_market_classifier</code> | 42/59 | 71.2% | 41/59 |
| Spread | 1 | Archived football probability · <code>s157:2,0,2:-9:3:linear</code> | 26/38 | 68.4% | 17/38 |
| Spread | 1 | Archived football probability · <code>s157:3,0,1:-9:3:linear</code> | 26/38 | 68.4% | 17/38 |
| Spread | 1 | Joint margin model · <code>joint_margin_14f9034d5b83</code> | 26/38 | 68.4% | 17/38 |
| Spread | 1 | Joint margin model · <code>joint_margin_14f9034d5b83</code> | 26/38 | 68.4% | 17/38 |
| Spread | 1 | Confidence-gated joint margin model · <code>conf_0525_kalshi__joint_margin_14f9034d5b83</code> | 26/38 | 68.4% | 17/38 |
| Total | 1 | Team residual adjustment · <code>team_h28_s24_m2</code> | 31/43 | 72.1% | 23/43 |
| Total | 2 | Team residual adjustment · <code>team residual 28d/24/0.5</code> | 30/43 | 69.8% | 23/43 |
| Total | 2 | Team residual adjustment · <code>team_h28_s24_m1</code> | 30/43 | 69.8% | 23/43 |
| Total | 2 | Team residual adjustment · <code>team_h28_s8_m0.5</code> | 30/43 | 69.8% | 23/43 |
| Total | 5 | Team residual adjustment · <code>team residual 28d/24/1</code> | 29/43 | 67.4% | 23/43 |

</details>

Each entry represents a distinct full-season set of signed calls. The dashboard gives input features, policy rules, registration aliases and the number tied at fifth. Scores use held 2026 outcomes. [Live FBS dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Whole-season top five](top-five.csv)

## All games

| Game and kickoff | Final score or status | Reviewed spread-model points and earlier forecast | Winner pick | Signed spread pick | Total pick |
|---|---|---|---|---|---|
| Ohio vs. Akron · Nov 3, 16:00:00 PT | 28–20 (away–home) | Ohio 32.5 · Akron 20.5 · <details><summary>Earlier score forecast</summary>Ohio 33.3 · Akron 18.0 · Ohio 85.7% · Earlier score model · V148 football ridge, local score distribution</details> | Ohio · correct | Ohio -11.5 · wrong | Over 52.5 · wrong |
| Buffalo vs. Miami (OH) · Nov 3, 17:00:00 PT | 34–31 (away–home) | Buffalo 19.9 · Miami (OH) 27.4 · <details><summary>Earlier score forecast</summary>Buffalo 20.5 · Miami (OH) 29.2 · Miami (OH) 71.7% · Earlier score model · V148 football ridge, local score distribution</details> | Miami (OH) · wrong | Miami (OH) -6.5 · wrong | Over 44.5 · correct |
| Ball State vs. Massachusetts · Nov 4, 16:00:00 PT | 30–31 (away–home) | Ball State 23.1 · Massachusetts 26.9 · <details><summary>Earlier score forecast</summary>Ball State 23.7 · Massachusetts 29.5 · Massachusetts 58.4% · Earlier score model · V148 football ridge, local score distribution</details> | Massachusetts · correct | Massachusetts -2.5 · wrong | Over 48.5 · correct |
| Toledo vs. Sacramento State · Nov 4, 16:00:00 PT | 20–17 (away–home) | Toledo 39.4 · Sacramento State 14.3 · <details><summary>Earlier score forecast</summary>Toledo 40.2 · Sacramento State 13.5 · Toledo 96.0% · Earlier score model · V148 football ridge, local score distribution</details> | Toledo · correct | Toledo -24.5 · wrong | Over 52.5 · wrong |
| Central Michigan vs. Eastern Michigan · Nov 4, 16:30:00 PT | 35–7 (away–home) | Central Michigan 23.7 · Eastern Michigan 22.2 · <details><summary>Earlier score forecast</summary>Central Michigan 23.3 · Eastern Michigan 21.8 · Central Michigan 52.2% · Earlier score model · V148 football ridge, local score distribution</details> | Central Michigan · correct | Eastern Michigan +2.5 · wrong | Under 44.5 · correct |
| UTSA vs. Florida Atlantic · Nov 5, 16:30:00 PT | 29–60 (away–home) | UTSA 38.6 · Florida Atlantic 33.0 · <details><summary>Earlier score forecast</summary>UTSA 37.0 · Florida Atlantic 30.3 · UTSA 72.7% · Earlier score model · V148 football ridge, local score distribution</details> | UTSA · wrong | Florida Atlantic +7.5 · correct | Over 72.5 · correct |
| James Madison vs. Southern Miss · Nov 5, 17:00:00 PT | 54–23 (away–home) | James Madison 34.9 · Southern Miss 22.8 · <details><summary>Earlier score forecast</summary>James Madison 41.5 · Southern Miss 17.9 · James Madison 92.9% · Earlier score model · V148 football ridge, local score distribution</details> | James Madison · correct | Southern Miss +13.5 · wrong | Over 57.5 · correct |
| Virginia Tech vs. SMU · Nov 6, 16:00:00 PT | 28–51 (away–home) | Virginia Tech 24.8 · SMU 31.2 · <details><summary>Earlier score forecast</summary>Virginia Tech 22.6 · SMU 32.8 · SMU 71.7% · Earlier score model · V148 football ridge, local score distribution</details> | SMU · correct | SMU -5.5 · correct | Under 56.5 · wrong |
| South Florida vs. East Carolina · Nov 6, 16:30:00 PT | 17–20 (away–home) | South Florida 19.1 · East Carolina 21.7 · <details><summary>Earlier score forecast</summary>South Florida 24.7 · East Carolina 25.0 · South Florida 51.9% · Earlier score model · V148 football ridge, local score distribution</details> | East Carolina · correct | East Carolina -1.5 · correct | Under 40.5 · correct |
| Nebraska vs. Illinois · Nov 6, 17:00:00 PT | 13–24 (away–home) | Nebraska 28.1 · Illinois 24.4 · <details><summary>Earlier score forecast</summary>Nebraska 27.2 · Illinois 25.3 · Nebraska 60.2% · Earlier score model · V148 football ridge, local score distribution</details> | Nebraska · wrong | Illinois +4.5 · correct | Under 52.5 · correct |
| New Mexico vs. Nevada · Nov 6, 18:00:00 PT | 31–3 (away–home) | New Mexico 24.7 · Nevada 15.2 · <details><summary>Earlier score forecast</summary>New Mexico 30.6 · Nevada 20.9 · New Mexico 74.5% · Earlier score model · V148 football ridge, local score distribution</details> | New Mexico · correct | Nevada +9.5 · wrong | Under 38.5 · correct |
| TCU vs. Arizona · Nov 6, 19:15:00 PT | 28–29 (away–home) | TCU 20.6 · Arizona 27.8 · <details><summary>Earlier score forecast</summary>TCU 18.0 · Arizona 28.6 · Arizona 74.8% · Earlier score model · V148 football ridge, local score distribution</details> | Arizona · correct | Arizona -5.5 · wrong | Under 46.5 · wrong |
| Texas vs. Missouri · Nov 7, 09:00:00 PT | 34–20 (away–home) | Texas 23.0 · Missouri 21.2 · <details><summary>Earlier score forecast</summary>Texas 23.9 · Missouri 23.6 · Missouri 51.6% · Earlier score model · V148 football ridge, local score distribution</details> | Texas · correct | Missouri +2.5 · wrong | Under 43.5 · wrong |
| BYU vs. Utah · Nov 7, 09:00:00 PT | 20–28 (away–home) | BYU 22.6 · Utah 27.9 · <details><summary>Earlier score forecast</summary>BYU 21.2 · Utah 29.6 · Utah 69.9% · Earlier score model · V148 football ridge, local score distribution</details> | Utah · correct | Utah -4.5 · correct | Over 50.5 · wrong |
| Iowa State vs. Baylor · Nov 7, 09:00:00 PT | 31–42 (away–home) | Iowa State 20.6 · Baylor 31.4 · <details><summary>Earlier score forecast</summary>Iowa State 22.2 · Baylor 27.6 · Baylor 65.8% · Earlier score model · V148 football ridge, local score distribution</details> | Baylor · correct | Baylor -9.5 · correct | Under 50.5 · wrong |
| Clemson vs. Syracuse · Nov 7, 09:00:00 PT | 18–13 (away–home) | Clemson 25.8 · Syracuse 24.9 · <details><summary>Earlier score forecast</summary>Clemson 24.9 · Syracuse 25.3 · Clemson 52.2% · Earlier score model · V148 football ridge, local score distribution</details> | Syracuse · wrong | Syracuse +1.5 · wrong | Over 50.5 · wrong |
| Florida State vs. Boston College · Nov 7, 09:00:00 PT | 31–24 (away–home) | Florida State 29.6 · Boston College 24.1 · <details><summary>Earlier score forecast</summary>Florida State 28.1 · Boston College 23.8 · Florida State 60.9% · Earlier score model · V148 football ridge, local score distribution</details> | Florida State · correct | Boston College +5.5 · wrong | Under 53.5 · wrong |
| North Carolina vs. UConn · Nov 7, 09:00:00 PT | 38–21 (away–home) | North Carolina 31.2 · UConn 24.1 · <details><summary>Earlier score forecast</summary>North Carolina 25.2 · UConn 29.0 · UConn 55.9% · Earlier score model · V148 football ridge, local score distribution</details> | North Carolina · correct | UConn +7.5 · wrong | Over 55.5 · correct |
| UCLA vs. Minnesota · Nov 7, 09:00:00 PT | 34–20 (away–home) | UCLA 21.2 · Minnesota 18.7 · <details><summary>Earlier score forecast</summary>UCLA 24.6 · Minnesota 21.7 · UCLA 55.9% · Earlier score model · V148 football ridge, local score distribution</details> | UCLA · correct | Minnesota +3.5 · wrong | Under 38.5 · wrong |
| Tulsa vs. Tulane · Nov 7, 09:00:00 PT | 60–10 (away–home) | Tulsa 26.9 · Tulane 24.7 · <details><summary>Earlier score forecast</summary>Tulsa 20.7 · Tulane 28.0 · Tulane 70.5% · Earlier score model · V148 football ridge, local score distribution</details> | Tulsa · correct | Tulsa -2.5 · correct | Over 50.5 · correct |
| Duke vs. NC State · Nov 7, 09:30:00 PT | 41–3 (away–home) | Duke 28.2 · NC State 24.7 · <details><summary>Earlier score forecast</summary>Duke 28.3 · NC State 27.0 · Duke 58.1% · Earlier score model · V148 football ridge, local score distribution</details> | Duke · correct | NC State +4.5 · wrong | Under 53.5 · correct |
| Maryland vs. Purdue · Nov 7, 09:30:00 PT | 34–29 (away–home) | Maryland 25.4 · Purdue 31.1 · <details><summary>Earlier score forecast</summary>Maryland 28.3 · Purdue 31.5 · Purdue 52.8% · Earlier score model · V148 football ridge, local score distribution</details> | Purdue · wrong | Purdue -5.5 · wrong | Over 56.5 · correct |
| Arkansas vs. Auburn · Nov 7, 09:45:00 PT | 23–26 (away–home) | Arkansas 21.8 · Auburn 33.1 · <details><summary>Earlier score forecast</summary>Arkansas 20.1 · Auburn 29.1 · Auburn 71.4% · Earlier score model · V148 football ridge, local score distribution</details> | Auburn · correct | Auburn -10.5 · wrong | Under 53.5 · correct |
| Oklahoma State vs. Kansas State · Nov 7, 10:00:00 PT | 66–28 (away–home) | Oklahoma State 34.4 · Kansas State 28.0 · <details><summary>Earlier score forecast</summary>Oklahoma State 25.7 · Kansas State 32.2 · Kansas State 60.6% · Earlier score model · V148 football ridge, local score distribution</details> | Oklahoma State · correct | Oklahoma State -6.5 · correct | Over 63.5 · correct |
| Old Dominion vs. Coastal Carolina · Nov 7, 10:00:00 PT | 21–8 (away–home) | Old Dominion 19.3 · Coastal Carolina 26.7 · <details><summary>Earlier score forecast</summary>Old Dominion 23.2 · Coastal Carolina 23.6 · Coastal Carolina 53.1% · Earlier score model · V148 football ridge, local score distribution</details> | Coastal Carolina · wrong | Coastal Carolina -6.5 · wrong | Under 43.5 · correct |
| Georgia State vs. App State · Nov 7, 11:30:00 PT | 39–23 (away–home) | Georgia State 23.5 · App State 30.4 · <details><summary>Earlier score forecast</summary>Georgia State 27.2 · App State 32.0 · App State 58.7% · Earlier score model · V148 football ridge, local score distribution</details> | App State · wrong | App State -6.5 · wrong | Over 52.5 · correct |
| Texas A&amp;M vs. South Carolina · Nov 7, 12:00:00 PT | 9–17 (away–home) | Texas A&amp;M 22.9 · South Carolina 30.3 · <details><summary>Earlier score forecast</summary>Texas A&amp;M 25.5 · South Carolina 25.4 · Texas A&amp;M 57.8% · Earlier score model · V148 football ridge, local score distribution</details> | South Carolina · correct | South Carolina -6.5 · correct | Over 52.5 · wrong |
| UL Monroe vs. Arkansas State · Nov 7, 12:00:00 PT | 19–17 (away–home) | UL Monroe 18.9 · Arkansas State 34.3 · <details><summary>Earlier score forecast</summary>UL Monroe 18.5 · Arkansas State 35.0 · Arkansas State 85.4% · Earlier score model · V148 football ridge, local score distribution</details> | Arkansas State · wrong | Arkansas State -14.5 · wrong | Over 53.5 · wrong |
| Delaware vs. Kennesaw State · Nov 7, 12:00:00 PT | 40–42 (away–home) | Delaware 28.7 · Kennesaw State 27.3 · <details><summary>Earlier score forecast</summary>Delaware 23.9 · Kennesaw State 29.3 · Kennesaw State 59.9% · Earlier score model · V148 football ridge, local score distribution</details> | Kennesaw State · correct | Kennesaw State +1.5 · correct | Under 55.5 · wrong |
| Alabama vs. LSU · Nov 7, 12:30:00 PT | 31–13 (away–home) | Alabama 23.6 · LSU 30.9 · <details><summary>Earlier score forecast</summary>Alabama 25.4 · LSU 29.1 · LSU 55.3% · Earlier score model · V148 football ridge, local score distribution</details> | LSU · wrong | LSU -5.5 · wrong | Over 53.5 · wrong |
| Cincinnati vs. Houston · Nov 7, 12:30:00 PT | 24–31 (away–home) | Cincinnati 25.1 · Houston 36.8 · <details><summary>Earlier score forecast</summary>Cincinnati 21.5 · Houston 34.2 · Houston 80.1% · Earlier score model · V148 football ridge, local score distribution</details> | Houston · correct | Houston -9.5 · wrong | Over 60.5 · wrong |
| Merrimack vs. Wake Forest · Nov 7, 12:30:00 PT | 0–77 (away–home) | Merrimack 5.6 · Wake Forest 53.5 · <details><summary>Earlier score forecast</summary>Merrimack 1.0 · Wake Forest 52.7 · Wake Forest 99.7% · Earlier score model · V148 football ridge, local score distribution</details> | Wake Forest · correct | Wake Forest -45.5 · correct | Under 55.5 · wrong |
| Oregon vs. Ohio State · Nov 7, 12:30:00 PT | 41–28 (away–home) | Oregon 18.6 · Ohio State 27.1 · <details><summary>Earlier score forecast</summary>Oregon 18.5 · Ohio State 31.8 · Ohio State 80.4% · Earlier score model · V148 football ridge, local score distribution</details> | Ohio State · wrong | Ohio State -7.5 · wrong | Over 44.5 · correct |
| Penn State vs. Washington · Nov 7, 12:30:00 PT | 28–25 (away–home) | Penn State 21.6 · Washington 24.8 · <details><summary>Earlier score forecast</summary>Penn State 25.9 · Washington 23.8 · Penn State 57.1% · Earlier score model · V148 football ridge, local score distribution</details> | Penn State · correct | Washington -2.5 · wrong | Under 46.5 · wrong |
| Charlotte vs. UAB · Nov 7, 12:30:00 PT | 12–23 (away–home) | Charlotte 19.7 · UAB 28.7 · <details><summary>Earlier score forecast</summary>Charlotte 19.0 · UAB 33.4 · UAB 84.2% · Earlier score model · V148 football ridge, local score distribution</details> | UAB · correct | UAB -7.5 · correct | Under 46.5 · correct |
| Temple vs. Navy · Nov 7, 12:30:00 PT | 35–42 (away–home) | Temple 23.9 · Navy 31.6 · <details><summary>Earlier score forecast</summary>Temple 20.0 · Navy 34.2 · Navy 87.0% · Earlier score model · V148 football ridge, local score distribution</details> | Navy · correct | Navy -7.5 · wrong | Under 55.5 · wrong |
| Marshall vs. Georgia Southern · Nov 7, 12:30:00 PT | 13–49 (away–home) | Marshall 23.9 · Georgia Southern 31.1 · <details><summary>Earlier score forecast</summary>Marshall 21.1 · Georgia Southern 30.5 · Georgia Southern 69.9% · Earlier score model · V148 football ridge, local score distribution</details> | Georgia Southern · correct | Marshall +7.5 · wrong | Under 54.5 · wrong |
| Western Kentucky vs. Middle Tennessee · Nov 7, 12:30:00 PT | 42–51 (away–home) | Western Kentucky 28.7 · Middle Tennessee 26.1 · <details><summary>Earlier score forecast</summary>Western Kentucky 27.2 · Middle Tennessee 24.0 · Western Kentucky 64.0% · Earlier score model · V148 football ridge, local score distribution</details> | Western Kentucky · wrong | Western Kentucky -2.5 · wrong | Over 52.5 · correct |
| UCF vs. Kansas · Nov 7, 12:45:00 PT | 33–32 (away–home) | UCF 21.4 · Kansas 28.3 · <details><summary>Earlier score forecast</summary>UCF 26.2 · Kansas 29.2 · Kansas 53.1% · Earlier score model · V148 football ridge, local score distribution</details> | Kansas · wrong | Kansas -5.5 · wrong | Over 48.5 · correct |
| Rice vs. North Texas · Nov 7, 13:00:00 PT | 23–52 (away–home) | Rice 24.4 · North Texas 40.3 · <details><summary>Earlier score forecast</summary>Rice 20.2 · North Texas 44.9 · North Texas 95.7% · Earlier score model · V148 football ridge, local score distribution</details> | North Texas · correct | North Texas -14.5 · correct | Over 65.5 · correct |
| Northern Illinois vs. San José State · Nov 7, 13:00:00 PT | 19–30 (away–home) | Northern Illinois 20.3 · San José State 33.3 · <details><summary>Earlier score forecast</summary>Northern Illinois 18.2 · San José State 29.9 · San José State 78.9% · Earlier score model · V148 football ridge, local score distribution</details> | San José State · correct | San José State -3.5 · correct | Under 52.5 · correct |
| Missouri State vs. Florida International · Nov 7, 13:00:00 PT | 20–23 (away–home) | Missouri State 24.4 · Florida International 28.3 · <details><summary>Earlier score forecast</summary>Missouri State 19.0 · Florida International 32.1 · Florida International 79.8% · Earlier score model · V148 football ridge, local score distribution</details> | Florida International · correct | Missouri State +7.5 · correct | Under 49.5 · correct |
| Louisiana Tech vs. Troy · Nov 7, 13:00:00 PT | 41–17 (away–home) | Louisiana Tech 28.0 · Troy 21.1 · <details><summary>Earlier score forecast</summary>Louisiana Tech 27.0 · Troy 21.6 · Louisiana Tech 57.1% · Earlier score model · V148 football ridge, local score distribution</details> | Louisiana Tech · correct | Louisiana Tech -6.5 · correct | Under 48.5 · wrong |
| Vanderbilt vs. Mississippi State · Nov 7, 13:15:00 PT | 25–23 (away–home) | Vanderbilt 23.2 · Mississippi State 26.6 · <details><summary>Earlier score forecast</summary>Vanderbilt 25.5 · Mississippi State 30.8 · Mississippi State 59.3% · Earlier score model · V148 football ridge, local score distribution</details> | Mississippi State · wrong | Mississippi State -2.5 · wrong | Over 48.5 · wrong |
| Rutgers vs. Wisconsin · Nov 7, 13:15:00 PT | 10–31 (away–home) | Rutgers 13.3 · Wisconsin 33.9 · <details><summary>Earlier score forecast</summary>Rutgers 17.9 · Wisconsin 31.6 · Wisconsin 81.4% · Earlier score model · V148 football ridge, local score distribution</details> | Wisconsin · correct | Rutgers +20.5 · wrong | Over 45.5 · wrong |
| South Alabama vs. Louisiana · Nov 7, 14:00:00 PT | 26–28 (away–home) | South Alabama 24.6 · Louisiana 32.4 · <details><summary>Earlier score forecast</summary>South Alabama 26.3 · Louisiana 32.8 · Louisiana 61.5% · Earlier score model · V148 football ridge, local score distribution</details> | Louisiana · correct | South Alabama +7.5 · correct | Over 56.5 · wrong |
| Boise State vs. Colorado State · Nov 7, 15:00:00 PT | 64–38 (away–home) | Boise State 41.6 · Colorado State 26.8 · <details><summary>Earlier score forecast</summary>Boise State 42.7 · Colorado State 24.3 · Boise State 87.3% · Earlier score model · V148 football ridge, local score distribution</details> | Boise State · correct | Boise State -14.5 · correct | Over 69.5 · correct |
| Kentucky vs. Tennessee · Nov 7, 15:15:00 PT | 6–34 (away–home) | Kentucky 21.9 · Tennessee 28.7 · <details><summary>Earlier score forecast</summary>Kentucky 20.2 · Tennessee 32.1 · Tennessee 73.3% · Earlier score model · V148 football ridge, local score distribution</details> | Tennessee · correct | Tennessee -6.5 · correct | Under 48.5 · correct |
| Sam Houston vs. Jacksonville State · Nov 7, 16:00:00 PT | 14–47 (away–home) | Sam Houston 14.6 · Jacksonville State 31.9 · <details><summary>Earlier score forecast</summary>Sam Houston 18.5 · Jacksonville State 32.9 · Jacksonville State 82.9% · Earlier score model · V148 football ridge, local score distribution</details> | Jacksonville State · correct | Sam Houston +17.5 · wrong | Under 48.5 · wrong |
| Georgia vs. Ole Miss · Nov 7, 16:30:00 PT | 42–7 (away–home) | Georgia 29.1 · Ole Miss 26.8 · <details><summary>Earlier score forecast</summary>Georgia 28.7 · Ole Miss 29.6 · Georgia 50.9% · Earlier score model · V148 football ridge, local score distribution</details> | Georgia · correct | Ole Miss +3.5 · wrong | Over 56.5 · wrong |
| Colorado vs. Arizona State · Nov 7, 16:30:00 PT | 10–20 (away–home) | Colorado 22.1 · Arizona State 25.9 · <details><summary>Earlier score forecast</summary>Colorado 22.3 · Arizona State 32.2 · Arizona State 71.4% · Earlier score model · V148 football ridge, local score distribution</details> | Arizona State · correct | Colorado +3.5 · wrong | Over 47.5 · wrong |
| Louisville vs. Georgia Tech · Nov 7, 16:30:00 PT | 44–17 (away–home) | Louisville 37.4 · Georgia Tech 24.1 · <details><summary>Earlier score forecast</summary>Louisville 34.2 · Georgia Tech 25.4 · Louisville 74.8% · Earlier score model · V148 football ridge, local score distribution</details> | Louisville · correct | Georgia Tech +14.5 · wrong | Over 61.5 · wrong |
| Miami vs. Notre Dame · Nov 7, 16:30:00 PT | 24–31 (away–home) | Miami 23.2 · Notre Dame 31.2 · <details><summary>Earlier score forecast</summary>Miami 27.1 · Notre Dame 32.5 · Notre Dame 59.9% · Earlier score model · V148 football ridge, local score distribution</details> | Notre Dame · correct | Notre Dame -7.5 · wrong | Over 54.5 · correct |
| Michigan State vs. Michigan · Nov 7, 16:30:00 PT | 15–6 (away–home) | Michigan State 13.1 · Michigan 28.0 · <details><summary>Earlier score forecast</summary>Michigan State 15.1 · Michigan 27.8 · Michigan 82.6% · Earlier score model · V148 football ridge, local score distribution</details> | Michigan · wrong | Michigan -14.5 · wrong | Under 39.5 · correct |
| Iowa vs. Northwestern · Nov 7, 16:30:00 PT | 24–10 (away–home) | Iowa 22.6 · Northwestern 21.1 · <details><summary>Earlier score forecast</summary>Iowa 22.4 · Northwestern 22.8 · Northwestern 55.3% · Earlier score model · V148 football ridge, local score distribution</details> | Iowa · correct | Iowa -2.5 · correct | Under 42.5 · correct |
| Air Force vs. Army · Nov 7, 16:30:00 PT | 24–21 (away–home) | Air Force 20.1 · Army 24.9 · <details><summary>Earlier score forecast</summary>Air Force 20.7 · Army 32.0 · Army 73.3% · Earlier score model · V148 football ridge, local score distribution</details> | Army · wrong | Army -3.5 · wrong | Over 43.5 · correct |
| Oklahoma vs. Florida · Nov 7, 16:45:00 PT | 23–7 (away–home) | Oklahoma 21.8 · Florida 26.5 · <details><summary>Earlier score forecast</summary>Oklahoma 23.0 · Florida 27.1 · Florida 61.2% · Earlier score model · V148 football ridge, local score distribution</details> | Florida · wrong | Florida -4.5 · wrong | Under 46.5 · correct |
| Liberty vs. New Mexico State · Nov 7, 17:00:00 PT | 30–14 (away–home) | Liberty 31.2 · New Mexico State 16.7 · <details><summary>Earlier score forecast</summary>Liberty 29.4 · New Mexico State 20.9 · Liberty 68.9% · Earlier score model · V148 football ridge, local score distribution</details> | Liberty · correct | New Mexico State +14.5 · wrong | Under 46.5 · correct |
| West Virginia vs. Texas Tech · Nov 7, 18:30:00 PT | 48–53 (away–home) | West Virginia 24.8 · Texas Tech 42.8 · <details><summary>Earlier score forecast</summary>West Virginia 21.0 · Texas Tech 41.1 · Texas Tech 93.5% · Earlier score model · V148 football ridge, local score distribution</details> | Texas Tech · correct | Texas Tech -15.5 · wrong | Over 69.5 · correct |
| Fresno State vs. Utah State · Nov 7, 18:30:00 PT | 10–17 (away–home) | Fresno State 21.2 · Utah State 23.3 · <details><summary>Earlier score forecast</summary>Fresno State 24.4 · Utah State 21.1 · Fresno State 56.2% · Earlier score model · V148 football ridge, local score distribution</details> | Utah State · correct | Utah State -1.5 · correct | Under 45.5 · correct |
| Hawai&#x27;i vs. UTEP · Nov 7, 18:30:00 PT | 17–14 (away–home) | Hawai&#x27;i 28.1 · UTEP 21.7 · <details><summary>Earlier score forecast</summary>Hawai&#x27;i 31.3 · UTEP 19.2 · Hawai&#x27;i 79.2% · Earlier score model · V148 football ridge, local score distribution</details> | Hawai&#x27;i · correct | Hawai&#x27;i -6.5 · wrong | Under 48.5 · correct |
| Texas State vs. Oregon State · Nov 7, 19:30:00 PT | 42–21 (away–home) | Texas State 31.8 · Oregon State 39.2 · <details><summary>Earlier score forecast</summary>Texas State 27.2 · Oregon State 36.1 · Oregon State 64.3% · Earlier score model · V148 football ridge, local score distribution</details> | Oregon State · wrong | Oregon State -5.5 · wrong | Over 70.5 · wrong |
| Wyoming vs. UNLV · Nov 7, 19:30:00 PT | 41–35 (away–home) | Wyoming 23.4 · UNLV 28.2 · <details><summary>Earlier score forecast</summary>Wyoming 16.8 · UNLV 28.1 · UNLV 78.9% · Earlier score model · V148 football ridge, local score distribution</details> | UNLV · wrong | UNLV -2.5 · wrong | Under 52.5 · wrong |

<details><summary>Forecast clocks, market quote and issue times, model IDs and exact-pair proof for each game</summary>

| Game | Market | Policy / score source | Quote, PT | Issued, PT | Market evidence |
|---|---|---|---|---|---|
| Ohio vs. Akron | Score forecast | V148 football ridge, local score distribution | Input Nov 3, 15:00:00 PT | — | archived pregame-input replay |
| Ohio vs. Akron | Winner | forecast-only preseason stack | Nov 3, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ohio vs. Akron | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 3, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ohio vs. Akron | Total | team_h84_s8_m2 | Nov 3, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Buffalo vs. Miami (OH) | Score forecast | V148 football ridge, local score distribution | Input Nov 3, 16:00:00 PT | — | archived pregame-input replay |
| Buffalo vs. Miami (OH) | Winner | forecast-only preseason stack | Nov 3, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Buffalo vs. Miami (OH) | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 3, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Buffalo vs. Miami (OH) | Total | team_h84_s8_m2 | Nov 3, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ball State vs. Massachusetts | Score forecast | V148 football ridge, local score distribution | Input Nov 4, 15:00:00 PT | — | archived pregame-input replay |
| Ball State vs. Massachusetts | Winner | forecast-only preseason stack | Nov 4, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ball State vs. Massachusetts | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 4, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ball State vs. Massachusetts | Total | team_h84_s8_m2 | Nov 4, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Toledo vs. Sacramento State | Score forecast | V148 football ridge, local score distribution | Input Nov 4, 15:00:00 PT | — | archived pregame-input replay |
| Toledo vs. Sacramento State | Winner | forecast-only preseason stack | Nov 4, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Toledo vs. Sacramento State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 4, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Toledo vs. Sacramento State | Total | team_h84_s8_m2 | Nov 4, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Central Michigan vs. Eastern Michigan | Score forecast | V148 football ridge, local score distribution | Input Nov 4, 15:30:00 PT | — | archived pregame-input replay |
| Central Michigan vs. Eastern Michigan | Winner | forecast-only preseason stack | Nov 4, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Central Michigan vs. Eastern Michigan | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 4, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Central Michigan vs. Eastern Michigan | Total | team_h84_s8_m2 | Nov 4, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UTSA vs. Florida Atlantic | Score forecast | V148 football ridge, local score distribution | Input Nov 5, 15:30:00 PT | — | archived pregame-input replay |
| UTSA vs. Florida Atlantic | Winner | forecast-only preseason stack | Nov 5, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UTSA vs. Florida Atlantic | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 5, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| UTSA vs. Florida Atlantic | Total | team_h84_s8_m2 | Nov 5, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| James Madison vs. Southern Miss | Score forecast | V148 football ridge, local score distribution | Input Nov 5, 16:00:00 PT | — | archived pregame-input replay |
| James Madison vs. Southern Miss | Winner | forecast-only preseason stack | Nov 5, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| James Madison vs. Southern Miss | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 5, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| James Madison vs. Southern Miss | Total | team_h84_s8_m2 | Nov 5, 16:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Virginia Tech vs. SMU | Score forecast | V148 football ridge, local score distribution | Input Nov 6, 15:00:00 PT | — | archived pregame-input replay |
| Virginia Tech vs. SMU | Winner | forecast-only preseason stack | Nov 6, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Virginia Tech vs. SMU | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 6, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Virginia Tech vs. SMU | Total | team_h84_s8_m2 | Nov 6, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Florida vs. East Carolina | Score forecast | V148 football ridge, local score distribution | Input Nov 6, 15:30:00 PT | — | archived pregame-input replay |
| South Florida vs. East Carolina | Winner | forecast-only preseason stack | Nov 6, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Florida vs. East Carolina | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 6, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Florida vs. East Carolina | Total | team_h84_s8_m2 | Nov 6, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Nebraska vs. Illinois | Score forecast | V148 football ridge, local score distribution | Input Nov 6, 16:00:00 PT | — | archived pregame-input replay |
| Nebraska vs. Illinois | Winner | forecast-only preseason stack | Nov 6, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Nebraska vs. Illinois | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 6, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Nebraska vs. Illinois | Total | team_h84_s8_m2 | Nov 6, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Mexico vs. Nevada | Score forecast | V148 football ridge, local score distribution | Input Nov 6, 17:00:00 PT | — | archived pregame-input replay |
| New Mexico vs. Nevada | Winner | forecast-only preseason stack | Nov 6, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Mexico vs. Nevada | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 6, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Mexico vs. Nevada | Total | team_h84_s8_m2 | Nov 6, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| TCU vs. Arizona | Score forecast | V148 football ridge, local score distribution | Input Nov 6, 18:15:00 PT | — | archived pregame-input replay |
| TCU vs. Arizona | Winner | forecast-only preseason stack | Nov 6, 19:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| TCU vs. Arizona | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 6, 19:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| TCU vs. Arizona | Total | team_h84_s8_m2 | Nov 6, 19:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas vs. Missouri | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 08:00:00 PT | — | archived pregame-input replay |
| Texas vs. Missouri | Winner | forecast-only preseason stack | Nov 7, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas vs. Missouri | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas vs. Missouri | Total | team_h84_s8_m2 | Nov 7, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| BYU vs. Utah | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 08:00:00 PT | — | archived pregame-input replay |
| BYU vs. Utah | Winner | forecast-only preseason stack | Nov 7, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| BYU vs. Utah | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| BYU vs. Utah | Total | team_h84_s8_m2 | Nov 7, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Iowa State vs. Baylor | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 08:00:00 PT | — | archived pregame-input replay |
| Iowa State vs. Baylor | Winner | forecast-only preseason stack | Nov 7, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Iowa State vs. Baylor | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Iowa State vs. Baylor | Total | team_h84_s8_m2 | Nov 7, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Clemson vs. Syracuse | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 08:00:00 PT | — | archived pregame-input replay |
| Clemson vs. Syracuse | Winner | forecast-only preseason stack | Nov 7, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Clemson vs. Syracuse | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Clemson vs. Syracuse | Total | team_h84_s8_m2 | Nov 7, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida State vs. Boston College | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 08:00:00 PT | — | archived pregame-input replay |
| Florida State vs. Boston College | Winner | forecast-only preseason stack | Nov 7, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida State vs. Boston College | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida State vs. Boston College | Total | team_h84_s8_m2 | Nov 7, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Carolina vs. UConn | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 08:00:00 PT | — | archived pregame-input replay |
| North Carolina vs. UConn | Winner | forecast-only preseason stack | Nov 7, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Carolina vs. UConn | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Carolina vs. UConn | Total | team_h84_s8_m2 | Nov 7, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UCLA vs. Minnesota | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 08:00:00 PT | — | archived pregame-input replay |
| UCLA vs. Minnesota | Winner | forecast-only preseason stack | Nov 7, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UCLA vs. Minnesota | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UCLA vs. Minnesota | Total | team_h84_s8_m2 | Nov 7, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tulsa vs. Tulane | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 08:00:00 PT | — | archived pregame-input replay |
| Tulsa vs. Tulane | Winner | forecast-only preseason stack | Nov 7, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tulsa vs. Tulane | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tulsa vs. Tulane | Total | team_h84_s8_m2 | Nov 7, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Duke vs. NC State | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 08:30:00 PT | — | archived pregame-input replay |
| Duke vs. NC State | Winner | forecast-only preseason stack | Nov 7, 09:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Duke vs. NC State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 09:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Duke vs. NC State | Total | team_h84_s8_m2 | Nov 7, 09:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Maryland vs. Purdue | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 08:30:00 PT | — | archived pregame-input replay |
| Maryland vs. Purdue | Winner | forecast-only preseason stack | Nov 7, 09:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Maryland vs. Purdue | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 09:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Maryland vs. Purdue | Total | team_h84_s8_m2 | Nov 7, 09:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas vs. Auburn | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 08:45:00 PT | — | archived pregame-input replay |
| Arkansas vs. Auburn | Winner | forecast-only preseason stack | Nov 7, 09:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas vs. Auburn | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 09:30:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Arkansas vs. Auburn | Total | team_h84_s8_m2 | Nov 7, 09:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oklahoma State vs. Kansas State | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 09:00:00 PT | — | archived pregame-input replay |
| Oklahoma State vs. Kansas State | Winner | forecast-only preseason stack | Nov 7, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oklahoma State vs. Kansas State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 09:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Oklahoma State vs. Kansas State | Total | team_h84_s8_m2 | Nov 7, 09:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Old Dominion vs. Coastal Carolina | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 09:00:00 PT | — | archived pregame-input replay |
| Old Dominion vs. Coastal Carolina | Winner | forecast-only preseason stack | Nov 7, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Old Dominion vs. Coastal Carolina | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Old Dominion vs. Coastal Carolina | Total | team_h84_s8_m2 | Nov 7, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia State vs. App State | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 10:30:00 PT | — | archived pregame-input replay |
| Georgia State vs. App State | Winner | forecast-only preseason stack | Nov 7, 11:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia State vs. App State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 11:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Georgia State vs. App State | Total | team_h84_s8_m2 | Nov 7, 11:14:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| Texas A&amp;M vs. South Carolina | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 11:00:00 PT | — | archived pregame-input replay |
| Texas A&amp;M vs. South Carolina | Winner | forecast-only preseason stack | Nov 7, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas A&amp;M vs. South Carolina | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas A&amp;M vs. South Carolina | Total | team_h84_s8_m2 | Nov 7, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UL Monroe vs. Arkansas State | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 11:00:00 PT | — | archived pregame-input replay |
| UL Monroe vs. Arkansas State | Winner | forecast-only preseason stack | Nov 7, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UL Monroe vs. Arkansas State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UL Monroe vs. Arkansas State | Total | team_h84_s8_m2 | Nov 7, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Delaware vs. Kennesaw State | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 11:00:00 PT | — | archived pregame-input replay |
| Delaware vs. Kennesaw State | Winner | forecast-only preseason stack | Nov 7, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Delaware vs. Kennesaw State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Delaware vs. Kennesaw State | Total | team_h84_s8_m2 | Nov 7, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Alabama vs. LSU | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 11:30:00 PT | — | archived pregame-input replay |
| Alabama vs. LSU | Winner | forecast-only preseason stack | Nov 7, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Alabama vs. LSU | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Alabama vs. LSU | Total | team_h84_s8_m2 | Nov 7, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Cincinnati vs. Houston | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 11:30:00 PT | — | archived pregame-input replay |
| Cincinnati vs. Houston | Winner | forecast-only preseason stack | Nov 7, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Cincinnati vs. Houston | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Cincinnati vs. Houston | Total | team_h84_s8_m2 | Nov 7, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Merrimack vs. Wake Forest | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 11:30:00 PT | — | archived pregame-input replay |
| Merrimack vs. Wake Forest | Winner | forecast-only preseason stack | Nov 7, 12:10:31 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Merrimack vs. Wake Forest | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Merrimack vs. Wake Forest | Total | team_h84_s8_m2 | Nov 7, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oregon vs. Ohio State | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 11:30:00 PT | — | archived pregame-input replay |
| Oregon vs. Ohio State | Winner | forecast-only preseason stack | Nov 7, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oregon vs. Ohio State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Oregon vs. Ohio State | Total | team_h84_s8_m2 | Nov 7, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Penn State vs. Washington | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 11:30:00 PT | — | archived pregame-input replay |
| Penn State vs. Washington | Winner | forecast-only preseason stack | Nov 7, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| Penn State vs. Washington | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Penn State vs. Washington | Total | team_h84_s8_m2 | Nov 7, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Charlotte vs. UAB | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 11:30:00 PT | — | archived pregame-input replay |
| Charlotte vs. UAB | Winner | forecast-only preseason stack | Nov 7, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Charlotte vs. UAB | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Charlotte vs. UAB | Total | team_h84_s8_m2 | Nov 7, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Temple vs. Navy | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 11:30:00 PT | — | archived pregame-input replay |
| Temple vs. Navy | Winner | forecast-only preseason stack | Nov 7, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Temple vs. Navy | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Temple vs. Navy | Total | team_h84_s8_m2 | Nov 7, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Marshall vs. Georgia Southern | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 11:30:00 PT | — | archived pregame-input replay |
| Marshall vs. Georgia Southern | Winner | forecast-only preseason stack | Nov 7, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Marshall vs. Georgia Southern | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Marshall vs. Georgia Southern | Total | team_h84_s8_m2 | Nov 7, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Western Kentucky vs. Middle Tennessee | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 11:30:00 PT | — | archived pregame-input replay |
| Western Kentucky vs. Middle Tennessee | Winner | forecast-only preseason stack | Nov 7, 12:14:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| Western Kentucky vs. Middle Tennessee | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Western Kentucky vs. Middle Tennessee | Total | team_h84_s8_m2 | Nov 7, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| UCF vs. Kansas | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 11:45:00 PT | — | archived pregame-input replay |
| UCF vs. Kansas | Winner | forecast-only preseason stack | Nov 7, 12:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UCF vs. Kansas | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 12:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UCF vs. Kansas | Total | team_h84_s8_m2 | Nov 7, 12:30:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Rice vs. North Texas | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 12:00:00 PT | — | archived pregame-input replay |
| Rice vs. North Texas | Winner | forecast-only preseason stack | Nov 7, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Rice vs. North Texas | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Rice vs. North Texas | Total | team_h84_s8_m2 | Nov 7, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northern Illinois vs. San José State | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 12:00:00 PT | — | archived pregame-input replay |
| Northern Illinois vs. San José State | Winner | forecast-only preseason stack | Nov 7, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northern Illinois vs. San José State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 12:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Northern Illinois vs. San José State | Total | team_h84_s8_m2 | Nov 7, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Missouri State vs. Florida International | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 12:00:00 PT | — | archived pregame-input replay |
| Missouri State vs. Florida International | Winner | forecast-only preseason stack | Nov 7, 12:44:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| Missouri State vs. Florida International | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 12:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Missouri State vs. Florida International | Total | team_h84_s8_m2 | Nov 7, 12:44:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| Louisiana Tech vs. Troy | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 12:00:00 PT | — | archived pregame-input replay |
| Louisiana Tech vs. Troy | Winner | forecast-only preseason stack | Nov 7, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisiana Tech vs. Troy | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisiana Tech vs. Troy | Total | team_h84_s8_m2 | Nov 7, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Vanderbilt vs. Mississippi State | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 12:15:00 PT | — | archived pregame-input replay |
| Vanderbilt vs. Mississippi State | Winner | forecast-only preseason stack | Nov 7, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Vanderbilt vs. Mississippi State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Vanderbilt vs. Mississippi State | Total | team_h84_s8_m2 | Nov 7, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Rutgers vs. Wisconsin | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 12:15:00 PT | — | archived pregame-input replay |
| Rutgers vs. Wisconsin | Winner | forecast-only preseason stack | Nov 7, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Rutgers vs. Wisconsin | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Rutgers vs. Wisconsin | Total | team_h84_s8_m2 | Nov 7, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Alabama vs. Louisiana | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 13:00:00 PT | — | archived pregame-input replay |
| South Alabama vs. Louisiana | Winner | forecast-only preseason stack | Nov 7, 13:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Alabama vs. Louisiana | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 13:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| South Alabama vs. Louisiana | Total | team_h84_s8_m2 | Nov 7, 13:40:16 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Boise State vs. Colorado State | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 14:00:00 PT | — | archived pregame-input replay |
| Boise State vs. Colorado State | Winner | forecast-only preseason stack | Nov 7, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Boise State vs. Colorado State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Boise State vs. Colorado State | Total | team_h84_s8_m2 | Nov 7, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kentucky vs. Tennessee | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 14:15:00 PT | — | archived pregame-input replay |
| Kentucky vs. Tennessee | Winner | forecast-only preseason stack | Nov 7, 15:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kentucky vs. Tennessee | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 15:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kentucky vs. Tennessee | Total | team_h84_s8_m2 | Nov 7, 15:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Sam Houston vs. Jacksonville State | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 15:00:00 PT | — | archived pregame-input replay |
| Sam Houston vs. Jacksonville State | Winner | forecast-only preseason stack | Nov 7, 15:44:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| Sam Houston vs. Jacksonville State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 15:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Sam Houston vs. Jacksonville State | Total | team_h84_s8_m2 | Nov 7, 15:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Georgia vs. Ole Miss | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 15:30:00 PT | — | archived pregame-input replay |
| Georgia vs. Ole Miss | Winner | forecast-only preseason stack | Nov 7, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia vs. Ole Miss | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Georgia vs. Ole Miss | Total | team_h84_s8_m2 | Nov 7, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Colorado vs. Arizona State | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 15:30:00 PT | — | archived pregame-input replay |
| Colorado vs. Arizona State | Winner | forecast-only preseason stack | Nov 7, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Colorado vs. Arizona State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Colorado vs. Arizona State | Total | team_h84_s8_m2 | Nov 7, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Louisville vs. Georgia Tech | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 15:30:00 PT | — | archived pregame-input replay |
| Louisville vs. Georgia Tech | Winner | forecast-only preseason stack | Nov 7, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisville vs. Georgia Tech | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Louisville vs. Georgia Tech | Total | team_h84_s8_m2 | Nov 7, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Miami vs. Notre Dame | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 15:30:00 PT | — | archived pregame-input replay |
| Miami vs. Notre Dame | Winner | forecast-only preseason stack | Nov 7, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Miami vs. Notre Dame | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Miami vs. Notre Dame | Total | team_h84_s8_m2 | Nov 7, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Michigan State vs. Michigan | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 15:30:00 PT | — | archived pregame-input replay |
| Michigan State vs. Michigan | Winner | forecast-only preseason stack | Nov 7, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Michigan State vs. Michigan | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Michigan State vs. Michigan | Total | team_h84_s8_m2 | Nov 7, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Iowa vs. Northwestern | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 15:30:00 PT | — | archived pregame-input replay |
| Iowa vs. Northwestern | Winner | forecast-only preseason stack | Nov 7, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Iowa vs. Northwestern | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Iowa vs. Northwestern | Total | team_h84_s8_m2 | Nov 7, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Air Force vs. Army | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 15:30:00 PT | — | archived pregame-input replay |
| Air Force vs. Army | Winner | forecast-only preseason stack | Nov 7, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Air Force vs. Army | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Air Force vs. Army | Total | team_h84_s8_m2 | Nov 7, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oklahoma vs. Florida | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 15:45:00 PT | — | archived pregame-input replay |
| Oklahoma vs. Florida | Winner | forecast-only preseason stack | Nov 7, 16:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oklahoma vs. Florida | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 16:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oklahoma vs. Florida | Total | team_h84_s8_m2 | Nov 7, 16:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Liberty vs. New Mexico State | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 16:00:00 PT | — | archived pregame-input replay |
| Liberty vs. New Mexico State | Winner | forecast-only preseason stack | Nov 7, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Liberty vs. New Mexico State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Liberty vs. New Mexico State | Total | team_h84_s8_m2 | Nov 7, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| West Virginia vs. Texas Tech | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 17:30:00 PT | — | archived pregame-input replay |
| West Virginia vs. Texas Tech | Winner | forecast-only preseason stack | Nov 7, 18:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| West Virginia vs. Texas Tech | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 18:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| West Virginia vs. Texas Tech | Total | team_h84_s8_m2 | Nov 7, 18:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Fresno State vs. Utah State | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 17:30:00 PT | — | archived pregame-input replay |
| Fresno State vs. Utah State | Winner | forecast-only preseason stack | Nov 7, 18:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Fresno State vs. Utah State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 18:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Fresno State vs. Utah State | Total | team_h84_s8_m2 | Nov 7, 18:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Hawai&#x27;i vs. UTEP | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 17:30:00 PT | — | archived pregame-input replay |
| Hawai&#x27;i vs. UTEP | Winner | forecast-only preseason stack | Nov 7, 18:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Hawai&#x27;i vs. UTEP | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 18:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Hawai&#x27;i vs. UTEP | Total | team_h84_s8_m2 | Nov 7, 18:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Texas State vs. Oregon State | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 18:30:00 PT | — | archived pregame-input replay |
| Texas State vs. Oregon State | Winner | forecast-only preseason stack | Nov 7, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas State vs. Oregon State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Texas State vs. Oregon State | Total | team_h84_s8_m2 | Nov 7, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Wyoming vs. UNLV | Score forecast | V148 football ridge, local score distribution | Input Nov 7, 18:30:00 PT | — | archived pregame-input replay |
| Wyoming vs. UNLV | Winner | forecast-only preseason stack | Nov 7, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wyoming vs. UNLV | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 7, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Wyoming vs. UNLV | Total | team_h84_s8_m2 | Nov 7, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |

| Ohio vs. Akron | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 3, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Buffalo vs. Miami (OH) | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 3, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Ball State vs. Massachusetts | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 4, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Toledo vs. Sacramento State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 4, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Central Michigan vs. Eastern Michigan | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 4, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UTSA vs. Florida Atlantic | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 5, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| James Madison vs. Southern Miss | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 5, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Virginia Tech vs. SMU | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 6, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| South Florida vs. East Carolina | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 6, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Nebraska vs. Illinois | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 6, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| New Mexico vs. Nevada | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 6, 17:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| TCU vs. Arizona | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 6, 18:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Texas vs. Missouri | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| BYU vs. Utah | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Iowa State vs. Baylor | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Clemson vs. Syracuse | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Florida State vs. Boston College | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| North Carolina vs. UConn | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UCLA vs. Minnesota | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Tulsa vs. Tulane | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Duke vs. NC State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 08:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Maryland vs. Purdue | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 08:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Arkansas vs. Auburn | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 08:45:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Oklahoma State vs. Kansas State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 09:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Old Dominion vs. Coastal Carolina | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 09:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Georgia State vs. App State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 10:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Texas A&amp;M vs. South Carolina | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 11:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UL Monroe vs. Arkansas State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 11:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Delaware vs. Kennesaw State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 11:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Alabama vs. LSU | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Cincinnati vs. Houston | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Merrimack vs. Wake Forest | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Oregon vs. Ohio State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Penn State vs. Washington | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Charlotte vs. UAB | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Temple vs. Navy | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Marshall vs. Georgia Southern | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Western Kentucky vs. Middle Tennessee | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UCF vs. Kansas | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 11:45:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Rice vs. North Texas | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 12:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Northern Illinois vs. San José State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 12:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Missouri State vs. Florida International | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 12:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Louisiana Tech vs. Troy | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 12:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Vanderbilt vs. Mississippi State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 12:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Rutgers vs. Wisconsin | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 12:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| South Alabama vs. Louisiana | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 13:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Boise State vs. Colorado State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 14:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Kentucky vs. Tennessee | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 14:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Sam Houston vs. Jacksonville State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Georgia vs. Ole Miss | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Colorado vs. Arizona State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Louisville vs. Georgia Tech | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Miami vs. Notre Dame | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Michigan State vs. Michigan | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Iowa vs. Northwestern | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Air Force vs. Army | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Oklahoma vs. Florida | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 15:45:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Liberty vs. New Mexico State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| West Virginia vs. Texas Tech | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 17:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Fresno State vs. Utah State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 17:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Hawai&#x27;i vs. UTEP | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 17:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Texas State vs. Oregon State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 18:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Wyoming vs. UNLV | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 7, 18:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |

</details>

Selected model and Kalshi each choose a side on the same contract. The projected scores use the score source shown in the clock table. A missing pair remains in the fixture count.

[All weeks](README.md) · [Previous week](week-09.md) · [Next week](week-11.md)

</details>
