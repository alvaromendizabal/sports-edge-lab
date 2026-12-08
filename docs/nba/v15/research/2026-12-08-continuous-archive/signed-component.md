# Signed sport-score component with two fallbacks

An NBA paired-score model supplied a numerical pregame issue for each winner, spread and total on Miami at Indiana and Charlotte at Toronto. On all other completed fixtures this rule took the fixed basketball-only score when available, then home or under. [Registration](original-component-registration.json) · [All 1,020 decisions and component clocks](signed-component-decisions.csv.gz)

| Market | Model | Matched Kalshi | Signed issue correct / used | Archived score correct / used | Cold fallback correct / used |
|---|---:|---:|---:|---:|---:|
| Winner | 204/340 | 226/340 | 1/2 | 196/319 | 7/19 |
| Spread | 161/340 | 185/340 | 0/2 | 156/319 | 5/19 |
| Total | 165/340 | 195/340 | 1/2 | 158/319 | 6/19 |

The fixed component, `registered_prior_paired_nba_scores_v1`, builds its distribution from historical NBA team-score pairs. The production return had 968 original market conditions, including 416 recorded conditions for this policy. Of its nine as-issued rows, six matched the selected game, target fingerprint and ticker. A separately identified certified spread and two winner rows outside the selected price-and-contract population accounted for the other three. Each eligible condition matched both labels, the numerical probability, vote, stored receipt, tip and cutoff. Information preceded issue, issue preceded commitment, and commitment preceded T−15. The original component issues are genuine. The new retrospective priority policy has zero independently issued grades. Its two-stage version without the signed component got 205, 163 and 164 correct respectively. [Two-stage comparison](sport-only.md)
