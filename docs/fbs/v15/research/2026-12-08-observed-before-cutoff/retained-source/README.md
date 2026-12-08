# Earlier pregame prices and all 901 outright decisions

Reopening retained Kalshi **bid and ask** data supplied two-sided markets for 16 more winners, both previously missing spreads and the previously missing total. Fifteen previously priced markets also received closer observations. The active eligible-price comparison now covers **890 winners, 901 spreads and 901 totals**. The 34 restored observations are all earlier than T−15. Their distance from the target ranges from one minute to 63 hours 45 minutes. The dated row file supplies each clock.

The scan checked 22,612 distinct hash-verified source objects across 14 archives. On a single native contract and observed close, the purchase asks came from the YES ask and the complement of the YES bid. The scan excluded crossed prices, boundary values and synthetic bars. At the most recent eligible view, a spread or total was chosen by the highest lower payout with its actual tie-breaks. The registered primary outright representation had priority where both teams offered a valid two-sided contract at the same clock. Historical price evidence was drawn from retained archives. The two previously ungraded spread selections also received fresh confirmation of their finalized exchange outcomes. All 34 native outcomes agreed with the official score and the selected contract’s terms.

For the 11 remaining winner markets, all 189 archived V159 source batches were inspected. They identified 31 distinct raw order-book responses reaching back one minute from T−15 for those games. The original response bytes contained 36 one-sided observations and no two-sided pairs. The seven-day subscription search and independent event-endpoint check are documented in the [provider gap audit](../provider-gap-check/README.md).

### Outright winner benchmark on all 901 games

| Evidence for the market benchmark | Games | Held-week FBS calibration | Half-book-margin ridge | Kalshi |
|---|---:|---:|---:|---:|
| Two-sided prices at or before the cutoff | 890 | 693/890 | 693/890 | 692/890 |
| Remaining games, last positive-volume trade | 11 | 11/11 | 11/11 | 11/11 |
| All games with the separate trade fallback | 901 | **704/901** | **704/901** | **703/901** |

The model calls are the original held-game team selections, with registered IDs `native_calibration` and `ridge2020/half_book_margin/192`. The full comparison adds the last genuine pre-cutoff trade on the 11 open winner-price rows. A trade above 50 cents selects YES, and a trade at or below 50 cents selects NO. Each trade has positive volume and belongs to a single identified, settled outright contract. The CSV reports the closing time of the period containing the trade. Those eleven games still lack a verified two-sided winner price. The separate 890-game market-quote scorecard uses executable-pair evidence. The 901-game column measures a different benchmark.

[All 901 games and both model picks](all-901-winners.csv) · [Each of the 34 earlier quotes](restored-quotes.csv) · [Every trade-only game](only-trade-evidence.csv) · [Verified counts and source digest](verification.json) · [Snapshot and quote ages across all graded markets](clock-distribution.json)
