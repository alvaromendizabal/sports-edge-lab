# NBA validation of score errors from comparable earlier games

Pricing each spread with errors from up to 160 comparable NBA games produced **187/336 correct (55.7%)** on the best observed T−15 contracts. Kalshi scored **182/336 (54.2%)** on the same contracts. The forecast corrected 75 Kalshi misses and gave back 70 successful calls. Its 95% Wilson interval was 50.3%–60.9%. The paired date-block 95% interval for its advantage over Kalshi was −5.5 to +8.9 percentage points. Reaching 70% on these 336 games would take 49 more correct calls.

The previous last-ten scoring leader had 186/336. The comparable-game method changed 69 of those calls, improving 35 and losing 34. On October 26 it selected Oklahoma City −8.5 against Phoenix, and Oklahoma City won by 11. On October 30 it selected Toronto −5.5 against Orlando, and Orlando won by seven. The market-wide certified spread result was 145/257 against 146/257 for Kalshi. The same comparable-game rule scored 541/1,071 observed spreads in 2025–26 against Kalshi’s 561.

| 2026–27 target at T−15 | Earlier residuals, all games | Up to 160 comparable | Comparable + native price | Fixed Kalshi |
|---|---:|---:|---:|---:|
| Observed spread | 180/336 | **187/336** | 185/336 | 182/336 |
| Certified spread | 140/257 | 145/257 | 143/257 | 146/257 |
| Observed total | 174/336 | 172/336 | 176/336 | 189/336 |
| Certified total | 126/248 | 130/248 | 130/248 | 138/248 |

No totals recipe improved either existing totals leader. The strongest earlier policy that changed market calls scored 180/336. The weekly selector and the market control agreed on every observed total, scoring 189/336. None of the three new recipes earned promotion.

The test adapts an FBS method for pricing a score forecast from its historical errors. Each NBA forecast used its teams’ ten most recent available games with a four-game league scoring prior. Each training score required an original native settlement consistent with the official result and a minimum 48-hour reporting lag. Each Pacific Monday, the replay froze all paired home-margin and combined-score errors available strictly before midnight. Eligible earlier seasons also contributed. One recipe used all errors. The next selected the 160 nearest historical forecasts in expected margin and total using scales estimated on that earlier pool. A third averaged its probability with the normalized native ask share. Each policy used the shorter-payout control when an input was missing. On the 336 observed current-season games, each supplied 311 direct calls and 25 registered fallbacks per market.

This was a bounded study on the verified 1:36 p.m. Pacific production return. It completed 36 comparisons and 11,073 decisions on 3,691 contract/proof rows. Certified and observed populations overlap. Earlier results had informed the method, and the comparison has zero independently issued grades. The lack of verified 2024–25 native spread and total grades leaves a two-season canonical champion unavailable.

A cold and warm run reproduced the full decisions, freezes and scorecards byte for byte. Moving late-season settlements beyond the season preserved all 600 earlier evaluated totals decisions and changed 92 later calls. The calibration clocks were checked on all 153 market-, season- and proof-specific weekly records.

[Registration](residual-transport-registration.json) · [All 36 comparisons](residual-transport-validation.csv) · [Current-season picks and matched controls](residual-transport-current-picks.csv.gz) · [Weekly source fingerprints and maturity clocks](residual-transport-freezes.csv) · [Reproducibility and timing checks](residual-transport-checks.json)
