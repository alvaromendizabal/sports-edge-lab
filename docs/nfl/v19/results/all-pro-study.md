# NFL All-Pro Panel study

December 16, 2026 · [Game desk](https://nfl.janusforecast.com/) · [Matched results by deadline](all-pro-comparisons.csv)

**No spread or total method in this comparison reached 70%** in 2025 validation or the replay of 208 known 2026 finals. With 208 decisive games, 70% takes 146 correct and 75% takes 156. The study has **zero independently verified forward grades**.

The combinations selected in 2025 beat their own market controls in **25 of 36 spread panels** and **23 of 36 total panels** on replay. Their median advantage over the market fell from +5.8 to +1.7 percentage points for spreads and +10.0 to +1.2 for totals. Every selected combination’s 95% interval for the replay advantage included zero. The data leave the size and direction of any future edge uncertain.

## Did combining models help?

Each market has four venues and nine deadlines. The table counts panels where the named method beat the market, then panels where it beat both the market and the first individual selected in 2025. A tie earns no win. The same game can count at several venues and deadlines. These comparisons share outcomes.

| Method | Spreads over market | Spreads over both | Totals over market | Totals over both |
| --- | ---: | ---: | ---: | ---: |
| First individual | 17/36 | — | 12/36 | — |
| Each delegate votes | 18/36 | 13/36 | 17/36 | 9/36 |
| One vote per family | 24/36 | 19/36 | 22/36 | 20/36 |
| Validation points | 23/36 | 17/36 | 26/36 | 22/36 |
| Joint vote with weekly inputs | 6/36 | 5/36 | 21/36 | 17/36 |
| Captain review with weekly inputs | 9/36 | 7/36 | 20/36 | 17/36 |
| Joint vote with earlier form | 9/36 | 5/36 | 6/36 | 3/36 |
| Captain review with earlier form | 7/36 | 5/36 | 18/36 | 14/36 |
| Combination selected in 2025 | 25/36 | 18/36 | 23/36 | 18/36 |

The first three votes count individual representatives, model families or points set by validation performance. The joint vote shares influence among families with identical earlier picks and reduces the weight of inconsistent contributions. Captain review allows that vote to replace a lead model’s pick only when earlier disagreements support a switch. Both approaches used weekly inputs or earlier team form alongside market terms.

On Kalshi spreads one day before kickoff, the equal-family vote corrected 35 market misses and lost 28 games the market got right. The net gain was seven. The panel supplied 126 correct calls in 206 direct decisions. The market supplied two more picks, one correct. On DraftKings totals at T−15m, validation points corrected 70 misses but lost 69 other calls.

## How the strongest validation results carried over

Each row follows the combination and deadline with the highest 2025 accuracy on graded games. Earlier deadlines break ties in this summary. Every replay entry follows the same method at that same deadline. The last column excludes any game where the market supplied the pick.

| Venue | Market | Combination and deadline | Validation | Replay | Correct / graded | Market | First individual | Correct / direct |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kalshi | Spread | One vote per family · T−1d | 184/285 | 127/208 | 127/208 | 120/208 | 115/208 | 126/206 |
| Kalshi | Total | Validation points · T−45m | 177/285 | 112/208 | 112/208 | 109/208 | 102/208 | 112/208 |
| DraftKings | Spread | Validation points · T−45m | 181/285 | 114/208 | 114/202 | 101/208 | 107/208 | 114/202 |
| DraftKings | Total | Validation points · T−45m | 179/285 | 115/208 | 115/208 | 112/208 | 107/208 | 115/208 |
| FanDuel | Spread | Validation points · T−10m | 184/285 | 115/208 | 115/205 | 109/208 | 108/208 | 115/205 |
| FanDuel | Total | Validation points · T−2d | 177/285 | 102/208 | 102/208 | 105/208 | 109/208 | 102/208 |
| Polymarket US | Spread | Validation points · T−1d | 186/285 | 112/208 | 112/208 | 109/208 | 106/208 | 112/208 |
| Polymarket US | Total | Validation points · T−1d | 176/285 | 109/208 | 109/208 | 111/208 | 105/208 | 109/208 |

Training covered 2020–2024. Validation covered 285 games including 13 postseason games. The replay includes Pittsburgh at Jacksonville. Each panel compared three voting rules and 64 blends on the same 2025 questions. Only 2025 scores determined which combination to follow. The Polymarket US comparisons use **Kalshi 2025–26 validation** and Polymarket US prices for 2026. Every other venue uses its own prices in both seasons.

## Reading the comparisons

The [download](all-pro-comparisons.csv) includes winner, spread and total results for all 108 panels. The selected combination may repeat a listed method. A gain is a game the method got right and its comparator missed. A loss is the reverse. Direct calls exclude market substitutions. Pushes and ties count toward official games only. For the selected combination in each panel, the final three columns report the replay accuracy difference against the market. The limits come from 999 resamples of whole NFL weeks. The paired test uses weekly sign changes with Holm adjustment across combinations within that panel. These checks cannot account for the entire search. Earlier historical rankings, weekly locks, Circa and signed picks stay separate.
