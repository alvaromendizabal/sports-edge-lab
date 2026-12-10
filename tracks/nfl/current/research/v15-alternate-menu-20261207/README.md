# NFL validation using alternate lines and saved model decisions

The best observed spread setting scored **113/192 (58.9%)** against **99/192 (51.6%)** for the fixed shorter-payout side on the same Kalshi contracts. The earlier best was 107/192. The new setting used the model's original opinion where available. Otherwise it averaged the selected contract's price with a probability estimated from the other spread lines. This produced 40 correct calls where Kalshi was wrong and 26 losses where Kalshi was correct. The accuracy interval is 51.8%–65.6%. The observed difference is selection-exposed across 2,640 configurations.

| 2026 market | Frozen weekly owner | Matched shorter payout | Best across eligible studies | Best of three new weekly selectors | More correct for 70% from overall best |
|---|---:|---:|---:|---:|---:|
| Winner | 125/191 | 129/191 | 133/191 (69.6%) | 128/191 | 1 |
| Spread | 94/192 | 99/192 | 113/192 (58.9%) | 105/192 | 22 |
| Total | 105/192 | 101/192 | 109/192 (56.8%) | 103/192 | 26 |
| Spread, certified best line | 86/178 | 91/178 | 103/178 (57.9%) | 94/178 | 22 |
| Total, certified best line | 92/175 | 89/175 | 97/175 (55.4%) | 91/175 | 26 |

The prior total leaders remain the weekly market-offset comparisons on their respective populations. Market-wide certification establishes the chosen line. The best observed settings were identified after reviewing the full season. There are zero independently settled grades for the new methods, and prospective evidence has yet to establish a proven-best policy.

## What was evaluated

Six fixed rules estimated winner, signed spread and total probabilities using the other two-sided alternate contracts at the same observation. For winners, the spread market supplied an estimate at zero margin. The 2026 source supported these estimates directly on all 575 graded contracts across 192 completed games. The binary winner tied once. The 415 earlier 2025 grades used the locked shorter-payout fallback because the study's input was published before the 2026 season. The 2024 source has no graded pair. All 5,940 held calls and the originally paired controls were checked against the settlement ledger.

A second, separately registered comparison evaluated each of 880 original-direction saved configurations with three fixed rules. Two used a full-menu estimate when the original opinion was missing. The third required confirmation from the alternate prices before switching away from the shorter-payout side. The inputs cover saved estimator families, football feature sets, probability calibration, blends and side thresholds. The comparison produced 4,320 fixed scorecards across overlapping observed and certified populations. Its three weekly selectors used only previously settled games. Reversing all 39 eligible market outcomes in the final held week changed zero curve forecasts and zero weekly choices.

The registered season-wide grade census remains 990 observations across 762 completed games. The observed 2026 pairs were exact at T−15. The exact historical qualification and market-wide line proof columns are available in the fixture census. Separate completed and prospective issues retain their original times. These are validation counts. The three targets remain independent.

Six-rule registration (unavailable public artifact; original target: `registration.json`) · Archive comparison registration (unavailable public artifact; original target: `archived-opinion-registration.json`) · All fixed archive settings (unavailable public artifact; original target: `archive-menu-settings.csv`) · Leaders, weekly results and paired uncertainty (unavailable public artifact; original target: `archive-menu-scores.csv`) · Every 2026 decision on each comparison population (unavailable public artifact; original target: `archive-menu-decisions.csv`) · 117 weekly archive locks (unavailable public artifact; original target: `archive-menu-freezes.csv`) · All alternate-line scorecards (unavailable public artifact; original target: `alternate-menu-scores.csv`) · Season and week clocks (unavailable public artifact; original target: `alternate-menu-freezes.csv`) · Independent checks (unavailable public artifact; original target: `verification.json`) · Historical ledger, every missing game and original clocks (unavailable public artifact; original target: `../v15-settled-contract-validation-20261207/README.md`) · Current game cards (unavailable public artifact; original target: `../../upcoming-game-cards/README.md`)
