# NFL V18 · R256 numerical audit

[Interactive comparison](https://nfl.janusforecast.com/r256.html) · [Standalone page](r256.html) · [All 30 comparisons](matched-2025.csv) · [R255 results](../r255-results/) · [R255 exposed replay](replay.json)

The R256 launcher stopped during its numerical comparison after persisting all 135 procedures. A separate review read those checkpoints, isolated two unstable procedures and verified all 30 R255 leaders. This is a post-run sensitivity analysis. No forecasts, weekly locks, flex versions or Circa selections changed.

## NFL final added after the 207-game snapshot

[Jacksonville 27, Pittsburgh 9](https://www.steelers.com/news/steelers-fall-to-jaguars-27-9) on December 14 is final number 208. The [NFL recap](https://fantasy-www.nfl.com/news/steelers-jaguars-on-monday-night-football-what-we-learned-from-jacksonville-s-27-9-win-over-pittsburgh) confirms the result. The [120 venue and deadline rows](game-208.csv) retain the existing price archive. Kalshi, DraftKings and FanDuel each had 30 earlier quotes. Polymarket US had 24 earlier and six late-only observations. None had a verified V18 issue for the added game. The final is separate from the 207-game replay and has zero grades.

## What ran

R255 had excluded 133 Theil–Sen configurations after the spatial median exhausted its iterations and two ARD configurations after iteration limits. R256 checked both original and extended settings for those 135 procedures. The 540 attempts per setting include expanding predictions for 2022, 2023 and 2024 and one through-2024 final fit per procedure. The two sets of attempts are separate from 540,009 successful R255 configurations.

- Original settings on the new host converged in 378 of 540 fits. Extended settings converged in all 540.
- All 378 previously passing predictions had different byte hashes on this host even with the original settings. The recorded interpreter build date changed. A hash mismatch alone does not establish its cause or size.
- Four predictions differed between original and extended settings on this same host after convergence. All four belonged to two ARD procedures. Both were excluded from the comparison. The remaining 133 procedures matched on every common successful fit on this host.
- The 133 candidates yielded 532 policies per question set using the four registered repricing rules. The analysis compared the highest validation score against the archived R255 leader and the market on identical rows. These maxima reflect selection across many alternatives.

## Results

The best eligible retry reached 174/285 spreads (61.05%) at 30 minutes and 157/285 totals (55.09%) at 45 minutes. Both trailed the corresponding R255 leaders. Every spread and total deadline favored the earlier R255 result, which in turn trailed R254. Spreads and totals have separate 75% targets. Repeated deadlines do not produce additional independent games.

The review used the 2025 Kalshi questions, independently checked the original coverage reports, and kept 2026 outcomes out of R256. The 207 exposed games belong to the R255 replay only. Earlier results remain under their original labels. Historical paired training prices were unavailable. This check cannot establish the effect of training on both payouts.
