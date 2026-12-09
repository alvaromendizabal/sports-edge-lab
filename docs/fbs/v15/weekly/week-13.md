# Week 13 · Regular season

[Open the live cutoff dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Top five with features and decision rules](horizon-top-five.csv) · [Every contract, issue and coverage gap](horizon-fixtures.csv)

| Forecast cutoff | Market | Season-selected policy | Correct / graded | Accuracy | Matched Kalshi | Missing finals | More correct for 70% |
|---|---|---|---:|---:|---:|---:|---:|
| T−5 days | Winner | interactions ExtraTrees from 2020 · 25% football blend | 50/65 | 76.92% | 51/65 | 4 | 0 |
| T−5 days | Spread | book and form ridge from 2020 · 51.5% confidence gate | 33/60 | 55.00% | 30/60 | 9 | 9 |
| T−5 days | Total | book and form ridge from 2020 · score means | 33/64 | 51.56% | 35/64 | 5 | 12 |
| T−1 day | Winner | Joint score law with current and earlier prices | 54/68 | 79.41% | 51/68 | 1 | 0 |
| T−1 day | Spread | Earlier-week native-price gradient boosting · 50% residual correction | 27/64 | 42.19% | 25/64 | 5 | 18 |
| T−1 day | Total | book and form ExtraTrees from 2020 · reverse local curve | 37/68 | 54.41% | 36/68 | 1 | 11 |
| T−1 hour | Winner | football ExtraTrees from 2020 · 55% confidence gate | 51/68 | 75.00% | 52/68 | 1 | 0 |
| T−1 hour | Spread | interactions ExtraTrees from 2020 · global settlement probability | 40/64 | 62.50% | 35/64 | 5 | 5 |
| T−1 hour | Total | book and form ridge from 2020 · 51.5% confidence gate | 36/68 | 52.94% | 34/68 | 1 | 12 |
| Just before T−15 | Winner | forecast-only preseason stack | 53/69 | 76.81% | 52/69 | 0 | 0 |
| Just before T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 44/69 | 63.77% | 31/69 | 0 | 5 |
| Just before T−15 | Total | team_h84_s8_m2 | 39/69 | 56.52% | 30/69 | 0 | 10 |
| Exact T−15 | Winner | forecast-only preseason stack | 53/69 | 76.81% | 52/69 | 0 | 0 |
| Exact T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 33/53 | 62.26% | 24/53 | 16 | 5 |
| Exact T−15 | Total | earlier_season/pooled_opponents/ridge_2016 | 29/54 | 53.70% | 22/54 | 15 | 9 |

Season-selected rules stay fixed across weeks. The top-five file also ranks the policies on each week’s own contracts. Each total uses graded 2026 games and a matched Kalshi reference. Historical model choices are retrospective.

<details><summary>Earlier T−15 release and fixture evidence</summary>

[All weeks](README.md) · [Previous week](week-12.md) · [Next week](week-14.md)

2026-11-24 through 2026-11-28 Pacific · 69 fixtures · 69 finals · NCAA schedule.

| Market, same saved model | Latest at or before T−15 | Matched Kalshi | Exact T−15 | Matched Kalshi |
|---|---:|---:|---:|---:|
| Winner · Preseason winner stack | 53/69 | 52/69 | 53/69 | 52/69 |
| Spread · Confidence-gated joint margin | 39/69 | 31/69 | 29/53 | 24/53 |
| Total · Team scoring residual | 39/69 | 30/69 | 32/54 | 22/54 |


## Registered top five

<details><summary>Latest at or before T−15</summary>

| Market | Rank | Model and policy | Correct / graded | Accuracy | Matched Kalshi |
|---|---:|---|---:|---:|---:|
| Winner | 1 | Archived football probability · <code>288ba505834676f714114ebc83e429c24d7a385756efae42f26c9f1d1952f9f7</code> | 57/69 | 82.6% | 52/69 |
| Winner | 2 | Team residual adjustment · <code>team residual 0d/2/0.5</code> | 55/69 | 79.7% | 52/69 |
| Winner | 2 | Team residual adjustment · <code>team residual 0d/24/2</code> | 55/69 | 79.7% | 52/69 |
| Winner | 2 | Team residual adjustment · <code>team residual 0d/8/1</code> | 55/69 | 79.7% | 52/69 |
| Winner | 2 | Team residual adjustment · <code>team residual 28d/2/0.5</code> | 55/69 | 79.7% | 52/69 |
| Spread | 1 | Football tree ensemble · <code>trees2020/drop_score/64</code> | 46/69 | 66.7% | 31/69 |
| Spread | 2 | Archived football probability · <code>s157:0,3,1:4:-3:linear</code> | 45/69 | 65.2% | 31/69 |
| Spread | 2 | Archived football probability · <code>s157:0,4,0:2:-3:linear</code> | 45/69 | 65.2% | 31/69 |
| Spread | 2 | Archived football probability · <code>v118/T60/pytorch/margin/frontier_no_market/conservative/direct_cdf/direct_monotone</code> | 45/69 | 65.2% | 31/69 |
| Spread | 2 | Archived football probability · <code>v118/T60/pytorch/margin/without_matchups/balanced/direct_cdf/direct_monotone</code> | 45/69 | 65.2% | 31/69 |
| Total | 1 | Archived football probability · <code>v118/T60/catboost/total/frontier_all/expressive/direct_cdf/direct_monotone</code> | 44/69 | 63.8% | 30/69 |
| Total | 1 | Score and market blend · <code>v118/T60/lightgbm/total/without_rest_schedule/balanced/direct_cdf/fixed_half_blend</code> | 44/69 | 63.8% | 30/69 |
| Total | 1 | Score and market blend · <code>v118/T60/lightgbm/total/without_volatility/balanced/direct_cdf/fixed_half_blend</code> | 44/69 | 63.8% | 30/69 |
| Total | 1 | Archived football probability · <code>v118/T60/pytorch/total/without_matchups/conservative/point_residual/residual_calibrated</code> | 44/69 | 63.8% | 30/69 |
| Total | 1 | Archived football probability · <code>v118/T60/xgboost/total/base_core/expressive/point_residual/integer_residual</code> | 44/69 | 63.8% | 30/69 |

</details>

<details><summary>Verified exact T−15</summary>

| Market | Rank | Model and policy | Correct / graded | Accuracy | Matched Kalshi |
|---|---:|---|---:|---:|---:|
| Winner | 1 | Archived football probability · <code>288ba505834676f714114ebc83e429c24d7a385756efae42f26c9f1d1952f9f7</code> | 57/69 | 82.6% | 52/69 |
| Winner | 2 | Team residual adjustment · <code>team residual 0d/2/0.5</code> | 55/69 | 79.7% | 52/69 |
| Winner | 2 | Team residual adjustment · <code>team residual 0d/24/2</code> | 55/69 | 79.7% | 52/69 |
| Winner | 2 | Team residual adjustment · <code>team residual 0d/8/1</code> | 55/69 | 79.7% | 52/69 |
| Winner | 2 | Team residual adjustment · <code>team residual 28d/2/0.5</code> | 55/69 | 79.7% | 52/69 |
| Spread | 1 | Score and market blend · <code>v118/T60/tensorflow/margin/without_raw/balanced/direct_cdf/fixed_half_blend</code> | 37/53 | 69.8% | 24/53 |
| Spread | 2 | Archived football probability · <code>v118/T60/pytorch/margin/frontier_no_market/conservative/direct_cdf/direct_monotone</code> | 36/53 | 67.9% | 24/53 |
| Spread | 2 | Archived football probability · <code>v118/T60/pytorch/margin/frontier_no_market/conservative/direct_cdf/integer_residual</code> | 36/53 | 67.9% | 24/53 |
| Spread | 4 | Archived football probability · <code>s157:4,0,0:2:-3:linear</code> | 35/53 | 66.0% | 24/53 |
| Spread | 4 | Football tree ensemble · <code>trees2020/drop_score/64</code> | 35/53 | 66.0% | 24/53 |
| Total | 1 | Archived football probability · <code>v118/T60/xgboost/total/base_core/expressive/point_residual/integer_residual</code> | 36/54 | 66.7% | 22/54 |
| Total | 2 | Archived football probability · <code>earlier_week/best_opponent/native_control</code> | 35/54 | 64.8% | 22/54 |
| Total | 2 | Football tree ensemble · <code>v090/A_SOURCE_ABLATIONS/extra_trees/total/combined/without_unibet_us/raw</code> | 35/54 | 64.8% | 22/54 |
| Total | 2 | Archived football probability · <code>v104/T60/score_frontier/tensorflow/total/market_free/add_score_balance/calibrated</code> | 35/54 | 64.8% | 22/54 |
| Total | 2 | Archived football probability · <code>v118/T60/catboost/total/base_combined/balanced/direct_cdf/direct_calibrated</code> | 35/54 | 64.8% | 22/54 |

</details>

Each entry represents a distinct full-season set of signed calls. The dashboard gives input features, policy rules, registration aliases and the number tied at fifth. Scores use held 2026 outcomes. [Live FBS dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Whole-season top five](top-five.csv)

## All games

| Game and kickoff | Final score or status | Reviewed spread-model points and earlier forecast | Winner pick | Signed spread pick | Total pick |
|---|---|---|---|---|---|
| Kent State vs. Eastern Michigan · Nov 24, 16:00:00 PT | 12–17 (away–home) | Kent State 20.4 · Eastern Michigan 27.7 · <details><summary>Earlier score forecast</summary>Kent State 20.9 · Eastern Michigan 29.8 · Eastern Michigan 70.8% · Earlier score model · V148 football ridge, local score distribution</details> | Eastern Michigan · correct | Eastern Michigan -6.5 · wrong | Under 45.5 · correct |
| Miami (OH) vs. Western Michigan · Nov 24, 16:00:00 PT | 28–24 (away–home) | Miami (OH) 21.3 · Western Michigan 25.6 · <details><summary>Earlier score forecast</summary>Miami (OH) 21.5 · Western Michigan 27.6 · Western Michigan 69.9% · Earlier score model · V148 football ridge, local score distribution</details> | Western Michigan · wrong | Miami (OH) +4.5 · correct | Over 42.5 · correct |
| TCU vs. Texas Tech · Nov 26, 17:00:00 PT | 27–48 (away–home) | TCU 16.6 · Texas Tech 32.0 · <details><summary>Earlier score forecast</summary>TCU 19.6 · Texas Tech 31.7 · Texas Tech 77.3% · Earlier score model · V148 football ridge, local score distribution</details> | Texas Tech · correct | Texas Tech -13.5 · correct | Over 45.5 · correct |
| Mississippi State vs. Ole Miss · Nov 27, 09:00:00 PT | 17–41 (away–home) | Mississippi State 18.7 · Ole Miss 37.8 · <details><summary>Earlier score forecast</summary>Mississippi State 18.4 · Ole Miss 38.9 · Ole Miss 92.5% · Earlier score model · V148 football ridge, local score distribution</details> | Ole Miss · correct | Ole Miss -17.5 · correct | Under 57.5 · wrong |
| Nebraska vs. Iowa · Nov 27, 09:00:00 PT | 7–31 (away–home) | Nebraska 27.8 · Iowa 27.3 · <details><summary>Earlier score forecast</summary>Nebraska 16.6 · Iowa 20.0 · Iowa 58.8% · Earlier score model · V160 eight-game football team scores</details> | Iowa · correct | Nebraska +3.5 · wrong | Under 40.5 · correct |
| Tulsa vs. UTSA · Nov 27, 09:00:00 PT | 22–28 (away–home) | Tulsa 27.2 · UTSA 28.5 · <details><summary>Earlier score forecast</summary>Tulsa 26.7 · UTSA 32.3 · UTSA 61.2% · Earlier score model · V148 football ridge, local score distribution</details> | UTSA · correct | UTSA +1.5 · correct | Over 55.5 · wrong |
| Buffalo vs. Akron · Nov 27, 09:00:00 PT | 17–9 (away–home) | Buffalo 26.4 · Akron 27.4 · <details><summary>Earlier score forecast</summary>Buffalo 30.7 · Akron 20.9 · Buffalo 76.4% · Earlier score model · V148 football ridge, local score distribution</details> | Buffalo · correct | Akron +7.5 · wrong | Over 50.5 · wrong |
| Toledo vs. Ohio · Nov 27, 09:00:00 PT | 34–31 (away–home) | Toledo 29.1 · Ohio 26.2 · <details><summary>Earlier score forecast</summary>Toledo 26.5 · Ohio 25.6 · Toledo 61.5% · Earlier score model · V148 football ridge, local score distribution</details> | Toledo · correct | Ohio +3.5 · correct | Over 44.5 · correct |
| App State vs. South Alabama · Nov 27, 12:00:00 PT | 13–20 (away–home) | App State 26.8 · South Alabama 30.0 · <details><summary>Earlier score forecast</summary>App State 26.1 · South Alabama 31.0 · South Alabama 59.0% · Earlier score model · V148 football ridge, local score distribution</details> | South Alabama · correct | App State +3.5 · wrong | Under 56.5 · correct |
| Florida vs. Florida State · Nov 27, 12:30:00 PT | 26–10 (away–home) | Florida 31.0 · Florida State 24.6 · <details><summary>Earlier score forecast</summary>Florida 25.8 · Florida State 28.3 · Florida 51.2% · Earlier score model · V148 football ridge, local score distribution</details> | Florida · correct | Florida State +6.5 · wrong | Under 54.5 · correct |
| Temple vs. Memphis · Nov 27, 12:30:00 PT | 35–31 (away–home) | Temple 22.7 · Memphis 43.6 · <details><summary>Earlier score forecast</summary>Temple 19.3 · Memphis 41.5 · Memphis 93.2% · Earlier score model · V148 football ridge, local score distribution</details> | Memphis · wrong | Memphis -20.5 · wrong | Over 65.5 · correct |
| North Dakota State vs. San José State · Nov 27, 12:30:00 PT | 38–31 (away–home) | North Dakota State 26.5 · San José State 17.7 · <details><summary>Earlier score forecast</summary>North Dakota State 23.8 · San José State 19.6 · North Dakota State 52.5% · Earlier score model · V148 football ridge, local score distribution</details> | North Dakota State · correct | San José State +9.5 · correct | Under 40.5 · wrong |
| Air Force vs. New Mexico · Nov 27, 13:30:00 PT | 19–42 (away–home) | Air Force 18.3 · New Mexico 26.2 · <details><summary>Earlier score forecast</summary>Air Force 19.2 · New Mexico 30.3 · New Mexico 74.8% · Earlier score model · V148 football ridge, local score distribution</details> | New Mexico · correct | New Mexico -7.5 · correct | Under 43.5 · wrong |
| Texas vs. Texas A&amp;M · Nov 27, 16:30:00 PT | 16–6 (away–home) | Texas 26.4 · Texas A&amp;M 16.6 · <details><summary>Earlier score forecast</summary>Texas 24.4 · Texas A&amp;M 20.2 · Texas 56.5% · Earlier score model · V148 football ridge, local score distribution</details> | Texas · correct | Texas A&amp;M +10.5 · correct | Under 41.5 · correct |
| Minnesota vs. Wisconsin · Nov 27, 16:30:00 PT | 5–28 (away–home) | Minnesota 14.8 · Wisconsin 24.3 · <details><summary>Earlier score forecast</summary>Minnesota 17.6 · Wisconsin 24.1 · Wisconsin 73.6% · Earlier score model · V148 football ridge, local score distribution</details> | Wisconsin · correct | Wisconsin -9.5 · correct | Under 36.5 · correct |
| West Virginia vs. Utah · Nov 27, 18:00:00 PT | 28–52 (away–home) | West Virginia 19.2 · Utah 46.4 · <details><summary>Earlier score forecast</summary>West Virginia 19.7 · Utah 43.3 · Utah 94.7% · Earlier score model · V148 football ridge, local score distribution</details> | Utah · correct | Utah -24.5 · wrong | Over 65.5 · correct |
| Louisville vs. Kentucky · Nov 28, 09:00:00 PT | 21–24 (away–home) | Louisville 28.4 · Kentucky 25.7 · <details><summary>Earlier score forecast</summary>Louisville 30.6 · Kentucky 24.9 · Louisville 59.6% · Earlier score model · V148 football ridge, local score distribution</details> | Louisville · wrong | Louisville -2.5 · wrong | Over 53.5 · wrong |
| Boston College vs. Miami · Nov 28, 09:00:00 PT | 11–45 (away–home) | Boston College 15.0 · Miami 41.0 · <details><summary>Earlier score forecast</summary>Boston College 11.7 · Miami 44.4 · Miami 99.1% · Earlier score model · V148 football ridge, local score distribution</details> | Miami · correct | Miami -24.5 · correct | Over 55.5 · correct |
| NC State vs. North Carolina · Nov 28, 09:00:00 PT | 6–35 (away–home) | NC State 24.5 · North Carolina 30.3 · <details><summary>Earlier score forecast</summary>NC State 21.9 · North Carolina 30.0 · North Carolina 68.9% · Earlier score model · V148 football ridge, local score distribution</details> | North Carolina · correct | North Carolina -5.5 · correct | Over 52.5 · wrong |
| Notre Dame vs. Syracuse · Nov 28, 09:00:00 PT | 52–17 (away–home) | Notre Dame 40.0 · Syracuse 14.5 · <details><summary>Earlier score forecast</summary>Notre Dame 38.1 · Syracuse 18.3 · Notre Dame 89.1% · Earlier score model · V148 football ridge, local score distribution</details> | Notre Dame · correct | Notre Dame -24.5 · correct | Over 54.5 · correct |
| Michigan vs. Ohio State · Nov 28, 09:00:00 PT | 0–45 (away–home) | Michigan 13.5 · Ohio State 24.8 · <details><summary>Earlier score forecast</summary>Michigan 12.7 · Ohio State 31.1 · Ohio State 86.3% · Earlier score model · V148 football ridge, local score distribution</details> | Ohio State · correct | Ohio State -10.5 · correct | Under 37.5 · wrong |
| UConn vs. Wyoming · Nov 28, 09:00:00 PT | 17–10 (away–home) | UConn 24.7 · Wyoming 21.4 · <details><summary>Earlier score forecast</summary>UConn 27.6 · Wyoming 23.9 · UConn 60.9% · Earlier score model · V148 football ridge, local score distribution</details> | UConn · correct | Wyoming +3.5 · wrong | Over 44.5 · wrong |
| Navy vs. Charlotte · Nov 28, 09:00:00 PT | 28–26 (away–home) | Navy 36.0 · Charlotte 18.7 · <details><summary>Earlier score forecast</summary>Navy 35.4 · Charlotte 19.2 · Navy 86.6% · Earlier score model · V148 football ridge, local score distribution</details> | Navy · correct | Navy -15.5 · wrong | Over 51.5 · correct |
| Central Michigan vs. Ball State · Nov 28, 09:00:00 PT | 17–10 (away–home) | Central Michigan 27.0 · Ball State 24.3 · <details><summary>Earlier score forecast</summary>Central Michigan 29.2 · Ball State 21.9 · Central Michigan 69.3% · Earlier score model · V148 football ridge, local score distribution</details> | Central Michigan · correct | Ball State +3.5 · wrong | Over 50.5 · wrong |
| Louisiana Tech vs. Georgia Southern · Nov 28, 09:00:00 PT | 3–41 (away–home) | Louisiana Tech 26.0 · Georgia Southern 27.6 · <details><summary>Earlier score forecast</summary>Louisiana Tech 27.4 · Georgia Southern 26.3 · Louisiana Tech 62.1% · Earlier score model · V148 football ridge, local score distribution</details> | Georgia Southern · correct | Georgia Southern -1.5 · correct | Over 52.5 · wrong |
| Illinois vs. Northwestern · Nov 28, 09:30:00 PT | 17–31 (away–home) | Illinois 21.2 · Northwestern 27.5 · <details><summary>Earlier score forecast</summary>Illinois 22.0 · Northwestern 27.2 · Northwestern 64.6% · Earlier score model · V148 football ridge, local score distribution</details> | Northwestern · correct | Northwestern -4.5 · correct | Under 47.5 · wrong |
| LSU vs. Arkansas · Nov 28, 09:45:00 PT | 25–10 (away–home) | LSU 33.3 · Arkansas 18.3 · <details><summary>Earlier score forecast</summary>LSU 30.0 · Arkansas 21.3 · LSU 71.7% · Earlier score model · V148 football ridge, local score distribution</details> | LSU · correct | LSU -14.5 · correct | Under 50.5 · correct |
| Florida Atlantic vs. East Carolina · Nov 28, 10:00:00 PT | 42–16 (away–home) | Florida Atlantic 27.6 · East Carolina 30.3 · <details><summary>Earlier score forecast</summary>Florida Atlantic 26.4 · East Carolina 33.3 · East Carolina 62.7% · Earlier score model · V148 football ridge, local score distribution</details> | East Carolina · wrong | East Carolina -2.5 · wrong | Under 57.5 · wrong |
| Kennesaw State vs. Western Kentucky · Nov 28, 10:00:00 PT | 35–31 (away–home) | Kennesaw State 29.2 · Western Kentucky 26.1 · <details><summary>Earlier score forecast</summary>Kennesaw State 26.3 · Western Kentucky 27.9 · Kennesaw State 53.1% · Earlier score model · V148 football ridge, local score distribution</details> | Kennesaw State · correct | Western Kentucky +4.5 · correct | Over 54.5 · correct |
| Marshall vs. UL Monroe · Nov 28, 10:00:00 PT | 27–17 (away–home) | Marshall 30.1 · UL Monroe 22.7 · <details><summary>Earlier score forecast</summary>Marshall 30.4 · UL Monroe 21.4 · Marshall 71.4% · Earlier score model · V148 football ridge, local score distribution</details> | Marshall · correct | Marshall -6.5 · correct | Under 50.5 · correct |
| Southern Miss vs. Old Dominion · Nov 28, 10:00:00 PT | 27–10 (away–home) | Southern Miss 22.9 · Old Dominion 26.7 · <details><summary>Earlier score forecast</summary>Southern Miss 22.0 · Old Dominion 30.4 · Old Dominion 68.6% · Earlier score model · V148 football ridge, local score distribution</details> | Old Dominion · wrong | Old Dominion -3.5 · wrong | Over 48.5 · wrong |
| UCF vs. Colorado · Nov 28, 11:00:00 PT | 28–47 (away–home) | UCF 22.1 · Colorado 24.9 · <details><summary>Earlier score forecast</summary>UCF 26.2 · Colorado 24.3 · UCF 57.8% · Earlier score model · V148 football ridge, local score distribution</details> | Colorado · correct | Colorado -2.5 · correct | Over 45.5 · correct |
| Kansas State vs. Iowa State · Nov 28, 11:00:00 PT | 20–38 (away–home) | Kansas State 23.0 · Iowa State 29.4 · <details><summary>Earlier score forecast</summary>Kansas State 24.1 · Iowa State 31.0 · Iowa State 59.3% · Earlier score model · V148 football ridge, local score distribution</details> | Iowa State · correct | Kansas State +6.5 · wrong | Over 51.5 · correct |
| Army vs. Rice · Nov 28, 11:00:00 PT | 35–17 (away–home) | Army 25.5 · Rice 21.2 · <details><summary>Earlier score forecast</summary>Army 32.4 · Rice 18.8 · Army 83.9% · Earlier score model · V148 football ridge, local score distribution</details> | Army · correct | Rice +4.5 · wrong | Over 47.5 · correct |
| Coastal Carolina vs. James Madison · Nov 28, 11:00:00 PT | 10–66 (away–home) | Coastal Carolina 18.3 · James Madison 36.8 · <details><summary>Earlier score forecast</summary>Coastal Carolina 16.6 · James Madison 39.5 · James Madison 94.1% · Earlier score model · V148 football ridge, local score distribution</details> | James Madison · correct | James Madison -17.5 · correct | Over 54.5 · correct |
| Louisiana vs. Georgia State · Nov 28, 11:00:00 PT | 40–38 (away–home) | Louisiana 29.8 · Georgia State 25.3 · <details><summary>Earlier score forecast</summary>Louisiana 30.4 · Georgia State 27.5 · Louisiana 57.8% · Earlier score model · V148 football ridge, local score distribution</details> | Louisiana · correct | Louisiana -3.5 · wrong | Under 56.5 · wrong |
| Liberty vs. Missouri State · Nov 28, 11:00:00 PT | 52–29 (away–home) | Liberty 36.7 · Missouri State 17.5 · <details><summary>Earlier score forecast</summary>Liberty 32.8 · Missouri State 20.0 · Liberty 83.5% · Earlier score model · V148 football ridge, local score distribution</details> | Liberty · correct | Missouri State +20.5 · wrong | Under 52.5 · wrong |
| Sam Houston vs. Florida International · Nov 28, 11:00:00 PT | 16–28 (away–home) | Sam Houston 15.5 · Florida International 27.5 · <details><summary>Earlier score forecast</summary>Sam Houston 16.2 · Florida International 26.6 · Florida International 75.2% · Earlier score model · V148 football ridge, local score distribution</details> | Florida International · correct | Sam Houston +13.5 · correct | Under 41.5 · wrong |
| New Mexico State vs. Middle Tennessee · Nov 28, 11:00:00 PT | 35–49 (away–home) | New Mexico State 24.3 · Middle Tennessee 28.1 · <details><summary>Earlier score forecast</summary>New Mexico State 26.0 · Middle Tennessee 28.0 · New Mexico State 50.6% · Earlier score model · V148 football ridge, local score distribution</details> | Middle Tennessee · correct | New Mexico State +4.5 · wrong | Under 51.5 · wrong |
| South Carolina vs. Clemson · Nov 28, 12:00:00 PT | 17–21 (away–home) | South Carolina 25.1 · Clemson 18.8 · <details><summary>Earlier score forecast</summary>South Carolina 23.6 · Clemson 23.3 · South Carolina 50.0% · Earlier score model · V148 football ridge, local score distribution</details> | South Carolina · wrong | Clemson +7.5 · correct | Under 43.5 · correct |
| Virginia vs. Virginia Tech · Nov 28, 12:00:00 PT | 37–13 (away–home) | Virginia 24.8 · Virginia Tech 26.6 · <details><summary>Earlier score forecast</summary>Virginia 26.4 · Virginia Tech 25.4 · Virginia 62.1% · Earlier score model · V148 football ridge, local score distribution</details> | Virginia Tech · wrong | Virginia Tech -1.5 · wrong | Over 48.5 · correct |
| Troy vs. Arkansas State · Nov 28, 12:00:00 PT | 7–21 (away–home) | Troy 22.5 · Arkansas State 26.5 · <details><summary>Earlier score forecast</summary>Troy 23.9 · Arkansas State 24.7 · Arkansas State 54.0% · Earlier score model · V148 football ridge, local score distribution</details> | Arkansas State · correct | Arkansas State -3.5 · correct | Under 47.5 · correct |
| Georgia Tech vs. Georgia · Nov 28, 12:30:00 PT | 0–63 (away–home) | Georgia Tech 8.3 · Georgia 47.5 · <details><summary>Earlier score forecast</summary>Georgia Tech 12.8 · Georgia 42.2 · Georgia 98.4% · Earlier score model · V148 football ridge, local score distribution</details> | Georgia · correct | Georgia -36.5 · correct | Over 55.5 · correct |
| Cincinnati vs. BYU · Nov 28, 12:30:00 PT | 10–42 (away–home) | Cincinnati 18.1 · BYU 35.9 · <details><summary>Earlier score forecast</summary>Cincinnati 18.2 · BYU 33.6 · BYU 84.5% · Earlier score model · V148 football ridge, local score distribution</details> | BYU · correct | BYU -17.5 · correct | Over 53.5 · wrong |
| Duke vs. Wake Forest · Nov 28, 12:30:00 PT | 7–31 (away–home) | Duke 19.6 · Wake Forest 36.1 · <details><summary>Earlier score forecast</summary>Duke 21.4 · Wake Forest 32.9 · Wake Forest 74.8% · Earlier score model · V148 football ridge, local score distribution</details> | Wake Forest · correct | Wake Forest -14.5 · correct | Under 54.5 · correct |
| SMU vs. Stanford · Nov 28, 12:30:00 PT | 34–35 (away–home) | SMU 33.2 · Stanford 26.7 · <details><summary>Earlier score forecast</summary>SMU 35.4 · Stanford 21.7 · SMU 83.9% · Earlier score model · V148 football ridge, local score distribution</details> | SMU · wrong | Stanford +7.5 · correct | Over 59.5 · correct |
| Penn State vs. Maryland · Nov 28, 12:30:00 PT | 27–26 (away–home) | Penn State 28.8 · Maryland 19.7 · <details><summary>Earlier score forecast</summary>Penn State 33.5 · Maryland 20.1 · Penn State 83.9% · Earlier score model · V148 football ridge, local score distribution</details> | Penn State · correct | Maryland +9.5 · correct | Over 45.5 · correct |
| USC vs. UCLA · Nov 28, 12:30:00 PT | 45–10 (away–home) | USC 25.1 · UCLA 21.5 · <details><summary>Earlier score forecast</summary>USC 24.5 · UCLA 27.5 · UCLA 54.3% · Earlier score model · V148 football ridge, local score distribution</details> | USC · correct | UCLA +4.5 · wrong | Under 45.5 · wrong |
| Tulane vs. South Florida · Nov 28, 12:30:00 PT | 24–34 (away–home) | Tulane 19.1 · South Florida 26.7 · <details><summary>Earlier score forecast</summary>Tulane 19.3 · South Florida 28.3 · South Florida 72.7% · Earlier score model · V148 football ridge, local score distribution</details> | South Florida · correct | South Florida -6.5 · correct | Under 45.5 · wrong |
| UTEP vs. Northern Illinois · Nov 28, 12:30:00 PT | 24–31 (away–home) | UTEP 23.3 · Northern Illinois 29.4 · <details><summary>Earlier score forecast</summary>UTEP 23.3 · Northern Illinois 27.8 · Northern Illinois 59.0% · Earlier score model · V148 football ridge, local score distribution</details> | Northern Illinois · correct | Northern Illinois -4.5 · correct | Under 50.5 · wrong |
| Massachusetts vs. Bowling Green · Nov 28, 12:30:00 PT | 16–13 (away–home) | Massachusetts 19.3 · Bowling Green 23.5 · <details><summary>Earlier score forecast</summary>Massachusetts 21.8 · Bowling Green 27.0 · Bowling Green 66.1% · Earlier score model · V148 football ridge, local score distribution</details> | Bowling Green · wrong | Bowling Green -3.5 · wrong | Over 38.5 · wrong |
| Jacksonville State vs. Delaware · Nov 28, 12:30:00 PT | 28–14 (away–home) | Jacksonville State 26.9 · Delaware 30.2 · <details><summary>Earlier score forecast</summary>Jacksonville State 30.0 · Delaware 27.1 · Jacksonville State 57.1% · Earlier score model · V148 football ridge, local score distribution</details> | Delaware · wrong | Delaware -2.5 · wrong | Over 57.5 · wrong |
| UAB vs. North Texas · Nov 28, 13:00:00 PT | 8–23 (away–home) | UAB 21.1 · North Texas 24.7 · <details><summary>Earlier score forecast</summary>UAB 22.7 · North Texas 40.7 · North Texas 90.1% · Earlier score model · V148 football ridge, local score distribution</details> | North Texas · correct | North Texas -2.5 · correct | Under 46.5 · correct |
| Oklahoma vs. Missouri · Nov 28, 13:15:00 PT | 34–31 (away–home) | Oklahoma 21.8 · Missouri 20.8 · <details><summary>Earlier score forecast</summary>Oklahoma 21.0 · Missouri 24.4 · Missouri 68.3% · Earlier score model · V148 football ridge, local score distribution</details> | Missouri · wrong | Oklahoma +1.5 · correct | Under 42.5 · wrong |
| Michigan State vs. Rutgers · Nov 28, 13:15:00 PT | 25–21 (away–home) | Michigan State 24.6 · Rutgers 22.4 · <details><summary>Earlier score forecast</summary>Michigan State 27.1 · Rutgers 25.0 · Michigan State 59.6% · Earlier score model · V148 football ridge, local score distribution</details> | Michigan State · correct | Rutgers +2.5 · wrong | Under 46.5 · correct |
| Boise State vs. Colorado State · Nov 28, 15:00:00 PT | 49–28 (away–home) | Boise State 49.3 · Colorado State 28.4 · <details><summary>Earlier score forecast</summary>Boise State 48.1 · Colorado State 24.1 · Boise State 93.8% · Earlier score model · V148 football ridge, local score distribution</details> | Boise State · correct | Colorado State +21.5 · correct | Over 77.5 · wrong |
| Kansas vs. Oklahoma State · Nov 28, 15:15:00 PT | 47–49 (away–home) | Kansas 28.7 · Oklahoma State 36.6 · <details><summary>Earlier score forecast</summary>Kansas 29.3 · Oklahoma State 33.5 · Oklahoma State 59.0% · Earlier score model · V148 football ridge, local score distribution</details> | Oklahoma State · correct | Oklahoma State -5.5 · wrong | Over 66.5 · correct |
| San Diego State vs. Washington State · Nov 28, 15:30:00 PT | 14–20 (away–home) | San Diego State 22.2 · Washington State 25.7 · <details><summary>Earlier score forecast</summary>San Diego State 21.4 · Washington State 28.4 · Washington State 69.6% · Earlier score model · V148 football ridge, local score distribution</details> | Washington State · correct | San Diego State +3.5 · wrong | Under 46.5 · correct |
| Tennessee vs. Vanderbilt · Nov 28, 16:00:00 PT | 26–12 (away–home) | Tennessee 28.5 · Vanderbilt 15.6 · <details><summary>Earlier score forecast</summary>Tennessee 31.3 · Vanderbilt 19.0 · Tennessee 79.2% · Earlier score model · V148 football ridge, local score distribution</details> | Tennessee · correct | Vanderbilt +13.5 · wrong | Under 42.5 · correct |
| Purdue vs. Indiana · Nov 28, 16:00:00 PT | 14–41 (away–home) | Purdue 14.8 · Indiana 38.3 · <details><summary>Earlier score forecast</summary>Purdue 11.2 · Indiana 40.8 · Indiana 98.4% · Earlier score model · V148 football ridge, local score distribution</details> | Indiana · correct | Indiana -23.5 · correct | Over 53.5 · correct |
| Auburn vs. Alabama · Nov 28, 16:30:00 PT | 30–23 (away–home) | Auburn 19.4 · Alabama 34.0 · <details><summary>Earlier score forecast</summary>Auburn 16.5 · Alabama 34.1 · Alabama 87.9% · Earlier score model · V148 football ridge, local score distribution</details> | Alabama · wrong | Alabama -13.5 · wrong | Under 53.5 · correct |
| Pittsburgh vs. California · Nov 28, 16:30:00 PT | 17–41 (away–home) | Pittsburgh 29.1 · California 19.9 · <details><summary>Earlier score forecast</summary>Pittsburgh 30.7 · California 19.7 · Pittsburgh 77.6% · Earlier score model · V148 football ridge, local score distribution</details> | Pittsburgh · wrong | California +9.5 · correct | Under 46.5 · wrong |
| Washington vs. Oregon · Nov 28, 16:30:00 PT | 33–27 (away–home) | Washington 18.9 · Oregon 33.7 · <details><summary>Earlier score forecast</summary>Washington 18.8 · Oregon 32.6 · Oregon 80.7% · Earlier score model · V148 football ridge, local score distribution</details> | Oregon · wrong | Oregon -13.5 · wrong | Over 51.5 · correct |
| Arizona State vs. Arizona · Nov 28, 18:00:00 PT | 21–42 (away–home) | Arizona State 21.7 · Arizona 32.3 · <details><summary>Earlier score forecast</summary>Arizona State 21.8 · Arizona 32.3 · Arizona 70.2% · Earlier score model · V148 football ridge, local score distribution</details> | Arizona · correct | Arizona -9.5 · correct | Over 52.5 · correct |
| Nevada vs. UNLV · Nov 28, 18:00:00 PT | 14–34 (away–home) | Nevada 20.3 · UNLV 25.6 · <details><summary>Earlier score forecast</summary>Nevada 20.0 · UNLV 30.2 · UNLV 72.0% · Earlier score model · V148 football ridge, local score distribution</details> | UNLV · correct | UNLV -3.5 · correct | Under 44.5 · wrong |
| Baylor vs. Houston · Nov 28, 18:30:00 PT | 27–30 (away–home) | Baylor 25.8 · Houston 30.9 · <details><summary>Earlier score forecast</summary>Baylor 24.4 · Houston 29.2 · Houston 59.3% · Earlier score model · V148 football ridge, local score distribution</details> | Houston · correct | Baylor +3.5 · correct | Under 57.5 · correct |
| Texas State vs. Utah State · Nov 28, 18:30:00 PT | 31–37 (away–home) | Texas State 30.7 · Utah State 23.6 · <details><summary>Earlier score forecast</summary>Texas State 29.6 · Utah State 25.0 · Texas State 59.6% · Earlier score model · V148 football ridge, local score distribution</details> | Texas State · wrong | Utah State +7.5 · correct | Under 52.5 · wrong |
| Oregon State vs. Fresno State · Nov 28, 19:00:00 PT | 38–10 (away–home) | Oregon State 28.3 · Fresno State 30.7 · <details><summary>Earlier score forecast</summary>Oregon State 25.5 · Fresno State 29.9 · Fresno State 57.8% · Earlier score model · V148 football ridge, local score distribution</details> | Fresno State · wrong | Fresno State -1.5 · wrong | Over 59.5 · wrong |
| Sacramento State vs. Hawai&#x27;i · Nov 28, 20:00:00 PT | 13–16 (away–home) | Sacramento State 13.3 · Hawai&#x27;i 28.0 · <details><summary>Earlier score forecast</summary>Sacramento State 12.1 · Hawai&#x27;i 35.2 · Hawai&#x27;i 93.8% · Earlier score model · V148 football ridge, local score distribution</details> | Hawai&#x27;i · correct | Hawai&#x27;i -13.5 · wrong | Under 39.5 · correct |

<details><summary>Forecast clocks, market quote and issue times, model IDs and exact-pair proof for each game</summary>

| Game | Market | Policy / score source | Quote, PT | Issued, PT | Market evidence |
|---|---|---|---|---|---|
| Kent State vs. Eastern Michigan | Score forecast | V148 football ridge, local score distribution | Input Nov 24, 15:00:00 PT | — | archived pregame-input replay |
| Kent State vs. Eastern Michigan | Winner | forecast-only preseason stack | Nov 24, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kent State vs. Eastern Michigan | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 24, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kent State vs. Eastern Michigan | Total | team_h84_s8_m2 | Nov 24, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Miami (OH) vs. Western Michigan | Score forecast | V148 football ridge, local score distribution | Input Nov 24, 15:00:00 PT | — | archived pregame-input replay |
| Miami (OH) vs. Western Michigan | Winner | forecast-only preseason stack | Nov 24, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Miami (OH) vs. Western Michigan | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 24, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Miami (OH) vs. Western Michigan | Total | team_h84_s8_m2 | Nov 24, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| TCU vs. Texas Tech | Score forecast | V148 football ridge, local score distribution | Input Nov 26, 16:00:00 PT | — | archived pregame-input replay |
| TCU vs. Texas Tech | Winner | forecast-only preseason stack | Nov 26, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| TCU vs. Texas Tech | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 26, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| TCU vs. Texas Tech | Total | team_h84_s8_m2 | Nov 26, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Mississippi State vs. Ole Miss | Score forecast | V148 football ridge, local score distribution | Input Nov 27, 08:00:00 PT | — | archived pregame-input replay |
| Mississippi State vs. Ole Miss | Winner | forecast-only preseason stack | Nov 27, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Mississippi State vs. Ole Miss | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 27, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Mississippi State vs. Ole Miss | Total | team_h84_s8_m2 | Nov 27, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Nebraska vs. Iowa | Score forecast | V160 eight-game football team scores | Input Nov 22, 16:00:00 PT | — | chronological held-week reconstruction |
| Nebraska vs. Iowa | Winner | forecast-only preseason stack | Nov 27, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Nebraska vs. Iowa | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 27, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Nebraska vs. Iowa | Total | team_h84_s8_m2 | Nov 27, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tulsa vs. UTSA | Score forecast | V148 football ridge, local score distribution | Input Nov 27, 08:00:00 PT | — | archived pregame-input replay |
| Tulsa vs. UTSA | Winner | forecast-only preseason stack | Nov 27, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tulsa vs. UTSA | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 27, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tulsa vs. UTSA | Total | team_h84_s8_m2 | Nov 27, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Buffalo vs. Akron | Score forecast | V148 football ridge, local score distribution | Input Nov 27, 08:00:00 PT | — | archived pregame-input replay |
| Buffalo vs. Akron | Winner | forecast-only preseason stack | Nov 27, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Buffalo vs. Akron | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 27, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Buffalo vs. Akron | Total | team_h84_s8_m2 | Nov 27, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Toledo vs. Ohio | Score forecast | V148 football ridge, local score distribution | Input Nov 27, 08:00:00 PT | — | archived pregame-input replay |
| Toledo vs. Ohio | Winner | forecast-only preseason stack | Nov 27, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Toledo vs. Ohio | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 27, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Toledo vs. Ohio | Total | team_h84_s8_m2 | Nov 27, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| App State vs. South Alabama | Score forecast | V148 football ridge, local score distribution | Input Nov 27, 11:00:00 PT | — | archived pregame-input replay |
| App State vs. South Alabama | Winner | forecast-only preseason stack | Nov 27, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| App State vs. South Alabama | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 27, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| App State vs. South Alabama | Total | team_h84_s8_m2 | Nov 27, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida vs. Florida State | Score forecast | V148 football ridge, local score distribution | Input Nov 27, 11:30:00 PT | — | archived pregame-input replay |
| Florida vs. Florida State | Winner | forecast-only preseason stack | Nov 27, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida vs. Florida State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 27, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida vs. Florida State | Total | team_h84_s8_m2 | Nov 27, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Temple vs. Memphis | Score forecast | V148 football ridge, local score distribution | Input Nov 27, 11:30:00 PT | — | archived pregame-input replay |
| Temple vs. Memphis | Winner | forecast-only preseason stack | Nov 27, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Temple vs. Memphis | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 27, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Temple vs. Memphis | Total | team_h84_s8_m2 | Nov 27, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| North Dakota State vs. San José State | Score forecast | V148 football ridge, local score distribution | Input Nov 27, 11:30:00 PT | — | archived pregame-input replay |
| North Dakota State vs. San José State | Winner | forecast-only preseason stack | Nov 27, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Dakota State vs. San José State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 27, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Dakota State vs. San José State | Total | team_h84_s8_m2 | Nov 27, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Air Force vs. New Mexico | Score forecast | V148 football ridge, local score distribution | Input Nov 27, 12:30:00 PT | — | archived pregame-input replay |
| Air Force vs. New Mexico | Winner | forecast-only preseason stack | Nov 27, 13:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Air Force vs. New Mexico | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 27, 13:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Air Force vs. New Mexico | Total | team_h84_s8_m2 | Nov 27, 13:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Texas vs. Texas A&amp;M | Score forecast | V148 football ridge, local score distribution | Input Nov 27, 15:30:00 PT | — | archived pregame-input replay |
| Texas vs. Texas A&amp;M | Winner | forecast-only preseason stack | Nov 27, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas vs. Texas A&amp;M | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 27, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas vs. Texas A&amp;M | Total | team_h84_s8_m2 | Nov 27, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Minnesota vs. Wisconsin | Score forecast | V148 football ridge, local score distribution | Input Nov 27, 15:30:00 PT | — | archived pregame-input replay |
| Minnesota vs. Wisconsin | Winner | forecast-only preseason stack | Nov 27, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Minnesota vs. Wisconsin | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 27, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Minnesota vs. Wisconsin | Total | team_h84_s8_m2 | Nov 27, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| West Virginia vs. Utah | Score forecast | V148 football ridge, local score distribution | Input Nov 27, 17:00:00 PT | — | archived pregame-input replay |
| West Virginia vs. Utah | Winner | forecast-only preseason stack | Nov 27, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| West Virginia vs. Utah | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 27, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| West Virginia vs. Utah | Total | team_h84_s8_m2 | Nov 27, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisville vs. Kentucky | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 08:00:00 PT | — | archived pregame-input replay |
| Louisville vs. Kentucky | Winner | forecast-only preseason stack | Nov 28, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisville vs. Kentucky | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisville vs. Kentucky | Total | team_h84_s8_m2 | Nov 28, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Boston College vs. Miami | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 08:00:00 PT | — | archived pregame-input replay |
| Boston College vs. Miami | Winner | forecast-only preseason stack | Nov 28, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Boston College vs. Miami | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Boston College vs. Miami | Total | team_h84_s8_m2 | Nov 28, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| NC State vs. North Carolina | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 08:00:00 PT | — | archived pregame-input replay |
| NC State vs. North Carolina | Winner | forecast-only preseason stack | Nov 28, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| NC State vs. North Carolina | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| NC State vs. North Carolina | Total | team_h84_s8_m2 | Nov 28, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Notre Dame vs. Syracuse | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 08:00:00 PT | — | archived pregame-input replay |
| Notre Dame vs. Syracuse | Winner | forecast-only preseason stack | Nov 28, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Notre Dame vs. Syracuse | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Notre Dame vs. Syracuse | Total | team_h84_s8_m2 | Nov 28, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Michigan vs. Ohio State | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 08:00:00 PT | — | archived pregame-input replay |
| Michigan vs. Ohio State | Winner | forecast-only preseason stack | Nov 28, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Michigan vs. Ohio State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Michigan vs. Ohio State | Total | team_h84_s8_m2 | Nov 28, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UConn vs. Wyoming | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 08:00:00 PT | — | archived pregame-input replay |
| UConn vs. Wyoming | Winner | forecast-only preseason stack | Nov 28, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UConn vs. Wyoming | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UConn vs. Wyoming | Total | team_h84_s8_m2 | Nov 28, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Navy vs. Charlotte | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 08:00:00 PT | — | archived pregame-input replay |
| Navy vs. Charlotte | Winner | forecast-only preseason stack | Nov 28, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Navy vs. Charlotte | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Navy vs. Charlotte | Total | team_h84_s8_m2 | Nov 28, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Central Michigan vs. Ball State | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 08:00:00 PT | — | archived pregame-input replay |
| Central Michigan vs. Ball State | Winner | forecast-only preseason stack | Nov 28, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Central Michigan vs. Ball State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Central Michigan vs. Ball State | Total | team_h84_s8_m2 | Nov 28, 08:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Louisiana Tech vs. Georgia Southern | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 08:00:00 PT | — | archived pregame-input replay |
| Louisiana Tech vs. Georgia Southern | Winner | forecast-only preseason stack | Nov 28, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisiana Tech vs. Georgia Southern | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisiana Tech vs. Georgia Southern | Total | team_h84_s8_m2 | Nov 28, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Illinois vs. Northwestern | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 08:30:00 PT | — | archived pregame-input replay |
| Illinois vs. Northwestern | Winner | forecast-only preseason stack | Nov 28, 09:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Illinois vs. Northwestern | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 09:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Illinois vs. Northwestern | Total | team_h84_s8_m2 | Nov 28, 09:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| LSU vs. Arkansas | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 08:45:00 PT | — | archived pregame-input replay |
| LSU vs. Arkansas | Winner | forecast-only preseason stack | Nov 28, 09:30:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| LSU vs. Arkansas | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 09:30:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| LSU vs. Arkansas | Total | team_h84_s8_m2 | Nov 28, 09:30:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Florida Atlantic vs. East Carolina | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 09:00:00 PT | — | archived pregame-input replay |
| Florida Atlantic vs. East Carolina | Winner | forecast-only preseason stack | Nov 28, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida Atlantic vs. East Carolina | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Florida Atlantic vs. East Carolina | Total | team_h84_s8_m2 | Nov 28, 09:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Kennesaw State vs. Western Kentucky | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 09:00:00 PT | — | archived pregame-input replay |
| Kennesaw State vs. Western Kentucky | Winner | forecast-only preseason stack | Nov 28, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kennesaw State vs. Western Kentucky | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 09:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Kennesaw State vs. Western Kentucky | Total | team_h84_s8_m2 | Nov 28, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Marshall vs. UL Monroe | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 09:00:00 PT | — | archived pregame-input replay |
| Marshall vs. UL Monroe | Winner | forecast-only preseason stack | Nov 28, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Marshall vs. UL Monroe | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Marshall vs. UL Monroe | Total | team_h84_s8_m2 | Nov 28, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Southern Miss vs. Old Dominion | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 09:00:00 PT | — | archived pregame-input replay |
| Southern Miss vs. Old Dominion | Winner | forecast-only preseason stack | Nov 28, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Southern Miss vs. Old Dominion | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 09:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Southern Miss vs. Old Dominion | Total | team_h84_s8_m2 | Nov 28, 09:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UCF vs. Colorado | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 10:00:00 PT | — | archived pregame-input replay |
| UCF vs. Colorado | Winner | forecast-only preseason stack | Nov 28, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UCF vs. Colorado | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UCF vs. Colorado | Total | team_h84_s8_m2 | Nov 28, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kansas State vs. Iowa State | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 10:00:00 PT | — | archived pregame-input replay |
| Kansas State vs. Iowa State | Winner | forecast-only preseason stack | Nov 28, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kansas State vs. Iowa State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kansas State vs. Iowa State | Total | team_h84_s8_m2 | Nov 28, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Army vs. Rice | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 10:00:00 PT | — | archived pregame-input replay |
| Army vs. Rice | Winner | forecast-only preseason stack | Nov 28, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| Army vs. Rice | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 10:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Army vs. Rice | Total | team_h84_s8_m2 | Nov 28, 10:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Coastal Carolina vs. James Madison | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 10:00:00 PT | — | archived pregame-input replay |
| Coastal Carolina vs. James Madison | Winner | forecast-only preseason stack | Nov 28, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Coastal Carolina vs. James Madison | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Coastal Carolina vs. James Madison | Total | team_h84_s8_m2 | Nov 28, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisiana vs. Georgia State | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 10:00:00 PT | — | archived pregame-input replay |
| Louisiana vs. Georgia State | Winner | forecast-only preseason stack | Nov 28, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisiana vs. Georgia State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisiana vs. Georgia State | Total | team_h84_s8_m2 | Nov 28, 10:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Liberty vs. Missouri State | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 10:00:00 PT | — | archived pregame-input replay |
| Liberty vs. Missouri State | Winner | forecast-only preseason stack | Nov 28, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Liberty vs. Missouri State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Liberty vs. Missouri State | Total | team_h84_s8_m2 | Nov 28, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Sam Houston vs. Florida International | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 10:00:00 PT | — | archived pregame-input replay |
| Sam Houston vs. Florida International | Winner | forecast-only preseason stack | Nov 28, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| Sam Houston vs. Florida International | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 10:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Sam Houston vs. Florida International | Total | team_h84_s8_m2 | Nov 28, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Mexico State vs. Middle Tennessee | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 10:00:00 PT | — | archived pregame-input replay |
| New Mexico State vs. Middle Tennessee | Winner | forecast-only preseason stack | Nov 28, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| New Mexico State vs. Middle Tennessee | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 10:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| New Mexico State vs. Middle Tennessee | Total | team_h84_s8_m2 | Nov 28, 10:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Carolina vs. Clemson | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 11:00:00 PT | — | archived pregame-input replay |
| South Carolina vs. Clemson | Winner | forecast-only preseason stack | Nov 28, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Carolina vs. Clemson | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| South Carolina vs. Clemson | Total | team_h84_s8_m2 | Nov 28, 11:45:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Virginia vs. Virginia Tech | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 11:00:00 PT | — | archived pregame-input replay |
| Virginia vs. Virginia Tech | Winner | forecast-only preseason stack | Nov 28, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Virginia vs. Virginia Tech | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Virginia vs. Virginia Tech | Total | team_h84_s8_m2 | Nov 28, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Troy vs. Arkansas State | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 11:00:00 PT | — | archived pregame-input replay |
| Troy vs. Arkansas State | Winner | forecast-only preseason stack | Nov 28, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Troy vs. Arkansas State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Troy vs. Arkansas State | Total | team_h84_s8_m2 | Nov 28, 11:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia Tech vs. Georgia | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 11:30:00 PT | — | archived pregame-input replay |
| Georgia Tech vs. Georgia | Winner | forecast-only preseason stack | Nov 28, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia Tech vs. Georgia | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Georgia Tech vs. Georgia | Total | team_h84_s8_m2 | Nov 28, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Cincinnati vs. BYU | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 11:30:00 PT | — | archived pregame-input replay |
| Cincinnati vs. BYU | Winner | forecast-only preseason stack | Nov 28, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Cincinnati vs. BYU | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Cincinnati vs. BYU | Total | team_h84_s8_m2 | Nov 28, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Duke vs. Wake Forest | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 11:30:00 PT | — | archived pregame-input replay |
| Duke vs. Wake Forest | Winner | forecast-only preseason stack | Nov 28, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Duke vs. Wake Forest | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Duke vs. Wake Forest | Total | team_h84_s8_m2 | Nov 28, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| SMU vs. Stanford | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 11:30:00 PT | — | archived pregame-input replay |
| SMU vs. Stanford | Winner | forecast-only preseason stack | Nov 28, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| SMU vs. Stanford | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| SMU vs. Stanford | Total | team_h84_s8_m2 | Nov 28, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Penn State vs. Maryland | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 11:30:00 PT | — | archived pregame-input replay |
| Penn State vs. Maryland | Winner | forecast-only preseason stack | Nov 28, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Penn State vs. Maryland | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Penn State vs. Maryland | Total | team_h84_s8_m2 | Nov 28, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| USC vs. UCLA | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 11:30:00 PT | — | archived pregame-input replay |
| USC vs. UCLA | Winner | forecast-only preseason stack | Nov 28, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| USC vs. UCLA | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| USC vs. UCLA | Total | team_h84_s8_m2 | Nov 28, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tulane vs. South Florida | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 11:30:00 PT | — | archived pregame-input replay |
| Tulane vs. South Florida | Winner | forecast-only preseason stack | Nov 28, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tulane vs. South Florida | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tulane vs. South Florida | Total | team_h84_s8_m2 | Nov 28, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UTEP vs. Northern Illinois | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 11:30:00 PT | — | archived pregame-input replay |
| UTEP vs. Northern Illinois | Winner | forecast-only preseason stack | Nov 28, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UTEP vs. Northern Illinois | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| UTEP vs. Northern Illinois | Total | team_h84_s8_m2 | Nov 28, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Massachusetts vs. Bowling Green | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 11:30:00 PT | — | archived pregame-input replay |
| Massachusetts vs. Bowling Green | Winner | forecast-only preseason stack | Nov 28, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Massachusetts vs. Bowling Green | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Massachusetts vs. Bowling Green | Total | team_h84_s8_m2 | Nov 28, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Jacksonville State vs. Delaware | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 11:30:00 PT | — | archived pregame-input replay |
| Jacksonville State vs. Delaware | Winner | forecast-only preseason stack | Nov 28, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Jacksonville State vs. Delaware | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 12:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Jacksonville State vs. Delaware | Total | team_h84_s8_m2 | Nov 28, 12:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UAB vs. North Texas | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 12:00:00 PT | — | archived pregame-input replay |
| UAB vs. North Texas | Winner | forecast-only preseason stack | Nov 28, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UAB vs. North Texas | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UAB vs. North Texas | Total | team_h84_s8_m2 | Nov 28, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oklahoma vs. Missouri | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 12:15:00 PT | — | archived pregame-input replay |
| Oklahoma vs. Missouri | Winner | forecast-only preseason stack | Nov 28, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oklahoma vs. Missouri | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oklahoma vs. Missouri | Total | team_h84_s8_m2 | Nov 28, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Michigan State vs. Rutgers | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 12:15:00 PT | — | archived pregame-input replay |
| Michigan State vs. Rutgers | Winner | forecast-only preseason stack | Nov 28, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Michigan State vs. Rutgers | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Michigan State vs. Rutgers | Total | team_h84_s8_m2 | Nov 28, 13:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Boise State vs. Colorado State | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 14:00:00 PT | — | archived pregame-input replay |
| Boise State vs. Colorado State | Winner | forecast-only preseason stack | Nov 28, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Boise State vs. Colorado State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Boise State vs. Colorado State | Total | team_h84_s8_m2 | Nov 28, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kansas vs. Oklahoma State | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 14:15:00 PT | — | archived pregame-input replay |
| Kansas vs. Oklahoma State | Winner | forecast-only preseason stack | Nov 28, 15:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kansas vs. Oklahoma State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 15:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Kansas vs. Oklahoma State | Total | team_h84_s8_m2 | Nov 28, 15:00:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| San Diego State vs. Washington State | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 14:30:00 PT | — | archived pregame-input replay |
| San Diego State vs. Washington State | Winner | forecast-only preseason stack | Nov 28, 15:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| San Diego State vs. Washington State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 15:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| San Diego State vs. Washington State | Total | team_h84_s8_m2 | Nov 28, 15:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tennessee vs. Vanderbilt | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 15:00:00 PT | — | archived pregame-input replay |
| Tennessee vs. Vanderbilt | Winner | forecast-only preseason stack | Nov 28, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tennessee vs. Vanderbilt | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Tennessee vs. Vanderbilt | Total | team_h84_s8_m2 | Nov 28, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Purdue vs. Indiana | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 15:00:00 PT | — | archived pregame-input replay |
| Purdue vs. Indiana | Winner | forecast-only preseason stack | Nov 28, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Purdue vs. Indiana | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Purdue vs. Indiana | Total | team_h84_s8_m2 | Nov 28, 15:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Auburn vs. Alabama | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 15:30:00 PT | — | archived pregame-input replay |
| Auburn vs. Alabama | Winner | forecast-only preseason stack | Nov 28, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Auburn vs. Alabama | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Auburn vs. Alabama | Total | team_h84_s8_m2 | Nov 28, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Pittsburgh vs. California | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 15:30:00 PT | — | archived pregame-input replay |
| Pittsburgh vs. California | Winner | forecast-only preseason stack | Nov 28, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Pittsburgh vs. California | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Pittsburgh vs. California | Total | team_h84_s8_m2 | Nov 28, 16:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Washington vs. Oregon | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 15:30:00 PT | — | archived pregame-input replay |
| Washington vs. Oregon | Winner | forecast-only preseason stack | Nov 28, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Washington vs. Oregon | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Washington vs. Oregon | Total | team_h84_s8_m2 | Nov 28, 16:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arizona State vs. Arizona | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 17:00:00 PT | — | archived pregame-input replay |
| Arizona State vs. Arizona | Winner | forecast-only preseason stack | Nov 28, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arizona State vs. Arizona | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Arizona State vs. Arizona | Total | team_h84_s8_m2 | Nov 28, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Nevada vs. UNLV | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 17:00:00 PT | — | archived pregame-input replay |
| Nevada vs. UNLV | Winner | forecast-only preseason stack | Nov 28, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Nevada vs. UNLV | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Nevada vs. UNLV | Total | team_h84_s8_m2 | Nov 28, 17:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Baylor vs. Houston | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 17:30:00 PT | — | archived pregame-input replay |
| Baylor vs. Houston | Winner | forecast-only preseason stack | Nov 28, 18:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Baylor vs. Houston | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 18:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Baylor vs. Houston | Total | team_h84_s8_m2 | Nov 28, 18:15:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas State vs. Utah State | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 17:30:00 PT | — | archived pregame-input replay |
| Texas State vs. Utah State | Winner | forecast-only preseason stack | Nov 28, 18:15:00 PT | Retrospective replay | Exact proof verified · cached native opposing-team book |
| Texas State vs. Utah State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 18:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Texas State vs. Utah State | Total | team_h84_s8_m2 | Nov 28, 18:15:00 PT | Retrospective replay | Market-wide exact proof open · cached native exact |
| Oregon State vs. Fresno State | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 18:00:00 PT | — | archived pregame-input replay |
| Oregon State vs. Fresno State | Winner | forecast-only preseason stack | Nov 28, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oregon State vs. Fresno State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Oregon State vs. Fresno State | Total | team_h84_s8_m2 | Nov 28, 18:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Sacramento State vs. Hawai&#x27;i | Score forecast | V148 football ridge, local score distribution | Input Nov 28, 19:00:00 PT | — | archived pregame-input replay |
| Sacramento State vs. Hawai&#x27;i | Winner | forecast-only preseason stack | Nov 28, 19:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Sacramento State vs. Hawai&#x27;i | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Nov 28, 19:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Sacramento State vs. Hawai&#x27;i | Total | team_h84_s8_m2 | Nov 28, 19:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |

| Kent State vs. Eastern Michigan | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 24, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Miami (OH) vs. Western Michigan | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 24, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| TCU vs. Texas Tech | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 26, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Mississippi State vs. Ole Miss | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 27, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Nebraska vs. Iowa | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 27, 08:08:00 PT | — | Archived point preview on superseded kickoff · source held by Dec 4, 15:21:09 PT |
| Tulsa vs. UTSA | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 27, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Buffalo vs. Akron | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 27, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Toledo vs. Ohio | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 27, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| App State vs. South Alabama | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 27, 11:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Florida vs. Florida State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 27, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Temple vs. Memphis | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 27, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| North Dakota State vs. San José State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 27, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Air Force vs. New Mexico | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 27, 12:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Texas vs. Texas A&amp;M | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 27, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Minnesota vs. Wisconsin | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 27, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| West Virginia vs. Utah | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 27, 17:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Louisville vs. Kentucky | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Boston College vs. Miami | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| NC State vs. North Carolina | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Notre Dame vs. Syracuse | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Michigan vs. Ohio State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UConn vs. Wyoming | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Navy vs. Charlotte | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Central Michigan vs. Ball State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Louisiana Tech vs. Georgia Southern | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Illinois vs. Northwestern | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 08:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| LSU vs. Arkansas | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 08:45:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Florida Atlantic vs. East Carolina | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 09:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Kennesaw State vs. Western Kentucky | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 09:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Marshall vs. UL Monroe | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 09:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Southern Miss vs. Old Dominion | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 09:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UCF vs. Colorado | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 10:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Kansas State vs. Iowa State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 10:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Army vs. Rice | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 10:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Coastal Carolina vs. James Madison | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 10:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Louisiana vs. Georgia State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 10:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Liberty vs. Missouri State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 10:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Sam Houston vs. Florida International | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 10:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| New Mexico State vs. Middle Tennessee | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 10:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| South Carolina vs. Clemson | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 11:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Virginia vs. Virginia Tech | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 11:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Troy vs. Arkansas State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 11:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Georgia Tech vs. Georgia | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Cincinnati vs. BYU | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Duke vs. Wake Forest | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| SMU vs. Stanford | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Penn State vs. Maryland | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| USC vs. UCLA | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Tulane vs. South Florida | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UTEP vs. Northern Illinois | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Massachusetts vs. Bowling Green | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Jacksonville State vs. Delaware | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 11:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UAB vs. North Texas | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 12:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Oklahoma vs. Missouri | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 12:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Michigan State vs. Rutgers | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 12:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Boise State vs. Colorado State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 14:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Kansas vs. Oklahoma State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 14:15:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| San Diego State vs. Washington State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 14:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Tennessee vs. Vanderbilt | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Purdue vs. Indiana | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 15:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Auburn vs. Alabama | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Pittsburgh vs. California | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Washington vs. Oregon | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 15:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Arizona State vs. Arizona | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 17:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Nevada vs. UNLV | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 17:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Baylor vs. Houston | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 17:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Texas State vs. Utah State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 17:30:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Oregon State vs. Fresno State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 18:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Sacramento State vs. Hawai&#x27;i | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Nov 28, 19:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |

</details>

Selected model and Kalshi each choose a side on the same contract. The projected scores use the score source shown in the clock table. A missing pair remains in the fixture count.

[All weeks](README.md) · [Previous week](week-12.md) · [Next week](week-14.md)

</details>
