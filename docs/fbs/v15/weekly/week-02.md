# Week 2 · Regular season

[Open the live cutoff dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Top five with features and decision rules](horizon-top-five.csv) · [Every contract, issue and coverage gap](horizon-fixtures.csv)

| Forecast cutoff | Market | Season-selected policy | Correct / graded | Accuracy | Matched Kalshi | Missing finals | More correct for 70% |
|---|---|---|---:|---:|---:|---:|---:|
| T−5 days | Winner | interactions ExtraTrees from 2020 · 25% football blend | 41/48 | 85.42% | 42/48 | 38 | 0 |
| T−5 days | Spread | book and form ridge from 2020 · 51.5% confidence gate | 8/22 | 36.36% | 8/22 | 64 | 8 |
| T−5 days | Total | book and form ridge from 2020 · score means | 30/48 | 62.50% | 26/48 | 38 | 4 |
| T−1 day | Winner | Joint score law with current and earlier prices | 45/51 | 88.24% | 45/51 | 35 | 0 |
| T−1 day | Spread | Earlier-week native-price gradient boosting · 50% residual correction | 9/22 | 40.91% | 9/22 | 64 | 7 |
| T−1 day | Total | book and form ExtraTrees from 2020 · reverse local curve | 22/51 | 43.14% | 27/51 | 35 | 14 |
| T−1 hour | Winner | football ExtraTrees from 2020 · 55% confidence gate | 45/52 | 86.54% | 46/52 | 34 | 0 |
| T−1 hour | Spread | interactions ExtraTrees from 2020 · global settlement probability | 12/22 | 54.55% | 9/22 | 64 | 4 |
| T−1 hour | Total | book and form ridge from 2020 · 51.5% confidence gate | 34/52 | 65.38% | 30/52 | 34 | 3 |
| Just before T−15 | Winner | forecast-only preseason stack | 69/81 | 85.19% | 71/81 | 5 | 0 |
| Just before T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 50/86 | 58.14% | 46/86 | 0 | 11 |
| Just before T−15 | Total | team_h84_s8_m2 | 39/86 | 45.35% | 42/86 | 0 | 22 |
| Exact T−15 | Winner | forecast-only preseason stack | 53/64 | 82.81% | 55/64 | 22 | 0 |
| Exact T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 35/65 | 53.85% | 33/65 | 21 | 11 |
| Exact T−15 | Total | earlier_season/pooled_opponents/ridge_2016 | 23/45 | 51.11% | 18/45 | 41 | 9 |

Season-selected rules stay fixed across weeks. The top-five file also ranks the policies on each week’s own contracts. Each total uses graded 2026 games and a matched Kalshi reference. Historical model choices are retrospective.

<details><summary>Earlier T−15 release and fixture evidence</summary>

[All weeks](README.md) · [Previous week](week-01.md) · [Next week](week-03.md)

2026-09-10 through 2026-09-12 Pacific · 86 fixtures · 86 finals · NCAA schedule.

| Market, same saved model | Latest at or before T−15 | Matched Kalshi | Exact T−15 | Matched Kalshi |
|---|---:|---:|---:|---:|
| Winner · Preseason winner stack | 72/84 | 74/84 | 53/64 | 55/64 |
| Spread · Confidence-gated joint margin | 56/86 | 46/86 | 39/65 | 33/65 |
| Total · Team scoring residual | 39/86 | 42/86 | 21/45 | 18/45 |


## Registered top five

<details><summary>Latest at or before T−15</summary>

| Market | Rank | Model and policy | Correct / graded | Accuracy | Matched Kalshi |
|---|---:|---|---:|---:|---:|
| Winner | 1 | Confidence-gated team points adjustment · <code>conf_0650_curve__v160_points8</code> | 76/84 | 90.5% | 74/84 |
| Winner | 1 | Confidence-gated team points adjustment · <code>conf_0650_curve__v160_points8_opponent</code> | 76/84 | 90.5% | 74/84 |
| Winner | 1 | Confidence-gated team points adjustment · <code>conf_0700_curve__v160_points8</code> | 76/84 | 90.5% | 74/84 |
| Winner | 1 | Confidence-gated team points adjustment · <code>conf_0700_curve__v160_points8_opponent</code> | 76/84 | 90.5% | 74/84 |
| Winner | 5 | Football ridge model · <code>earlier_season_ridge_market_classifier</code> | 75/84 | 89.3% | 74/84 |
| Spread | 1 | Confidence-gated joint margin · <code>conf_0525_kalshi__joint_margin_a57b871ec2a9</code> | 56/86 | 65.1% | 46/86 |
| Spread | 2 | Joint margin model · <code>joint_margin_99c2a395ee6c</code> | 55/86 | 64.0% | 46/86 |
| Spread | 2 | Joint margin model · <code>joint_margin_ac0a39dfd551</code> | 55/86 | 64.0% | 46/86 |
| Spread | 2 | Confidence-gated joint margin model · <code>conf_0505_curve__joint_margin_7efd6068396f</code> | 55/86 | 64.0% | 46/86 |
| Spread | 2 | Confidence-gated joint margin model · <code>conf_0515_curve__joint_margin_7efd6068396f</code> | 55/86 | 64.0% | 46/86 |
| Total | 1 | Football tree ensemble · <code>trees2020_global</code> | 53/86 | 61.6% | 42/86 |
| Total | 1 | Football tree ensemble · <code>trees2020_global</code> | 53/86 | 61.6% | 42/86 |
| Total | 1 | Confidence-gated football tree ensemble · <code>conf_0515_curve__trees2020_global</code> | 53/86 | 61.6% | 42/86 |
| Total | 1 | Confidence-gated football tree ensemble · <code>conf_0515_curve__trees2020_local160</code> | 53/86 | 61.6% | 42/86 |
| Total | 1 | Confidence-gated football tree ensemble · <code>conf_0515_kalshi__trees2020_global</code> | 53/86 | 61.6% | 42/86 |

</details>

<details><summary>Verified exact T−15</summary>

| Market | Rank | Model and policy | Correct / graded | Accuracy | Matched Kalshi |
|---|---:|---|---:|---:|---:|
| Winner | 1 | Confidence-gated team points adjustment · <code>conf_0650_curve__v160_points8</code> | 57/64 | 89.1% | 55/64 |
| Winner | 1 | Confidence-gated team points adjustment · <code>conf_0650_curve__v160_points8_opponent</code> | 57/64 | 89.1% | 55/64 |
| Winner | 1 | Confidence-gated team points adjustment · <code>conf_0700_curve__v160_points8</code> | 57/64 | 89.1% | 55/64 |
| Winner | 1 | Confidence-gated team points adjustment · <code>conf_0700_curve__v160_points8_opponent</code> | 57/64 | 89.1% | 55/64 |
| Winner | 5 | Football ridge model · <code>earlier_season_ridge_market_classifier</code> | 56/64 | 87.5% | 55/64 |
| Spread | 1 | Confidence-gated joint margin model · <code>conf_0515_curve__joint_margin_7efd6068396f</code> | 43/65 | 66.2% | 33/65 |
| Spread | 1 | Confidence-gated joint margin model · <code>conf_0515_kalshi__joint_margin_7efd6068396f</code> | 43/65 | 66.2% | 33/65 |
| Spread | 1 | Confidence-gated joint margin model · <code>conf_0525_frozen_stack__joint_margin_7efd6068396f</code> | 43/65 | 66.2% | 33/65 |
| Spread | 4 | Confidence-gated joint margin model · <code>conf_0505_curve__joint_margin_7efd6068396f</code> | 42/65 | 64.6% | 33/65 |
| Spread | 4 | Confidence-gated joint margin model · <code>conf_0515_frozen_stack__joint_margin_7efd6068396f</code> | 42/65 | 64.6% | 33/65 |
| Total | 1 | Confidence-gated football tree ensemble · <code>conf_0515_curve__trees2020_local160</code> | 32/45 | 71.1% | 18/45 |
| Total | 2 | Football tree ensemble · <code>trees2020_local160</code> | 31/45 | 68.9% | 18/45 |
| Total | 2 | Football tree ensemble · <code>trees2020_local160</code> | 31/45 | 68.9% | 18/45 |
| Total | 2 | Confidence-gated football tree ensemble · <code>conf_0515_frozen_stack__trees2020_local160</code> | 31/45 | 68.9% | 18/45 |
| Total | 2 | Confidence-gated football tree ensemble · <code>conf_0515_kalshi__trees2020_local160</code> | 31/45 | 68.9% | 18/45 |

</details>

Each entry represents a distinct full-season set of signed calls. The dashboard gives input features, policy rules, registration aliases and the number tied at fifth. Scores use held 2026 outcomes. [Live FBS dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Whole-season top five](top-five.csv)

## All games

| Game and kickoff | Final score or status | Reviewed spread-model points and earlier forecast | Winner pick | Signed spread pick | Total pick |
|---|---|---|---|---|---|
| Florida A&amp;M vs. Miami · Sep 10, 17:00:00 PT | 7–77 (away–home) | Florida A&amp;M 3.5 · Miami 62.5 · <details><summary>Earlier score forecast</summary>Florida A&amp;M 4.1 · Miami 50.8 · Miami 99.7% · Earlier score model · V148 football ridge, local score distribution</details> | Miami · correct | Florida A&amp;M +60.5 · wrong | Over 66.5 · correct |
| Villanova vs. Louisville · Sep 11, 16:00:00 PT | 13–59 (away–home) | Villanova 9.7 · Louisville 50.9 · <details><summary>Earlier score forecast</summary>Villanova 8.7 · Louisville 46.2 · Louisville 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Louisville · correct | Louisville -38.5 · correct | Over 56.5 · correct |
| Norfolk State vs. Virginia · Sep 11, 16:00:00 PT | 3–59 (away–home) | Norfolk State 6.9 · Virginia 55.8 · <details><summary>Earlier score forecast</summary>Norfolk State 7.1 · Virginia 48.2 · Virginia 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Pair unavailable | Virginia -45.5 · correct | Under 55.5 · wrong |
| Richmond vs. NC State · Sep 11, 16:00:00 PT | 0–73 (away–home) | Richmond 9.0 · NC State 44.8 · <details><summary>Earlier score forecast</summary>Richmond 12.6 · NC State 43.1 · NC State 98.4% · Earlier score model · V148 football ridge, local score distribution</details> | NC State · correct | NC State -33.5 · correct | Under 50.5 · wrong |
| Rutgers vs. Boston College · Sep 11, 16:30:00 PT | 21–28 (away–home) | Rutgers 24.7 · Boston College 28.7 · <details><summary>Earlier score forecast</summary>Rutgers 23.8 · Boston College 29.9 · Boston College 59.0% · Earlier score model · V148 football ridge, local score distribution</details> | Boston College · correct | Boston College -2.5 · correct | Over 53.5 · wrong |
| Missouri vs. Kansas · Sep 11, 17:00:00 PT | 38–21 (away–home) | Missouri 27.3 · Kansas 23.9 · <details><summary>Earlier score forecast</summary>Missouri 23.3 · Kansas 26.6 · Kansas 62.1% · Earlier score model · V148 football ridge, local score distribution</details> | Missouri · correct | Kansas +4.5 · wrong | Over 51.5 · correct |
| Oklahoma vs. Michigan · Sep 12, 09:00:00 PT | 10–17 (away–home) | Oklahoma 24.7 · Michigan 18.9 · <details><summary>Earlier score forecast</summary>Oklahoma 18.4 · Michigan 27.1 · Michigan 73.0% · Earlier score model · V148 football ridge, local score distribution</details> | Oklahoma · wrong | Oklahoma -4.5 · wrong | Under 43.5 · correct |
| Arizona State vs. Texas A&amp;M · Sep 12, 09:00:00 PT | 20–48 (away–home) | Arizona State 18.2 · Texas A&amp;M 32.0 · <details><summary>Earlier score forecast</summary>Arizona State 17.3 · Texas A&amp;M 33.2 · Texas A&amp;M 82.6% · Earlier score model · V148 football ridge, local score distribution</details> | Texas A&amp;M · correct | Arizona State +14.5 · wrong | Under 51.5 · wrong |
| Washington State vs. Kansas State · Sep 12, 09:00:00 PT | 7–34 (away–home) | Washington State 15.4 · Kansas State 31.8 · <details><summary>Earlier score forecast</summary>Washington State 20.1 · Kansas State 31.0 · Kansas State 73.6% · Earlier score model · V148 football ridge, local score distribution</details> | Kansas State · correct | Washington State +17.5 · wrong | Under 49.5 · correct |
| Oregon vs. Oklahoma State · Sep 12, 09:00:00 PT | 31–39 (away–home) | Oregon 38.5 · Oklahoma State 15.6 · <details><summary>Earlier score forecast</summary>Oregon 33.7 · Oklahoma State 15.5 · Oregon 86.3% · Earlier score model · V148 football ridge, local score distribution</details> | Oregon · wrong | Oklahoma State +23.5 · correct | Under 55.5 · wrong |
| East Tennessee State vs. North Carolina · Sep 12, 09:00:00 PT | 3–35 (away–home) | East Tennessee State 10.5 · North Carolina 49.3 · <details><summary>Earlier score forecast</summary>East Tennessee State 10.9 · North Carolina 42.2 · North Carolina 98.4% · Earlier score model · V148 football ridge, local score distribution</details> | North Carolina · correct | North Carolina -35.5 · wrong | Under 54.5 · correct |
| Old Dominion vs. Virginia Tech · Sep 12, 09:00:00 PT | 21–44 (away–home) | Old Dominion 14.4 · Virginia Tech 32.9 · <details><summary>Earlier score forecast</summary>Old Dominion 23.4 · Virginia Tech 25.3 · Virginia Tech 57.5% · Earlier score model · V148 football ridge, local score distribution</details> | Virginia Tech · correct | Virginia Tech -17.5 · correct | Under 49.5 · wrong |
| Wake Forest vs. Purdue · Sep 12, 09:00:00 PT | 38–36 (away–home) | Wake Forest 26.8 · Purdue 22.4 · <details><summary>Earlier score forecast</summary>Wake Forest 25.6 · Purdue 24.5 · Wake Forest 55.0% · Earlier score model · V148 football ridge, local score distribution</details> | Wake Forest · correct | Wake Forest -2.5 · wrong | Over 51.5 · correct |
| Howard vs. Indiana · Sep 12, 09:00:00 PT | 0–55 (away–home) | Howard 5.5 · Indiana 60.6 · <details><summary>Earlier score forecast</summary>Howard 1.2 · Indiana 57.8 · Indiana 99.7% · Earlier score model · V148 football ridge, local score distribution</details> | Indiana · correct | Howard +57.5 · correct | Over 66.5 · wrong |
| Penn State vs. Temple · Sep 12, 09:00:00 PT | 27–9 (away–home) | Penn State 37.8 · Temple 13.5 · <details><summary>Earlier score forecast</summary>Penn State 30.7 · Temple 20.1 · Penn State 76.4% · Earlier score model · V148 football ridge, local score distribution</details> | Penn State · correct | Temple +24.5 · correct | Over 50.5 · wrong |
| South Florida vs. Army · Sep 12, 09:00:00 PT | 28–24 (away–home) | South Florida 21.1 · Army 24.4 · <details><summary>Earlier score forecast</summary>South Florida 23.6 · Army 28.2 · Army 59.9% · Earlier score model · V148 football ridge, local score distribution</details> | Army · wrong | South Florida +3.5 · correct | Over 44.5 · correct |
| App State vs. East Carolina · Sep 12, 09:00:00 PT | 27–24 (away–home) | App State 24.4 · East Carolina 30.6 · <details><summary>Earlier score forecast</summary>App State 16.8 · East Carolina 36.9 · East Carolina 91.3% · Earlier score model · V148 football ridge, local score distribution</details> | East Carolina · wrong | App State +6.5 · correct | Over 55.5 · wrong |
| Wofford vs. Kent State · Sep 12, 09:00:00 PT | 15–36 (away–home) | Wofford 18.1 · Kent State 29.3 · <details><summary>Earlier score forecast</summary>Wofford 18.5 · Kent State 38.0 · Kent State 91.9% · Earlier score model · V148 football ridge, local score distribution</details> | Kent State · correct | Kent State -10.5 · correct | Over 29.5 · correct |
| Wagner vs. James Madison · Sep 12, 09:00:00 PT | 3–87 (away–home) | Wagner 7.0 · James Madison 52.8 · <details><summary>Earlier score forecast</summary>Wagner 2.9 · James Madison 55.1 · James Madison 99.7% · Earlier score model · V148 football ridge, local score distribution</details> | James Madison · correct | James Madison -45.5 · correct | Under 55.5 · wrong |
| Gardner-Webb vs. Liberty · Sep 12, 09:00:00 PT | 23–24 (away–home) | Gardner-Webb 13.6 · Liberty 43.9 · <details><summary>Earlier score forecast</summary>Gardner-Webb 15.9 · Liberty 40.2 · Liberty 95.3% · Earlier score model · V148 football ridge, local score distribution</details> | Liberty · correct | Gardner-Webb +30.5 · correct | Over 46.5 · correct |
| Western Kentucky vs. Georgia · Sep 12, 09:45:00 PT | 20–70 (away–home) | Western Kentucky 7.2 · Georgia 48.5 · <details><summary>Earlier score forecast</summary>Western Kentucky 14.8 · Georgia 36.5 · Georgia 93.5% · Earlier score model · V148 football ridge, local score distribution</details> | Georgia · correct | Georgia -39.5 · correct | Over 55.5 · correct |
| UT Martin vs. West Virginia · Sep 12, 10:00:00 PT | 7–52 (away–home) | UT Martin 8.3 · West Virginia 51.5 · <details><summary>Earlier score forecast</summary>UT Martin 11.8 · West Virginia 42.2 · West Virginia 98.4% · Earlier score model · V148 football ridge, local score distribution</details> | West Virginia · correct | West Virginia -35.5 · correct | Under 59.5 · correct |
| Colgate vs. Central Michigan · Sep 12, 10:00:00 PT | 10–13 (away–home) | Colgate 15.0 · Central Michigan 35.0 · <details><summary>Earlier score forecast</summary>Colgate 14.4 · Central Michigan 40.4 · Central Michigan 96.9% · Earlier score model · V148 football ridge, local score distribution</details> | Central Michigan · correct | Colgate +23.5 · correct | Under 57.5 · correct |
| Holy Cross vs. Miami (OH) · Sep 12, 10:00:00 PT | 7–45 (away–home) | Holy Cross 8.6 · Miami (OH) 40.8 · <details><summary>Earlier score forecast</summary>Holy Cross 13.1 · Miami (OH) 37.0 · Miami (OH) 95.0% · Earlier score model · V148 football ridge, local score distribution</details> | Miami (OH) · correct | Miami (OH) -30.5 · correct | Under 49.5 · wrong |
| Stony Brook vs. Ball State · Sep 12, 11:00:00 PT | 17–41 (away–home) | Stony Brook 19.3 · Ball State 34.2 · <details><summary>Earlier score forecast</summary>Stony Brook 13.8 · Ball State 39.2 · Ball State 95.7% · Earlier score model · V148 football ridge, local score distribution</details> | Ball State · correct | Stony Brook +14.5 · wrong | Under 57.5 · wrong |
| Alabama vs. Kentucky · Sep 12, 12:30:00 PT | 45–17 (away–home) | Alabama 27.3 · Kentucky 18.7 · <details><summary>Earlier score forecast</summary>Alabama 25.4 · Kentucky 20.5 · Alabama 57.1% · Earlier score model · V148 football ridge, local score distribution</details> | Alabama · correct | Kentucky +9.5 · wrong | Over 47.5 · correct |
| Mississippi State vs. Minnesota · Sep 12, 12:30:00 PT | 38–13 (away–home) | Mississippi State 27.6 · Minnesota 26.3 · <details><summary>Earlier score forecast</summary>Mississippi State 20.5 · Minnesota 30.4 · Minnesota 71.4% · Earlier score model · V148 football ridge, local score distribution</details> | Minnesota · wrong | Mississippi State +1.5 · correct | Over 54.5 · wrong |
| Weber State vs. Colorado · Sep 12, 12:30:00 PT | 21–52 (away–home) | Weber State 9.8 · Colorado 50.2 · <details><summary>Earlier score forecast</summary>Weber State 12.7 · Colorado 40.7 · Colorado 98.4% · Earlier score model · V148 football ridge, local score distribution</details> | Colorado · correct | Colorado -38.5 · wrong | Under 56.5 · wrong |
| UCF vs. Pittsburgh · Sep 12, 12:30:00 PT | 7–12 (away–home) | UCF 23.4 · Pittsburgh 30.6 · <details><summary>Earlier score forecast</summary>UCF 19.8 · Pittsburgh 32.5 · Pittsburgh 78.9% · Earlier score model · V148 football ridge, local score distribution</details> | Pittsburgh · correct | UCF +7.5 · correct | Under 55.5 · correct |
| Arizona vs. BYU · Sep 12, 12:30:00 PT | 17–28 (away–home) | Arizona 20.3 · BYU 26.5 · <details><summary>Earlier score forecast</summary>Arizona 19.1 · BYU 31.4 · BYU 76.7% · Earlier score model · V148 football ridge, local score distribution</details> | BYU · correct | BYU -6.5 · correct | Under 49.5 · correct |
| California vs. Syracuse · Sep 12, 12:30:00 PT | 21–18 (away–home) | California 25.8 · Syracuse 28.7 · <details><summary>Earlier score forecast</summary>California 23.7 · Syracuse 27.5 · Syracuse 58.7% · Earlier score model · V148 football ridge, local score distribution</details> | Syracuse · wrong | California +3.5 · correct | Over 56.5 · wrong |
| Duke vs. Illinois · Sep 12, 12:30:00 PT | 31–27 (away–home) | Duke 22.2 · Illinois 28.5 · <details><summary>Earlier score forecast</summary>Duke 23.1 · Illinois 31.2 · Illinois 66.5% · Earlier score model · V148 football ridge, local score distribution</details> | Illinois · wrong | Duke +6.5 · correct | Over 51.5 · correct |
| Eastern Michigan vs. Michigan State · Sep 12, 12:30:00 PT | 7–35 (away–home) | Eastern Michigan 16.8 · Michigan State 34.5 · <details><summary>Earlier score forecast</summary>Eastern Michigan 21.7 · Michigan State 29.2 · Michigan State 68.3% · Earlier score model · V148 football ridge, local score distribution</details> | Michigan State · correct | Michigan State -16.5 · correct | Under 50.5 · correct |
| Maryland vs. UConn · Sep 12, 12:30:00 PT | 38–14 (away–home) | Maryland 32.3 · UConn 20.7 · <details><summary>Earlier score forecast</summary>Maryland 21.5 · UConn 33.0 · UConn 76.1% · Earlier score model · V148 football ridge, local score distribution</details> | Maryland · correct | Maryland -9.5 · correct | Over 53.5 · wrong |
| Utah State vs. Washington · Sep 12, 12:30:00 PT | 14–16 (away–home) | Utah State 12.7 · Washington 40.7 · <details><summary>Earlier score forecast</summary>Utah State 17.6 · Washington 38.9 · Washington 92.9% · Earlier score model · V148 football ridge, local score distribution</details> | Washington · correct | Washington -27.5 · wrong | Under 55.5 · correct |
| Rice vs. Notre Dame · Sep 12, 12:30:00 PT | 0–52 (away–home) | Rice 4.7 · Notre Dame 49.8 · <details><summary>Earlier score forecast</summary>Rice 8.2 · Notre Dame 45.3 · Notre Dame 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Notre Dame · correct | Notre Dame -44.5 · correct | Over 54.5 · wrong |
| UTSA vs. Texas State · Sep 12, 12:30:00 PT | 31–26 (away–home) | UTSA 30.1 · Texas State 32.2 · <details><summary>Earlier score forecast</summary>UTSA 26.5 · Texas State 35.2 · Texas State 62.7% · Earlier score model · V148 football ridge, local score distribution</details> | Texas State · wrong | UTSA +2.5 · correct | Over 64.5 · wrong |
| UL Monroe vs. UAB · Sep 12, 12:30:00 PT | 20–26 (away–home) | UL Monroe 22.1 · UAB 32.0 · <details><summary>Earlier score forecast</summary>UL Monroe 20.7 · UAB 33.2 · UAB 80.4% · Earlier score model · V148 football ridge, local score distribution</details> | UAB · correct | UAB -9.5 · wrong | Over 53.5 · wrong |
| Robert Morris vs. Akron · Sep 12, 12:30:00 PT | 10–45 (away–home) | Robert Morris 9.9 · Akron 38.9 · <details><summary>Earlier score forecast</summary>Robert Morris 13.7 · Akron 40.3 · Akron 97.5% · Earlier score model · V148 football ridge, local score distribution</details> | Akron · correct | Akron -24.5 · correct | Over 46.5 · correct |
| Central Connecticut vs. Toledo · Sep 12, 12:30:00 PT | 10–63 (away–home) | Central Connecticut 9.1 · Toledo 47.9 · <details><summary>Earlier score forecast</summary>Central Connecticut 6.7 · Toledo 48.8 · Toledo 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Toledo · correct | Toledo -35.5 · correct | Over 51.5 · correct |
| Sacred Heart vs. Massachusetts · Sep 12, 12:30:00 PT | 10–37 (away–home) | Sacred Heart 15.1 · Massachusetts 40.5 · <details><summary>Earlier score forecast</summary>Sacred Heart 23.1 · Massachusetts 29.6 · Massachusetts 60.9% · Earlier score model · V148 football ridge, local score distribution</details> | Massachusetts · correct | Massachusetts -23.5 · correct | Over 52.5 · wrong |
| UNLV vs. North Texas · Sep 12, 12:45:00 PT | 6–44 (away–home) | UNLV 29.8 · North Texas 27.9 · <details><summary>Earlier score forecast</summary>UNLV 26.8 · North Texas 37.3 · North Texas 73.6% · Earlier score model · V148 football ridge, local score distribution</details> | UNLV · wrong | North Texas +2.5 · correct | Under 58.5 · correct |
| UC Davis vs. SMU · Sep 12, 13:00:00 PT | 10–56 (away–home) | UC Davis 13.6 · SMU 47.6 · <details><summary>Earlier score forecast</summary>UC Davis 7.2 · SMU 50.1 · SMU 99.4% · Earlier score model · V148 football ridge, local score distribution</details> | SMU · correct | UC Davis +33.5 · wrong | Under 59.5 · wrong |
| Northern Colorado vs. Wyoming · Sep 12, 13:00:00 PT | 13–21 (away–home) | Northern Colorado 10.0 · Wyoming 36.0 · <details><summary>Earlier score forecast</summary>Northern Colorado 12.8 · Wyoming 34.2 · Wyoming 93.5% · Earlier score model · V148 football ridge, local score distribution</details> | Wyoming · correct | Wyoming -23.5 · wrong | Over 44.5 · wrong |
| Mercyhurst vs. New Mexico · Sep 12, 13:00:00 PT | 7–70 (away–home) | Mercyhurst 6.5 · New Mexico 51.5 · <details><summary>Earlier score forecast</summary>Mercyhurst 16.2 · New Mexico 37.8 · New Mexico 91.9% · Earlier score model · V148 football ridge, local score distribution</details> | New Mexico · correct | Mercyhurst +48.5 · wrong | Over 53.5 · correct |
| Alabama State vs. Troy · Sep 12, 13:00:00 PT | 17–34 (away–home) | Alabama State 14.0 · Troy 39.6 · <details><summary>Earlier score forecast</summary>Alabama State 16.4 · Troy 36.1 · Troy 92.2% · Earlier score model · V148 football ridge, local score distribution</details> | Troy · correct | Troy -23.5 · wrong | Under 59.5 · correct |
| Delaware vs. Vanderbilt · Sep 12, 13:15:00 PT | 26–35 (away–home) | Delaware 15.9 · Vanderbilt 37.0 · <details><summary>Earlier score forecast</summary>Delaware 16.2 · Vanderbilt 43.9 · Vanderbilt 97.5% · Earlier score model · V148 football ridge, local score distribution</details> | Vanderbilt · correct | Vanderbilt -20.5 · wrong | Under 54.5 · wrong |
| Campbell vs. Florida · Sep 12, 14:30:00 PT | 3–52 (away–home) | Campbell 7.5 · Florida 57.6 · <details><summary>Earlier score forecast</summary>Campbell 6.9 · Florida 46.7 · Florida 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Florida · correct | Campbell +51.5 · correct | Over 66.5 · wrong |
| Memphis vs. Boise State · Sep 12, 15:00:00 PT | 20–38 (away–home) | Memphis 22.3 · Boise State 32.9 · <details><summary>Earlier score forecast</summary>Memphis 24.7 · Boise State 27.9 · Boise State 55.6% · Earlier score model · V148 football ridge, local score distribution</details> | Boise State · correct | Boise State -9.5 · correct | Over 54.5 · correct |
| Buffalo vs. Florida International · Sep 12, 15:00:00 PT | 20–33 (away–home) | Buffalo 17.9 · Florida International 29.0 · <details><summary>Earlier score forecast</summary>Buffalo 22.4 · Florida International 31.5 · Florida International 68.9% · Earlier score model · V148 football ridge, local score distribution</details> | Florida International · correct | Florida International -10.5 · correct | Under 47.5 · wrong |
| Jacksonville State vs. Ohio · Sep 12, 15:00:00 PT | 27–29 (away–home) | Jacksonville State 25.1 · Ohio 27.3 · <details><summary>Earlier score forecast</summary>Jacksonville State 20.1 · Ohio 29.6 · Ohio 71.4% · Earlier score model · V148 football ridge, local score distribution</details> | Ohio · correct | Ohio -1.5 · correct | Over 50.5 · correct |
| Monmouth vs. Western Michigan · Sep 12, 15:30:00 PT | 14–49 (away–home) | Monmouth 12.7 · Western Michigan 42.7 · <details><summary>Earlier score forecast</summary>Monmouth 16.1 · Western Michigan 37.8 · Western Michigan 92.2% · Earlier score model · V148 football ridge, local score distribution</details> | Western Michigan · correct | Monmouth +30.5 · wrong | Under 54.5 · wrong |
| Towson vs. South Carolina · Sep 12, 16:00:00 PT | 9–45 (away–home) | Towson 7.1 · South Carolina 54.4 · <details><summary>Earlier score forecast</summary>Towson 9.5 · South Carolina 42.2 · South Carolina 98.4% · Earlier score model · V148 football ridge, local score distribution</details> | South Carolina · correct | Towson +45.5 · correct | Over 57.5 · wrong |
| Tennessee vs. Georgia Tech · Sep 12, 16:00:00 PT | 45–24 (away–home) | Tennessee 32.7 · Georgia Tech 21.1 · <details><summary>Earlier score forecast</summary>Tennessee 26.8 · Georgia Tech 29.8 · Georgia Tech 51.2% · Earlier score model · V148 football ridge, local score distribution</details> | Tennessee · correct | Tennessee -11.5 · correct | Under 56.5 · wrong |
| Western Carolina vs. Cincinnati · Sep 12, 16:00:00 PT | 10–62 (away–home) | Western Carolina 12.3 · Cincinnati 52.0 · <details><summary>Earlier score forecast</summary>Western Carolina 12.5 · Cincinnati 42.8 · Cincinnati 98.4% · Earlier score model · V148 football ridge, local score distribution</details> | Cincinnati · correct | Cincinnati -35.5 · correct | Under 61.5 · wrong |
| Southern vs. Houston · Sep 12, 16:00:00 PT | 6–77 (away–home) | Southern 5.2 · Houston 59.1 · <details><summary>Earlier score forecast</summary>Southern 11.2 · Houston 44.0 · Houston 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Houston · correct | Houston -51.5 · correct | Over 60.5 · correct |
| Bowling Green vs. Nebraska · Sep 12, 16:00:00 PT | 7–56 (away–home) | Bowling Green 8.8 · Nebraska 41.1 · <details><summary>Earlier score forecast</summary>Bowling Green 17.3 · Nebraska 31.1 · Nebraska 82.6% · Earlier score model · V148 football ridge, local score distribution</details> | Nebraska · correct | Nebraska -30.5 · correct | Under 50.5 · wrong |
| Southern Utah vs. Colorado State · Sep 12, 16:00:00 PT | 24–58 (away–home) | Southern Utah 18.5 · Colorado State 39.3 · <details><summary>Earlier score forecast</summary>Southern Utah 17.4 · Colorado State 34.7 · Colorado State 87.3% · Earlier score model · V148 football ridge, local score distribution</details> | Colorado State · correct | Colorado State -20.5 · correct | Over 58.5 · correct |
| Tulsa vs. Sam Houston · Sep 12, 16:00:00 PT | 23–17 (away–home) | Tulsa 31.7 · Sam Houston 20.4 · <details><summary>Earlier score forecast</summary>Tulsa 22.9 · Sam Houston 30.6 · Sam Houston 64.3% · Earlier score model · V148 football ridge, local score distribution</details> | Tulsa · correct | Sam Houston +11.5 · correct | Under 51.5 · correct |
| Illinois State vs. Northern Illinois · Sep 12, 16:00:00 PT | 28–24 (away–home) | Illinois State 25.3 · Northern Illinois 23.2 · <details><summary>Earlier score forecast</summary>Illinois State 12.8 · Northern Illinois 36.6 · Northern Illinois 94.7% · Earlier score model · V148 football ridge, local score distribution</details> | Illinois State · correct | Illinois State -2.5 · correct | Under 47.5 · wrong |
| South Alabama vs. Tulane · Sep 12, 16:00:00 PT | 24–28 (away–home) | South Alabama 19.2 · Tulane 29.6 · <details><summary>Earlier score forecast</summary>South Alabama 17.9 · Tulane 33.6 · Tulane 84.5% · Earlier score model · V148 football ridge, local score distribution</details> | Tulane · correct | Tulane -9.5 · wrong | Under 51.5 · wrong |
| West Georgia vs. Arkansas State · Sep 12, 16:00:00 PT | 7–52 (away–home) | West Georgia 12.7 · Arkansas State 45.5 · <details><summary>Earlier score forecast</summary>West Georgia 18.4 · Arkansas State 36.0 · Arkansas State 87.9% · Earlier score model · V148 football ridge, local score distribution</details> | Arkansas State · correct | Arkansas State -30.5 · correct | Over 56.5 · correct |
| Georgia State vs. Kennesaw State · Sep 12, 16:00:00 PT | 31–17 (away–home) | Georgia State 23.5 · Kennesaw State 31.6 · <details><summary>Earlier score forecast</summary>Georgia State 19.1 · Kennesaw State 34.3 · Kennesaw State 87.0% · Earlier score model · V148 football ridge, local score distribution</details> | Kennesaw State · wrong | Kennesaw State -7.5 · wrong | Under 57.5 · correct |
| Middle Tennessee vs. Marshall · Sep 12, 16:00:00 PT | 26–28 (away–home) | Middle Tennessee 20.5 · Marshall 34.4 · <details><summary>Earlier score forecast</summary>Middle Tennessee 17.8 · Marshall 36.8 · Marshall 89.8% · Earlier score model · V148 football ridge, local score distribution</details> | Marshall · correct | Marshall -11.5 · wrong | Under 55.5 · correct |
| Lindenwood vs. Missouri State · Sep 12, 16:00:00 PT | 14–48 (away–home) | Lindenwood 18.2 · Missouri State 34.8 · <details><summary>Earlier score forecast</summary>Lindenwood 12.3 · Missouri State 41.8 · Missouri State 98.4% · Earlier score model · V148 football ridge, local score distribution</details> | Missouri State · correct | Missouri State -16.5 · correct | Under 52.5 · wrong |
| San Diego State vs. UCLA · Sep 12, 16:15:00 PT | 10–28 (away–home) | San Diego State 19.2 · UCLA 32.5 · <details><summary>Earlier score forecast</summary>San Diego State 21.4 · UCLA 24.3 · UCLA 66.5% · Earlier score model · V148 football ridge, local score distribution</details> | UCLA · correct | San Diego State +13.5 · wrong | Over 52.5 · wrong |
| Western Illinois vs. Wisconsin · Sep 12, 16:15:00 PT | 9–36 (away–home) | Western Illinois 5.8 · Wisconsin 50.8 · <details><summary>Earlier score forecast</summary>Western Illinois 6.6 · Wisconsin 42.3 · Wisconsin 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Wisconsin · correct | Wisconsin -41.5 · wrong | Over 52.5 · wrong |
| Ohio State vs. Texas · Sep 12, 16:30:00 PT | 23–24 (away–home) | Ohio State 24.1 · Texas 24.5 · <details><summary>Earlier score forecast</summary>Ohio State 24.2 · Texas 22.6 · Ohio State 54.3% · Earlier score model · V148 football ridge, local score distribution</details> | Texas · correct | Ohio State +2.5 · correct | Over 50.5 · wrong |
| Texas Tech vs. Oregon State · Sep 12, 16:30:00 PT | 35–24 (away–home) | Texas Tech 38.7 · Oregon State 13.0 · <details><summary>Earlier score forecast</summary>Texas Tech 30.0 · Oregon State 18.9 · Texas Tech 74.8% · Earlier score model · V148 football ridge, local score distribution</details> | Texas Tech · correct | Texas Tech -24.5 · wrong | Under 52.5 · wrong |
| Georgia Southern vs. Clemson · Sep 12, 16:30:00 PT | 7–22 (away–home) | Georgia Southern 18.0 · Clemson 36.3 · <details><summary>Earlier score forecast</summary>Georgia Southern 16.3 · Clemson 36.7 · Clemson 92.5% · Earlier score model · V148 football ridge, local score distribution</details> | Clemson · correct | Georgia Southern +20.5 · correct | Under 54.5 · correct |
| Navy vs. Florida Atlantic · Sep 12, 16:30:00 PT | 30–38 (away–home) | Navy 30.5 · Florida Atlantic 26.1 · <details><summary>Earlier score forecast</summary>Navy 27.9 · Florida Atlantic 27.0 · Navy 60.9% · Earlier score model · V148 football ridge, local score distribution</details> | Navy · wrong | Florida Atlantic +4.5 · correct | Over 59.5 · correct |
| Louisiana Tech vs. LSU · Sep 12, 16:30:00 PT | 14–45 (away–home) | Louisiana Tech 10.1 · LSU 44.9 · <details><summary>Earlier score forecast</summary>Louisiana Tech 16.0 · LSU 31.6 · LSU 82.9% · Earlier score model · V148 football ridge, local score distribution</details> | LSU · correct | Louisiana Tech +35.5 · correct | Over 55.5 · correct |
| Fordham vs. Coastal Carolina · Sep 12, 16:30:00 PT | 7–45 (away–home) | Fordham 8.9 · Coastal Carolina 46.8 · <details><summary>Earlier score forecast</summary>Fordham 17.3 · Coastal Carolina 40.7 · Coastal Carolina 93.8% · Earlier score model · V148 football ridge, local score distribution</details> | Coastal Carolina · correct | Coastal Carolina -35.5 · correct | Over 53.5 · wrong |
| Iowa State vs. Iowa · Sep 12, 16:36:00 PT | 13–16 (away–home) | Iowa State 14.5 · Iowa 26.4 · <details><summary>Earlier score forecast</summary>Iowa State 19.4 · Iowa 24.9 · Iowa 58.4% · Earlier score model · V160 eight-game football team scores</details> | Iowa · correct | Iowa State +14.5 · correct | Under 42.5 · correct |
| Southern Miss vs. Auburn · Sep 12, 16:45:00 PT | 8–43 (away–home) | Southern Miss 10.8 · Auburn 44.9 · <details><summary>Earlier score forecast</summary>Southern Miss 15.2 · Auburn 35.4 · Auburn 93.2% · Earlier score model · V148 football ridge, local score distribution</details> | Auburn · correct | Auburn -33.5 · correct | Under 56.5 · correct |
| Charlotte vs. Ole Miss · Sep 12, 16:45:00 PT | 9–41 (away–home) | Charlotte 7.0 · Ole Miss 52.6 · <details><summary>Earlier score forecast</summary>Charlotte 8.4 · Ole Miss 46.4 · Ole Miss 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Ole Miss · correct | Ole Miss -45.5 · wrong | Over 59.5 · wrong |
| Prairie View A&amp;M vs. Baylor · Sep 12, 17:00:00 PT | 3–44 (away–home) | Prairie View A&amp;M 10.1 · Baylor 45.6 · <details><summary>Earlier score forecast</summary>Prairie View A&amp;M 12.5 · Baylor 46.7 · Baylor 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Baylor · correct | Baylor -35.5 · correct | Under 55.5 · correct |
| Grambling vs. TCU · Sep 12, 17:00:00 PT | 7–63 (away–home) | Grambling 7.3 · TCU 54.4 · <details><summary>Earlier score forecast</summary>Grambling 9.6 · TCU 47.0 · TCU 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Pair unavailable | Grambling +45.5 · wrong | Under 56.5 · wrong |
| Cal Poly vs. San José State · Sep 12, 18:00:00 PT | 20–30 (away–home) | Cal Poly 19.2 · San José State 43.5 · <details><summary>Earlier score forecast</summary>Cal Poly 16.3 · San José State 43.6 · San José State 96.9% · Earlier score model · V148 football ridge, local score distribution</details> | San José State · correct | Cal Poly +23.5 · correct | Over 58.5 · wrong |
| Texas Southern vs. UTEP · Sep 12, 18:00:00 PT | 10–51 (away–home) | Texas Southern 13.4 · UTEP 42.4 · <details><summary>Earlier score forecast</summary>Texas Southern 14.2 · UTEP 42.5 · UTEP 98.4% · Earlier score model · V148 football ridge, local score distribution</details> | UTEP · correct | UTEP -27.5 · correct | Under 57.5 · wrong |
| North Dakota State vs. Air Force · Sep 12, 19:00:00 PT | 38–32 (away–home) | North Dakota State 25.4 · Air Force 24.1 · <details><summary>Earlier score forecast</summary>North Dakota State 21.4 · Air Force 29.4 · Air Force 71.7% · Earlier score model · V148 football ridge, local score distribution</details> | Air Force · wrong | Air Force +1.5 · wrong | Under 48.5 · wrong |
| Arkansas vs. Utah · Sep 12, 19:15:00 PT | 10–43 (away–home) | Arkansas 20.5 · Utah 32.9 · <details><summary>Earlier score forecast</summary>Arkansas 19.3 · Utah 39.0 · Utah 91.9% · Earlier score model · V148 football ridge, local score distribution</details> | Utah · correct | Arkansas +13.5 · wrong | Over 55.5 · wrong |
| Sacramento State vs. Fresno State · Sep 12, 19:30:00 PT | 3–49 (away–home) | Sacramento State 13.3 · Fresno State 32.4 · <details><summary>Earlier score forecast</summary>Sacramento State 13.2 · Fresno State 36.2 · Fresno State 93.5% · Earlier score model · V148 football ridge, local score distribution</details> | Fresno State · correct | Fresno State -17.5 · correct | Under 43.5 · wrong |
| Montana State vs. Nevada · Sep 12, 19:30:00 PT | 20–7 (away–home) | Montana State 28.1 · Nevada 24.1 · <details><summary>Earlier score forecast</summary>Montana State 18.6 · Nevada 33.2 · Nevada 83.5% · Earlier score model · V148 football ridge, local score distribution</details> | Montana State · correct | Nevada +4.5 · wrong | Under 51.5 · correct |
| Louisiana vs. USC · Sep 12, 20:00:00 PT | 30–49 (away–home) | Louisiana 13.1 · USC 44.8 · <details><summary>Earlier score forecast</summary>Louisiana 19.4 · USC 39.5 · USC 92.9% · Earlier score model · V148 football ridge, local score distribution</details> | USC · correct | USC -30.5 · wrong | Under 58.5 · wrong |
| New Mexico State vs. Hawai&#x27;i · Sep 12, 21:00:00 PT | 19–29 (away–home) | New Mexico State 22.1 · Hawai&#x27;i 31.3 · <details><summary>Earlier score forecast</summary>New Mexico State 21.5 · Hawai&#x27;i 36.6 · Hawai&#x27;i 78.6% · Earlier score model · V160 eight-game football team scores</details> | Hawai&#x27;i · correct | Hawai&#x27;i -7.5 · correct | Over 50.5 · wrong |

<details><summary>Forecast clocks, market quote and issue times, model IDs and exact-pair proof for each game</summary>

| Game | Market | Policy / score source | Quote, PT | Issued, PT | Market evidence |
|---|---|---|---|---|---|
| Florida A&amp;M vs. Miami | Score forecast | V148 football ridge, local score distribution | Input Sep 10, 16:00:00 PT | — | archived pregame-input replay |
| Florida A&amp;M vs. Miami | Winner | forecast-only preseason stack | Sep 10, 16:40:31 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Florida A&amp;M vs. Miami | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 10, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida A&amp;M vs. Miami | Total | team_h84_s8_m2 | Sep 10, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Villanova vs. Louisville | Score forecast | V148 football ridge, local score distribution | Input Sep 11, 15:00:00 PT | — | archived pregame-input replay |
| Villanova vs. Louisville | Winner | forecast-only preseason stack | Sep 11, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Villanova vs. Louisville | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 11, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Villanova vs. Louisville | Total | team_h84_s8_m2 | Sep 11, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Norfolk State vs. Virginia | Score forecast | V148 football ridge, local score distribution | Input Sep 11, 15:00:00 PT | — | archived pregame-input replay |
| Norfolk State vs. Virginia | Winner | — | — | — | Market-wide exact proof open |
| Norfolk State vs. Virginia | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 11, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Norfolk State vs. Virginia | Total | team_h84_s8_m2 | Sep 11, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Richmond vs. NC State | Score forecast | V148 football ridge, local score distribution | Input Sep 11, 15:00:00 PT | — | archived pregame-input replay |
| Richmond vs. NC State | Winner | forecast-only preseason stack | Sep 11, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Richmond vs. NC State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 11, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Richmond vs. NC State | Total | team_h84_s8_m2 | Sep 11, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Rutgers vs. Boston College | Score forecast | V148 football ridge, local score distribution | Input Sep 11, 15:30:00 PT | — | archived pregame-input replay |
| Rutgers vs. Boston College | Winner | forecast-only preseason stack | Sep 11, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Rutgers vs. Boston College | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 11, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Rutgers vs. Boston College | Total | team_h84_s8_m2 | Sep 11, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Missouri vs. Kansas | Score forecast | V148 football ridge, local score distribution | Input Sep 11, 16:00:00 PT | — | archived pregame-input replay |
| Missouri vs. Kansas | Winner | forecast-only preseason stack | Sep 11, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Missouri vs. Kansas | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 11, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Missouri vs. Kansas | Total | team_h84_s8_m2 | Sep 11, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oklahoma vs. Michigan | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 08:00:00 PT | — | archived pregame-input replay |
| Oklahoma vs. Michigan | Winner | forecast-only preseason stack | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oklahoma vs. Michigan | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oklahoma vs. Michigan | Total | team_h84_s8_m2 | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arizona State vs. Texas A&amp;M | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 08:00:00 PT | — | archived pregame-input replay |
| Arizona State vs. Texas A&amp;M | Winner | forecast-only preseason stack | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arizona State vs. Texas A&amp;M | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arizona State vs. Texas A&amp;M | Total | team_h84_s8_m2 | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Washington State vs. Kansas State | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 08:00:00 PT | — | archived pregame-input replay |
| Washington State vs. Kansas State | Winner | forecast-only preseason stack | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Washington State vs. Kansas State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Washington State vs. Kansas State | Total | team_h84_s8_m2 | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oregon vs. Oklahoma State | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 08:00:00 PT | — | archived pregame-input replay |
| Oregon vs. Oklahoma State | Winner | forecast-only preseason stack | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oregon vs. Oklahoma State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oregon vs. Oklahoma State | Total | team_h84_s8_m2 | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| East Tennessee State vs. North Carolina | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 08:00:00 PT | — | archived pregame-input replay |
| East Tennessee State vs. North Carolina | Winner | forecast-only preseason stack | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| East Tennessee State vs. North Carolina | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| East Tennessee State vs. North Carolina | Total | team_h84_s8_m2 | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Old Dominion vs. Virginia Tech | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 08:00:00 PT | — | archived pregame-input replay |
| Old Dominion vs. Virginia Tech | Winner | forecast-only preseason stack | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Old Dominion vs. Virginia Tech | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Old Dominion vs. Virginia Tech | Total | team_h84_s8_m2 | Sep 12, 08:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Wake Forest vs. Purdue | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 08:00:00 PT | — | archived pregame-input replay |
| Wake Forest vs. Purdue | Winner | forecast-only preseason stack | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wake Forest vs. Purdue | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wake Forest vs. Purdue | Total | team_h84_s8_m2 | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Howard vs. Indiana | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 08:00:00 PT | — | archived pregame-input replay |
| Howard vs. Indiana | Winner | forecast-only preseason stack | Sep 12, 08:40:13 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Howard vs. Indiana | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Howard vs. Indiana | Total | team_h84_s8_m2 | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Penn State vs. Temple | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 08:00:00 PT | — | archived pregame-input replay |
| Penn State vs. Temple | Winner | forecast-only preseason stack | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Penn State vs. Temple | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Penn State vs. Temple | Total | team_h84_s8_m2 | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Florida vs. Army | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 08:00:00 PT | — | archived pregame-input replay |
| South Florida vs. Army | Winner | forecast-only preseason stack | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Florida vs. Army | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Florida vs. Army | Total | team_h84_s8_m2 | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| App State vs. East Carolina | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 08:00:00 PT | — | archived pregame-input replay |
| App State vs. East Carolina | Winner | forecast-only preseason stack | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| App State vs. East Carolina | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| App State vs. East Carolina | Total | team_h84_s8_m2 | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wofford vs. Kent State | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 08:00:00 PT | — | archived pregame-input replay |
| Wofford vs. Kent State | Winner | forecast-only preseason stack | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| Wofford vs. Kent State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 08:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Wofford vs. Kent State | Total | team_h84_s8_m2 | Sep 12, 08:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Wagner vs. James Madison | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 08:00:00 PT | — | archived pregame-input replay |
| Wagner vs. James Madison | Winner | forecast-only preseason stack | Sep 12, 08:40:13 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Wagner vs. James Madison | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wagner vs. James Madison | Total | team_h84_s8_m2 | Sep 12, 08:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Gardner-Webb vs. Liberty | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 08:00:00 PT | — | archived pregame-input replay |
| Gardner-Webb vs. Liberty | Winner | forecast-only preseason stack | Sep 12, 08:40:13 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Gardner-Webb vs. Liberty | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Gardner-Webb vs. Liberty | Total | team_h84_s8_m2 | Sep 12, 08:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Western Kentucky vs. Georgia | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 08:45:00 PT | — | archived pregame-input replay |
| Western Kentucky vs. Georgia | Winner | forecast-only preseason stack | Sep 12, 09:25:30 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Western Kentucky vs. Georgia | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 09:30:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Western Kentucky vs. Georgia | Total | team_h84_s8_m2 | Sep 12, 09:30:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| UT Martin vs. West Virginia | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 09:00:00 PT | — | archived pregame-input replay |
| UT Martin vs. West Virginia | Winner | forecast-only preseason stack | Sep 9, 18:00:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| UT Martin vs. West Virginia | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 09:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| UT Martin vs. West Virginia | Total | team_h84_s8_m2 | Sep 12, 09:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Colgate vs. Central Michigan | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 09:00:00 PT | — | archived pregame-input replay |
| Colgate vs. Central Michigan | Winner | forecast-only preseason stack | Sep 12, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Colgate vs. Central Michigan | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 09:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Colgate vs. Central Michigan | Total | team_h84_s8_m2 | Sep 12, 09:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Holy Cross vs. Miami (OH) | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 09:00:00 PT | — | archived pregame-input replay |
| Holy Cross vs. Miami (OH) | Winner | forecast-only preseason stack | Sep 12, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Holy Cross vs. Miami (OH) | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Holy Cross vs. Miami (OH) | Total | team_h84_s8_m2 | Sep 12, 09:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Stony Brook vs. Ball State | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 10:00:00 PT | — | archived pregame-input replay |
| Stony Brook vs. Ball State | Winner | forecast-only preseason stack | Sep 12, 10:00:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| Stony Brook vs. Ball State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 10:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Stony Brook vs. Ball State | Total | team_h84_s8_m2 | Sep 12, 10:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Alabama vs. Kentucky | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 11:30:00 PT | — | archived pregame-input replay |
| Alabama vs. Kentucky | Winner | forecast-only preseason stack | Sep 12, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Alabama vs. Kentucky | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Alabama vs. Kentucky | Total | team_h84_s8_m2 | Sep 12, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Mississippi State vs. Minnesota | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 11:30:00 PT | — | archived pregame-input replay |
| Mississippi State vs. Minnesota | Winner | forecast-only preseason stack | Sep 12, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Mississippi State vs. Minnesota | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Mississippi State vs. Minnesota | Total | team_h84_s8_m2 | Sep 12, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Weber State vs. Colorado | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 11:30:00 PT | — | archived pregame-input replay |
| Weber State vs. Colorado | Winner | forecast-only preseason stack | Sep 12, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Weber State vs. Colorado | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Weber State vs. Colorado | Total | team_h84_s8_m2 | Sep 12, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| UCF vs. Pittsburgh | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 11:30:00 PT | — | archived pregame-input replay |
| UCF vs. Pittsburgh | Winner | forecast-only preseason stack | Sep 12, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UCF vs. Pittsburgh | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| UCF vs. Pittsburgh | Total | team_h84_s8_m2 | Sep 12, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arizona vs. BYU | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 11:30:00 PT | — | archived pregame-input replay |
| Arizona vs. BYU | Winner | forecast-only preseason stack | Sep 12, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arizona vs. BYU | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arizona vs. BYU | Total | team_h84_s8_m2 | Sep 12, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| California vs. Syracuse | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 11:30:00 PT | — | archived pregame-input replay |
| California vs. Syracuse | Winner | forecast-only preseason stack | Sep 12, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| California vs. Syracuse | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| California vs. Syracuse | Total | team_h84_s8_m2 | Sep 12, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Duke vs. Illinois | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 11:30:00 PT | — | archived pregame-input replay |
| Duke vs. Illinois | Winner | forecast-only preseason stack | Sep 12, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Duke vs. Illinois | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Duke vs. Illinois | Total | team_h84_s8_m2 | Sep 12, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Eastern Michigan vs. Michigan State | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 11:30:00 PT | — | archived pregame-input replay |
| Eastern Michigan vs. Michigan State | Winner | forecast-only preseason stack | Sep 12, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Eastern Michigan vs. Michigan State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Eastern Michigan vs. Michigan State | Total | team_h84_s8_m2 | Sep 12, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Maryland vs. UConn | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 11:30:00 PT | — | archived pregame-input replay |
| Maryland vs. UConn | Winner | forecast-only preseason stack | Sep 12, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Maryland vs. UConn | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Maryland vs. UConn | Total | team_h84_s8_m2 | Sep 12, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Utah State vs. Washington | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 11:30:00 PT | — | archived pregame-input replay |
| Utah State vs. Washington | Winner | forecast-only preseason stack | Sep 12, 12:14:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| Utah State vs. Washington | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Utah State vs. Washington | Total | team_h84_s8_m2 | Sep 12, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Rice vs. Notre Dame | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 11:30:00 PT | — | archived pregame-input replay |
| Rice vs. Notre Dame | Winner | forecast-only preseason stack | Sep 12, 12:09:54 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Rice vs. Notre Dame | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Rice vs. Notre Dame | Total | team_h84_s8_m2 | Sep 12, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| UTSA vs. Texas State | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 11:30:00 PT | — | archived pregame-input replay |
| UTSA vs. Texas State | Winner | forecast-only preseason stack | Sep 12, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UTSA vs. Texas State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UTSA vs. Texas State | Total | team_h84_s8_m2 | Sep 12, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| UL Monroe vs. UAB | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 11:30:00 PT | — | archived pregame-input replay |
| UL Monroe vs. UAB | Winner | forecast-only preseason stack | Sep 12, 12:09:55 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| UL Monroe vs. UAB | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UL Monroe vs. UAB | Total | team_h84_s8_m2 | Sep 12, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Robert Morris vs. Akron | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 11:30:00 PT | — | archived pregame-input replay |
| Robert Morris vs. Akron | Winner | forecast-only preseason stack | Sep 12, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Robert Morris vs. Akron | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Robert Morris vs. Akron | Total | team_h84_s8_m2 | Sep 12, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Central Connecticut vs. Toledo | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 11:30:00 PT | — | archived pregame-input replay |
| Central Connecticut vs. Toledo | Winner | forecast-only preseason stack | Sep 12, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Central Connecticut vs. Toledo | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Central Connecticut vs. Toledo | Total | team_h84_s8_m2 | Sep 12, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Sacred Heart vs. Massachusetts | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 11:30:00 PT | — | archived pregame-input replay |
| Sacred Heart vs. Massachusetts | Winner | forecast-only preseason stack | Sep 12, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| Sacred Heart vs. Massachusetts | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Sacred Heart vs. Massachusetts | Total | team_h84_s8_m2 | Sep 12, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| UNLV vs. North Texas | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 11:45:00 PT | — | archived pregame-input replay |
| UNLV vs. North Texas | Winner | forecast-only preseason stack | Sep 12, 12:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UNLV vs. North Texas | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 12:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UNLV vs. North Texas | Total | team_h84_s8_m2 | Sep 12, 12:30:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| UC Davis vs. SMU | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 12:00:00 PT | — | archived pregame-input replay |
| UC Davis vs. SMU | Winner | forecast-only preseason stack | Sep 12, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UC Davis vs. SMU | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UC Davis vs. SMU | Total | team_h84_s8_m2 | Sep 12, 12:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Northern Colorado vs. Wyoming | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 12:00:00 PT | — | archived pregame-input replay |
| Northern Colorado vs. Wyoming | Winner | forecast-only preseason stack | Sep 12, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| Northern Colorado vs. Wyoming | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Northern Colorado vs. Wyoming | Total | team_h84_s8_m2 | Sep 12, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Mercyhurst vs. New Mexico | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 12:00:00 PT | — | archived pregame-input replay |
| Mercyhurst vs. New Mexico | Winner | forecast-only preseason stack | Sep 12, 12:40:07 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Mercyhurst vs. New Mexico | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 12:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Mercyhurst vs. New Mexico | Total | team_h84_s8_m2 | Sep 12, 12:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Alabama State vs. Troy | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 12:00:00 PT | — | archived pregame-input replay |
| Alabama State vs. Troy | Winner | forecast-only preseason stack | Sep 12, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| Alabama State vs. Troy | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Alabama State vs. Troy | Total | team_h84_s8_m2 | Sep 12, 12:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Delaware vs. Vanderbilt | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 12:15:00 PT | — | archived pregame-input replay |
| Delaware vs. Vanderbilt | Winner | forecast-only preseason stack | Sep 12, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Delaware vs. Vanderbilt | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Delaware vs. Vanderbilt | Total | team_h84_s8_m2 | Sep 12, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Campbell vs. Florida | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 13:30:00 PT | — | archived pregame-input replay |
| Campbell vs. Florida | Winner | forecast-only preseason stack | Sep 12, 14:10:21 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Campbell vs. Florida | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 14:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Campbell vs. Florida | Total | team_h84_s8_m2 | Sep 12, 14:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Memphis vs. Boise State | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 14:00:00 PT | — | archived pregame-input replay |
| Memphis vs. Boise State | Winner | forecast-only preseason stack | Sep 12, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Memphis vs. Boise State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Memphis vs. Boise State | Total | team_h84_s8_m2 | Sep 12, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Buffalo vs. Florida International | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 14:00:00 PT | — | archived pregame-input replay |
| Buffalo vs. Florida International | Winner | forecast-only preseason stack | Sep 12, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Buffalo vs. Florida International | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 14:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Buffalo vs. Florida International | Total | team_h84_s8_m2 | Sep 12, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Jacksonville State vs. Ohio | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 14:00:00 PT | — | archived pregame-input replay |
| Jacksonville State vs. Ohio | Winner | forecast-only preseason stack | Sep 12, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Jacksonville State vs. Ohio | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Jacksonville State vs. Ohio | Total | team_h84_s8_m2 | Sep 12, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Monmouth vs. Western Michigan | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 14:30:00 PT | — | archived pregame-input replay |
| Monmouth vs. Western Michigan | Winner | forecast-only preseason stack | Sep 12, 15:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Monmouth vs. Western Michigan | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 15:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Monmouth vs. Western Michigan | Total | team_h84_s8_m2 | Sep 12, 15:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Towson vs. South Carolina | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 15:00:00 PT | — | archived pregame-input replay |
| Towson vs. South Carolina | Winner | forecast-only preseason stack | Sep 12, 15:40:29 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Towson vs. South Carolina | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Towson vs. South Carolina | Total | team_h84_s8_m2 | Sep 12, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tennessee vs. Georgia Tech | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 15:00:00 PT | — | archived pregame-input replay |
| Tennessee vs. Georgia Tech | Winner | forecast-only preseason stack | Sep 12, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tennessee vs. Georgia Tech | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tennessee vs. Georgia Tech | Total | team_h84_s8_m2 | Sep 12, 15:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Western Carolina vs. Cincinnati | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 15:00:00 PT | — | archived pregame-input replay |
| Western Carolina vs. Cincinnati | Winner | forecast-only preseason stack | Sep 12, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| Western Carolina vs. Cincinnati | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Western Carolina vs. Cincinnati | Total | team_h84_s8_m2 | Sep 12, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Southern vs. Houston | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 15:00:00 PT | — | archived pregame-input replay |
| Southern vs. Houston | Winner | forecast-only preseason stack | Sep 12, 15:40:29 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Southern vs. Houston | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Southern vs. Houston | Total | team_h84_s8_m2 | Sep 12, 15:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Bowling Green vs. Nebraska | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 15:00:00 PT | — | archived pregame-input replay |
| Bowling Green vs. Nebraska | Winner | forecast-only preseason stack | Sep 12, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Bowling Green vs. Nebraska | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Bowling Green vs. Nebraska | Total | team_h84_s8_m2 | Sep 12, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Southern Utah vs. Colorado State | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 15:00:00 PT | — | archived pregame-input replay |
| Southern Utah vs. Colorado State | Winner | forecast-only preseason stack | Sep 12, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| Southern Utah vs. Colorado State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Southern Utah vs. Colorado State | Total | team_h84_s8_m2 | Sep 12, 15:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Tulsa vs. Sam Houston | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 15:00:00 PT | — | archived pregame-input replay |
| Tulsa vs. Sam Houston | Winner | forecast-only preseason stack | Sep 12, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| Tulsa vs. Sam Houston | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tulsa vs. Sam Houston | Total | team_h84_s8_m2 | Sep 12, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Illinois State vs. Northern Illinois | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 15:00:00 PT | — | archived pregame-input replay |
| Illinois State vs. Northern Illinois | Winner | forecast-only preseason stack | Sep 12, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Illinois State vs. Northern Illinois | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Illinois State vs. Northern Illinois | Total | team_h84_s8_m2 | Sep 12, 15:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| South Alabama vs. Tulane | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 15:00:00 PT | — | archived pregame-input replay |
| South Alabama vs. Tulane | Winner | forecast-only preseason stack | Sep 12, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Alabama vs. Tulane | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Alabama vs. Tulane | Total | team_h84_s8_m2 | Sep 12, 15:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| West Georgia vs. Arkansas State | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 15:00:00 PT | — | archived pregame-input replay |
| West Georgia vs. Arkansas State | Winner | forecast-only preseason stack | Sep 12, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| West Georgia vs. Arkansas State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 15:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| West Georgia vs. Arkansas State | Total | team_h84_s8_m2 | Sep 12, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia State vs. Kennesaw State | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 15:00:00 PT | — | archived pregame-input replay |
| Georgia State vs. Kennesaw State | Winner | forecast-only preseason stack | Sep 12, 15:44:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| Georgia State vs. Kennesaw State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia State vs. Kennesaw State | Total | team_h84_s8_m2 | Sep 12, 15:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Middle Tennessee vs. Marshall | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 15:00:00 PT | — | archived pregame-input replay |
| Middle Tennessee vs. Marshall | Winner | forecast-only preseason stack | Sep 12, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Middle Tennessee vs. Marshall | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Middle Tennessee vs. Marshall | Total | team_h84_s8_m2 | Sep 12, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Lindenwood vs. Missouri State | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 15:00:00 PT | — | archived pregame-input replay |
| Lindenwood vs. Missouri State | Winner | forecast-only preseason stack | Sep 12, 15:44:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| Lindenwood vs. Missouri State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Lindenwood vs. Missouri State | Total | team_h84_s8_m2 | Sep 12, 15:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| San Diego State vs. UCLA | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 15:15:00 PT | — | archived pregame-input replay |
| San Diego State vs. UCLA | Winner | forecast-only preseason stack | Sep 12, 16:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| San Diego State vs. UCLA | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 16:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| San Diego State vs. UCLA | Total | team_h84_s8_m2 | Sep 12, 16:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Western Illinois vs. Wisconsin | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 15:15:00 PT | — | archived pregame-input replay |
| Western Illinois vs. Wisconsin | Winner | forecast-only preseason stack | Sep 12, 15:55:30 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Western Illinois vs. Wisconsin | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 16:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Western Illinois vs. Wisconsin | Total | team_h84_s8_m2 | Sep 12, 16:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ohio State vs. Texas | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 15:30:00 PT | — | archived pregame-input replay |
| Ohio State vs. Texas | Winner | forecast-only preseason stack | Sep 12, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ohio State vs. Texas | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Ohio State vs. Texas | Total | team_h84_s8_m2 | Sep 12, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas Tech vs. Oregon State | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 15:30:00 PT | — | archived pregame-input replay |
| Texas Tech vs. Oregon State | Winner | forecast-only preseason stack | Sep 12, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas Tech vs. Oregon State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas Tech vs. Oregon State | Total | team_h84_s8_m2 | Sep 12, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Georgia Southern vs. Clemson | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 15:30:00 PT | — | archived pregame-input replay |
| Georgia Southern vs. Clemson | Winner | forecast-only preseason stack | Sep 12, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia Southern vs. Clemson | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia Southern vs. Clemson | Total | team_h84_s8_m2 | Sep 12, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Navy vs. Florida Atlantic | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 15:30:00 PT | — | archived pregame-input replay |
| Navy vs. Florida Atlantic | Winner | forecast-only preseason stack | Sep 12, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Navy vs. Florida Atlantic | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Navy vs. Florida Atlantic | Total | team_h84_s8_m2 | Sep 12, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisiana Tech vs. LSU | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 15:30:00 PT | — | archived pregame-input replay |
| Louisiana Tech vs. LSU | Winner | forecast-only preseason stack | Sep 12, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisiana Tech vs. LSU | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisiana Tech vs. LSU | Total | team_h84_s8_m2 | Sep 12, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Fordham vs. Coastal Carolina | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 15:30:00 PT | — | archived pregame-input replay |
| Fordham vs. Coastal Carolina | Winner | forecast-only preseason stack | Sep 12, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Fordham vs. Coastal Carolina | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Fordham vs. Coastal Carolina | Total | team_h84_s8_m2 | Sep 12, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Iowa State vs. Iowa | Score forecast | V160 eight-game football team scores | Input Sep 6, 17:00:00 PT | — | chronological held-week reconstruction |
| Iowa State vs. Iowa | Winner | forecast-only preseason stack | Sep 12, 16:21:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Iowa State vs. Iowa | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 16:21:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Iowa State vs. Iowa | Total | team_h84_s8_m2 | Sep 12, 16:21:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Southern Miss vs. Auburn | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 15:45:00 PT | — | archived pregame-input replay |
| Southern Miss vs. Auburn | Winner | forecast-only preseason stack | Sep 12, 16:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Southern Miss vs. Auburn | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 16:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Southern Miss vs. Auburn | Total | team_h84_s8_m2 | Sep 12, 16:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Charlotte vs. Ole Miss | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 15:45:00 PT | — | archived pregame-input replay |
| Charlotte vs. Ole Miss | Winner | forecast-only preseason stack | Sep 12, 16:25:27 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Charlotte vs. Ole Miss | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 16:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Charlotte vs. Ole Miss | Total | team_h84_s8_m2 | Sep 12, 16:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Prairie View A&amp;M vs. Baylor | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 16:00:00 PT | — | archived preview on superseded kickoff |
| Prairie View A&amp;M vs. Baylor | Winner | forecast-only preseason stack | Sep 12, 16:40:10 PT | Retrospective replay | Market-wide exact proof open · The Odds API Kalshi |
| Prairie View A&amp;M vs. Baylor | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Prairie View A&amp;M vs. Baylor | Total | team_h84_s8_m2 | Sep 12, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Grambling vs. TCU | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 16:00:00 PT | — | archived pregame-input replay |
| Grambling vs. TCU | Winner | — | — | — | Market-wide exact proof open |
| Grambling vs. TCU | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 16:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Grambling vs. TCU | Total | team_h84_s8_m2 | Sep 12, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Cal Poly vs. San José State | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 17:00:00 PT | — | archived pregame-input replay |
| Cal Poly vs. San José State | Winner | forecast-only preseason stack | Sep 12, 17:00:00 PT | Retrospective replay | Market-wide exact proof open · cached native earlier close |
| Cal Poly vs. San José State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 17:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Cal Poly vs. San José State | Total | team_h84_s8_m2 | Sep 12, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas Southern vs. UTEP | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 17:00:00 PT | — | archived pregame-input replay |
| Texas Southern vs. UTEP | Winner | forecast-only preseason stack | Sep 12, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas Southern vs. UTEP | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas Southern vs. UTEP | Total | team_h84_s8_m2 | Sep 12, 17:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| North Dakota State vs. Air Force | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 18:00:00 PT | — | archived pregame-input replay |
| North Dakota State vs. Air Force | Winner | forecast-only preseason stack | Sep 12, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Dakota State vs. Air Force | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Dakota State vs. Air Force | Total | team_h84_s8_m2 | Sep 12, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas vs. Utah | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 18:15:00 PT | — | archived pregame-input replay |
| Arkansas vs. Utah | Winner | forecast-only preseason stack | Sep 12, 19:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas vs. Utah | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 19:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arkansas vs. Utah | Total | team_h84_s8_m2 | Sep 12, 19:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Sacramento State vs. Fresno State | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 18:30:00 PT | — | archived pregame-input replay |
| Sacramento State vs. Fresno State | Winner | forecast-only preseason stack | Sep 12, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| Sacramento State vs. Fresno State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Sacramento State vs. Fresno State | Total | team_h84_s8_m2 | Sep 12, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Montana State vs. Nevada | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 18:30:00 PT | — | archived pregame-input replay |
| Montana State vs. Nevada | Winner | forecast-only preseason stack | Sep 12, 19:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Montana State vs. Nevada | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Montana State vs. Nevada | Total | team_h84_s8_m2 | Sep 12, 19:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Louisiana vs. USC | Score forecast | V148 football ridge, local score distribution | Input Sep 12, 19:00:00 PT | — | archived pregame-input replay |
| Louisiana vs. USC | Winner | forecast-only preseason stack | Sep 12, 19:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisiana vs. USC | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 19:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisiana vs. USC | Total | team_h84_s8_m2 | Sep 12, 19:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Mexico State vs. Hawai&#x27;i | Score forecast | V160 eight-game football team scores | Input Sep 6, 17:00:00 PT | — | chronological held-week reconstruction |
| New Mexico State vs. Hawai&#x27;i | Winner | forecast-only preseason stack | Sep 12, 20:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Mexico State vs. Hawai&#x27;i | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Sep 12, 20:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Mexico State vs. Hawai&#x27;i | Total | team_h84_s8_m2 | Sep 12, 20:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |

| Florida A&amp;M vs. Miami | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 10, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Villanova vs. Louisville | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 11, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Norfolk State vs. Virginia | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 11, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Richmond vs. NC State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 11, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Rutgers vs. Boston College | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 11, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Missouri vs. Kansas | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 11, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Oklahoma vs. Michigan | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Arizona State vs. Texas A&amp;M | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Washington State vs. Kansas State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Oregon vs. Oklahoma State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| East Tennessee State vs. North Carolina | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Old Dominion vs. Virginia Tech | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Wake Forest vs. Purdue | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Howard vs. Indiana | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Penn State vs. Temple | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| South Florida vs. Army | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| App State vs. East Carolina | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Wofford vs. Kent State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Wagner vs. James Madison | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Gardner-Webb vs. Liberty | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Western Kentucky vs. Georgia | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 08:45:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UT Martin vs. West Virginia | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 09:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Colgate vs. Central Michigan | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 09:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Holy Cross vs. Miami (OH) | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 09:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Stony Brook vs. Ball State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 10:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Alabama vs. Kentucky | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Mississippi State vs. Minnesota | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Weber State vs. Colorado | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UCF vs. Pittsburgh | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Arizona vs. BYU | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| California vs. Syracuse | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Duke vs. Illinois | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Eastern Michigan vs. Michigan State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Maryland vs. UConn | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Utah State vs. Washington | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Rice vs. Notre Dame | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UTSA vs. Texas State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UL Monroe vs. UAB | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Robert Morris vs. Akron | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Central Connecticut vs. Toledo | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Sacred Heart vs. Massachusetts | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UNLV vs. North Texas | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 11:45:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UC Davis vs. SMU | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 12:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Northern Colorado vs. Wyoming | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 12:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Mercyhurst vs. New Mexico | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 12:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Alabama State vs. Troy | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 12:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Delaware vs. Vanderbilt | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 12:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Campbell vs. Florida | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 13:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Memphis vs. Boise State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 14:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Buffalo vs. Florida International | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 14:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Jacksonville State vs. Ohio | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 14:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Monmouth vs. Western Michigan | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 14:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Towson vs. South Carolina | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Tennessee vs. Georgia Tech | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Western Carolina vs. Cincinnati | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Southern vs. Houston | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Bowling Green vs. Nebraska | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Southern Utah vs. Colorado State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Tulsa vs. Sam Houston | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Illinois State vs. Northern Illinois | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| South Alabama vs. Tulane | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| West Georgia vs. Arkansas State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Georgia State vs. Kennesaw State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Middle Tennessee vs. Marshall | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Lindenwood vs. Missouri State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| San Diego State vs. UCLA | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 15:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Western Illinois vs. Wisconsin | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 15:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Ohio State vs. Texas | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Texas Tech vs. Oregon State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Georgia Southern vs. Clemson | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Navy vs. Florida Atlantic | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Louisiana Tech vs. LSU | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Fordham vs. Coastal Carolina | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Iowa State vs. Iowa | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 15:30:00 PT | — | Archived point preview on superseded kickoff · source held by Dec 4, 15:21:09 PT |
| Southern Miss vs. Auburn | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 15:45:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Charlotte vs. Ole Miss | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 15:45:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Prairie View A&amp;M vs. Baylor | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 16:00:00 PT | — | Archived point preview on superseded kickoff · source held by Dec 4, 15:21:09 PT |
| Grambling vs. TCU | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Cal Poly vs. San José State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 17:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Texas Southern vs. UTEP | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 17:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| North Dakota State vs. Air Force | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 18:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Arkansas vs. Utah | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 18:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Sacramento State vs. Fresno State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 18:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Montana State vs. Nevada | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 18:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Louisiana vs. USC | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 19:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| New Mexico State vs. Hawai&#x27;i | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Sep 12, 19:59:00 PT | — | Archived point preview on superseded kickoff · source held by Dec 4, 15:21:09 PT |

</details>

Selected model and Kalshi each choose a side on the same contract. The projected scores use the score source shown in the clock table. A missing pair remains in the fixture count.

[All weeks](README.md) · [Previous week](week-01.md) · [Next week](week-03.md)

</details>
