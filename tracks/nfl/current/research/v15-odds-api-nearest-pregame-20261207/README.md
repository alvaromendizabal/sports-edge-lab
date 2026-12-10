# NFL historical subscription comparison

The source frame covers all 285 completed 2024 fixtures, all 285 completed 2025 fixtures and 192 completed 2026 fixtures through December 7 Pacific. Each fixture has a winner, spread and total entry. The Odds API returned Kalshi main and alternate menus for at least one checked pregame snapshot on 0, 115 and 182 games, respectively. Winner team YES offers on different native tickers do not supply a binary YES/NO pair on one contract.

## Source-only held-out rows

| Year | Market | Paired observations | Binary grades | Correct | Wrong | Fixed shorter payout correct | Model only | Control only | Before T−15 | After T−15 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2024 | winner | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2024 | spread | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2024 | total | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025 | winner | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025 | spread | 60 | 60 | 31 | 29 | 31 | 17 | 17 | 0 | 60 |
| 2025 | total | 62 | 62 | 35 | 27 | 29 | 18 | 12 | 0 | 62 |
| 2026 | winner | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026 | spread | 181 | 181 | 95 | 86 | 95 | 2 | 2 | 2 | 179 |
| 2026 | total | 181 | 181 | 97 | 84 | 98 | 3 | 4 | 2 | 179 |

Select the closest verified paired pregame snapshot to the scheduled kickoff minus 15 minutes. Equal-distance timestamps favor the later one. Keep the market update timestamp, the snapshot timestamp and the UTC receipt time separately. The signed distance measures the snapshot against T−15. Every selected snapshot precedes official kickoff. For each spread and total menu the selector maximizes the lower of the displayed decimal gross payouts, then the other payout, then ascending native ticker. The comparison uses the shorter payout of the identical native contract. Settlement must agree with the official final score.

One 2026 fixture with two-sided menus, Arizona at the Chargers, had its usable September 6 subscription snapshot before the September 10 archived official schedule witness. Both markets are excluded. The 2025 source archive covered 115 fixtures with all five listed menus. Missing authenticated contract terms or signed side mappings prevented inclusion of every listed market.

The 2025 rows replay the model fitted on 2024 data. They have no verified original issue clocks. The 2026 source-only calculation reprices eligible earlier-issued forecasts and takes the fixed market side when an eligible forecast is missing. A historical response retrieved after kickoff adds zero independently issued picks. Provider decimal prices do not certify native quote precision or a full exchange menu.

## Combined nearest pregame grades

| Year | Market | Population | Model correct | Graded | Control correct | Native exact grades | Subscription grades |
|---|---|---|---:|---:|---:|---:|---:|
| 2025 | winner | observed | 74 | 119 | 83 | 119 | 0 |
| 2025 | spread | observed | 44 | 90 | 45 | 42 | 48 |
| 2025 | spread | certified | 18 | 36 | 18 | 36 | 0 |
| 2025 | total | observed | 44 | 80 | 38 | 31 | 49 |
| 2025 | total | certified | 16 | 30 | 17 | 30 | 0 |
| 2026 | winner | observed | 125 | 191 | 129 | 191 | 0 |
| 2026 | spread | observed | 94 | 192 | 99 | 192 | 0 |
| 2026 | spread | certified | 86 | 178 | 91 | 178 | 0 |
| 2026 | total | observed | 105 | 192 | 101 | 192 | 0 |
| 2026 | total | certified | 92 | 175 | 89 | 175 | 0 |

These rows deduplicate the source studies by game and market. A verified native target at exactly T−15 has zero distance and takes precedence at equal observation time. On 2026 targets the registered weekly selector uses earlier-week settlements available before the first held decision. Original candidate votes apply only to a matching authenticated contract, price and decision clock. Changed targets use the registered shorter-payout fallback. The 2026 evaluation followed design exposure. The 2025 model remains fixed throughout that held-out season.

Source-only counts, clock offsets and 70% gaps (unavailable public artifact; original target: `subscription-validation.csv`) · Combined paired model and control scores (unavailable public artifact; original target: `closest-pregame-validation.csv`)

## Fixture coverage and clocks

2024 fixture ledger (unavailable public artifact; original target: `coverage-2024.csv`) · 2025 fixture ledger (unavailable public artifact; original target: `coverage-2025.csv`) · 2026 fixture ledger (unavailable public artifact; original target: `coverage-2026.csv`)

The three ledgers contain 2,286 fixture-market entries. The combined 2025 grades cover 188 distinct games. A blank quote-update field on a retained native row means its exact cutoff state was verified but an individual exchange update time was unavailable. The weekly freeze refers to the registered 2026 selector. An original forecast timestamp identifies its underlying model issue. Historical contract decisions were reconstructed, so their original contract-pick issue timestamps are blank. Each missing primary grade and each missing subscription comparison has its own reason.
