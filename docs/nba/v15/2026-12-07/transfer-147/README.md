# How three NFL strategies scored on the 340 completed NBA games

A saved NBA neural network could match the best 2026–27 winner result by making just **30 direct calls** and deferring to Kalshi on the other 308. It scored **233/338** against the market’s **225/338**. It changed 12 picks, correcting ten and losing two. Selecting among the same archived opinions using earlier weeks scored **223/338**. The 233 is a retrospective high. The three tested strategies left the earlier-season model selections and prospective issues unchanged.

We froze the NBA receiving specification against register entries 143–145 before scoring their settings. The 2026–27 outcomes had already been studied. The signed return published at 06:24 UTC on December 8 provided the current comparison census. All 1,700 native target and settlement records, the 1,020 subscription fixture/market records, the original 2026–27 archive scorecards and the contract order were checked against the newest return. Repricing reused the NBA owner’s original sorted lines, purchase prices and receipt-bound forecasts. [Preregistered NBA test](registration.md) · [Production return](../../owner-runs/20261208T062252.803721Z-ad20bc/README.md) · [All fixtures and quote coverage](../validation-0417/completed-fixtures.csv)

## Earlier-week choices on the same contracts

The team method estimates each team’s error relative to earlier market prices. The confidence method uses an original saved opinion when the market’s preference is weak enough, then uses the registered backup. The point-error method uses NBA score errors from 1,048 earlier NBA games with matched spread and total evidence. The weekly election saw only settlements before the Monday Pacific freeze.

| Market and evidence | Kalshi | Weekly team residual | Weekly confidence gate | Weekly scoring error | Highest in these three studies |
|---|---:|---:|---:|---:|---:|
| Exact winner | 225/338 | 222/338 | 223/338 | — | 233/338 |
| Spread · proven-best line | 148/259 | 138/259 | 137/259 | 138/259 | 150/259 |
| Spread · best-observed exact line | 184/338 | 184/338 | 168/338 | 174/338 | 193/338 |
| Total · proven-best line | 72/126 | 68/126 | 72/126 | 63/126 | 74/126 |
| Total · best-observed exact line | 193/338 | 171/338 | 192/338 | 176/338 | 202/338 |
| Earlier snapshot · displayed winner | 226/340 | 228/340 | 226/340 | — | 232/340 |
| Earlier snapshot · positive-size winner | 225/337 | 227/337 | 225/337 | — | 231/337 |
| Earlier snapshot · positive-size spread | 183/340 | 175/340 | 182/340 | 177/340 | 195/340 |
| Earlier snapshot · positive-size total | 194/340 | 172/340 | 194/340 | 172/340 | 198/340 |

The archive confidence result also tied the project’s best-observed total high at **202/338**, versus **193/338** for Kalshi. That XGBoost recipe used 109 direct archived opinions, the alternate-line blend on 228 games, and the shorter-payout side on one. It changed 59 decisions, gaining 34 and losing 25. The earlier-week confidence gate scored 192/338. On the source’s 340 displayed winner prices, the prespecified team residual scored 228/340 versus 226/340. Only the original earlier-season NBA market settlements could update that winner effect, since the displayed two-team purchases lack matched native settlement clocks. We retained the full denominator.

Across the nine overlapping panels, these tests produced **312,063 scorecards, 90,546,281 reconstructed recipe decisions and 180 weekly choices**. The native archive contributes 3,888 eligible winner opinions, 1,904 spread opinions and 1,896 total opinions. The subscription panels use the 12–15 archived opinions that bind to their own contracts. A separate recount reconstructed every score and paired disagreement from the saved decision masks, checked every earlier-settlement mask, and recomputed the weekly winners. Inverting all outcomes within each held week preserved the choice for that week. There were zero base-model refits and zero independently issued picks in this replay. [Settings, direct calls and fallback counts](scorecards.csv) · [Input hashes and coverage](verification.json) · [Readable NBA receiver](nba_late_nfl.py) · [Independent recount for the private decision archive](verify_replay.py)

The wider NBA project’s same-season highs remain **233/338 winners, 195/338 best-observed spreads and 202/338 best-observed totals**. Where market-wide line proof exists, the spread and total highs remain 155/259 and 74/126. On the full matched earlier subscription panels, the positive-size highs remain 232/337 winners, 196/340 spreads and 203/340 totals. All three targets remain below 70%. The complete 147-finding index gives each entry its NBA test, shared procedure, source audit or specific missing input. [All 147 register dispositions](register-001-147.csv) · [Earlier-season choices and the previous spread high](../weekly-experts-0530/fbs-132-results.md)

Across eight held weeks, the retrospective 233/338 winner rule had a Wilson 95% interval of 63.8%–73.6%. Its paired accuracy difference versus Kalshi ranged from 0.0 to +6.0 percentage points in the 5,000 week-block resamples. That interval describes the fixed result. Comparing thousands of settings on this season adds selection uncertainty. [All matched 95% intervals](uncertainty.csv)

## Six decisions behind the weekly confidence result

The table of decisions takes the first model-only and the first Kalshi-only win, in cutoff order, for each market. The weekly rule picked Philadelphia to beat Miami. Philadelphia won 111–104. Its earlier Charlotte pick lost 117–111 to Memphis. Minnesota +3.5 covered in a 127–125 loss to Cleveland, while Philadelphia −7.5 missed in a 114–109 win over Indiana. Atlanta and Oklahoma City combined for 229, making Under 229.5 correct by half a point. Portland and Milwaukee combined for 238 on the week’s losing Under 229.5 call. [Fixture IDs, tickers, signed sides, cutoffs and settlements](six-decisions.csv)
