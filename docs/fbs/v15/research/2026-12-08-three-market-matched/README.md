# FBS 2026 football decisions on common fixtures

All 901 FBS-involved finals had an outright outcome. A December 8 retrospective policy combining the NFL-derived preseason stack with an archived FBS football forecast scored **706/901 (78.36%)**. For the 890 available two-sided markets, the policy preserved each recorded stack decision, scoring **695/890** against **692/890** for Kalshi. On the other 11, the archived ridge and native-calibrated forecasts both supplied direct directions. All 11 picked the designated home team and were correct. A designated-home fallback on those 11 produced exactly the same decisions. The designated-home fallback matched every call from the two fitted football fallbacks. The two archived unconditional models alone scored 704/901.

Across the full schedule, 703/901 reference directions were correct, including 11 derived only from last positive-volume trades. The historical paired-price control has 890 decisions. Selection used previously exposed 2026 results and the new policy has zero independently issued grades. Its 11 fallback calls are a reconstruction, with no historical issue assigned to the new policy. This receiving test applies the fixed-denominator fallback structure in NCAA entries 201 and 202. The paired NFL-derived head and archived FBS fallbacks retain their own inputs and model identities.

[Registration](fallback-registration.json) · [All 901 directions](fallback-winner-calls.csv) · [Three panels and six policies](fallback-winner-scorecards.csv) · [Python reproduction](fallback_winners.py)

## Three FBS markets on identical fixtures

Of the 901 completed FBS games, 890 have a verified winner, spread and total at or before T−15. The stricter intersection has 471 games with a two-sided winner at the cutoff and two market-wide certified lines. Holding the models fixed across both groups makes the effect of the coverage restriction visible.

| Price evidence on all three markets | Market | Fixed incumbent | Selected model | Kalshi | Net correct vs. Kalshi |
|---|---|---:|---:|---:|---:|
| Latest at or before T−15 | Winner | 659/890 | 695/890 (78.09%) | 692/890 | 3 |
| Latest at or before T−15 | Spread | 446/890 | 480/890 (53.93%) | 455/890 | 25 |
| Latest at or before T−15 | Total | 421/890 | 476/890 (53.48%) | 444/890 | 32 |
| Exact proof on all three markets | Winner | 340/471 | 362/471 (76.86%) | 357/471 | 5 |
| Exact proof on all three markets | Spread | 235/471 | 250/471 (53.08%) | 239/471 | 11 |
| Exact proof on all three markets | Total | 213/471 | 248/471 (52.65%) | 231/471 | 17 |

The selected models are the forecast-only preseason stack for winners, the V173 confidence-gated joint-margin rule for spreads and the V173 team residual rule for totals. Those models tied or led in the broad market-by-market results. This recount applies their saved decisions to each intersection without selecting again. Retrospective selection used 2026 outcomes. The individual exact-total leaderboard reaches 336/606 with a different choice. The broad-panel team residual model itself scores 316/606 in that same exact-total population.

All calculations use the original ticker, quote and settlement for each grade. Each comparison uses identical fixtures and contracts for the three policies within a market. The groups overlap. A missing contract remains visible in the full membership ledger. [901 fixture memberships and each missing market](cohort-membership.csv) · [36 scorecards by market, cohort and quote age](scorecards.csv) · [Per-market clock audit](../2026-12-08-price-clock-audit/README.md) · [All registered market leaders](../2026-12-08-observed-before-cutoff/registered-bounds/README.md)

The reproducible check reads four pinned public Git blobs in a full repository checkout and verifies each blob identity. Run it from the repository root with Python 3.11 or later.

```bash
python3 docs/fbs/v15/research/2026-12-08-three-market-matched/common_football_markets.py --repo . --output /tmp/fbs-three-markets
```
