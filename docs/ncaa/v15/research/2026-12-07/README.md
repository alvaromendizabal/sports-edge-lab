# Can last week’s winner choose this week’s policy?

Each Monday at midnight Pacific, the replay ranks four frozen alternatives using games that had settled before that moment. A league starts with the shorter-payout control until it has 20 settled targets in that market and evidence population. Each comparison uses one contract per fixture and one locally selected policy per week. The same rule was registered for men and women before this test.

| Division | Target | Evidence | Weekly policy | Fixed Kalshi | Policy only / Kalshi only | 95% Wilson interval | More correct for 70% |
|---|---|---|---:|---:|---:|---:|---:|
| Men | Spread | Certified | 90/182 (49.5%) | 94/182 | 2 / 6 | 42.3%–56.7% | 38 |
| Men | Spread | Observed | 596/1068 (55.8%) | 595/1068 | 1 / 0 | 52.8%–58.8% | 152 |
| Men | Total | Certified | 100/179 (55.9%) | 92/179 | 40 / 32 | 48.5%–62.9% | 26 |
| Men | Total | Observed | 611/1093 (55.9%) | 611/1093 | 0 / 0 | 52.9%–58.8% | 155 |
| Women | Spread | Certified | 41/74 (55.4%) | 39/74 | 13 / 11 | 44.1%–66.2% | 11 |
| Women | Spread | Observed | 227/347 (65.4%) | 227/347 | 0 / 0 | 60.3%–70.2% | 16 |
| Women | Total | Certified | 33/61 (54.1%) | 33/61 | 0 / 0 | 41.7%–66.0% | 10 |
| Women | Total | Observed | 240/352 (68.2%) | 240/352 | 0 / 0 | 63.1%–72.8% | 7 |

On men’s certified totals the weekly rule gained eight correct calls. It won 40 disagreements and lost 32. The gain disappeared on the larger observed population, where both policies made the same calls. On men’s certified spreads the rule lost four correct calls. On women’s certified spreads it gained two. The observed women’s spread and both women’s total comparisons produced no change.

The two December 7 owner returns contained 2,161 distinct graded men’s contracts and 699 women’s contracts across these markets. Settlement timestamps were checked against the native catalog and matched to the frozen ticker and official-checked outcome. Certified rows overlap the observed rows. The forecast and validation files retain their original issue classes. No earlier market was reconstructed from a later price.

The registration follows a cross-project finding that was already informed by 2026 results. Each week excluded its own settlements from the choice of policy. The trials provide retrospective validation only. One week can share teams with another, and the Wilson intervals cover each accuracy separately. Neither competition has a verified pair of historical selection seasons for these products.

[Registration](weekly-registration.json) · [Men’s freezes and disagreements](ncaam-weekly.json) · [Women’s freezes and disagreements](ncaaw-weekly.json) · [Men’s settlement clocks](ncaam-settlements.csv.gz) · [Women’s settlement clocks](ncaaw-settlements.csv.gz) · [Reproduction code](weekly_test.py)
