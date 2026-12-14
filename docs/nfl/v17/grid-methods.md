# NFL spread and total search audit

[Browse the 60 panel results](grid-replay.csv) · [Return to Janus NFL](https://nfl.janusforecast.com/)

## What this checks

How often could a researcher appear to improve an NFL record by searching many settings after the outcomes were available? This retrospective check uses games already seen in other research. It grants zero independent forward decisions and changes no picks, rankings, weekly locks or Circa entries.

The replay procedure was registered before this secondary sweep. Its SHA-256 is `dfff2bf0ea4e9c8a000f71236861c1fe490dab8e6b31b40585953136fe11f34a`. Historical selection and its backup were frozen separately with SHA-256 `b271408d6b7cc803255b41a5a23d1373540d2ffdf27341fe53044bb3110fb331`.

## What was compared

For each of Kalshi, DraftKings and FanDuel, the study compares spreads and totals at ten cutoffs. Each panel uses the exact games, lines, observation times and deadlines of the fixed historical selection's matched test. The file includes a hash of each list. Some of the 206 finals lack an eligible row. Late previews, pushes and missing evidence are excluded. Games recur at different sources and times. Never count those observations as independent games. Polymarket US lacks a comparable historical series.

The Fourier search covers 1,023 nonempty sets of ten feature groups. Four kernel and penalty settings, two recency schemes and two prediction targets produce 16,368 ordinary settings. Every setting and its inverse are compared. An additional 16 settings use labels shuffled within each training year, also in both directions. The same fitted joint forecasts support both markets and all ten cutoffs. This test adds no new fitted Fourier models.

The direct decision uses the home scoring margin or game total strictly above the observed hurdle. Its inverse requires a forecast strictly below that hurdle. These tests reproduce a Gaussian screen with scale 14. Exact equality takes the negative side. A forecast must have all required inputs available by the quote, and the quote must be available by the deadline. When those inputs are missing the same frozen annual team model replaces either direction. The spread backup reverses the Gaussian screen. The total backup reverses a tilted empirical score distribution trained on earlier out-of-fold seasons, conditional on a nonpush. A missing-input placeholder never counts as a prediction.

## Reading the file

- `leader` and `control` are the fixed incumbent and market correct counts on the same rows. `historical_correct` is the separate historical election's result with its fixed backup.
- `beat`, `tied` and `lost` count ordinary variants, including duplicate decisions. The shuffled-label control counts are separate.
- `max_correct` is the best possible choice from this grid after seeing the 2026 outcomes. Ties use ascending mask, setting, then the original direction. A maximum can overstate performance on future games. `max_direct` counts uses of that chosen Fourier forecast, including inverses. `max_fallback` counts replacements.
- `max_only` and `leader_only` count the two ways the retrospective choice and incumbent disagreed on correctness. Their difference is `max_gain`.

## Accounting for the search

For each candidate, sum the differences in correct counts against the fixed leader within each NFL week. Generate 4,095 random sign patterns for the 14 weeks with NumPy's default random generator and seed 235110. Each draw uses the same weekly signs for every setting, market, venue and cutoff, preserving the dependence between overlapping comparisons. Count ties as extreme and use the add-one correction.

- `naive_p` treats the retrospective winner as if it had been picked in advance. It is included to show the effect of ignoring selection.
- `panel_search_p` reselects the maximum gain across the 32,736 ordinary policies in that panel for every draw.
- `market_search_p` also reselects across all 30 panels for that market, using gain divided by matched games to compare panels of different sizes.

These are one-sided sensitivity checks under the assumption that weekly paired differences can jointly reverse sign under a null of no advantage. The fixed benchmark also has selection history. The checks do not undo prior research exposure, account for all experiments across releases, or estimate a game's win probability. Prospective testing still requires new, independently verified decisions.
