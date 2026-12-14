# NFL · What changed at the exact Kalshi quotes?

[Repriced decisions for all 13 games](r247-reprice.csv) · [Native quote checks](r247-native.md) · [Original 207-game replay](r247-207.md)

Three one-hour spreads changed by a point. **Every caucus method stayed on the same side in all 13 games.** The different lines changed how many delegates supported each team. The original totals matched all 13 five-minute lines.

| Game and final score | Original popular pick | Repriced popular pick | Votes for that team before | Votes for that team after | Grade |
|---|---|---|---:|---:|---|
| Denver 24, New York Jets 22 | DEN −3.5 | DEN −2.5 | 67/116 | 84/116 | Loss |
| Los Angeles Chargers 41, Las Vegas 18 | LAC +3.5 | LAC +2.5 | 108/116 | 90/116 | Win |
| New Orleans 35, Carolina 52 | NO +6.5 | NO +5.5 | 110/116 | 92/116 | Loss |

The market control changed sides on all three. It went from 5/13 to 4/13 on spreads and stayed at 8/13 on totals. A change in the control also changes any prediction that depended on that fallback.

## How the methods compared

| Method | Original | Repriced | Repriced direct decisions only |
|---|---:|---:|---:|
| Each caucus method, spreads | 5/13 | 5/13 | 4/12 |
| Each caucus method, totals | 8/13 | 8/13 | 7/12 |
| First R247 validation model, spreads | 6/13 | 6/13 | 5/12 |
| First R247 validation model, totals | 8/13 | 8/13 | No direct decisions |
| Fourth model from the price-independent list, spreads | 5/13 | 6/13 | 5/12 |

The popular vote, equal-family vote and validation-weighted vote produced the same records. Kansas City at Cincinnati had zero eligible delegates in both markets, so the full replay used the control. Each other game had 116 of 800 eligible spread delegates and just two of 800 eligible total delegates. Both total voters came from TensorFlow.

Among the five spread models selected without a weekly price input, only the fourth switched sides. It went from New Orleans +6.5 to Carolina −5.5 and gained one correct call. In the ordinary R247 rankings, spread models two through five and all five total models used the control for every game in this group.

## How to read the comparison

The CSV pairs the original and recovered observations. Positive means the home team covering or Over. The home spread column uses the displayed handicap. The vote columns show counts for the popular and equal-family methods and points for the weighted method. The source columns separate direct predictions from market fallbacks.

We held the R247 models, calibration and seats fixed and applied their saved price rules at each observed line. The comparison covers the R247 candidates. The historical site leader remains in the original ledger. The recovered quotes do not establish complete coverage of all contracts. They cannot move a late calculation back before its deadline. The original strict results, weekly locks and Circa remain unchanged. These checks add zero signed forward results.
