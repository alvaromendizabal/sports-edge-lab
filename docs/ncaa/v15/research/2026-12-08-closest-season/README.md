# Closest available NCAA cutoff prices, 2026–27

The men’s and women’s scorecards use the December 8, 2026, 10:00 a.m. Pacific owner returns. They cover 2,014 men’s finals and 1,965 women’s finals. Each market has one row per completed fixture. A selected price appears once even when several sources or evidence tiers cover the game.

| Division | Market | Best observed validation method | Correct/graded | Kalshi on those contracts | Accuracy | Missing | Extra correct for 70% |
|---|---|---|---:|---:|---:|---:|---:|
| Men | Winner | PyTorch outright-win forecast, used through an 80% market-implied confidence ceiling | 1058/1448 | 1051/1448 | 73.1% | 566 | 0 |
| Men | Spread | Agreement with the five-game score policy, with a half-weight alternate-line curve fallback | 870/1535 | 849/1535 | 56.7% | 479 | 205 |
| Men | Total | Saved points or chronological earlier scores on provider contracts, shorter payout on native selections | 899/1599 | 879/1599 | 56.2% | 415 | 221 |
| Women | Winner | Linear margin forecast with a 60% market-implied confidence ceiling | 262/319 | 258/319 | 82.1% | 1646 | 0 |
| Women | Spread | Linear margin forecast with a 55% market-implied confidence ceiling | 284/435 | 281/435 | 65.3% | 1530 | 21 |
| Women | Total | Residual policy elected using prior-season results | 331/512 | 325/512 | 64.6% | 1453 | 28 |

The 141,496 method–market comparisons include settings that make identical decisions. The 70% goal was reached on both winner panels. Each spread and total remains below 70% on its season-wide panel. Choosing the displayed method after reviewing 2026–27 outcomes leaves every comparative best unproven.

## Exact cutoff and proven menus

Each row below independently ranks all registered comparisons on that subset. Exact native price evidence attests the cutoff timestamp. For spreads and totals, a certified menu additionally proves that the retained line maximized the smaller of its two gross payouts. Winner verification concerns the single two-team instrument.

| Division | Market | Best exact / graded | Exact Kalshi | Best certified line or verified winner / graded | Matched Kalshi | Certified-menu or verified-instrument leader |
|---|---|---:|---:|---:|---:|---|
| Men | Winner | 592/818 | 586 | 592/818 | 586 | native Monday 2 |
| Men | Spread | 693/1189 | 671 | 113/198 | 100 | frontier_f04aefb75e1907790e260da7  /  0.55  /  curve |
| Men | Total | 688/1206 | 680 | 108/189 | 99 | earlier_date_score_shrink10 |
| Women | Winner | 160/196 | 156 | 160/196 | 156 | frontier_1d0358f3cb2afb4875e0affd  /  0.6  /  market |
| Women | Spread | 251/374 | 248 | 62/102 | 55 | pure_native_bracket |
| Women | Total | 259/377 | 254 | 47/71 | 40 | residual_84d_24_2 |

The women’s certified spread leader is the native bracket policy at 62/102. The women’s certified total leader is the 84-day residual, shrinkage 24, adjustment multiplier 2 at 47/71 against Kalshi’s 40/71. The preceding published certified-total comparison reported 44/71. Season-wide weekly elections and deduplicated targets can change the earlier training population used for later decisions.

## Uncertainty and original issues

The model accuracy interval is a 95% Wilson interval. The paired difference interval resamples seven Pacific calendar weeks together, using 5,000 fixed-seed paired bootstrap draws. Both intervals are descriptive after model selection. They do not correct for comparisons across candidates.

| Division | Market | Accuracy interval | Model minus Kalshi, weekly interval (pp) | Winner of comparison used a model component / used control | Independently issued native side, correct/graded | Its Kalshi correct/graded |
|---|---|---:|---:|---:|---:|---:|
| Men | Winner | 70.7%–75.3% | +0.00 to +1.46 | 62 / 1386 | 40/54 | 42/54 |
| Men | Spread | 54.2%–59.1% | +0.33 to +2.51 | 1146 / 389 | 4/6 | 2/6 |
| Men | Total | 53.8%–58.6% | -0.06 to +3.06 | 391 / 1208 | 4/14 | 6/14 |
| Women | Winner | 77.6%–85.9% | +0.00 to +2.40 | 9 / 310 | 38/46 | 38/46 |
| Women | Spread | 60.7%–69.6% | +0.00 to +1.24 | 24 / 411 | 1/5 | 3/5 |
| Women | Total | 60.4%–68.7% | +0.00 to +2.26 | 137 / 375 | 4/9 | 5/9 |

The original-side column requires the same native ticker, an originally saved side and issuance at or before cutoff. It covers separate historical issues. Newly reconstructed champions have zero historical issues of their own. Each fixture row preserves the source quote, observed snapshot, original forecast and available exact-contract native issue clocks.

## Source and model coverage

1. The owner first chooses the latest qualifying two-sided snapshot at or before scheduled tip minus 15 minutes, before consulting settlement or the ability to grade Kalshi. Its spread and total menu ranks by greatest smaller gross payout, then greatest larger payout and stable contract identifier. There is no floor or cap. This search covers the provider and native history recovered by the shared owner. Unknown or absent quotes remain individually listed.
2. The source audit covered 5,106 provider and 4,721 native priced projections. Native observations and proven-menu labels selected the same ticker on every overlap. Authentic native metadata resolved 81 earlier equal-payout spread/total controls. Three of five remaining equal-payout winner observations had a closer verified native price. Men’s 6650995 and women’s 6647782 retain the chosen ungraded earlier price. The only two unmatched native price projections were for postponed women’s fixture 6648974. Eight men’s official placeholder tips were independently verified against contemporaneous school schedules. Seven contributed 21 earlier observed prices.
3. The archive comparison uses individual signed win, margin, total and paired team-score objects, feature selections, ablations, calibration variants and the equal-family vote. The 27 confidence-grid rules per object combine nine market-implied confidence ceilings with market, alternate-curve or stacked fallbacks. Other comparators include NCAA saved-point, shrinkage and distribution policies, alternate-curve/component blends, NFL/NBA residuals and committees, FBS brackets and phase elections, and the prior-only/chronological 38-method receiver. All comparisons share the same contract and market control within a league and market.
4. The men’s winning PyTorch object and women’s winning linear object each have 204 core-all-source features. The men’s training starts in 2020–21. The women’s object uses all available training seasons. The inventory labels both source models `unqualified_reconstruction`. Their number of supported games and market fallbacks are shown above. These are retrospective nominations. The donor register was frozen through entry 190.
5. Grading existing availability/feature ablations exposes differing original commit clocks. The earlier paired-feature study has 90 unique supported men’s games and zero direct women’s head-to-head feature comparisons. A causal feature effect and a forward accuracy claim remain unestablished. Aggregate-only historical studies without a fixture/contract ballot retain their original published populations and are excluded from this season-wide rank.

## Downloads

- **Men.** [Full model/market scoreboard](ncaam/closest-season-scorecards.csv.gz) · [All completed fixture-markets, prices, selections, missing inputs and issue clocks](ncaam/closest-season-fixtures.csv.gz) · [Three leaders, exact and certified ranks, ties and uncertainty](ncaam/closest-season-leaders.csv) · [Machine-readable summary](ncaam/closest-season.json)
- **Women.** [Full model/market scoreboard](ncaaw/closest-season-scorecards.csv.gz) · [All completed fixture-markets, prices, selections, missing inputs and issue clocks](ncaaw/closest-season-fixtures.csv.gz) · [Three leaders, exact and certified ranks, ties and uncertainty](ncaaw/closest-season-leaders.csv) · [Machine-readable summary](ncaaw/closest-season.json)

[Signed transfer study through 187](../2026-12-08-prior-stack-187/README.md) · [Added West Virginia observation](../2026-12-08-prior-stack-187/qualified-winner/README.md) · [Original feature-pair study](../2026-12-07-paired-features/README.md) · [NCAA owner instructions](../../../../../protocols/v15/ncaa/owner.md) · [Shared donor register](../../../../../protocols/v15/transfer-ledger.jsonl)

[Verified cause for every exclusion, entry 191 receiving tests, and 200 additional signed model and transfer checks](evidence-and-intake191/README.md)
