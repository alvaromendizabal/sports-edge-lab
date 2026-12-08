# NFL reception of FBS V173

The three registered branches graded 192 winners, 193 spreads and 193 totals against the fixed shorter-payout side of each identical, frozen Kalshi contract. The winner tie remains in the owner fixture ledger. The football-specific team-history signal, its stricter integer witness, and the postseason-neighbor signal were registered on GitHub before grading. Every archive, blend and pure action retains the full population. Each branch also froze its weekly choice on earlier settled games.

| Held 2026 policy | Winner | Spread | Total |
| --- | ---: | ---: | ---: |
| Shorter-payout control | 130/192 | 100/193 | 101/193 |
| Postseason interpolation, best registered action per column | 131/192 | 99/193 | 107/193 |
| Postseason interpolation, earlier-week choice | 131/192 | 98/193 | 101/193 |
| Two-settlement team history, best action | 128/192 | 93/193 | 92/193 |
| Two-settlement team history, earlier-week choice | 126/192 | 92/193 | 91/193 |
| Strict integer team history, best action including archived side | 130/192 | 100/193 | 102/193 |
| Strict integer team history, earlier-week choice | 130/192 | 100/193 | 101/193 |

The best-action rows use each market's observed maximum after grading. The prospective issue count for these policies is zero. The 70% target and the incumbent are unchanged.

## Postseason and score witnesses

The pre-2026 source held 1,693 authentic paired final scores. Its original nflverse Git blob supplied the official game type, with 13 postseason games in each season from 2020 through 2025. The interpolation excluded the selected economic strike, grouped signed representations by threshold and required two monotone bracketing prices from the original quote snapshot. It directly repriced 187/192 winners, 193/193 spreads and 190/193 totals. Dallas used its original earlier winner snapshot and the 00:55:36Z paid alternate menu for spread and total.

The football-sensitivity branch verified the original final score against two independent signed binary contracts on 304 earlier NFL games, including 125 from 2025 and 179 from 2026. Each score required at least 48 hours and both settlement clocks before the weekly freeze. It resolved every held target directly. A binary settlement can corroborate a score without proving its integer value. The strict branch inspected 15,882 source records from 966 distinct saved native documents and proved the numeric margin and total from disjoint sets of source digests for 20 games. The donor requires 24 prior authenticated games. The strict team estimate had zero eligible forecasts. Only one authentic saved-side decision was available in each market. Its total improved the matched comparison by one.

## Cross-sport register

Records 148 and 149 are the FBS and NBA receptions of three earlier NFL methods. Record 150 is an exact-winner cohort extension in FBS for those methods. Their methods already have NFL receiver results. Record 151 introduced this FBS transfer. Results include 108 observed, exact-native or market-wide-certified policy scorecards and their 6,936 fixture decisions. Each decision carries native identity, quote, cutoff, freeze, settlement, forecast issue and side issue when present. The separate initial joint-score-grid chapter has 171 additional scorecards.

[All scorecards](donor-151-all-scores.csv) · [Recount](donor-151-recount.json) · [Strict source inventory](integer-ladder-inventory.csv) · [Playoff sources](postseason-source-games.csv) · [All neighboring strikes](postseason-neighbor-brackets.csv) · [Portable replay code](fbs-151-nfl-replay.zip) · [Project-wide validation and fixtures](../../all-games/)

## Replay

Extract the replay ZIP in an empty directory with Python and NumPy. Place the original nflverse file from Git commit `83b7ae0d40f99de91d02cf706614736b9d2516ab` at `source-games.csv`. Its Git object is `a9304ba1325cc2d1d033ce1ad21771c792c7cb9e`. Place the archived Dallas paid historical body at `paid-dal.json` and the original December 7 21:40:56Z native spread body/receipt at `pregame-dal.json` and `pregame-dal-receipt.json`. Their exact source digests are checked by the replay. The original bodies remain in owner custody. Give each command the SHA-guarded owner executable and its matching graded public return directory. They run the registered supplemental calculations without launching the owner.

```bash
python replay_tail.py --owner "$nfl_owner" --public "$nfl_public" --out witnessed
python replay_ladders.py --owner "$nfl_owner" --public "$nfl_public" --out integer
python replay_neighbors.py --owner "$nfl_owner" --public "$nfl_public" --out playoff
```
