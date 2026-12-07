# Historical native quote recovery

The December 7 batch checked every 2026 rival identified as potentially decisive and every winner contract missing its matched control. It covered 2,065 tickers across 203 exact T−15 minutes in 207 Kalshi requests. The exchange returned no additional executable pair at cutoff. The certified spread population stays at 621 games, the certified total population at 558, and winner control coverage at 780 among 901 finals.

| Market | Contracts checked | No exact minute for returned ticker | Ticker absent from response | Repeated existing side | Newly usable pairs |
|---|---:|---:|---:|---:|---:|
| Winner | 121 | 37 | 83 | 1 | 0 |
| Spread | 855 | 545 | 310 | 0 | 0 |
| Total | 1,089 | 653 | 436 | 0 | 0 |

All 207 calls succeeded. Across the three markets, 829 tickers were absent from the response, 1,235 returned no candle ending at cutoff and one confirmed a previously known side. Replaying from saved, hash-verified source bytes into an empty cache reproduced the findings. The receipt ledger SHA-256 is `08e2336b6d6c414e107fc56515f9624e737a90443c30685c53599535c0212bf1`.

The original rival bounds were also checked against two hypothetical exchange constraints. Whole-cent pricing alone, allowing a locked book, would identify zero additional spread or total menus. Adding a strictly positive gap between bid and ask could identify at most 37 more spread and 47 more total menus with an observed pair. Neither constraint has historical cutoff proof for these cases, so all 84 remain unresolved. Four spread and nine total games also lack an observed executable pair.

[Aggregate batch results and receipt fingerprints](results.json) · [Per-rival coverage ledger](../../current/rival-quote-gaps.csv.gz) · [Unresolved markets](../../current/coverage-gaps.csv.gz)
