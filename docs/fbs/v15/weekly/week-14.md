# Week 14 · Conference championships

[Open the live cutoff dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Top five with features and decision rules](horizon-top-five.csv) · [Every contract, issue and coverage gap](horizon-fixtures.csv)

| Forecast cutoff | Market | Season-selected policy | Correct / graded | Accuracy | Matched Kalshi | Missing finals | More correct for 70% |
|---|---|---|---:|---:|---:|---:|---:|
| T−5 days | Winner | interactions ExtraTrees from 2020 · 25% football blend | 6/7 | 85.71% | 6/7 | 3 | 0 |
| T−5 days | Spread | book and form ridge from 2020 · 51.5% confidence gate | 5/6 | 83.33% | 3/6 | 4 | 0 |
| T−5 days | Total | book and form ridge from 2020 · score means | 4/6 | 66.67% | 1/6 | 4 | 1 |
| T−1 day | Winner | Joint score law with current and earlier prices | 6/8 | 75.00% | 6/8 | 2 | 0 |
| T−1 day | Spread | Earlier-week native-price gradient boosting · 50% residual correction | 6/8 | 75.00% | 2/8 | 2 | 0 |
| T−1 day | Total | book and form ExtraTrees from 2020 · reverse local curve | 5/8 | 62.50% | 4/8 | 2 | 1 |
| T−1 hour | Winner | football ExtraTrees from 2020 · 55% confidence gate | 6/8 | 75.00% | 6/8 | 2 | 0 |
| T−1 hour | Spread | interactions ExtraTrees from 2020 · global settlement probability | 5/8 | 62.50% | 3/8 | 2 | 1 |
| T−1 hour | Total | book and form ridge from 2020 · 51.5% confidence gate | 7/8 | 87.50% | 7/8 | 2 | 0 |
| Just before T−15 | Winner | forecast-only preseason stack | 8/10 | 80.00% | 8/10 | 0 | 0 |
| Just before T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 6/10 | 60.00% | 6/10 | 0 | 1 |
| Just before T−15 | Total | team_h84_s8_m2 | 4/10 | 40.00% | 7/10 | 0 | 3 |
| Exact T−15 | Winner | forecast-only preseason stack | 8/10 | 80.00% | 8/10 | 0 | 0 |
| Exact T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 6/10 | 60.00% | 6/10 | 0 | 1 |
| Exact T−15 | Total | earlier_season/pooled_opponents/ridge_2016 | 7/10 | 70.00% | 7/10 | 0 | 0 |

Season-selected rules stay fixed across weeks. The top-five file also ranks the policies on each week’s own contracts. Each total uses graded 2026 games and a matched Kalshi reference. Historical model choices are retrospective.

<details><summary>Earlier T−15 release and fixture evidence</summary>

[All weeks](README.md) · [Previous week](week-13.md) · [Next week](week-15.md)

2026-12-04 through 2026-12-05 Pacific · 10 fixtures · 10 finals · NCAA schedule.

| Market, same saved model | Latest at or before T−15 | Matched Kalshi | Exact T−15 | Matched Kalshi |
|---|---:|---:|---:|---:|
| Winner · Preseason winner stack | 8/10 | 8/10 | 8/10 | 8/10 |
| Spread · Confidence-gated joint margin | 6/10 | 6/10 | 6/10 | 6/10 |
| Total · Team scoring residual | 4/10 | 7/10 | 4/10 | 7/10 |


## Registered top five

<details><summary>Latest at or before T−15</summary>

| Market | Rank | Model and policy | Correct / graded | Accuracy | Matched Kalshi |
|---|---:|---|---:|---:|---:|
| Winner | 1 | Team residual adjustment · <code>team residual 0d/2/2</code> | 9/10 | 90.0% | 8/10 |
| Winner | 1 | Team residual adjustment · <code>team residual 0d/8/2</code> | 9/10 | 90.0% | 8/10 |
| Winner | 1 | Team residual adjustment · <code>team residual 28d/2/2</code> | 9/10 | 90.0% | 8/10 |
| Winner | 1 | Team residual adjustment · <code>team residual 84d/2/2</code> | 9/10 | 90.0% | 8/10 |
| Winner | 1 | Team residual adjustment · <code>team_h0_s2_m2</code> | 9/10 | 90.0% | 8/10 |
| Spread | 1 | Archived football probability · <code>s157:0,3,1:-2:3:linear</code> | 8/10 | 80.0% | 6/10 |
| Spread | 1 | Archived football probability · <code>s157:0,4,0:-2:3:linear</code> | 8/10 | 80.0% | 6/10 |
| Spread | 1 | Archived football probability · <code>s157:1,3,0:-2:3:linear</code> | 8/10 | 80.0% | 6/10 |
| Spread | 1 | Archived football probability · <code>chronological T120 / two pure sport families</code> | 8/10 | 80.0% | 6/10 |
| Spread | 1 | Archived football probability · <code>chronological / fixed family majority</code> | 8/10 | 80.0% | 6/10 |
| Total | 1 | Football ridge model · <code>ridge2016_global</code> | 9/10 | 90.0% | 7/10 |
| Total | 1 | Football ridge model · <code>ridge2016_global</code> | 9/10 | 90.0% | 7/10 |
| Total | 1 | Confidence-gated football ridge model · <code>conf_0550_curve__ridge2016_global</code> | 9/10 | 90.0% | 7/10 |
| Total | 1 | Confidence-gated football ridge model · <code>conf_0550_frozen_stack__ridge2016_global</code> | 9/10 | 90.0% | 7/10 |
| Total | 1 | Confidence-gated football ridge model · <code>conf_0600_curve__ridge2016_global</code> | 9/10 | 90.0% | 7/10 |

</details>

<details><summary>Verified exact T−15</summary>

| Market | Rank | Model and policy | Correct / graded | Accuracy | Matched Kalshi |
|---|---:|---|---:|---:|---:|
| Winner | 1 | Team residual adjustment · <code>team residual 0d/2/2</code> | 9/10 | 90.0% | 8/10 |
| Winner | 1 | Team residual adjustment · <code>team residual 0d/8/2</code> | 9/10 | 90.0% | 8/10 |
| Winner | 1 | Team residual adjustment · <code>team residual 28d/2/2</code> | 9/10 | 90.0% | 8/10 |
| Winner | 1 | Team residual adjustment · <code>team residual 84d/2/2</code> | 9/10 | 90.0% | 8/10 |
| Winner | 1 | Team residual adjustment · <code>team_h0_s2_m2</code> | 9/10 | 90.0% | 8/10 |
| Spread | 1 | Archived football probability · <code>s157:0,3,1:-2:3:linear</code> | 8/10 | 80.0% | 6/10 |
| Spread | 1 | Archived football probability · <code>s157:0,4,0:-2:3:linear</code> | 8/10 | 80.0% | 6/10 |
| Spread | 1 | Archived football probability · <code>s157:1,3,0:-2:3:linear</code> | 8/10 | 80.0% | 6/10 |
| Spread | 1 | Archived football probability · <code>chronological T120 / two pure sport families</code> | 8/10 | 80.0% | 6/10 |
| Spread | 1 | Archived football probability · <code>chronological / fixed family majority</code> | 8/10 | 80.0% | 6/10 |
| Total | 1 | Football ridge model · <code>ridge2016_global</code> | 9/10 | 90.0% | 7/10 |
| Total | 1 | Football ridge model · <code>ridge2016_global</code> | 9/10 | 90.0% | 7/10 |
| Total | 1 | Confidence-gated football ridge model · <code>conf_0550_curve__ridge2016_global</code> | 9/10 | 90.0% | 7/10 |
| Total | 1 | Confidence-gated football ridge model · <code>conf_0550_frozen_stack__ridge2016_global</code> | 9/10 | 90.0% | 7/10 |
| Total | 1 | Confidence-gated football ridge model · <code>conf_0600_curve__ridge2016_global</code> | 9/10 | 90.0% | 7/10 |

</details>

Each entry represents a distinct full-season set of signed calls. The dashboard gives input features, policy rules, registration aliases and the number tied at fifth. Scores use held 2026 outcomes. [Live FBS dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Whole-season top five](top-five.csv)

## All games

| Game and kickoff | Final score or status | Reviewed spread-model points and earlier forecast | Winner pick | Signed spread pick | Total pick |
|---|---|---|---|---|---|
| Jacksonville State vs. Liberty · Conference USA Championship · Dec 4, 15:00:00 PT | 20–17 (away–home) | Jacksonville State 26.6 · Liberty 28.2 · <details><summary>Earlier score forecast</summary>Jacksonville State 20.2 · Liberty 30.2 · Liberty 71.4% · Earlier score model · V148 football ridge, local score distribution</details> | Liberty · wrong | Liberty -11.5 · wrong | Over 50.5 · wrong |
| Louisiana Tech vs. Georgia Southern · Sun Belt Championship · Dec 4, 16:06:00 PT | 17–41 (away–home) | Louisiana Tech 29.4 · Georgia Southern 26.5 · <details><summary>Earlier score forecast</summary>Louisiana Tech 28.7 · Georgia Southern 23.4 · Louisiana Tech 66.1% · Earlier score model · V160 eight-game football team scores</details> | Georgia Southern · correct | Louisiana Tech +3.5 · wrong | Under 50.5 · wrong |
| Texas Tech vs. Utah · Edward Jones Big 12 Championship · Dec 4, 17:00:00 PT | 33–34 (away–home) | Texas Tech 26.1 · Utah 30.2 · <details><summary>Earlier score forecast</summary>Texas Tech 26.1 · Utah 29.6 · Utah 54.7% · Earlier score model · V148 football ridge, local score distribution</details> | Utah · correct | Texas Tech +1.5 · correct | Over 62.5 · correct |
| San Diego State vs. Boise State · Pac-12 Championship · Dec 4, 17:00:00 PT | 17–28 (away–home) | San Diego State 22.7 · Boise State 32.2 · <details><summary>Earlier score forecast</summary>San Diego State 21.1 · Boise State 36.1 · Boise State 84.5% · Earlier score model · V148 football ridge, local score distribution</details> | Boise State · correct | San Diego State +17.5 · correct | Over 56.5 · wrong |
| North Dakota State vs. New Mexico · Mountain West Championship · Dec 4, 18:10:00 PT | 27–30 (away–home) | North Dakota State 24.0 · New Mexico 30.5 · <details><summary>Earlier score forecast</summary>North Dakota State 16.7 · New Mexico 20.1 · New Mexico 57.0% · Earlier score model · V160 eight-game football team scores</details> | New Mexico · correct | New Mexico -9.5 · wrong | Under 38.5 · wrong |
| Wake Forest vs. Miami · ACC Championship · Dec 5, 09:00:00 PT | 34–31 (away–home) | Wake Forest 25.3 · Miami 31.3 · <details><summary>Earlier score forecast</summary>Wake Forest 27.8 · Miami 30.9 · Wake Forest 50.0% · Earlier score model · V148 football ridge, local score distribution</details> | Miami · wrong | Wake Forest +3.5 · correct | Over 58.5 · correct |
| Toledo vs. Buffalo · MAC Championship · Dec 5, 09:00:00 PT | 17–16 (away–home) | Toledo 29.0 · Buffalo 26.1 · <details><summary>Earlier score forecast</summary>Toledo 29.3 · Buffalo 19.2 · Toledo 70.5% · Earlier score model · V148 football ridge, local score distribution</details> | Toledo · correct | Toledo -7.5 · wrong | Over 48.5 · wrong |
| Texas vs. Georgia · SEC Championship · Dec 5, 13:00:00 PT | 17–34 (away–home) | Texas 24.9 · Georgia 31.4 · <details><summary>Earlier score forecast</summary>Texas 20.4 · Georgia 28.0 · Georgia 69.9% · Earlier score model · V148 football ridge, local score distribution</details> | Georgia · correct | Georgia -7.5 · correct | Over 43.5 · correct |
| North Texas vs. UTSA · American Championship · Dec 5, 17:00:00 PT | 38–39 (away–home) | North Texas 29.9 · UTSA 26.3 · <details><summary>Earlier score forecast</summary>North Texas 32.9 · UTSA 33.7 · North Texas 51.6% · Earlier score model · V148 football ridge, local score distribution</details> | UTSA · correct | North Texas +4.5 · correct | Over 57.5 · correct |
| UCLA vs. Indiana · Big Ten Championship · Dec 5, 17:00:00 PT | 21–31 (away–home) | UCLA 25.9 · Indiana 29.7 · <details><summary>Earlier score forecast</summary>UCLA 16.0 · Indiana 27.6 · Indiana 79.5% · Earlier score model · V148 football ridge, local score distribution</details> | Indiana · correct | UCLA +14.5 · correct | Under 40.5 · wrong |

<details><summary>Forecast clocks, market quote and issue times, model IDs and exact-pair proof for each game</summary>

| Game | Market | Policy / score source | Quote, PT | Issued, PT | Market evidence |
|---|---|---|---|---|---|
| Jacksonville State vs. Liberty | Score forecast | V148 football ridge, local score distribution | Input Dec 4, 14:00:00 PT | — | archived pregame-input replay |
| Jacksonville State vs. Liberty | Winner | forecast-only preseason stack | Dec 4, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Jacksonville State vs. Liberty | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Dec 4, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Jacksonville State vs. Liberty | Total | team_h84_s8_m2 | Dec 4, 14:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisiana Tech vs. Georgia Southern | Score forecast | V160 eight-game football team scores | Input Nov 29, 16:00:00 PT | — | chronological held-week reconstruction |
| Louisiana Tech vs. Georgia Southern | Winner | forecast-only preseason stack | Dec 4, 15:51:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisiana Tech vs. Georgia Southern | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Dec 4, 15:51:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Louisiana Tech vs. Georgia Southern | Total | team_h84_s8_m2 | Dec 4, 15:51:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas Tech vs. Utah | Score forecast | V148 football ridge, local score distribution | Input Dec 4, 16:00:00 PT | — | archived pregame-input replay |
| Texas Tech vs. Utah | Winner | forecast-only preseason stack | Dec 4, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas Tech vs. Utah | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Dec 4, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas Tech vs. Utah | Total | team_h84_s8_m2 | Dec 4, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| San Diego State vs. Boise State | Score forecast | V148 football ridge, local score distribution | Input Dec 4, 16:00:00 PT | — | archived pregame-input replay |
| San Diego State vs. Boise State | Winner | forecast-only preseason stack | Dec 4, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| San Diego State vs. Boise State | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Dec 4, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| San Diego State vs. Boise State | Total | team_h84_s8_m2 | Dec 4, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Dakota State vs. New Mexico | Score forecast | V160 eight-game football team scores | Input Nov 29, 16:00:00 PT | — | chronological held-week reconstruction |
| North Dakota State vs. New Mexico | Winner | forecast-only preseason stack | Dec 4, 17:55:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Dakota State vs. New Mexico | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Dec 4, 17:55:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Dakota State vs. New Mexico | Total | team_h84_s8_m2 | Dec 4, 17:55:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wake Forest vs. Miami | Score forecast | V148 football ridge, local score distribution | Input Dec 5, 08:00:00 PT | — | archived pregame-input replay |
| Wake Forest vs. Miami | Winner | forecast-only preseason stack | Dec 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wake Forest vs. Miami | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Dec 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Wake Forest vs. Miami | Total | team_h84_s8_m2 | Dec 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Toledo vs. Buffalo | Score forecast | V148 football ridge, local score distribution | Input Dec 5, 08:00:00 PT | — | archived pregame-input replay |
| Toledo vs. Buffalo | Winner | forecast-only preseason stack | Dec 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Toledo vs. Buffalo | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Dec 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Toledo vs. Buffalo | Total | team_h84_s8_m2 | Dec 5, 08:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas vs. Georgia | Score forecast | V148 football ridge, local score distribution | Input Dec 5, 12:00:00 PT | — | archived pregame-input replay |
| Texas vs. Georgia | Winner | forecast-only preseason stack | Dec 5, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas vs. Georgia | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Dec 5, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| Texas vs. Georgia | Total | team_h84_s8_m2 | Dec 5, 12:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Texas vs. UTSA | Score forecast | V148 football ridge, local score distribution | Input Dec 5, 16:00:00 PT | — | archived pregame-input replay |
| North Texas vs. UTSA | Winner | forecast-only preseason stack | Dec 5, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Texas vs. UTSA | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Dec 5, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| North Texas vs. UTSA | Total | team_h84_s8_m2 | Dec 5, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UCLA vs. Indiana | Score forecast | V148 football ridge, local score distribution | Input Dec 5, 16:00:00 PT | — | archived pregame-input replay |
| UCLA vs. Indiana | Winner | forecast-only preseason stack | Dec 5, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UCLA vs. Indiana | Spread | conf_0525_kalshi__joint_margin_a57b871ec2a9 | Dec 5, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |
| UCLA vs. Indiana | Total | team_h84_s8_m2 | Dec 5, 16:45:00 PT | Retrospective replay | Exact proof verified · cached native exact |

| Jacksonville State vs. Liberty | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Dec 4, 14:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Louisiana Tech vs. Georgia Southern | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Dec 4, 15:00:00 PT | — | Archived point preview on superseded kickoff · source held by Dec 4, 15:21:09 PT |
| Texas Tech vs. Utah | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Dec 4, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| San Diego State vs. Boise State | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Dec 4, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| North Dakota State vs. New Mexico | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Dec 4, 17:00:00 PT | — | Archived point preview on superseded kickoff · source held by Dec 4, 15:21:09 PT |
| Wake Forest vs. Miami | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Dec 5, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Toledo vs. Buffalo | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Dec 5, 08:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| Texas vs. Georgia | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Dec 5, 12:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| North Texas vs. UTSA | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Dec 5, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |
| UCLA vs. Indiana | Reviewed spread component | Joint148 book_form extra_trees since 2020 | Dec 5, 16:00:00 PT | — | Replayed with original pregame inputs and matching kickoff · source held by Dec 4, 15:21:09 PT |

</details>

Selected model and Kalshi each choose a side on the same contract. The projected scores use the score source shown in the clock table. A missing pair remains in the fixture count.

[All weeks](README.md) · [Previous week](week-13.md) · [Next week](week-15.md)

</details>
