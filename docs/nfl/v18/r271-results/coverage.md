# NFL price coverage by season

**December 16, 2026 · Modeling stopped.** The archive covers 135,090 of 228,120 historical slots. Of those, 30,229 match the requested second and 104,851 have approximate times. The remaining ten included slots have an inferred venue and unknown time. Every season includes the playoffs through its last completed game. There are 1,408 training finals, 285 validation finals including 13 playoff games, and 208 test finals including Pittsburgh at Jacksonville. The canceled Buffalo at Cincinnati game leaves 284 finals in 2022.

[Week 15 game desk](https://nfl.janusforecast.com/) · [Market and cutoff counts](all-cutoffs.csv) · [Original R271 results](README.md)

One slot means one game, one venue, one market and one cutoff. The three markets are winner, spread and total. The main comparison uses the closest eligible pregame observation. The historical view also includes the labeled exceptions below. A single observation may be closest to several cutoffs. An equally close earlier observation wins a tie. Exact refers to the archived timestamp and does not prove that an order could have filled.

## What changed in the 2020 and 2021 sportsbook review

The two books cover 33,240 of 33,240 questions across those seasons. The archive originally lacked 46. Six revised-schedule slots and 30 explicitly attributed report slots are now included as approximate. The ten Bengals–Raiders winner slots are included only in the expanded count. They have no verified FanDuel pair or paired timestamp.

- **Buffalo at Tennessee, October 2020.** The [NFL moved this game](https://www.tennesseetitans.com/news/titans-bills-rescheduled-for-tuesday-at-nissan-stadium) from Sunday to Tuesday. Both books have all three markets on the Tuesday schedule. The October 6 five-day deadline keeps its original time. For historical comparison only, the closest verified pairs recovered on the new clock were October 12 at 13:55 UTC for DraftKings and 14:45 UTC for FanDuel. This also brings six two-day comparisons closer to the deadline. The [October 4 FanDuel opening spread](https://www.sportsbettingdime.com/news/nfl/nfl-week-5-opening-lines-spreads/) has no publication hour and the page was subsequently edited. It remains a separate reference.
- **Miami at the New York Jets.** [Sports Betting Dime](https://www.sportsbettingdime.com/news/nfl/week-11-odds-opening-lines-spreads-all-games/) reported both FanDuel moneyline and spread payouts at 23:23 UTC on November 14, 2021. [Jets X-Factor](https://jetsxfactor.com/2021/11/21/ny-jets-vs-miami-dolphins-week-10-preview-joe-flacco/) reported both pairs at 12:00 UTC on November 21. The closer publication supplies each approximate comparison. Publication time is distinct from a sportsbook update.
- **Cincinnati at Las Vegas.** [ClutchPoints](https://clutchpoints.com/betting/nfl-odds-bengals-raiders-week-11-odds-prediction-pick-and-more) reported both FanDuel spread payouts at 14:10 UTC on November 20, 2021. [Sporting News](https://www.sportingnews.com/us/nfl/news/nfl-odds-lines-spreads-week-11/1o9xurnt1b1xl1qeapr29rrktk) named FanDuel for the Cincinnati moneyline. [Sportskeeda](https://hindi3.sportskeeda.com/nfl/raiders-vs-bengals-prediction-odds-picks-nfl-week-11) published both moneylines without naming the sportsbook and displays a November 2022 edit. The latter report agrees with the named Cincinnati price and with both sides of the reported spread and total. Those matches do not prove the sportsbook identity of the Las Vegas payout.

The provider review linked 1,027 archived snapshots from November 14 through the last available one before Cincinnati kicked off on November 21, 2021. No intervening provider links were missing. The two games had FanDuel totals, but no verified FanDuel moneyline or spread pair in this sequence. The supplemental records have no effect on original locks, training, selection, scoring or forward results.

## Exchange history

- **93,030 exchange slots.** The earliest archived standard Kalshi NFL winner contracts opened in May 2025 and the first spreads and totals in August 2025. No eligible native prices were recovered for either exchange for 2020–24. All 163 dated Polymarket US entries located in the separate 2025 audit were created after kickoff. FanDuel alone supplies its 2025 validation and selection. No book or global Polymarket price fills a US exchange slot.
- **Zero historical slots missing in 2026.** The 24,960 slots include Polymarket US display history. For 4,114 US slots we lack an independent pair by the cutoff. The historical feed does not establish size or an independent update time on each side. Two Kalshi five-day slots first had pairs later. Both books have all 6,240 pairs apiece by their deadlines.

## Timing

The preferred windows are ±48 hours for five days, ±6 hours for two days and one day, ±30 minutes for two hours, and ±10 minutes for one hour and every minute cutoff. The 920 observations beyond those windows count as approximate. There are 25,511 closest observations after the requested time. A later price cannot enter the on-time record or selection, even when an earlier eligible price also exists. No prices from kickoff onward count. This report leaves model fits, ranks, grades and forward records unchanged.

| Season | Venue | Required | Exact | Approximate | Inferred | Missing | Paired by cutoff |
|---|---|---:|---:|---:|---:|---:|---:|
| 2026 | Kalshi | 6,240 | 3,729 | 2,511 | 0 | 0 | 6,238 |
| 2026 | DraftKings | 6,240 | 0 | 6,240 | 0 | 0 | 6,240 |
| 2026 | FanDuel | 6,240 | 0 | 6,240 | 0 | 0 | 6,240 |
| 2026 | Polymarket US | 6,240 | 6,238 | 2 | 0 | 0 | 2,126 |
| 2025 | Kalshi | 8,550 | 6,635 | 1,915 | 0 | 0 | 8,460 |
| 2025 | DraftKings | 8,550 | 0 | 8,550 | 0 | 0 | 8,544 |
| 2025 | FanDuel | 8,550 | 0 | 8,550 | 0 | 0 | 8,544 |
| 2025 | Polymarket US | 8,550 | 0 | 0 | 0 | 8,550 | 0 |
| 2024 | Kalshi | 8,550 | 0 | 0 | 0 | 8,550 | 0 |
| 2024 | DraftKings | 8,550 | 0 | 8,550 | 0 | 0 | 8,550 |
| 2024 | FanDuel | 8,550 | 0 | 8,550 | 0 | 0 | 8,529 |
| 2024 | Polymarket US | 8,550 | 0 | 0 | 0 | 8,550 | 0 |
| 2023 | Kalshi | 8,550 | 0 | 0 | 0 | 8,550 | 0 |
| 2023 | DraftKings | 8,550 | 0 | 8,550 | 0 | 0 | 8,541 |
| 2023 | FanDuel | 8,550 | 0 | 8,550 | 0 | 0 | 8,541 |
| 2023 | Polymarket US | 8,550 | 0 | 0 | 0 | 8,550 | 0 |
| 2022 | Kalshi | 8,520 | 0 | 0 | 0 | 8,520 | 0 |
| 2022 | DraftKings | 8,520 | 279 | 8,241 | 0 | 0 | 8,517 |
| 2022 | FanDuel | 8,520 | 237 | 8,283 | 0 | 0 | 8,505 |
| 2022 | Polymarket US | 8,520 | 0 | 0 | 0 | 8,520 | 0 |
| 2021 | Kalshi | 8,550 | 0 | 0 | 0 | 8,550 | 0 |
| 2021 | DraftKings | 8,550 | 3,624 | 4,926 | 0 | 0 | 8,515 |
| 2021 | FanDuel | 8,550 | 3,214 | 5,326 | 10 | 0 | 8,413 |
| 2021 | Polymarket US | 8,550 | 0 | 0 | 0 | 8,550 | 0 |
| 2020 | Kalshi | 8,070 | 0 | 0 | 0 | 8,070 | 0 |
| 2020 | DraftKings | 8,070 | 3,323 | 4,747 | 0 | 0 | 7,987 |
| 2020 | FanDuel | 8,070 | 2,950 | 5,120 | 0 | 0 | 7,874 |
| 2020 | Polymarket US | 8,070 | 0 | 0 | 0 | 8,070 | 0 |

## All historical prices

The denominator applies separately to each cutoff. Each number counts game and market combinations.

| Year | Venue | Per cutoff | 5d | 2d | 1d | 2h | 1h | 45m | 30m | 15m | 10m | 5m |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2026 | Kalshi | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 |
| 2026 | DraftKings | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 |
| 2026 | FanDuel | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 |
| 2026 | Polymarket US | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 |
| 2025 | Kalshi | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 |
| 2025 | DraftKings | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 |
| 2025 | FanDuel | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 |
| 2025 | Polymarket US | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2024 | Kalshi | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2024 | DraftKings | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 |
| 2024 | FanDuel | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 |
| 2024 | Polymarket US | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2023 | Kalshi | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2023 | DraftKings | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 |
| 2023 | FanDuel | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 |
| 2023 | Polymarket US | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2022 | Kalshi | 852 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2022 | DraftKings | 852 | 852 | 852 | 852 | 852 | 852 | 852 | 852 | 852 | 852 | 852 |
| 2022 | FanDuel | 852 | 852 | 852 | 852 | 852 | 852 | 852 | 852 | 852 | 852 | 852 |
| 2022 | Polymarket US | 852 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2021 | Kalshi | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2021 | DraftKings | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 |
| 2021 | FanDuel | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 |
| 2021 | Polymarket US | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2020 | Kalshi | 807 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2020 | DraftKings | 807 | 807 | 807 | 807 | 807 | 807 | 807 | 807 | 807 | 807 | 807 |
| 2020 | FanDuel | 807 | 807 | 807 | 807 | 807 | 807 | 807 | 807 | 807 | 807 | 807 |
| 2020 | Polymarket US | 807 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Exact to the second

The denominator applies separately to each cutoff. Each number counts game and market combinations.

| Year | Venue | Per cutoff | 5d | 2d | 1d | 2h | 1h | 45m | 30m | 15m | 10m | 5m |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2026 | Kalshi | 624 | 341 | 357 | 377 | 475 | 477 | 288 | 313 | 622 | 83 | 396 |
| 2026 | DraftKings | 624 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026 | FanDuel | 624 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026 | Polymarket US | 624 | 624 | 624 | 624 | 622 | 624 | 624 | 624 | 624 | 624 | 624 |
| 2025 | Kalshi | 855 | 524 | 440 | 437 | 751 | 762 | 713 | 707 | 756 | 751 | 794 |
| 2025 | DraftKings | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025 | FanDuel | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025 | Polymarket US | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2024 | Kalshi | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2024 | DraftKings | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2024 | FanDuel | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2024 | Polymarket US | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2023 | Kalshi | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2023 | DraftKings | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2023 | FanDuel | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2023 | Polymarket US | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2022 | Kalshi | 852 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2022 | DraftKings | 852 | 39 | 36 | 33 | 18 | 18 | 33 | 18 | 33 | 18 | 33 |
| 2022 | FanDuel | 852 | 9 | 36 | 33 | 6 | 18 | 33 | 18 | 33 | 18 | 33 |
| 2022 | Polymarket US | 852 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2021 | Kalshi | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2021 | DraftKings | 855 | 274 | 276 | 276 | 276 | 276 | 564 | 276 | 569 | 276 | 561 |
| 2021 | FanDuel | 855 | 57 | 268 | 269 | 151 | 269 | 556 | 269 | 556 | 269 | 550 |
| 2021 | Polymarket US | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2020 | Kalshi | 807 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2020 | DraftKings | 807 | 263 | 273 | 276 | 279 | 279 | 525 | 267 | 453 | 252 | 456 |
| 2020 | FanDuel | 807 | 82 | 261 | 273 | 129 | 279 | 525 | 267 | 438 | 252 | 444 |
| 2020 | Polymarket US | 807 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Approximate prices

The denominator applies separately to each cutoff. Each number counts game and market combinations.

| Year | Venue | Per cutoff | 5d | 2d | 1d | 2h | 1h | 45m | 30m | 15m | 10m | 5m |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2026 | Kalshi | 624 | 283 | 267 | 247 | 149 | 147 | 336 | 311 | 2 | 541 | 228 |
| 2026 | DraftKings | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 |
| 2026 | FanDuel | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 |
| 2026 | Polymarket US | 624 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025 | Kalshi | 855 | 331 | 415 | 418 | 104 | 93 | 142 | 148 | 99 | 104 | 61 |
| 2025 | DraftKings | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 |
| 2025 | FanDuel | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 |
| 2025 | Polymarket US | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2024 | Kalshi | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2024 | DraftKings | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 |
| 2024 | FanDuel | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 |
| 2024 | Polymarket US | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2023 | Kalshi | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2023 | DraftKings | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 |
| 2023 | FanDuel | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 |
| 2023 | Polymarket US | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2022 | Kalshi | 852 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2022 | DraftKings | 852 | 813 | 816 | 819 | 834 | 834 | 819 | 834 | 819 | 834 | 819 |
| 2022 | FanDuel | 852 | 843 | 816 | 819 | 846 | 834 | 819 | 834 | 819 | 834 | 819 |
| 2022 | Polymarket US | 852 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2021 | Kalshi | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2021 | DraftKings | 855 | 581 | 579 | 579 | 579 | 579 | 291 | 579 | 286 | 579 | 294 |
| 2021 | FanDuel | 855 | 797 | 586 | 585 | 703 | 585 | 298 | 585 | 298 | 585 | 304 |
| 2021 | Polymarket US | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2020 | Kalshi | 807 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2020 | DraftKings | 807 | 544 | 534 | 531 | 528 | 528 | 282 | 540 | 354 | 555 | 351 |
| 2020 | FanDuel | 807 | 725 | 546 | 534 | 678 | 528 | 282 | 540 | 369 | 555 | 363 |
| 2020 | Polymarket US | 807 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Inferred source, paired timestamp unknown

The denominator applies separately to each cutoff. Each number counts game and market combinations.

| Year | Venue | Per cutoff | 5d | 2d | 1d | 2h | 1h | 45m | 30m | 15m | 10m | 5m |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2026 | Kalshi | 624 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026 | DraftKings | 624 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026 | FanDuel | 624 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026 | Polymarket US | 624 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025 | Kalshi | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025 | DraftKings | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025 | FanDuel | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025 | Polymarket US | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2024 | Kalshi | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2024 | DraftKings | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2024 | FanDuel | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2024 | Polymarket US | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2023 | Kalshi | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2023 | DraftKings | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2023 | FanDuel | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2023 | Polymarket US | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2022 | Kalshi | 852 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2022 | DraftKings | 852 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2022 | FanDuel | 852 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2022 | Polymarket US | 852 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2021 | Kalshi | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2021 | DraftKings | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2021 | FanDuel | 855 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2021 | Polymarket US | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2020 | Kalshi | 807 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2020 | DraftKings | 807 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2020 | FanDuel | 807 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2020 | Polymarket US | 807 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Missing prices

The denominator applies separately to each cutoff. Each number counts game and market combinations.

| Year | Venue | Per cutoff | 5d | 2d | 1d | 2h | 1h | 45m | 30m | 15m | 10m | 5m |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2026 | Kalshi | 624 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026 | DraftKings | 624 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026 | FanDuel | 624 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026 | Polymarket US | 624 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025 | Kalshi | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025 | DraftKings | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025 | FanDuel | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025 | Polymarket US | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 |
| 2024 | Kalshi | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 |
| 2024 | DraftKings | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2024 | FanDuel | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2024 | Polymarket US | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 |
| 2023 | Kalshi | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 |
| 2023 | DraftKings | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2023 | FanDuel | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2023 | Polymarket US | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 |
| 2022 | Kalshi | 852 | 852 | 852 | 852 | 852 | 852 | 852 | 852 | 852 | 852 | 852 |
| 2022 | DraftKings | 852 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2022 | FanDuel | 852 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2022 | Polymarket US | 852 | 852 | 852 | 852 | 852 | 852 | 852 | 852 | 852 | 852 | 852 |
| 2021 | Kalshi | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 |
| 2021 | DraftKings | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2021 | FanDuel | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2021 | Polymarket US | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 |
| 2020 | Kalshi | 807 | 807 | 807 | 807 | 807 | 807 | 807 | 807 | 807 | 807 | 807 |
| 2020 | DraftKings | 807 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2020 | FanDuel | 807 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2020 | Polymarket US | 807 | 807 | 807 | 807 | 807 | 807 | 807 | 807 | 807 | 807 | 807 |

## Independent paired archive by deadline

The denominator applies separately to each cutoff. Each number counts game and market combinations.

| Year | Venue | Per cutoff | 5d | 2d | 1d | 2h | 1h | 45m | 30m | 15m | 10m | 5m |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2026 | Kalshi | 624 | 622 | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 |
| 2026 | DraftKings | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 |
| 2026 | FanDuel | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 | 624 |
| 2026 | Polymarket US | 624 | 174 | 212 | 214 | 218 | 218 | 218 | 218 | 218 | 218 | 218 |
| 2025 | Kalshi | 855 | 769 | 851 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 |
| 2025 | DraftKings | 855 | 849 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 |
| 2025 | FanDuel | 855 | 849 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 |
| 2025 | Polymarket US | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2024 | Kalshi | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2024 | DraftKings | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 |
| 2024 | FanDuel | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 852 | 852 | 840 |
| 2024 | Polymarket US | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2023 | Kalshi | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2023 | DraftKings | 855 | 846 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 |
| 2023 | FanDuel | 855 | 849 | 852 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 |
| 2023 | Polymarket US | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2022 | Kalshi | 852 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2022 | DraftKings | 852 | 849 | 852 | 852 | 852 | 852 | 852 | 852 | 852 | 852 | 852 |
| 2022 | FanDuel | 852 | 843 | 852 | 852 | 852 | 852 | 852 | 852 | 849 | 852 | 849 |
| 2022 | Polymarket US | 852 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2021 | Kalshi | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2021 | DraftKings | 855 | 823 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 852 |
| 2021 | FanDuel | 855 | 760 | 851 | 851 | 851 | 851 | 851 | 851 | 851 | 851 | 845 |
| 2021 | Polymarket US | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2020 | Kalshi | 807 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2020 | DraftKings | 807 | 742 | 798 | 798 | 807 | 807 | 807 | 807 | 807 | 807 | 807 |
| 2020 | FanDuel | 807 | 748 | 796 | 798 | 807 | 804 | 807 | 804 | 753 | 765 | 792 |
| 2020 | Polymarket US | 807 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## CSV fields

Use the rows marked **all** for the three-market totals. The individual market rows break down those same slots. The full historical count is **covered**. The fields **snapExact**, **approx**, **inferred** and **missing** partition the denominator. The field **outside** counts observations beyond the preferred window. **histLate** counts the closest observations after the cutoff. **by** counts the paired archive available at or before the deadline, excluding display-only additions. **price** and **priceExact** describe the separately resolved on-time archive with display history. They can differ from the retrospective counts when additional timestamped records are available only for comparison. **original** preserves coverage at the research freeze. Historical comparisons never authorize a model restart. **before_recovery** captures historical coverage before this review. **published_pairs** and **from_revised_schedule** are the additional sourced comparisons. **inferred** is counted separately from all attributed pairs.
