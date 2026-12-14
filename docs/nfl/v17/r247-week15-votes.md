# Week 15 · R247 caucus turnout

We evaluated 15 games at DraftKings and FanDuel across the winner, spread and total markets. The 90 observations were collected on December 14, 2026, between 18:35:52 and 18:35:55 UTC. The two books often ask the same question. Count each game once when describing the schedule.

**Only two delegates could vote on each total.** Both were from TensorFlow. The other 798 lacked required inputs. A 2–0 vote here gives no evidence of broad agreement among the eight families.

| Market | Observations | Voters per question | Families with voters | Low turnout | Popular decisions | Equal-family decisions | Weighted decisions |
|---|---:|---:|---:|---:|---:|---:|---:|
| Spread | 30 | 116/800 | 7 | 2 | 28 | 30 | 30 |
| Total | 30 | 2/800 | 1 | 30 | 27 | 27 | 27 |
| Winner | 30 | 76/800 | 6 | 30 | 30 | 30 | 30 |

A vote carries a low-turnout warning when fewer than 10% of seated delegates vote or fewer than five families form a majority with at least 10% turnout in that family. Cincinnati at Carolina triggered the spread warning at both books. All 62 warnings are retained.

The Jacksonville at Houston spread split 58–58 at both books with Houston +3. Both totals delegates split 1–1 on Atlanta at Washington at 40.5 at both books and Detroit at Minnesota at 45.5 at DraftKings. A tied tally abstains. There is no fallback in the preview.

## Coverage checks

The original registry covered 42 observations. We applied the frozen models to 15 additional spread lines and 17 additional totals to cover the remaining 48 observations. All original calls matched before extending the registry. We checked the 72,000 delegate positions for eligibility and reconstructed the 720 lead model calls separately from the saved forecasts. No new observation changes a past issue, a weekly lock or a Circa card. These previews have no signed forward results.

- [The market table](r247-week15-turnout.csv) shows observed prices, turnout, votes and decisions by rule.
- [The family roll call](r247-week15-rollcall.csv) shows votes by family, unavailable and late inputs, allocated points and majorities. A tied or empty family contributes zero points.
