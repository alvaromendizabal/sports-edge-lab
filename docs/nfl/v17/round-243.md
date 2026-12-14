## Week 14 · R243 caucus and R244 spread results

[Open the game center](https://nfl.janusforecast.com/#tab=sunday) · [Compare models](r243-comparison.md) · [Review the caucus](r243-caucus.md) · [Check prices](pregame-prices.csv) · [Download the offline edition](Janus-NFL-V17.html)

Both validation leaders improved. Each season has half the weight. The 2026 columns compare calls on identical, on-time Kalshi questions through 207 finals. They include market fallbacks where inputs were missing. The published leaders are season-selected replays. The new selections used 2024 and 2025 outcomes only. Neither market reached 66.9% or 70% on these featured comparisons.

| Market | Prior validation | New validation | Change | Prior leader in 2026 | New leader in 2026 | Published in 2026 | Equal | Weighted | Popular |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Spread · 1 hour | RandomForest 58.49% | PyTorch 59.48% | +0.99 pp | 98/194 | 98/194 | 124/194 | 106/194 | 105/194 | 107/194 |
| Total · 5 minutes | PyTorch 59.13% | RandomForest 59.58% | +0.45 pp | 94/198 | 87/198 | 130/198 | 87/198 | 86/198 | 90/198 |

The first 194 games and the expanded on-time comparisons differ. The published spread replay remains 124/194. Totals moved from 128/194 to 130/198 as four more games qualified. Neither record includes independent forward grades. Later calculations and observations appear in a separate view. The 648 earlier weekly records and Circa sheet stay fixed.

### R244 · Latest spread result

The next 164,000 annual fits improved spread validation to **60.48%**. XGBoost scored 149/250 in 2024 and 154/251 in 2025. It did not displace the published model on any of 120 matched historical comparisons. The best total remained **59.58%**, with 152/248 in 2024 and 147/254 in 2025. R244 covered four of 16 configurations per feature subset. The [spread review](r244-challenge.md) stays separate from the R243 vote. The new spread model lacks the weekly inputs for a direct Pittsburgh–Jacksonville call.

### Pittsburgh at Jacksonville · Monday previews

| Kalshi | First by validation | Equal families | Weighted points | Popular vote | Eligible delegates |
| --- | --- | --- | --- | --- | ---: |
| Spread · 1 hour | PIT +6.5 (market fallback) | JAX -6.5 (6–1) | JAX -6.5 (7,519–1,259) | JAX -6.5 (34–22) | 56/800 |
| Total · 5 minutes | Over 37.5 (market fallback) | Over 37.5 (6–0) | Over 37.5 (7,579–0) | Over 37.5 (34–0) | 34/800 |
| Winner · 5 minutes | JAX (market fallback) | JAX (3–0) | JAX (3,728–0) | JAX (31–0) | 31/800 |

The published Kalshi top five favor Jacksonville −6.5 and Under 37.5. The R243 vote favors Jacksonville −6.5 and Over 37.5. All five R243 validation representatives fell back to the market because their weekly inputs were incomplete. Only 56 of 800 spread delegates and 34 of 800 total delegates could vote. The counts measure support for a side. Model agreement does not estimate the chance of winning. These are unsigned previews. The Kalshi quote was checked at 9:42 p.m. Pacific on December 13. Updating prices leaves the dates of the weekly model inputs unchanged. The [ranked forecast log](r243-preview.csv) identifies stale or missing inputs and market fallbacks. The earlier five ranked picks remain accessible for comparison.

### Coverage

R243 completed 600,760 annual fits in 120,152 batches with no failed batches. The combined search with Q241 and Q242 covered all 130,944 ordinary settings across eight families. It used all 1,023 nonempty combinations of ten feature groups for each family, four estimator settings, two target styles and two recency choices. The 48 additional control batches were excluded from voting. This covers the specified grid. Further model families and feature designs remain open.

Inspect five representatives and all three voting methods across ten cutoffs on Kalshi, DraftKings and FanDuel. The earlier Monday coverage is 464 of 500 positions, with 322 on time, 142 late, 35 missing DraftKings positions and one confidence abstention. Polymarket US has a current price check only. The new model comparison requires matched historical data.

[Validation counts](r243-validation.csv) · [Matched results](r243-paired.csv) · [Voting records](r243-caucus.csv) · [Caucus versus Q242](r243-versus-q242.csv) · [Week 14 comparison cards](r243-card-votes.csv) · [Delegate roster](r243-seats.csv)
