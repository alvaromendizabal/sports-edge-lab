# NBA historical validation
     
The two validation seasons use separate chronological folds. The four margin and four total recipes in each fold were frozen before their eligible fixtures. Replays use each saved T−60 forecast and its original transforms at the selected T−15 line. A model never chooses its own strike. Point and CDF variants, the native shorter-payout benchmark, and the registered direction diagnostic have separate rows.

| Season | Official finals | Paired winner | Observed spread | Certified spread | Observed total | Certified total |
|---|---:|---:|---:|---:|---:|---:|
| 2024–25 | 1,321 | 68 | 0 | 0 | 0 | 0 |
| 2025–26 | 1,322 | 1,060 | 1,071 | 179 | 1,066 | 198 |

The shorter gross payout ranked first for outright winners at all five annual weightings. It scored 41/68 in 2024–25 and 730/1,060 in 2025–26, for 64.58% with equal season weights. Three additional verified 2025–26 winner contracts lacked a matched T−15 control price. The archive yielded no verified 2024–25 spread or total targets, so all two-year weightings for those markets are unavailable.

On 2025–26 observed lines the shorter-payout control scored 561/1,071 spreads (52.38%) and 581/1,066 totals (54.50%). The leading trained variants were calibrated Extra Trees for spreads (550/1,071) and calibrated Ridge for totals (556/1,066). The certified-line control scored 99/179 spreads and 110/198 totals. These one-season rankings are provisional.

[All policy scores and paired intervals](accuracy.csv) · [Two-season rankings and sensitivity](weights.csv) · [Coverage](coverage.csv) · [2024–25 fixture ledger](2024-25-fixtures.csv.gz) · [2025–26 fixture ledger](2025-26-fixtures.csv.gz) · [Target seal](target_manifest.json)

The target ledger includes official regular-season, play-in, postseason and in-season tournament championship games as played. Schedule proof uses the original published NBA schedules or a dated pre-cutoff official NBA listing matching the fixture time. The native Kalshi archive supplied the genuine one-minute close exactly at the cutoff. The complementary opposite bid establishes the purchase ask for NO. Unresolved cases remain visible. Historical certification here uses the recovered exact-minute evidence and reconciled listings. The season-to-date source additionally tests defensible rival price bounds. Accuracy uses settled targets with both authentic prices and a comparable benchmark. Intervals for individual accuracy use Wilson 95%. Matched differences use 1,500 resamples of complete UTC cutoff dates. All probabilities and model selections shown here are out of fit.

The original exchange event inventory exhausted every listings cursor in each of the three NBA series. It matched 86 winner events and zero spread/total events to the 2024–25 official fixture calendar. For 2025–26 it matched 1,315 winner events and 1,320 events apiece for spread and total. [Dated full-series inventory receipt](event-inventory.json)
