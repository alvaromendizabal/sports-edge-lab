# Alternate Kalshi lines and archived model votes

On the 2026–27 men’s Division I schedule, the registered receiver reached **112/198** on certified spreads against **100/198** for Kalshi. On best-observed native spreads it reached **693/1,189** against **671/1,189**. Those are 12 and 22 more correct calls on identical contracts. Both improve the previous historical-policy leaders, 108 and 683. On the women’s schedule the receiver tied the previous certified spread leader at **60/102** against **55/102**. No spread or total candidate reached 70% in either division.

Every result below is retrospective. The test used 34 fixed candidates per market and evidence class. The registration preceded grading and was published after earlier NCAA season results were known. Both the line and both Kalshi sides were fixed before comparing policies. The certified spread and total rows carry the owner’s exact-T−15 quotes and full-menu certificate. Native best-observed rows can include certified rows. An earlier Odds API snapshot used by a challenger keeps its actual clock on either population. Provider-observed rows use the latest eligible provider snapshot at or before T−15.

[Frozen registration](https://github.com/alvaromendizabal/sports-edge-lab/blob/b31a0465d144429688bab7627eae16d7acd8a7f7/docs/ncaa/v15/research/2026-12-07-alternate-lines/registration.json) · [Previous signed-forecast and transfer research](../../current/)

## Results by division

The table displays the highest correct count in this new panel for each population. Among ties, it displays the earliest recipe in the fixed candidate order. C/A/F gives the number decided by a non-neutral curve, a pregame archived vote, and the registered Kalshi fallback. The discordant counts give calls only the policy got right and calls only Kalshi got right. A 95% Wilson interval for each candidate appears in its scorecard.

### Men

| Market | Price evidence | Best of 34 | Kalshi | Policy only / Kalshi only | C/A/F | First tied recipe |
|---|---|---:|---:|---:|---:|---|
| Winner | Exact winner | 583/818 (71.3%) | 586/818 | 8 / 11 | 554/116/148 | component 2 calibrated → else half curve |
| Winner | Provider observed | 916/1,246 (73.5%) | 920/1,246 | 0 / 4 | 1128/0/118 | half fixed market |
| Spread | Certified | 112/198 (56.6%) | 100/198 | 33 / 21 | 115/52/31 | agree with score5 else market → else curve |
| Spread | Native observed | 693/1,189 (58.3%) | 671/1,189 | 68 / 46 | 869/90/230 | agree with score5 else market → else half curve |
| Spread | Provider observed | 621/1,124 (55.2%) | 618/1,124 | 60 / 57 | 1122/0/2 | half adaptive market |
| Total | Certified | 103/189 (54.5%) | 99/189 | 8 / 4 | 187/0/2 | half fixed market |
| Total | Native observed | 682/1,206 (56.6%) | 680/1,206 | 23 / 21 | 1164/0/42 | half fixed market |
| Total | Provider observed | 715/1,354 (52.8%) | 707/1,354 | 26 / 18 | 1349/5/0 | prior four paired → else half curve |

[All 272 scorecards](ncaam-scorecards.csv) · [Game decisions, contracts and clocks](ncaam-decisions.csv.gz) · [Every missing game and reason](ncaam-gaps.csv.gz)

### Women

| Market | Price evidence | Best of 34 | Kalshi | Policy only / Kalshi only | C/A/F | First tied recipe |
|---|---|---:|---:|---:|---:|---|
| Winner | Exact winner | 157/196 (80.1%) | 156/196 | 1 / 0 | 79/0/117 | adaptive curve |
| Winner | Provider observed | 154/179 (86.0%) | 153/179 | 3 / 2 | 133/0/46 | fixed curve |
| Spread | Certified | 60/102 (58.8%) | 55/102 | 12 / 7 | 30/30/42 | deployed mix calibrated → curve confirms |
| Spread | Native observed | 242/374 (64.7%) | 248/374 | 25 / 31 | 110/106/158 | two point gate else market → curve confirms |
| Spread | Provider observed | 81/152 (53.3%) | 89/152 | 10 / 18 | 142/8/2 | prior four paired → else half curve |
| Total | Certified | 39/71 (54.9%) | 40/71 | 9 / 10 | 39/23/9 | deployed mix point → else half curve |
| Total | Native observed | 249/377 (66.0%) | 254/377 | 15 / 20 | 178/132/67 | deployed mix point → else half curve |
| Total | Provider observed | 138/260 (53.1%) | 144/260 | 29 / 35 | 258/0/2 | half fixed market |

[All 272 scorecards](ncaaw-scorecards.csv) · [Game decisions, contracts and clocks](ncaaw-decisions.csv.gz) · [Every missing game and reason](ncaaw-gaps.csv.gz)

## How the comparison works

The first NFL donor estimates a distribution from alternate strikes in one game. Each NCAA cache response had to come from The Odds API with the Kalshi bookmaker filter, a verified SHA-256 digest, a pregame provider observation and two opposite legs attributed to the same native strike. Spreads are expressed in home-margin points and totals in game points. The receiver removes the held strike from the curve, requires two other simultaneous strikes, and compares the estimate with the settlement of the original contract. For winners it estimates the probability of a positive home margin using alternate spreads. Control and held-out curve each break a price tie according to the registered owner rules. The archived quote request can occur after the game. The public row keeps that receipt time alongside the provider snapshot and market update.

Prior to this season, 125 men’s and 114 women’s dated tournament recaps met the score and publication filters for calibrating spread and total scale. No current-season final contributed to those scales. The fixed and adaptive versions have independent pure-curve and equal-weight market-blend scorecards. The second NFL donor uses a timely archived vote when available. The study tested a curve fallback, a half-market curve fallback, and agreement with the curve. The archive includes native mixture and component policies, point and calibrated variants, an agreement filter, a two-point gate and the previously tested four-game receiving model. In the women’s checkpoint the second component has no direct votes. For the historical NCAA tests across candidate files, see the current men’s and women’s signed archive scorecards.

The new Oklahoma–Alabama State final is in the men’s provider rows. The Oklahoma winner was correct. The selected total was 133.5 and settled Under at 131. The other 16 simultaneous total strikes gave the adaptive model 54.92% Over. The winner fell back to the named-team Kalshi price because no pair of usable alternate spread strikes existed. Both market updates were at 01:40:33 UTC before the 01:45:00 UTC deadline on December 8.

## Coverage and evidence

The 2,014 completed men’s games contributed 7,324 matched game–market–evidence rows and 8,788 rows with a specific missing input across eight evidence populations. The 1,962 completed women’s games contributed 1,711 matched rows and 13,985 missing-input rows. A given game can contribute to several populations. Each of the 544 scorecards counts every paired outcome for its population, including fallback decisions. All 307,190 individual decisions can be reconstructed from the public bitmaps. The source intake verified 1,998 men’s and 502 women’s distinct matching historical receipts.

The scorecards establish the best observed counts among these 34 frozen recipes on these games. Each contract that carries a native menu certificate has proven maximum smaller payout on both sides for that fixture. Selecting each model leader on these same outcomes leaves prospective accuracy and future optimality unproven. The full 2026–27 season and many exact-T−15 price records are still incomplete. None of the new challengers has been promoted into live picks.

## Reproduction

The constant candidate order is in [study.json](study.json). The binary pick at each position in a decision row is 1 for the displayed positive label and 0 for the negative label. Each corresponding source is C for curve, A for archived vote and F for fallback. A neutral curve uses the control and receives F. The original points and side issue fields are independent of the retrospective reprice. The direct archive value lists its last required pregame input, and the adjacent map retains original score issue times when available. Grade the public decisions with `python check_scorecards.py`.

The full reconstruction accepts the existing private, licensed raw cache and signed owner extracts. Supply `--intake` with each division’s native fixture ledger, provider targets, provider gaps, and earlier receiver vote rows as `ncaam-native.csv.gz`, `ncaam-provider.csv`, `ncaam-provider-gaps.csv.gz`, `ncaam-rows.csv.gz` and the corresponding women’s names. Supply `--raw` with both division subdirectories containing `whole-source-pack.zip`, `--signed` with the verified owner return ZIP, `--seeds` with each division’s original asset directory, `--tournament` with the dated recap ZIP, and repeated `--supplement` for subsequent provider receipt packages. Supply `--out` for results. Rebuilding the cards from distributed decisions requires only Python’s standard library.

[Frozen registration](registration.json) · [Source reconstruction](receiver.py) · [Independent public scorecard check](check_scorecards.py) · [Ties and highest scores](best-observed.csv)
