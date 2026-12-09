# Week 11 · Regular season

[Open the live cutoff dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Top five with features and decision rules](horizon-top-five.csv) · [Every contract, issue and coverage gap](horizon-fixtures.csv)

| Forecast cutoff | Market | Season-selected policy | Correct / graded | Accuracy | Matched Kalshi | Missing finals | More correct for 70% |
|---|---|---|---:|---:|---:|---:|---:|
| T−5 days | Winner | interactions ExtraTrees from 2020 · 25% football blend | 40/54 | 74.07% | 39/54 | 13 | 0 |
| T−5 days | Spread | book and form ridge from 2020 · 51.5% confidence gate | 30/54 | 55.56% | 27/54 | 13 | 8 |
| T−5 days | Total | book and form ridge from 2020 · score means | 19/55 | 34.55% | 27/55 | 12 | 20 |
| T−1 day | Winner | Joint score law with current and earlier prices | 41/59 | 69.49% | 41/59 | 8 | 1 |
| T−1 day | Spread | Earlier-week native-price gradient boosting · 50% residual correction | 36/58 | 62.07% | 29/58 | 9 | 5 |
| T−1 day | Total | book and form ExtraTrees from 2020 · reverse local curve | 34/59 | 57.63% | 33/59 | 8 | 8 |
| T−1 hour | Winner | football ExtraTrees from 2020 · 55% confidence gate | 46/66 | 69.70% | 45/66 | 1 | 1 |
| T−1 hour | Spread | interactions ExtraTrees from 2020 · global settlement probability | 41/65 | 63.08% | 38/65 | 2 | 5 |
| T−1 hour | Total | book and form ridge from 2020 · 51.5% confidence gate | 31/66 | 46.97% | 29/66 | 1 | 16 |
| Just before T−15 | Winner | forecast-only preseason stack | 45/67 | 67.16% | 46/67 | 0 | 2 |
| Just before T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 35/67 | 52.24% | 35/67 | 0 | 12 |
| Just before T−15 | Total | team_h84_s8_m2 | 48/67 | 71.64% | 30/67 | 0 | 0 |
| Exact T−15 | Winner | forecast-only preseason stack | 44/66 | 66.67% | 45/66 | 1 | 3 |
| Exact T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 25/49 | 51.02% | 24/49 | 18 | 10 |
| Exact T−15 | Total | earlier_season/pooled_opponents/ridge_2016 | 17/44 | 38.64% | 20/44 | 23 | 14 |

Season-selected rules stay fixed across weeks. The top-five file also ranks the policies on each week’s own contracts. Each total uses graded 2026 games and a matched Kalshi reference. Historical model choices are retrospective.

<details><summary>Earlier T−15 release and fixture evidence</summary>

[All weeks](README.md) · [Previous week](week-10.md) · [Next week](week-12.md)

2026-11-10 through 2026-11-15 Pacific · 67 fixtures · 67 finals · NCAA schedule.

| Market, same saved model | Latest at or before T−15 | Matched Kalshi | Exact T−15 | Matched Kalshi |
|---|---:|---:|---:|---:|
| Winner · Preseason winner stack | 45/67 | 46/67 | 44/66 | 45/66 |
| Spread · Confidence-gated joint margin | 34/67 | 35/67 | 24/49 | 24/49 |
| Total · Team scoring residual | 48/67 | 30/67 | 29/44 | 20/44 |


## Registered top five

<details><summary>Latest at or before T−15</summary>

| Market | Rank | Model and policy | Correct / graded | Accuracy | Matched Kalshi |
|---|---:|---|---:|---:|---:|
| Winner | 1 | Team residual adjustment · <code>team_h84_s2_m2</code> | 50/67 | 74.6% | 46/67 |
| Winner | 1 | Confidence-gated joint margin model · <code>conf_0650_curve__joint_margin_99c2a395ee6c</code> | 50/67 | 74.6% | 46/67 |
| Winner | 1 | Confidence-gated joint margin model · <code>conf_0650_curve__joint_margin_ac0a39dfd551</code> | 50/67 | 74.6% | 46/67 |
| Winner | 1 | Football tree ensemble · <code>trees2020/drop_conference/64</code> | 50/67 | 74.6% | 46/67 |
| Winner | 1 | Football tree ensemble · <code>trees2020/drop_disagreement/64</code> | 50/67 | 74.6% | 46/67 |
| Spread | 1 | Confidence-gated joint margin model · <code>conf_0515_frozen_stack__joint_margin_21be93b59987</code> | 44/67 | 65.7% | 35/67 |
| Spread | 2 | Confidence-gated joint margin model · <code>conf_0505_frozen_stack__joint_margin_21be93b59987</code> | 43/67 | 64.2% | 35/67 |
| Spread | 2 | Confidence-gated joint margin model · <code>conf_0505_frozen_stack__joint_margin_ac0a39dfd551</code> | 43/67 | 64.2% | 35/67 |
| Spread | 2 | Confidence-gated score and market blend · <code>conf_0550_curve__score_native_blend_75</code> | 43/67 | 64.2% | 35/67 |
| Spread | 2 | Confidence-gated score and market blend · <code>conf_0550_frozen_stack__score_native_blend_75</code> | 43/67 | 64.2% | 35/67 |
| Total | 1 | Team residual adjustment · <code>team_h84_s2_m1</code> | 48/67 | 71.6% | 30/67 |
| Total | 1 | Team residual adjustment · <code>team_h84_s2_m2</code> | 48/67 | 71.6% | 30/67 |
| Total | 1 | Team scoring residual · <code>team_h84_s8_m2</code> | 48/67 | 71.6% | 30/67 |
| Total | 4 | Team residual adjustment · <code>team residual 84d/2/1</code> | 47/67 | 70.1% | 30/67 |
| Total | 4 | Team residual adjustment · <code>team residual 84d/8/2</code> | 47/67 | 70.1% | 30/67 |

</details>

<details><summary>Verified exact T−15</summary>

| Market | Rank | Model and policy | Correct / graded | Accuracy | Matched Kalshi |
|---|---:|---|---:|---:|---:|
| Winner | 1 | Football tree ensemble · <code>trees2020/drop_conference/64</code> | 50/66 | 75.8% | 45/66 |
| Winner | 1 | Football tree ensemble · <code>trees2020/drop_disagreement/64</code> | 50/66 | 75.8% | 45/66 |
| Winner | 3 | Team residual adjustment · <code>team_h84_s2_m2</code> | 49/66 | 74.2% | 45/66 |
| Winner | 3 | Confidence-gated joint margin model · <code>conf_0650_curve__joint_margin_99c2a395ee6c</code> | 49/66 | 74.2% | 45/66 |
| Winner | 3 | Confidence-gated joint margin model · <code>conf_0650_curve__joint_margin_ac0a39dfd551</code> | 49/66 | 74.2% | 45/66 |
| Spread | 1 | Score and market blend · <code>score_native_blend_50</code> | 31/49 | 63.3% | 24/49 |
| Spread | 1 | Score and market blend · <code>score_native_blend_75</code> | 31/49 | 63.3% | 24/49 |
| Spread | 1 | Confidence-gated joint margin model · <code>conf_0515_frozen_stack__joint_margin_21be93b59987</code> | 31/49 | 63.3% | 24/49 |
| Spread | 1 | Confidence-gated score and market blend · <code>conf_0550_curve__score_native_blend_50</code> | 31/49 | 63.3% | 24/49 |
| Spread | 1 | Confidence-gated score and market blend · <code>conf_0550_curve__score_native_blend_75</code> | 31/49 | 63.3% | 24/49 |
| Total | 1 | Team residual adjustment · <code>team_h84_s24_m2</code> | 30/44 | 68.2% | 20/44 |
| Total | 1 | Team residual adjustment · <code>team_h84_s2_m0.5</code> | 30/44 | 68.2% | 20/44 |
| Total | 1 | Team residual adjustment · <code>team_h84_s8_m1</code> | 30/44 | 68.2% | 20/44 |
| Total | 4 | Team residual adjustment · <code>team residual 84d/2/0.5</code> | 29/44 | 65.9% | 20/44 |
| Total | 4 | Team residual adjustment · <code>team residual 84d/2/1</code> | 29/44 | 65.9% | 20/44 |

</details>

Each entry represents a distinct full-season set of signed calls. The dashboard gives input features, policy rules, registration aliases and the number tied at fifth. Scores use held 2026 outcomes. [Live FBS dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Whole-season top five](top-five.csv)

## All games

| Game and kickoff | Final score or status | Reviewed spread-model points and earlier forecast | Winner pick | Signed spread pick | Total pick |
|---|---|---|---|---|---|
| Western Michigan vs. Akron · Nov 10, 16:00:00 PT | 42–14 (away–home) | Western Michigan 33.8 · Akron 18.5 · <details><summary>Earlier score forecast</summary>Western Michigan 32.3 · Akron 17.4 · Western Michigan 83.9% · Earlier score model · V148 football ridge, local score distribution</details> | Western Michigan · correct | Western Michigan -14.5 · correct | Under 50.5 · wrong |
| Kent State vs. Bowling Green · Nov 10, 16:00:00 PT | 28–33 (away–home) | Kent State 19.2 · Bowling Green 24.8 · <details><summary>Earlier score forecast</summary>Kent State 18.1 · Bowling Green 29.5 · Bowling Green 79.2% · Earlier score model · V148 football ridge, local score distribution</details> | Bowling Green · correct | Bowling Green -3.5 · correct | Over 40.5 · correct |
| Ohio vs. Miami (OH) · Nov 10, 17:00:00 PT | 17–34 (away–home) | Ohio 25.1 · Miami (OH) 23.9 · <details><summary>Earlier score forecast</summary>Ohio 25.8 · Miami (OH) 24.0 · Ohio 56.2% · Earlier score model · V148 football ridge, local score distribution</details> | Miami (OH) · correct | Miami (OH) +1.5 · correct | Over 47.5 · correct |
| Buffalo vs. Ball State · Nov 11, 16:30:00 PT | 28–7 (away–home) | Buffalo 26.7 · Ball State 25.8 · <details><summary>Earlier score forecast</summary>Buffalo 28.5 · Ball State 24.9 · Buffalo 62.1% · Earlier score model · V148 football ridge, local score distribution</details> | Ball State · wrong | Ball State +1.5 · wrong | Under 53.5 · correct |
| Sacramento State vs. Central Michigan · Nov 11, 16:30:00 PT | 7–28 (away–home) | Sacramento State 12.7 · Central Michigan 32.2 · <details><summary>Earlier score forecast</summary>Sacramento State 13.6 · Central Michigan 35.1 · Central Michigan 93.8% · Earlier score model · V148 football ridge, local score distribution</details> | Central Michigan · correct | Central Michigan -17.5 · correct | Under 42.5 · correct |
| Massachusetts vs. Toledo · Nov 11, 16:30:00 PT | 0–24 (away–home) | Massachusetts 18.9 · Toledo 34.3 · <details><summary>Earlier score forecast</summary>Massachusetts 17.6 · Toledo 38.2 · Toledo 93.2% · Earlier score model · V148 football ridge, local score distribution</details> | Toledo · correct | Toledo -13.5 · correct | Over 51.5 · wrong |
| Memphis vs. South Florida · Nov 12, 17:00:00 PT | 52–41 (away–home) | Memphis 27.6 · South Florida 24.1 · <details><summary>Earlier score forecast</summary>Memphis 26.6 · South Florida 27.9 · Memphis 53.4% · Earlier score model · V148 football ridge, local score distribution</details> | Memphis · correct | South Florida +4.5 · wrong | Over 50.5 · correct |
| Louisiana vs. UL Monroe · Nov 12, 18:00:00 PT | 42–21 (away–home) | Louisiana 29.2 · UL Monroe 19.6 · <details><summary>Earlier score forecast</summary>Louisiana 34.2 · UL Monroe 18.1 · Louisiana 84.8% · Earlier score model · V148 football ridge, local score distribution</details> | Louisiana · correct | Louisiana -9.5 · correct | Under 47.5 · wrong |
| Florida State vs. Pittsburgh · Nov 13, 16:00:00 PT | 16–10 (away–home) | Florida State 24.5 · Pittsburgh 28.2 · <details><summary>Earlier score forecast</summary>Florida State 23.6 · Pittsburgh 30.8 · Pittsburgh 63.4% · Earlier score model · V148 football ridge, local score distribution</details> | Pittsburgh · wrong | Pittsburgh -2.5 · wrong | Over 51.5 · wrong |
| Illinois vs. UCLA · Nov 13, 18:00:00 PT | 14–22 (away–home) | Illinois 19.4 · UCLA 30.1 · <details><summary>Earlier score forecast</summary>Illinois 20.5 · UCLA 27.8 · UCLA 72.0% · Earlier score model · V148 football ridge, local score distribution</details> | UCLA · correct | UCLA -10.5 · wrong | Under 48.5 · correct |
| Houston vs. Colorado · Nov 13, 19:15:00 PT | 32–42 (away–home) | Houston 31.1 · Colorado 23.5 · <details><summary>Earlier score forecast</summary>Houston 30.9 · Colorado 19.9 · Houston 78.6% · Earlier score model · V148 football ridge, local score distribution</details> | Houston · wrong | Houston -7.5 · wrong | Over 51.5 · correct |
| Cincinnati vs. Iowa State · Nov 14, 09:00:00 PT | 13–41 (away–home) | Cincinnati 27.3 · Iowa State 30.6 · <details><summary>Earlier score forecast</summary>Cincinnati 25.6 · Iowa State 31.7 · Iowa State 60.6% · Earlier score model · V148 football ridge, local score distribution</details> | Iowa State · correct | Iowa State -2.5 · correct | Over 56.5 · wrong |
| Duke vs. Miami · Nov 14, 09:00:00 PT | 25–36 (away–home) | Duke 20.0 · Miami 35.4 · <details><summary>Earlier score forecast</summary>Duke 19.1 · Miami 38.6 · Miami 92.2% · Earlier score model · V148 football ridge, local score distribution</details> | Miami · correct | Miami -13.5 · wrong | Over 55.5 · correct |
| Syracuse vs. NC State · Nov 14, 09:00:00 PT | 34–31 (away–home) | Syracuse 28.8 · NC State 26.0 · <details><summary>Earlier score forecast</summary>Syracuse 25.7 · NC State 31.8 · NC State 60.9% · Earlier score model · V148 football ridge, local score distribution</details> | Syracuse · correct | Syracuse -2.5 · correct | Over 54.5 · correct |
| Wake Forest vs. SMU · Nov 14, 09:00:00 PT | 49–7 (away–home) | Wake Forest 28.7 · SMU 31.1 · <details><summary>Earlier score forecast</summary>Wake Forest 26.8 · SMU 29.1 · SMU 50.3% · Earlier score model · V148 football ridge, local score distribution</details> | SMU · wrong | Wake Forest +2.5 · correct | Over 59.5 · wrong |
| Wisconsin vs. Maryland · Nov 14, 09:00:00 PT | 21–24 (away–home) | Wisconsin 25.2 · Maryland 17.8 · <details><summary>Earlier score forecast</summary>Wisconsin 27.1 · Maryland 20.2 · Wisconsin 61.5% · Earlier score model · V148 football ridge, local score distribution</details> | Wisconsin · wrong | Maryland +7.5 · correct | Under 41.5 · wrong |
| Northwestern vs. Ohio State · Nov 14, 09:00:00 PT | 19–28 (away–home) | Northwestern 15.8 · Ohio State 30.9 · <details><summary>Earlier score forecast</summary>Northwestern 15.6 · Ohio State 34.5 · Ohio State 91.3% · Earlier score model · V148 football ridge, local score distribution</details> | Ohio State · correct | Ohio State -14.5 · wrong | Over 45.5 · correct |
| James Madison vs. UConn · Nov 14, 09:00:00 PT | 22–46 (away–home) | James Madison 29.8 · UConn 26.1 · <details><summary>Earlier score forecast</summary>James Madison 33.7 · UConn 26.1 · James Madison 68.9% · Earlier score model · V148 football ridge, local score distribution</details> | James Madison · wrong | UConn +4.5 · correct | Over 55.5 · correct |
| Georgia Tech vs. Clemson · Nov 14, 09:30:00 PT | 20–6 (away–home) | Georgia Tech 16.9 · Clemson 32.7 · <details><summary>Earlier score forecast</summary>Georgia Tech 19.4 · Clemson 30.3 · Clemson 73.9% · Earlier score model · V148 football ridge, local score distribution</details> | Clemson · wrong | Georgia Tech +16.5 · correct | Under 48.5 · correct |
| Nebraska vs. Rutgers · Nov 14, 09:30:00 PT | 31–0 (away–home) | Nebraska 34.0 · Rutgers 18.6 · <details><summary>Earlier score forecast</summary>Nebraska 32.3 · Rutgers 22.7 · Nebraska 82.0% · Earlier score model · V148 football ridge, local score distribution</details> | Nebraska · correct | Rutgers +16.5 · wrong | Under 51.5 · correct |
| Alabama vs. Vanderbilt · Nov 14, 09:45:00 PT | 21–6 (away–home) | Alabama 32.1 · Vanderbilt 18.5 · <details><summary>Earlier score forecast</summary>Alabama 34.5 · Vanderbilt 19.9 · Alabama 87.0% · Earlier score model · V148 football ridge, local score distribution</details> | Alabama · correct | Vanderbilt +14.5 · wrong | Over 46.5 · wrong |
| East Carolina vs. Charlotte · Nov 14, 10:00:00 PT | 17–16 (away–home) | East Carolina 28.7 · Charlotte 18.4 · <details><summary>Earlier score forecast</summary>East Carolina 34.5 · Charlotte 18.0 · East Carolina 84.5% · Earlier score model · V148 football ridge, local score distribution</details> | East Carolina · correct | Charlotte +10.5 · correct | Under 45.5 · correct |
| UAB vs. Temple · Nov 14, 10:00:00 PT | 36–10 (away–home) | UAB 22.8 · Temple 26.1 · <details><summary>Earlier score forecast</summary>UAB 23.4 · Temple 27.7 · Temple 59.0% · Earlier score model · V148 football ridge, local score distribution</details> | Temple · wrong | Temple -1.5 · wrong | Under 50.5 · correct |
| Arkansas State vs. Coastal Carolina · Nov 14, 10:00:00 PT | 21–28 (away–home) | Arkansas State 26.2 · Coastal Carolina 27.5 · <details><summary>Earlier score forecast</summary>Arkansas State 25.6 · Coastal Carolina 28.9 · Coastal Carolina 53.4% · Earlier score model · V148 football ridge, local score distribution</details> | Coastal Carolina · correct | Arkansas State +1.5 · wrong | Under 54.5 · correct |
| Kansas State vs. TCU · Nov 14, 11:00:00 PT | 10–20 (away–home) | Kansas State 15.5 · TCU 30.5 · <details><summary>Earlier score forecast</summary>Kansas State 20.5 · TCU 25.5 · TCU 69.9% · Earlier score model · V148 football ridge, local score distribution</details> | TCU · correct | TCU -14.5 · wrong | Under 44.5 · correct |
| Kennesaw State vs. Sam Houston · Nov 14, 11:00:00 PT | 26–7 (away–home) | Kennesaw State 26.7 · Sam Houston 20.3 · <details><summary>Earlier score forecast</summary>Kennesaw State 24.8 · Sam Houston 21.8 · Kennesaw State 56.5% · Earlier score model · V148 football ridge, local score distribution</details> | Kennesaw State · correct | Sam Houston +7.5 · wrong | Under 43.5 · correct |
| Tennessee vs. Texas A&amp;M · Nov 14, 12:00:00 PT | 22–7 (away–home) | Tennessee 23.3 · Texas A&amp;M 22.4 · <details><summary>Earlier score forecast</summary>Tennessee 22.8 · Texas A&amp;M 25.8 · Texas A&amp;M 62.7% · Earlier score model · V148 football ridge, local score distribution</details> | Texas A&amp;M · wrong | Texas A&amp;M +1.5 · wrong | Under 44.5 · correct |
| New Mexico State vs. Missouri State · Nov 14, 12:00:00 PT | 21–27 (away–home) | New Mexico State 24.8 · Missouri State 26.6 · <details><summary>Earlier score forecast</summary>New Mexico State 24.3 · Missouri State 27.6 · Missouri State 56.2% · Earlier score model · V148 football ridge, local score distribution</details> | Missouri State · correct | Missouri State -1.5 · correct | Under 49.5 · correct |
| Florida International vs. Delaware · Nov 14, 12:00:00 PT | 16–24 (away–home) | Florida International 25.4 · Delaware 29.9 · <details><summary>Earlier score forecast</summary>Florida International 23.1 · Delaware 29.1 · Delaware 63.0% · Earlier score model · V148 football ridge, local score distribution</details> | Delaware · correct | Delaware -4.5 · correct | Over 54.5 · wrong |
| Kansas vs. West Virginia · Nov 14, 12:30:00 PT | 37–14 (away–home) | Kansas 33.0 · West Virginia 35.7 · <details><summary>Earlier score forecast</summary>Kansas 31.5 · West Virginia 30.5 · Kansas 51.2% · Earlier score model · V148 football ridge, local score distribution</details> | West Virginia · wrong | West Virginia -2.5 · wrong | Over 68.5 · wrong |
| Missouri vs. Georgia · Nov 14, 12:30:00 PT | 21–48 (away–home) | Missouri 16.7 · Georgia 34.0 · <details><summary>Earlier score forecast</summary>Missouri 19.1 · Georgia 31.8 · Georgia 78.3% · Earlier score model · V148 football ridge, local score distribution</details> | Georgia · correct | Georgia -16.5 · correct | Over 48.5 · correct |
| Boston College vs. Notre Dame · Nov 14, 12:30:00 PT | 7–41 (away–home) | Boston College 11.5 · Notre Dame 41.9 · <details><summary>Earlier score forecast</summary>Boston College 9.8 · Notre Dame 43.3 · Notre Dame 98.4% · Earlier score model · V148 football ridge, local score distribution</details> | Notre Dame · correct | Boston College +30.5 · wrong | Over 51.5 · wrong |
| California vs. Virginia · Nov 14, 12:30:00 PT | 7–36 (away–home) | California 18.3 · Virginia 30.3 · <details><summary>Earlier score forecast</summary>California 18.6 · Virginia 30.1 · Virginia 78.6% · Earlier score model · V148 football ridge, local score distribution</details> | Virginia · correct | Virginia -11.5 · correct | Under 46.5 · correct |
| USC vs. Indiana · Nov 14, 12:30:00 PT | 13–27 (away–home) | USC 21.3 · Indiana 31.7 · <details><summary>Earlier score forecast</summary>USC 17.9 · Indiana 34.6 · Indiana 85.7% · Earlier score model · V148 football ridge, local score distribution</details> | Indiana · correct | Indiana -9.5 · correct | Under 51.5 · correct |
| Michigan vs. Oregon · Nov 14, 12:30:00 PT | 7–31 (away–home) | Michigan 15.3 · Oregon 26.6 · <details><summary>Earlier score forecast</summary>Michigan 16.8 · Oregon 29.3 · Oregon 82.6% · Earlier score model · V148 football ridge, local score distribution</details> | Oregon · correct | Oregon -9.5 · correct | Under 39.5 · correct |
| Nevada vs. Northern Illinois · Nov 14, 12:30:00 PT | 28–7 (away–home) | Nevada 27.4 · Northern Illinois 21.9 · <details><summary>Earlier score forecast</summary>Nevada 27.9 · Northern Illinois 21.7 · Nevada 62.7% · Earlier score model · V148 football ridge, local score distribution</details> | Nevada · correct | Northern Illinois +6.5 · wrong | Under 47.5 · correct |
| Georgia Southern vs. Georgia State · Nov 14, 12:30:00 PT | 34–17 (away–home) | Georgia Southern 30.9 · Georgia State 25.5 · <details><summary>Earlier score forecast</summary>Georgia Southern 28.0 · Georgia State 28.1 · Georgia Southern 55.0% · Earlier score model · V148 football ridge, local score distribution</details> | Georgia Southern · correct | Georgia State +10.5 · wrong | Under 55.5 · correct |
| Jacksonville State vs. Western Kentucky · Nov 14, 12:30:00 PT | 24–34 (away–home) | Jacksonville State 32.1 · Western Kentucky 23.9 · <details><summary>Earlier score forecast</summary>Jacksonville State 27.8 · Western Kentucky 23.8 · Jacksonville State 60.6% · Earlier score model · V148 football ridge, local score distribution</details> | Jacksonville State · wrong | Jacksonville State -7.5 · wrong | Over 52.5 · correct |
| Middle Tennessee vs. Liberty · Nov 14, 12:30:00 PT | 23–28 (away–home) | Middle Tennessee 16.4 · Liberty 38.2 · <details><summary>Earlier score forecast</summary>Middle Tennessee 14.3 · Liberty 38.8 · Liberty 95.0% · Earlier score model · V148 football ridge, local score distribution</details> | Liberty · correct | Liberty -21.5 · wrong | Under 53.5 · correct |
| Fresno State vs. Texas State · Nov 14, 13:00:00 PT | 35–37 (away–home) | Fresno State 24.4 · Texas State 35.4 · <details><summary>Earlier score forecast</summary>Fresno State 27.8 · Texas State 31.2 · Texas State 51.6% · Earlier score model · V148 football ridge, local score distribution</details> | Texas State · correct | Texas State -10.5 · wrong | Over 60.5 · correct |
| Auburn vs. Mississippi State · Nov 14, 13:15:00 PT | 41–9 (away–home) | Auburn 27.3 · Mississippi State 25.1 · <details><summary>Earlier score forecast</summary>Auburn 25.7 · Mississippi State 26.2 · Auburn 57.1% · Earlier score model · V148 football ridge, local score distribution</details> | Auburn · correct | Auburn -2.5 · correct | Under 51.5 · correct |
| Tulane vs. Rice · Nov 14, 13:30:00 PT | 20–17 (away–home) | Tulane 23.9 · Rice 27.5 · <details><summary>Earlier score forecast</summary>Tulane 29.0 · Rice 18.2 · Tulane 74.2% · Earlier score model · V148 football ridge, local score distribution</details> | Rice · wrong | Rice -3.5 · wrong | Over 49.5 · wrong |
| Southern Miss vs. Louisiana Tech · Nov 14, 14:00:00 PT | 31–63 (away–home) | Southern Miss 18.9 · Louisiana Tech 37.2 · <details><summary>Earlier score forecast</summary>Southern Miss 18.7 · Louisiana Tech 35.6 · Louisiana Tech 85.7% · Earlier score model · V148 football ridge, local score distribution</details> | Louisiana Tech · correct | Louisiana Tech -16.5 · correct | Over 55.5 · correct |
| Arizona State vs. UCF · Nov 14, 14:30:00 PT | 26–13 (away–home) | Arizona State 21.7 · UCF 25.7 · <details><summary>Earlier score forecast</summary>Arizona State 25.9 · UCF 28.9 · UCF 51.2% · Earlier score model · V148 football ridge, local score distribution</details> | UCF · wrong | UCF -3.5 · wrong | Over 46.5 · wrong |
| Washington vs. Michigan State · Nov 14, 14:30:00 PT | 21–14 (away–home) | Washington 23.7 · Michigan State 22.1 · <details><summary>Earlier score forecast</summary>Washington 28.2 · Michigan State 19.6 · Washington 64.3% · Earlier score model · V148 football ridge, local score distribution</details> | Washington · correct | Michigan State +2.5 · wrong | Under 43.5 · correct |
| Oregon State vs. Boise State · Nov 14, 15:00:00 PT | 41–46 (away–home) | Oregon State 23.9 · Boise State 41.7 · <details><summary>Earlier score forecast</summary>Oregon State 25.4 · Boise State 36.2 · Boise State 73.6% · Earlier score model · V148 football ridge, local score distribution</details> | Boise State · correct | Boise State -16.5 · wrong | Over 66.5 · correct |
| App State vs. Marshall · Nov 14, 15:00:00 PT | 20–16 (away–home) | App State 27.2 · Marshall 28.7 · <details><summary>Earlier score forecast</summary>App State 25.1 · Marshall 27.3 · App State 50.9% · Earlier score model · V148 football ridge, local score distribution</details> | Marshall · wrong | App State +1.5 · correct | Under 54.5 · correct |
| Florida vs. Kentucky · Nov 14, 15:15:00 PT | 21–14 (away–home) | Florida 24.6 · Kentucky 28.3 · <details><summary>Earlier score forecast</summary>Florida 26.5 · Kentucky 28.8 · Florida 50.9% · Earlier score model · V148 football ridge, local score distribution</details> | Kentucky · wrong | Kentucky -2.5 · wrong | Under 52.5 · correct |
| Baylor vs. BYU · Nov 14, 16:00:00 PT | 7–28 (away–home) | Baylor 20.5 · BYU 30.1 · <details><summary>Earlier score forecast</summary>Baylor 21.2 · BYU 29.4 · BYU 71.4% · Earlier score model · V148 football ridge, local score distribution</details> | BYU · correct | BYU -9.5 · correct | Under 49.5 · correct |
| Louisville vs. North Carolina · Nov 14, 16:00:00 PT | 16–14 (away–home) | Louisville 29.8 · North Carolina 27.1 · <details><summary>Earlier score forecast</summary>Louisville 30.1 · North Carolina 26.1 · Louisville 57.1% · Earlier score model · V148 football ridge, local score distribution</details> | Louisville · correct | North Carolina +3.5 · correct | Over 58.5 · wrong |
| Minnesota vs. Penn State · Nov 14, 16:00:00 PT | 14–42 (away–home) | Minnesota 15.4 · Penn State 28.6 · <details><summary>Earlier score forecast</summary>Minnesota 17.5 · Penn State 28.9 · Penn State 79.5% · Earlier score model · V148 football ridge, local score distribution</details> | Penn State · correct | Penn State -11.5 · correct | Under 42.5 · wrong |
| San José State vs. Air Force · Nov 14, 16:00:00 PT | 3–24 (away–home) | San José State 18.2 · Air Force 33.5 · <details><summary>Earlier score forecast</summary>San José State 19.9 · Air Force 29.7 · Air Force 71.4% · Earlier score model · V148 football ridge, local score distribution</details> | Air Force · correct | Air Force -11.5 · correct | Under 50.5 · correct |
| Troy vs. South Alabama · Nov 14, 16:00:00 PT | 14–27 (away–home) | Troy 25.7 · South Alabama 29.9 · <details><summary>Earlier score forecast</summary>Troy 26.6 · South Alabama 29.3 · South Alabama 53.1% · Earlier score model · V148 football ridge, local score distribution</details> | South Alabama · correct | South Alabama -2.5 · correct | Under 55.5 · correct |
| Florida Atlantic vs. Tulsa · Nov 14, 16:15:00 PT | 21–38 (away–home) | Florida Atlantic 32.2 · Tulsa 39.6 · <details><summary>Earlier score forecast</summary>Florida Atlantic 28.5 · Tulsa 34.9 · Tulsa 62.1% · Earlier score model · V148 football ridge, local score distribution</details> | Tulsa · correct | Tulsa -6.5 · correct | Over 72.5 · wrong |
| Texas vs. LSU · Nov 14, 16:30:00 PT | 22–21 (away–home) | Texas 21.6 · LSU 27.1 · <details><summary>Earlier score forecast</summary>Texas 21.6 · LSU 28.7 · LSU 68.9% · Earlier score model · V148 football ridge, local score distribution</details> | LSU · wrong | LSU -4.5 · wrong | Over 47.5 · wrong |
| Stanford vs. Virginia Tech · Nov 14, 16:30:00 PT | 40–22 (away–home) | Stanford 19.3 · Virginia Tech 38.2 · <details><summary>Earlier score forecast</summary>Stanford 17.8 · Virginia Tech 36.5 · Virginia Tech 88.5% · Earlier score model · V148 football ridge, local score distribution</details> | Virginia Tech · wrong | Virginia Tech -17.5 · wrong | Over 57.5 · correct |
| Purdue vs. Iowa · Nov 14, 16:30:00 PT | 7–28 (away–home) | Purdue 15.0 · Iowa 34.0 · <details><summary>Earlier score forecast</summary>Purdue 14.6 · Iowa 36.2 · Iowa 92.5% · Earlier score model · V148 football ridge, local score distribution</details> | Iowa · correct | Iowa -17.5 · correct | Under 47.5 · correct |
| UNLV vs. New Mexico · Nov 14, 16:30:00 PT | 21–17 (away–home) | UNLV 14.8 · New Mexico 33.2 · <details><summary>Earlier score forecast</summary>UNLV 20.1 · New Mexico 31.7 · New Mexico 73.9% · Earlier score model · V148 football ridge, local score distribution</details> | New Mexico · wrong | UNLV +20.5 · correct | Under 46.5 · correct |
| South Carolina vs. Arkansas · Nov 14, 16:45:00 PT | 6–34 (away–home) | South Carolina 29.9 · Arkansas 22.8 · <details><summary>Earlier score forecast</summary>South Carolina 30.8 · Arkansas 23.8 · South Carolina 66.1% · Earlier score model · V148 football ridge, local score distribution</details> | South Carolina · wrong | South Carolina -6.5 · wrong | Under 51.5 · correct |
| North Texas vs. UTSA · Nov 14, 18:00:00 PT | 16–35 (away–home) | North Texas 38.0 · UTSA 37.4 · <details><summary>Earlier score forecast</summary>North Texas 33.6 · UTSA 36.1 · UTSA 55.0% · Earlier score model · V148 football ridge, local score distribution</details> | North Texas · wrong | UTSA +2.5 · correct | Over 75.5 · wrong |
| Texas Tech vs. Oklahoma State · Nov 14, 18:30:00 PT | 52–27 (away–home) | Texas Tech 34.3 · Oklahoma State 39.9 · <details><summary>Earlier score forecast</summary>Texas Tech 33.7 · Oklahoma State 27.9 · Texas Tech 66.8% · Earlier score model · V148 football ridge, local score distribution</details> | Oklahoma State · wrong | Oklahoma State -3.5 · wrong | Over 73.5 · correct |
| Utah State vs. San Diego State · Nov 14, 18:30:00 PT | 13–30 (away–home) | Utah State 23.1 · San Diego State 21.1 · <details><summary>Earlier score forecast</summary>Utah State 23.4 · San Diego State 25.4 · San Diego State 57.5% · Earlier score model · V148 football ridge, local score distribution</details> | Utah State · wrong | San Diego State +3.5 · correct | Under 43.5 · correct |
| Wyoming vs. UTEP · Nov 14, 19:00:00 PT | 27–15 (away–home) | Wyoming 23.8 · UTEP 17.9 · <details><summary>Earlier score forecast</summary>Wyoming 28.4 · UTEP 17.0 · Wyoming 75.8% · Earlier score model · V148 football ridge, local score distribution</details> | Wyoming · correct | UTEP +7.5 · wrong | Under 41.5 · wrong |
| Utah vs. Arizona · Nov 14, 19:30:00 PT | 40–39 (away–home) | Utah 27.6 · Arizona 27.6 · <details><summary>Earlier score forecast</summary>Utah 27.1 · Arizona 26.1 · Utah 60.9% · Earlier score model · V148 football ridge, local score distribution</details> | Utah · correct | Arizona +2.5 · correct | Over 55.5 · correct |
| Colorado State vs. Washington State · Nov 14, 19:30:00 PT | 7–73 (away–home) | Colorado State 27.6 · Washington State 36.9 · <details><summary>Earlier score forecast</summary>Colorado State 24.0 · Washington State 34.6 · Washington State 72.4% · Earlier score model · V148 football ridge, local score distribution</details> | Washington State · correct | Washington State -7.5 · correct | Over 63.5 · correct |
| North Dakota State vs. Hawai&#x27;i · Nov 14, 20:00:00 PT | 21–13 (away–home) | North Dakota State 24.3 · Hawai&#x27;i 17.4 · <details><summary>Earlier score forecast</summary>North Dakota State 23.7 · Hawai&#x27;i 21.3 · North Dakota State 55.0% · Earlier score model · V148 football ridge, local score distribution</details> | North Dakota State · correct | Hawai&#x27;i +7.5 · wrong | Under 40.5 · correct |
| Ole Miss vs. Oklahoma · Nov 15, 10:00:00 PT | 17–24 (away–home) | Ole Miss 31.0 · Oklahoma 25.5 · <details><summary>Earlier score forecast</summary>Ole Miss 28.9 · Oklahoma 21.9 · Ole Miss 68.6% · Earlier score model · V148 football ridge, local score distribution</details> | Oklahoma · correct | Ole Miss +2.5 · wrong | Under 48.5 · correct |

<details><summary>Forecast clocks, market quote and issue times, model IDs and exact-pair proof for each game</summary>

| Game | Market | Policy / score source | Quote, PT | Issued, PT | Market evidence |
|---|---|---|---|---|---|
| Western Michigan vs. Akron | Score forecast | V148 football ridge, local score distribution | Input Nov 10, 15:00:00 PT | — | archived pregame-input replay |
| Western Michigan vs. Akron | Winner | forecast-only preseason stack | Nov 10, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Western Michigan vs. Akron | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 10, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Western Michigan vs. Akron | Total | team_h84_s8_m2 | Nov 10, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kent State vs. Bowling Green | Score forecast | V148 football ridge, local score distribution | Input Nov 10, 15:00:00 PT | — | archived pregame-input replay |
| Kent State vs. Bowling Green | Winner | forecast-only preseason stack | Nov 10, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kent State vs. Bowling Green | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 10, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kent State vs. Bowling Green | Total | team_h84_s8_m2 | Nov 10, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ohio vs. Miami (OH) | Score forecast | V148 football ridge, local score distribution | Input Nov 10, 16:00:00 PT | — | archived pregame-input replay |
| Ohio vs. Miami (OH) | Winner | forecast-only preseason stack | Nov 10, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ohio vs. Miami (OH) | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 10, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ohio vs. Miami (OH) | Total | team_h84_s8_m2 | Nov 10, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Buffalo vs. Ball State | Score forecast | V148 football ridge, local score distribution | Input Nov 11, 15:30:00 PT | — | archived pregame-input replay |
| Buffalo vs. Ball State | Winner | forecast-only preseason stack | Nov 11, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Buffalo vs. Ball State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 11, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Buffalo vs. Ball State | Total | team_h84_s8_m2 | Nov 11, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Sacramento State vs. Central Michigan | Score forecast | V148 football ridge, local score distribution | Input Nov 11, 15:30:00 PT | — | archived pregame-input replay |
| Sacramento State vs. Central Michigan | Winner | forecast-only preseason stack | Nov 11, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Sacramento State vs. Central Michigan | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 11, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Sacramento State vs. Central Michigan | Total | team_h84_s8_m2 | Nov 11, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Massachusetts vs. Toledo | Score forecast | V148 football ridge, local score distribution | Input Nov 11, 15:30:00 PT | — | archived pregame-input replay |
| Massachusetts vs. Toledo | Winner | forecast-only preseason stack | Nov 11, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Massachusetts vs. Toledo | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 11, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Massachusetts vs. Toledo | Total | team_h84_s8_m2 | Nov 11, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Memphis vs. South Florida | Score forecast | V148 football ridge, local score distribution | Input Nov 12, 16:00:00 PT | — | archived pregame-input replay |
| Memphis vs. South Florida | Winner | forecast-only preseason stack | Nov 12, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Memphis vs. South Florida | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 12, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Memphis vs. South Florida | Total | team_h84_s8_m2 | Nov 12, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisiana vs. UL Monroe | Score forecast | V148 football ridge, local score distribution | Input Nov 12, 17:00:00 PT | — | archived pregame-input replay |
| Louisiana vs. UL Monroe | Winner | forecast-only preseason stack | Nov 12, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisiana vs. UL Monroe | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 12, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisiana vs. UL Monroe | Total | team_h84_s8_m2 | Nov 12, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida State vs. Pittsburgh | Score forecast | V148 football ridge, local score distribution | Input Nov 13, 15:00:00 PT | — | archived pregame-input replay |
| Florida State vs. Pittsburgh | Winner | forecast-only preseason stack | Nov 13, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida State vs. Pittsburgh | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 13, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida State vs. Pittsburgh | Total | team_h84_s8_m2 | Nov 13, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Illinois vs. UCLA | Score forecast | V148 football ridge, local score distribution | Input Nov 13, 17:00:00 PT | — | archived pregame-input replay |
| Illinois vs. UCLA | Winner | forecast-only preseason stack | Nov 13, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Illinois vs. UCLA | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 13, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Illinois vs. UCLA | Total | team_h84_s8_m2 | Nov 13, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Houston vs. Colorado | Score forecast | V148 football ridge, local score distribution | Input Nov 13, 18:15:00 PT | — | archived pregame-input replay |
| Houston vs. Colorado | Winner | forecast-only preseason stack | Nov 13, 19:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Houston vs. Colorado | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 13, 19:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Houston vs. Colorado | Total | team_h84_s8_m2 | Nov 13, 19:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Cincinnati vs. Iowa State | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 08:00:00 PT | — | archived pregame-input replay |
| Cincinnati vs. Iowa State | Winner | forecast-only preseason stack | Nov 14, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Cincinnati vs. Iowa State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Cincinnati vs. Iowa State | Total | team_h84_s8_m2 | Nov 14, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Duke vs. Miami | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 08:00:00 PT | — | archived pregame-input replay |
| Duke vs. Miami | Winner | forecast-only preseason stack | Nov 14, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Duke vs. Miami | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Duke vs. Miami | Total | team_h84_s8_m2 | Nov 14, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Syracuse vs. NC State | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 08:00:00 PT | — | archived pregame-input replay |
| Syracuse vs. NC State | Winner | forecast-only preseason stack | Nov 14, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Syracuse vs. NC State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Syracuse vs. NC State | Total | team_h84_s8_m2 | Nov 14, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wake Forest vs. SMU | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 08:00:00 PT | — | archived pregame-input replay |
| Wake Forest vs. SMU | Winner | forecast-only preseason stack | Nov 14, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wake Forest vs. SMU | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wake Forest vs. SMU | Total | team_h84_s8_m2 | Nov 14, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wisconsin vs. Maryland | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 08:00:00 PT | — | archived pregame-input replay |
| Wisconsin vs. Maryland | Winner | forecast-only preseason stack | Nov 14, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wisconsin vs. Maryland | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wisconsin vs. Maryland | Total | team_h84_s8_m2 | Nov 14, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northwestern vs. Ohio State | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 08:00:00 PT | — | archived pregame-input replay |
| Northwestern vs. Ohio State | Winner | forecast-only preseason stack | Nov 14, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northwestern vs. Ohio State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northwestern vs. Ohio State | Total | team_h84_s8_m2 | Nov 14, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| James Madison vs. UConn | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 08:00:00 PT | — | archived pregame-input replay |
| James Madison vs. UConn | Winner | forecast-only preseason stack | Nov 14, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| James Madison vs. UConn | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| James Madison vs. UConn | Total | team_h84_s8_m2 | Nov 14, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia Tech vs. Clemson | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 08:30:00 PT | — | archived pregame-input replay |
| Georgia Tech vs. Clemson | Winner | forecast-only preseason stack | Nov 14, 09:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia Tech vs. Clemson | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 09:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Georgia Tech vs. Clemson | Total | team_h84_s8_m2 | Nov 14, 09:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Nebraska vs. Rutgers | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 08:30:00 PT | — | archived pregame-input replay |
| Nebraska vs. Rutgers | Winner | forecast-only preseason stack | Nov 14, 09:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Nebraska vs. Rutgers | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 09:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Nebraska vs. Rutgers | Total | team_h84_s8_m2 | Nov 14, 09:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Alabama vs. Vanderbilt | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 08:45:00 PT | — | archived pregame-input replay |
| Alabama vs. Vanderbilt | Winner | forecast-only preseason stack | Nov 14, 09:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Alabama vs. Vanderbilt | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 09:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Alabama vs. Vanderbilt | Total | team_h84_s8_m2 | Nov 14, 09:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| East Carolina vs. Charlotte | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 09:00:00 PT | — | archived pregame-input replay |
| East Carolina vs. Charlotte | Winner | forecast-only preseason stack | Nov 14, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| East Carolina vs. Charlotte | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| East Carolina vs. Charlotte | Total | team_h84_s8_m2 | Nov 14, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UAB vs. Temple | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 09:00:00 PT | — | archived pregame-input replay |
| UAB vs. Temple | Winner | forecast-only preseason stack | Nov 14, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UAB vs. Temple | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 09:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| UAB vs. Temple | Total | team_h84_s8_m2 | Nov 14, 09:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Arkansas State vs. Coastal Carolina | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 09:00:00 PT | — | archived pregame-input replay |
| Arkansas State vs. Coastal Carolina | Winner | forecast-only preseason stack | Nov 14, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas State vs. Coastal Carolina | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas State vs. Coastal Carolina | Total | team_h84_s8_m2 | Nov 14, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kansas State vs. TCU | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 10:00:00 PT | — | archived pregame-input replay |
| Kansas State vs. TCU | Winner | forecast-only preseason stack | Nov 14, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kansas State vs. TCU | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kansas State vs. TCU | Total | team_h84_s8_m2 | Nov 14, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kennesaw State vs. Sam Houston | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 10:00:00 PT | — | archived pregame-input replay |
| Kennesaw State vs. Sam Houston | Winner | forecast-only preseason stack | Nov 14, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kennesaw State vs. Sam Houston | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kennesaw State vs. Sam Houston | Total | team_h84_s8_m2 | Nov 14, 10:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Tennessee vs. Texas A&amp;M | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 11:00:00 PT | — | archived pregame-input replay |
| Tennessee vs. Texas A&amp;M | Winner | forecast-only preseason stack | Nov 14, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tennessee vs. Texas A&amp;M | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tennessee vs. Texas A&amp;M | Total | team_h84_s8_m2 | Nov 14, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Mexico State vs. Missouri State | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 11:00:00 PT | — | archived pregame-input replay |
| New Mexico State vs. Missouri State | Winner | forecast-only preseason stack | Nov 14, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Mexico State vs. Missouri State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Mexico State vs. Missouri State | Total | team_h84_s8_m2 | Nov 14, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida International vs. Delaware | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 11:00:00 PT | — | archived pregame-input replay |
| Florida International vs. Delaware | Winner | forecast-only preseason stack | Nov 14, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| Florida International vs. Delaware | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 11:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Florida International vs. Delaware | Total | team_h84_s8_m2 | Nov 14, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kansas vs. West Virginia | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 11:30:00 PT | — | archived pregame-input replay |
| Kansas vs. West Virginia | Winner | forecast-only preseason stack | Nov 14, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kansas vs. West Virginia | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Kansas vs. West Virginia | Total | team_h84_s8_m2 | Nov 14, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Missouri vs. Georgia | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 11:30:00 PT | — | archived pregame-input replay |
| Missouri vs. Georgia | Winner | forecast-only preseason stack | Nov 14, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Missouri vs. Georgia | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Missouri vs. Georgia | Total | team_h84_s8_m2 | Nov 14, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Boston College vs. Notre Dame | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 11:30:00 PT | — | archived pregame-input replay |
| Boston College vs. Notre Dame | Winner | forecast-only preseason stack | Nov 14, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Boston College vs. Notre Dame | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Boston College vs. Notre Dame | Total | team_h84_s8_m2 | Nov 14, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| California vs. Virginia | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 11:30:00 PT | — | archived pregame-input replay |
| California vs. Virginia | Winner | forecast-only preseason stack | Nov 14, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| California vs. Virginia | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| California vs. Virginia | Total | team_h84_s8_m2 | Nov 14, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| USC vs. Indiana | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 11:30:00 PT | — | archived pregame-input replay |
| USC vs. Indiana | Winner | forecast-only preseason stack | Nov 14, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| USC vs. Indiana | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| USC vs. Indiana | Total | team_h84_s8_m2 | Nov 14, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Michigan vs. Oregon | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 11:30:00 PT | — | archived pregame-input replay |
| Michigan vs. Oregon | Winner | forecast-only preseason stack | Nov 14, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Michigan vs. Oregon | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Michigan vs. Oregon | Total | team_h84_s8_m2 | Nov 14, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Nevada vs. Northern Illinois | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 11:30:00 PT | — | archived pregame-input replay |
| Nevada vs. Northern Illinois | Winner | forecast-only preseason stack | Nov 14, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Nevada vs. Northern Illinois | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Nevada vs. Northern Illinois | Total | team_h84_s8_m2 | Nov 14, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Georgia Southern vs. Georgia State | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 11:30:00 PT | — | archived pregame-input replay |
| Georgia Southern vs. Georgia State | Winner | forecast-only preseason stack | Nov 14, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia Southern vs. Georgia State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Georgia Southern vs. Georgia State | Total | team_h84_s8_m2 | Nov 14, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Jacksonville State vs. Western Kentucky | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 11:30:00 PT | — | archived pregame-input replay |
| Jacksonville State vs. Western Kentucky | Winner | forecast-only preseason stack | Nov 14, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Jacksonville State vs. Western Kentucky | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Jacksonville State vs. Western Kentucky | Total | team_h84_s8_m2 | Nov 14, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Middle Tennessee vs. Liberty | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 11:30:00 PT | — | archived pregame-input replay |
| Middle Tennessee vs. Liberty | Winner | forecast-only preseason stack | Nov 14, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Middle Tennessee vs. Liberty | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Middle Tennessee vs. Liberty | Total | team_h84_s8_m2 | Nov 14, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Fresno State vs. Texas State | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 12:00:00 PT | — | archived pregame-input replay |
| Fresno State vs. Texas State | Winner | forecast-only preseason stack | Nov 14, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Fresno State vs. Texas State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Fresno State vs. Texas State | Total | team_h84_s8_m2 | Nov 14, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Auburn vs. Mississippi State | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 12:15:00 PT | — | archived pregame-input replay |
| Auburn vs. Mississippi State | Winner | forecast-only preseason stack | Nov 14, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Auburn vs. Mississippi State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Auburn vs. Mississippi State | Total | team_h84_s8_m2 | Nov 14, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tulane vs. Rice | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 12:30:00 PT | — | archived pregame-input replay |
| Tulane vs. Rice | Winner | forecast-only preseason stack | Nov 14, 13:15:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| Tulane vs. Rice | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 13:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tulane vs. Rice | Total | team_h84_s8_m2 | Nov 14, 13:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Southern Miss vs. Louisiana Tech | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 13:00:00 PT | — | archived pregame-input replay |
| Southern Miss vs. Louisiana Tech | Winner | forecast-only preseason stack | Nov 14, 13:45:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| Southern Miss vs. Louisiana Tech | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 13:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Southern Miss vs. Louisiana Tech | Total | team_h84_s8_m2 | Nov 14, 13:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arizona State vs. UCF | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 13:30:00 PT | — | archived pregame-input replay |
| Arizona State vs. UCF | Winner | forecast-only preseason stack | Nov 14, 14:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arizona State vs. UCF | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 14:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arizona State vs. UCF | Total | team_h84_s8_m2 | Nov 14, 14:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Washington vs. Michigan State | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 13:30:00 PT | — | archived pregame-input replay |
| Washington vs. Michigan State | Winner | forecast-only preseason stack | Nov 14, 14:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Washington vs. Michigan State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 14:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Washington vs. Michigan State | Total | team_h84_s8_m2 | Nov 14, 14:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Oregon State vs. Boise State | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 14:00:00 PT | — | archived pregame-input replay |
| Oregon State vs. Boise State | Winner | forecast-only preseason stack | Nov 14, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oregon State vs. Boise State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oregon State vs. Boise State | Total | team_h84_s8_m2 | Nov 14, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| App State vs. Marshall | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 14:00:00 PT | — | archived pregame-input replay |
| App State vs. Marshall | Winner | forecast-only preseason stack | Nov 14, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| App State vs. Marshall | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| App State vs. Marshall | Total | team_h84_s8_m2 | Nov 14, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida vs. Kentucky | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 14:15:00 PT | — | archived pregame-input replay |
| Florida vs. Kentucky | Winner | forecast-only preseason stack | Nov 14, 15:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida vs. Kentucky | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 15:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida vs. Kentucky | Total | team_h84_s8_m2 | Nov 14, 15:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Baylor vs. BYU | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 15:00:00 PT | — | archived pregame-input replay |
| Baylor vs. BYU | Winner | forecast-only preseason stack | Nov 14, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Baylor vs. BYU | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Baylor vs. BYU | Total | team_h84_s8_m2 | Nov 14, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisville vs. North Carolina | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 15:00:00 PT | — | archived pregame-input replay |
| Louisville vs. North Carolina | Winner | forecast-only preseason stack | Nov 14, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisville vs. North Carolina | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisville vs. North Carolina | Total | team_h84_s8_m2 | Nov 14, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Minnesota vs. Penn State | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 15:00:00 PT | — | archived pregame-input replay |
| Minnesota vs. Penn State | Winner | forecast-only preseason stack | Nov 14, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Minnesota vs. Penn State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Minnesota vs. Penn State | Total | team_h84_s8_m2 | Nov 14, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| San José State vs. Air Force | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 15:00:00 PT | — | archived pregame-input replay |
| San José State vs. Air Force | Winner | forecast-only preseason stack | Nov 14, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| San José State vs. Air Force | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 15:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| San José State vs. Air Force | Total | team_h84_s8_m2 | Nov 14, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Troy vs. South Alabama | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 15:00:00 PT | — | archived pregame-input replay |
| Troy vs. South Alabama | Winner | forecast-only preseason stack | Nov 14, 15:44:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| Troy vs. South Alabama | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Troy vs. South Alabama | Total | team_h84_s8_m2 | Nov 14, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida Atlantic vs. Tulsa | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 15:15:00 PT | — | archived pregame-input replay |
| Florida Atlantic vs. Tulsa | Winner | forecast-only preseason stack | Nov 14, 16:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida Atlantic vs. Tulsa | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 16:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida Atlantic vs. Tulsa | Total | team_h84_s8_m2 | Nov 14, 16:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas vs. LSU | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 15:30:00 PT | — | archived pregame-input replay |
| Texas vs. LSU | Winner | forecast-only preseason stack | Nov 14, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas vs. LSU | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas vs. LSU | Total | team_h84_s8_m2 | Nov 14, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Stanford vs. Virginia Tech | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 15:30:00 PT | — | archived pregame-input replay |
| Stanford vs. Virginia Tech | Winner | forecast-only preseason stack | Nov 14, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Stanford vs. Virginia Tech | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Stanford vs. Virginia Tech | Total | team_h84_s8_m2 | Nov 14, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Purdue vs. Iowa | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 15:30:00 PT | — | archived pregame-input replay |
| Purdue vs. Iowa | Winner | forecast-only preseason stack | Nov 14, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Purdue vs. Iowa | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Purdue vs. Iowa | Total | team_h84_s8_m2 | Nov 14, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| UNLV vs. New Mexico | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 15:30:00 PT | — | archived pregame-input replay |
| UNLV vs. New Mexico | Winner | forecast-only preseason stack | Nov 14, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UNLV vs. New Mexico | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UNLV vs. New Mexico | Total | team_h84_s8_m2 | Nov 14, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Carolina vs. Arkansas | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 15:45:00 PT | — | archived pregame-input replay |
| South Carolina vs. Arkansas | Winner | forecast-only preseason stack | Nov 14, 16:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Carolina vs. Arkansas | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 16:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Carolina vs. Arkansas | Total | team_h84_s8_m2 | Nov 14, 16:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Texas vs. UTSA | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 17:00:00 PT | — | archived pregame-input replay |
| North Texas vs. UTSA | Winner | forecast-only preseason stack | Nov 14, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Texas vs. UTSA | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Texas vs. UTSA | Total | team_h84_s8_m2 | Nov 14, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas Tech vs. Oklahoma State | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 17:30:00 PT | — | archived pregame-input replay |
| Texas Tech vs. Oklahoma State | Winner | forecast-only preseason stack | Nov 14, 18:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas Tech vs. Oklahoma State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 18:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas Tech vs. Oklahoma State | Total | team_h84_s8_m2 | Nov 14, 18:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Utah State vs. San Diego State | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 17:30:00 PT | — | archived pregame-input replay |
| Utah State vs. San Diego State | Winner | forecast-only preseason stack | Nov 14, 18:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Utah State vs. San Diego State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 18:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Utah State vs. San Diego State | Total | team_h84_s8_m2 | Nov 14, 18:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Wyoming vs. UTEP | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 18:00:00 PT | — | archived pregame-input replay |
| Wyoming vs. UTEP | Winner | forecast-only preseason stack | Nov 14, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wyoming vs. UTEP | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wyoming vs. UTEP | Total | team_h84_s8_m2 | Nov 14, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Utah vs. Arizona | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 18:30:00 PT | — | archived pregame-input replay |
| Utah vs. Arizona | Winner | forecast-only preseason stack | Nov 14, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Utah vs. Arizona | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Utah vs. Arizona | Total | team_h84_s8_m2 | Nov 14, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Colorado State vs. Washington State | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 18:30:00 PT | — | archived pregame-input replay |
| Colorado State vs. Washington State | Winner | forecast-only preseason stack | Nov 14, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Colorado State vs. Washington State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Colorado State vs. Washington State | Total | team_h84_s8_m2 | Nov 14, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| North Dakota State vs. Hawai&#x27;i | Score forecast | V148 football ridge, local score distribution | Input Nov 14, 19:00:00 PT | — | archived pregame-input replay |
| North Dakota State vs. Hawai&#x27;i | Winner | forecast-only preseason stack | Nov 14, 19:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Dakota State vs. Hawai&#x27;i | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 14, 19:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Dakota State vs. Hawai&#x27;i | Total | team_h84_s8_m2 | Nov 14, 19:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ole Miss vs. Oklahoma | Score forecast | V148 football ridge, local score distribution | Input Nov 13, 20:00:00 PT | — | archived pregame-input replay |
| Ole Miss vs. Oklahoma | Winner | forecast-only preseason stack | Nov 15, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ole Miss vs. Oklahoma | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 15, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ole Miss vs. Oklahoma | Total | team_h84_s8_m2 | Nov 15, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |

| Western Michigan vs. Akron | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 10, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Kent State vs. Bowling Green | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 10, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Ohio vs. Miami (OH) | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 10, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Buffalo vs. Ball State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 11, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Sacramento State vs. Central Michigan | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 11, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Massachusetts vs. Toledo | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 11, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Memphis vs. South Florida | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 12, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Louisiana vs. UL Monroe | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 12, 17:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Florida State vs. Pittsburgh | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 13, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Illinois vs. UCLA | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 13, 17:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Houston vs. Colorado | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 13, 18:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Cincinnati vs. Iowa State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Duke vs. Miami | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Syracuse vs. NC State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Wake Forest vs. SMU | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Wisconsin vs. Maryland | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Northwestern vs. Ohio State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| James Madison vs. UConn | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Georgia Tech vs. Clemson | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 08:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Nebraska vs. Rutgers | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 08:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Alabama vs. Vanderbilt | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 08:45:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| East Carolina vs. Charlotte | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 09:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UAB vs. Temple | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 09:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Arkansas State vs. Coastal Carolina | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 09:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Kansas State vs. TCU | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 10:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Kennesaw State vs. Sam Houston | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 10:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Tennessee vs. Texas A&amp;M | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 11:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| New Mexico State vs. Missouri State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 11:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Florida International vs. Delaware | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 11:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Kansas vs. West Virginia | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Missouri vs. Georgia | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Boston College vs. Notre Dame | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| California vs. Virginia | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| USC vs. Indiana | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Michigan vs. Oregon | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Nevada vs. Northern Illinois | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Georgia Southern vs. Georgia State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Jacksonville State vs. Western Kentucky | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Middle Tennessee vs. Liberty | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Fresno State vs. Texas State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 12:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Auburn vs. Mississippi State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 12:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Tulane vs. Rice | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 12:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Southern Miss vs. Louisiana Tech | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 13:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Arizona State vs. UCF | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 13:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Washington vs. Michigan State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 13:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Oregon State vs. Boise State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 14:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| App State vs. Marshall | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 14:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Florida vs. Kentucky | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 14:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Baylor vs. BYU | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Louisville vs. North Carolina | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Minnesota vs. Penn State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| San José State vs. Air Force | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Troy vs. South Alabama | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Florida Atlantic vs. Tulsa | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 15:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Texas vs. LSU | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Stanford vs. Virginia Tech | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Purdue vs. Iowa | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UNLV vs. New Mexico | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| South Carolina vs. Arkansas | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 15:45:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| North Texas vs. UTSA | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 17:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Texas Tech vs. Oklahoma State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 17:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Utah State vs. San Diego State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 17:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Wyoming vs. UTEP | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 18:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Utah vs. Arizona | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 18:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Colorado State vs. Washington State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 18:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| North Dakota State vs. Hawai&#x27;i | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 14, 19:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Ole Miss vs. Oklahoma | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 13, 20:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |

</details>

Selected model and Kalshi each choose a side on the same contract. The projected scores use the score source shown in the clock table. A missing pair remains in the fixture count.

[All weeks](README.md) · [Previous week](week-10.md) · [Next week](week-12.md)

</details>
