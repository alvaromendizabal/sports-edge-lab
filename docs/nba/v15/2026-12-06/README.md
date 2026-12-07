# NBA · December 6, 2026 validation scorecard

| Market / selection | Finals | Two-sided | Certified | Unresolved | Graded | Right / wrong | Accuracy | 95% CI | Matched control | More for 70% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Winner | 333 | 333 | — | 0 | 333 | 221 / 112 | 66.4% | 61.1%–71.2% | 221/333 | — |
| Spread · observed | 333 | 333 | 254 | 0 | 333 | 180 / 153 | 54.1% | 48.7%–59.3% | 180/333 | 54 |
| Spread · certified | 333 | 333 | 254 | 79 | 254 | 144 / 110 | 56.7% | 50.5%–62.6% | 144/254 | 34 |
| Total · observed | 333 | 333 | 245 | 0 | 333 | 187 / 146 | 56.2% | 50.8%–61.4% | 187/333 | 47 |
| Total · certified | 333 | 333 | 245 | 88 | 245 | 136 / 109 | 55.5% | 49.3%–61.6% | 136/245 | 36 |

Official fixture snapshot **Dec 06, 06:07 PM PST**. The table shows the best observed registered policy on each matched, settled population. Choosing the leader on these 2026–27 outcomes makes its ranking exploratory. “Certified” means the complete native menu and competing prices or defensible bounds prove the chosen line ranks first. “Observed” means the highest verified pair. These populations overlap. Each row uses one common line for every policy. Additional wins use the fixed graded denominator.

[Every completed game](completed-fixtures.csv) · [Full official season ledger](full-season-fixtures.csv) · [Today and the next seven days](upcoming.md) · [All due contract rows and missing quote tickers](due-contracts.csv.gz)

## Native quote coverage

The spread menus contained 10,989 contracts. 6,537 had two verified asks at T−15. The selected pair paid less than 1.86× on at least one side in 7 games.

The total menus contained 9,657 contracts. 5,375 had two verified asks at T−15. The selected pair paid less than 1.86× on at least one side in 29 games.

An independent event-level request checked all 390 remaining competitive tickers across 167 unresolved game/market combinations. It supplied no additional exact quote fields. [Independent audit](independent-checks.json) · [Minute-only and interval-bound counts](interval_diagnostics.json) · [Per-fixture proof receipts](interval_fixture_receipts.csv)

## Current-season comparisons

| Population | Current leader | Direct / fallback | Model-only / control-only correct | Registered trials |
| --- | --- | --- | --- | --- |
| Winner | Shorter native payout | 333 / 0 | 0 / 0 | 26 |
| Spread · observed | Shorter native payout | 333 / 0 | 0 / 0 | 30 |
| Spread · certified | Shorter native payout | 254 / 0 | 0 / 0 | 30 |
| Total · observed | Shorter native payout | 333 / 0 | 0 / 0 | 48 |
| Total · certified | Shorter native payout | 245 / 0 | 0 / 0 | 48 |

All three observed markets have comparable prices and settlements on **333 shared games**. [Three-market matched results](three-market-intersection.csv) · [All policy comparisons](policy-comparisons.csv) · [Leaders by family](family-leaders.csv) · [Direct, fallback, original issues, reconstructed issues and paired intervals](replay-and-original-issues.csv) · [Every model pick](policy-game-picks.csv.gz) · [Registered comparisons](trial-registration.json)

The frozen two-season winner benchmark is the shorter native payout. It is also the provisional spread and total benchmark from 2025–26. No 2024–25 spread or total validation price qualified. Some model replays reconstruct earlier inputs under a documented 48-hour publication assumption. Retrospective sides carry their actual calculation time. No training accuracy enters these tables.

[Historical validation and weighting sensitivity](history/README.md)

## A settled three-market example

Utah Jazz at Memphis Grizzlies on October 21. The cutoff was 4:45 p.m. Pacific (23:45 UTC). Memphis won 123–103, for 226 total points. Both selected spread and total were market-wide certified. Exact reciprocals and the ticker recover the ranking tuple.

| Market | Native ticker | YES / NO terms | YES / NO asks ($) | YES / NO gross payouts | Settled |
| --- | --- | --- | --- | --- | --- |
| winner | KXNBAGAME-26OCT21UTAMEM-MEM | Memphis Grizzlies / Utah Jazz | 14/25 / 9/20 | 25/14 / 20/9 | YES |
| spread | KXNBASPREAD-26OCT21UTAMEM-MEM2 | Memphis Grizzlies -1.5 / Utah Jazz +1.5 | 53/100 / 12/25 | 100/53 / 25/12 | YES |
| total | KXNBATOTAL-26OCT21UTAMEM-243 | Over 242.5 / Under 242.5 | 12/25 / 53/100 | 25/12 / 100/53 | NO |

[Quote, terms, settlement and fixture receipts](examples.csv)

## Next capture

The next scheduled named matchup reaches T−15 at **Dec 07, 03:45 PM PST**. Each market selects independently by maximizing its smaller gross payout, then the larger payout, then the ascending native ticker. NO wins an exact tie in the shorter-payout control. Cutoff prices come from native Kalshi quote evidence.


## Original pre-tip declarations

Two Huber variants had timestamped pre-tip declarations that matched the V15 selected ticker, handicap, terms and side. Each scored **1/7** on the same graded games. Both retain their predecessor registration. The original forecast and commitment clocks are in the [per-game ledger](policy-game-picks.csv.gz).

[Model clock audit](model-clocks.csv) · [Best trained, sport-only, market-assisted, hybrid and overall](model-family-results.csv) · [Cross-project comparison register](transfer.md) · [Native source examples, rank and payout](source_examples.json)

The normalized paired ask share shown for the market control is a quote-derived benchmark probability. The weekly file also gives the sport-only model probability where available. Each named upcoming fixture has a score outlook or its own explicit pending reason. The Cup slot with unassigned teams remains open.

The seven previously highlighted V14 games were repriced from their saved distributions with the V15 selector. The shorter payout scored 4/7 and the repriced Huber CDF 2/7 on that previously selected subset. Miami’s native choice moved to −11.5. [Seven-game repricing](seven-game-repricing.csv)
