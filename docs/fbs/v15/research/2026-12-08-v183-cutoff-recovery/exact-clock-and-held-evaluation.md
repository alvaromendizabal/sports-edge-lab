# FBS exact-clock prices and held-season results

The 2026 season census contains 901 completed fixtures. At exactly 15 minutes before kickoff, the archive verifies two opposing prices and a graded outcome for **816 winners, 897 spreads and 892 totals**. For **658 spreads and 606 totals**, the native menu and rival-price evidence also establishes that the selected contract maximized the lower gross payout. The extra 239 spread and 286 total observations remain eligible for the observed-price comparison. The two panels overlap. The winner target is the same on both panels. [Fixture coverage and market-wide proof](../2026-12-08-complete-season-v178/coverage-lookup/README.md) · [Native line audit](../2026-12-08-native-menu-recount/README.md)

| Evidence and model selection | Winner | Spread | Total |
|---|---:|---:|---:|
| Exact-clock observed, retained 2026 reviewed policies | 623/816 · 76.35% | 498/897 · 55.52% | 475/892 · 53.25% |
| Matched Kalshi shorter-payout side | 620/816 · 75.98% | 458/897 · 51.06% | 444/892 · 49.78% |
| Exact-clock certified, retained 2026 reviewed policies | 623/816 · 76.35% | 369/658 · 56.08% | 336/606 · 55.45% |
| Matched Kalshi shorter-payout side | 620/816 · 75.98% | 331/658 · 50.30% | 300/606 · 49.50% |

The first row keeps the policy selected on the close-to-15-minute panel and regrades its signed side on the exact-clock rows. The spread policy blends the local ExtraTrees score distribution and normalized native prices in equal proportions. The total policy uses an 84-day team settlement residual. The certified total row uses the earlier-season pooled-opponents policy with the 2016 ridge family removed. All policy rankings in this table used 2026 outcomes. [Retained policy IDs, correct counts, paired disagreements and missing fixtures](exact-clock-incumbents-and-held.csv) · [Published horizon decisions](../../weekly/horizons.json)

## What a prior-season choice did on 2026 games

A separate registered comparison chose each market policy from its **2025 validation accuracy**, weighting the regular season and postseason equally. Its 2026 held evaluation scored **620/816 winners, 333/658 certified spreads and 306/606 certified totals**. The matched Kalshi side scored 620, 331 and 300, respectively. On the broader exact-clock panel its spread selection scored **460/897** against 458 for Kalshi, and its total selection scored **442/892** against 444. The policy choice within this experiment is independent of the 2026 grades. The broader FBS research program had already reviewed 2026 results when it adapted these methods. [2025 selections and sample counts](../2026-12-08-phase-validation/prior-selections.csv) · [2026 held scorecards](../2026-12-08-phase-validation/scorecards.csv) · [Study design](../2026-12-08-phase-validation/phase-study.md)

The December 8 review froze the new five-day, one-day and one-hour selections for future use. **Zero independently settled prospective games** had accrued to those new selections at this review. Upcoming issues have their own recorded quote and publication times. [Dated forward issues](../../forward/week.md)

## Source verification

For every retained-policy row, the signed model decision matches the public fixture-price ledger on game, market, native ticker, Kalshi side, source-response SHA-256 and settlement. Both exact gross prices match the owner's signed contract ledger. Both the quote clock and snapshot clock equal the registered kickoff minus 900 seconds. The recount independently checked the signed YES/NO decision against the native result and deduplicated fixture IDs within each market. The price ledger SHA-256 is `96a5efa2e3d9bcc04c0cc2e7d0a1793006bdc9d79d0de416ea0936fd149940d8`. The frozen horizon registry SHA-256 is `958104bc98d39a98c02680e4962aa90d8d8f10a293cf9ca69c265cb1e565aaa3`. [Fixture prices and source identities](../2026-12-08-observed-before-cutoff/fixture-prices.csv) · [Fixture-level horizon decisions](../../weekly/horizon-fixtures.csv)
