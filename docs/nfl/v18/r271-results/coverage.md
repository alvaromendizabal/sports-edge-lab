# NFL price coverage by season

**December 16, 2026 · Modeling stopped.** The archive covers 135,044 of 228,120 historical slots. Of those, 30,229 match the requested second and 104,815 are approximate. Every season includes the playoffs through its last completed game. There are 1,408 training finals, 285 validation finals including 13 playoff games, and 208 test finals including Pittsburgh at Jacksonville. The canceled Buffalo at Cincinnati game leaves 284 finals in 2022.

[Week 15 game desk](https://nfl.janusforecast.com/) · [Market and cutoff counts](all-cutoffs.csv) · [Original R271 results](README.md)

One slot means one game, one venue, one market and one cutoff. The three markets are winner, spread and total. We count the closest recorded pregame price for that venue, matchup, market and schedule version. A single observation may be closest to several cutoffs. An equally close earlier observation wins a tie. Exact refers to the archived timestamp and does not prove that an order could have filled.

## Remaining gaps

- **93,030 exchange slots.** The earliest archived standard Kalshi NFL winner contracts opened in May 2025 and the first spreads and totals in August 2025. No eligible native prices were recovered for either exchange for 2020–24. All 163 dated Polymarket US entries located in the separate 2025 audit were created after kickoff. FanDuel alone supplies its 2025 validation and selection. No book or global Polymarket price fills a US exchange slot.
- **Six sportsbook slots in 2020.** Neither DraftKings nor FanDuel had a verified original five-day price for Buffalo at Tennessee across the three markets. We checked 88 snapshots. Prices for the rescheduled game cannot be assigned to the original clock.
- **40 FanDuel slots in 2021.** Cincinnati at Las Vegas and Miami at the New York Jets each lack winner and spread pairs at all ten deadlines. Both have totals. A further 86 event requests recovered no additional pairs.
- **Zero historical slots missing in 2026.** The 24,960 slots include Polymarket US display history. For 4,114 US slots we lack an independent pair by the cutoff. The historical feed does not establish size or an independent update time on each side. Two Kalshi five-day slots first had pairs later. Both books have all 6,240 pairs apiece by their deadlines.

## Timing

The preferred windows are ±48 hours for five days, ±6 hours for two days and one day, ±30 minutes for two hours, and ±10 minutes for one hour and every minute cutoff. The 886 observations beyond those windows count as approximate. There are 25,499 closest observations after the requested time. A later price cannot enter the on-time record or selection, even when an earlier eligible price also exists. No prices from kickoff onward count. This report leaves model fits, ranks, grades and forward records unchanged.

| Season | Venue | Required | Exact | Approximate | Missing | Paired by cutoff |
|---|---|---:|---:|---:|---:|---:|
| 2026 | Kalshi | 6,240 | 3,729 | 2,511 | 0 | 6,238 |
| 2026 | DraftKings | 6,240 | 0 | 6,240 | 0 | 6,240 |
| 2026 | FanDuel | 6,240 | 0 | 6,240 | 0 | 6,240 |
| 2026 | Polymarket US | 6,240 | 6,238 | 2 | 0 | 2,126 |
| 2025 | Kalshi | 8,550 | 6,635 | 1,915 | 0 | 8,460 |
| 2025 | DraftKings | 8,550 | 0 | 8,550 | 0 | 8,544 |
| 2025 | FanDuel | 8,550 | 0 | 8,550 | 0 | 8,544 |
| 2025 | Polymarket US | 8,550 | 0 | 0 | 8,550 | 0 |
| 2024 | Kalshi | 8,550 | 0 | 0 | 8,550 | 0 |
| 2024 | DraftKings | 8,550 | 0 | 8,550 | 0 | 8,550 |
| 2024 | FanDuel | 8,550 | 0 | 8,550 | 0 | 8,529 |
| 2024 | Polymarket US | 8,550 | 0 | 0 | 8,550 | 0 |
| 2023 | Kalshi | 8,550 | 0 | 0 | 8,550 | 0 |
| 2023 | DraftKings | 8,550 | 0 | 8,550 | 0 | 8,541 |
| 2023 | FanDuel | 8,550 | 0 | 8,550 | 0 | 8,541 |
| 2023 | Polymarket US | 8,550 | 0 | 0 | 8,550 | 0 |
| 2022 | Kalshi | 8,520 | 0 | 0 | 8,520 | 0 |
| 2022 | DraftKings | 8,520 | 279 | 8,241 | 0 | 8,517 |
| 2022 | FanDuel | 8,520 | 237 | 8,283 | 0 | 8,505 |
| 2022 | Polymarket US | 8,520 | 0 | 0 | 8,520 | 0 |
| 2021 | Kalshi | 8,550 | 0 | 0 | 8,550 | 0 |
| 2021 | DraftKings | 8,550 | 3,624 | 4,926 | 0 | 8,515 |
| 2021 | FanDuel | 8,550 | 3,214 | 5,296 | 40 | 8,413 |
| 2021 | Polymarket US | 8,550 | 0 | 0 | 8,550 | 0 |
| 2020 | Kalshi | 8,070 | 0 | 0 | 8,070 | 0 |
| 2020 | DraftKings | 8,070 | 3,323 | 4,744 | 3 | 7,987 |
| 2020 | FanDuel | 8,070 | 2,950 | 5,117 | 3 | 7,874 |
| 2020 | Polymarket US | 8,070 | 0 | 0 | 8,070 | 0 |

## All historical prices

The denominator applies separately to each cutoff. Each value counts game and market combinations.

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
| 2021 | FanDuel | 855 | 851 | 851 | 851 | 851 | 851 | 851 | 851 | 851 | 851 | 851 |
| 2021 | Polymarket US | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2020 | Kalshi | 807 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2020 | DraftKings | 807 | 804 | 807 | 807 | 807 | 807 | 807 | 807 | 807 | 807 | 807 |
| 2020 | FanDuel | 807 | 804 | 807 | 807 | 807 | 807 | 807 | 807 | 807 | 807 | 807 |
| 2020 | Polymarket US | 807 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Exact to the second

The denominator applies separately to each cutoff. Each value counts game and market combinations.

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

The denominator applies separately to each cutoff. Each value counts game and market combinations.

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
| 2021 | FanDuel | 855 | 794 | 583 | 582 | 700 | 582 | 295 | 582 | 295 | 582 | 301 |
| 2021 | Polymarket US | 855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2020 | Kalshi | 807 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2020 | DraftKings | 807 | 541 | 534 | 531 | 528 | 528 | 282 | 540 | 354 | 555 | 351 |
| 2020 | FanDuel | 807 | 722 | 546 | 534 | 678 | 528 | 282 | 540 | 369 | 555 | 363 |
| 2020 | Polymarket US | 807 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Missing prices

The denominator applies separately to each cutoff. Each value counts game and market combinations.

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
| 2021 | FanDuel | 855 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| 2021 | Polymarket US | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 | 855 |
| 2020 | Kalshi | 807 | 807 | 807 | 807 | 807 | 807 | 807 | 807 | 807 | 807 | 807 |
| 2020 | DraftKings | 807 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2020 | FanDuel | 807 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2020 | Polymarket US | 807 | 807 | 807 | 807 | 807 | 807 | 807 | 807 | 807 | 807 | 807 |

## Independent paired archive by deadline

The denominator applies separately to each cutoff. Each value counts game and market combinations.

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

Use the rows marked **all** for the three-market totals. The individual market rows break down those same slots. The full historical count is **covered**. The fields **snapExact**, **approx** and **missing** partition the denominator. The field **outside** counts observations beyond the preferred window. **histLate** counts the closest observations after the cutoff. **by** counts the paired archive available at or before the deadline, excluding display-only additions. **price** and **priceExact** describe the separately resolved on-time archive with display history. They can differ from the retrospective counts when additional timestamped records are available only for comparison. **original** preserves coverage at the research freeze. Historical comparisons never authorize a model restart.
