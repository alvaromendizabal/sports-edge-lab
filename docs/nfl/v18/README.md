# NFL · Janus Forecast V18

[Live R253 scorecard](https://nfl.janusforecast.com/r253.html) · [Offline HTML](r253.html) · [NFL owner guide](../../../protocols/v18/nfl/owner.md) · [Season rules](../../../protocols/v18/seasons.md) · [V17 archive](../v17/README.md)

R253 completed 2,222 football model fits across 28 scikit-learn algorithms. Six additional fits failed. The models learned from 1,408 games in the 2020–24 seasons. The evaluation used the actual line where applicable and both offered payouts at prediction time. The football models were trained without paired historical payout data.

## How to read the scorecard

Choose spread, total or winner, then a cutoff and one of five validation ranks. The 30 panels compare those selections with the market, three R252 methods and six voting rules. Each panel uses Kalshi quotes available by its deadline. A rank can refer to a different model at another cutoff.

- **2025 validation** selected the methods on eligible questions from 285 games, including 13 postseason games.
- **2026 replay** graded the frozen selections on the previously examined 207-game snapshot. Missing prices, unverified schedule revisions and pushes reduce the graded count. A tied or empty vote uses the market fallback. Games repeat across cutoffs.

For example, at 15 minutes before kickoff the top spread selection went from 176 correct out of 285 in validation to 100 out of 207 in replay. The top total selection went from 164 out of 285 to 99 out of 207. Neither reached the 75% goal in that comparison.

These are retrospective results. They establish no independent forward record or live promotion. The study excluded player availability, injury replacements and weather. See the [Kalshi coverage rules](../../../protocols/v18/kalshi.md) and [line and price inputs](../../../protocols/v18/line-inputs.md).

Download the HTML and open it locally with JavaScript enabled to use the controls offline.
