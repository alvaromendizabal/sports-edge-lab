# NFL historical validation at or before T−15

Across 762 completed fixtures, 888 winner, spread or total decisions have a verified contract and a binary settlement. The 2025 sample has 313 grades on 209 of 285 fixtures. The 2026 sample has 575 grades on 192 fixtures, with one tied winner. The 285 completed 2024 games yielded zero eligible Kalshi pairs in the archived coverage.

## Registered validation

| Season | Market | Correct / graded | Accuracy | 95% Wilson interval | Shorter-payout control | Model only / control only | More correct for 70% |
|---|---|---:|---:|---:|---:|---:|---:|
| 2025 | Winner | 84/138 | 60.9% | 52.5%–68.6% | 94/138 | 11 / 21 | 13 |
| 2025 | Spread | 47/95 | 49.5% | 39.6%–59.4% | 46/95 | 25 / 24 | 20 |
| 2025 | Total | 44/80 | 55.0% | 44.1%–65.4% | 42/80 | 22 / 20 | 12 |
| 2026 | Winner | 125/191 | 65.4% | 58.5%–71.8% | 129/191 | 3 / 7 | 9 |
| 2026 | Spread | 94/192 | 49.0% | 42.0%–56.0% | 99/192 | 15 / 20 | 41 |
| 2026 | Total | 105/192 | 54.7% | 47.6%–61.6% | 101/192 | 31 / 27 | 30 |

For each market, select the latest verified snapshot at or before scheduled kickoff minus 15 minutes. The market update must precede or equal its snapshot. A snapshot received after the historical game can document the pre-cutoff market. Its retrieval time and the historical market time occupy separate fields. An observation following T−15 is excluded even if its displayed update time is earlier. When two sources verify the same instant, use the higher-precision exact native witness.

Within a snapshot, the spread and total selectors maximize the smaller gross payout of the two purchase sides on a single native ticker. They break ties using the other payout and then ascending ticker. No payout floor applies. The shorter-payout control uses the same game, contract, prices and settlement, with NO selected on equal payouts. The selector rejects crossed pairs. All winner, spread and total outcomes require agreement between the official final and the native settlement.

The 2025 comparison replays a model trained on 2024 games. Its 217 native exact grades comprise 138 winners, 47 spreads and 32 totals. A further 48 spreads and 48 totals use subscription snapshots. The 2026 incumbent selected among 320 winner, 400 spread and 160 total policies. Its 39 weekly locks use earlier-week outcomes settled before the first eligible held decision. Changed or missing registered inputs use the fixed market fallback. The incumbent and challenger families had been reviewed during 2026, so this is retrospective chronological validation. The 70% column gives the additional correct decisions required at the observed denominator.

Registered scores and uncertainty (unavailable public artifact; original target: `validation.csv`) · Weekly decision and settlement clocks (unavailable public artifact; original target: `registered-weekly-freezes.csv`)

## Exact-T−15 verification

| Season | Market | Exact observed | Matched control | Exact certified | Matched control |
|---|---|---:|---:|---:|---:|
| 2025 | Winner | 84/138 | 94/138 | 84/138 | 94/138 |
| 2025 | Spread | 23/47 | 24/47 | 21/41 | 22/41 |
| 2025 | Total | 17/32 | 19/32 | 17/31 | 18/31 |
| 2026 | Winner | 125/191 | 129/191 | 125/191 | 129/191 |
| 2026 | Spread | 94/192 | 99/192 | 86/178 | 91/178 |
| 2026 | Total | 105/192 | 101/192 | 92/175 | 89/175 |

An exact observed grade has an authenticated native market state at the precise cutoff. Certified spread and total grades also establish that no competing eligible native line beat the selected pair. The 2026 observed contracts were all available at the precise reference. The 2025 combined rows include earlier observations. Exact counts are subsets of the registered population.

Exact verification, counts and matched controls (unavailable public artifact; original target: `exact-native-verification.csv`)

## Subscription observations

The independent source calculation uses The Odds API with Kalshi as the sole bookmaker. It inspects the main and alternate pre-cutoff markets and binds both outcome sides to the same native contract. In 2025 the saved model scored 31/60 spreads against 29/60 for the control, and 34/61 totals against 32/61. In 2026 the saved-law replay and the control each scored 93/181 spreads and 97/181 totals. The licensed source reported team YES orders on separate winner tickers, with no verified NO leg on the selected ticker.

All 483 signed subscription grades came from earlier snapshots; none was exactly at T−15. Median offsets before the cutoff were 263 seconds for 2025 and 264 seconds for 2026. The oldest qualifying 2026 frame was 259,464 seconds earlier. In the Arizona–Chargers fixture, the available older frame preceded its archived official schedule witness, so the provider comparison has no grade. These source-only counts overlap the combined study.

Subscription-only counts, controls and offsets (unavailable public artifact; original target: `subscription-comparison.csv`)

## Every fixture and original clock

The season ledgers cover all 2,286 game-market combinations once. They show the actual observation and market update when available, original forecast and weekly freeze clocks, exact and certified coverage, model and control decisions, and each missing-evidence reason. A retained native state can verify the precise cutoff even when the timestamp of the last exchange update is unavailable. A historical reprice has no original contract-pick issuance clock.

2024 fixtures and gaps (unavailable public artifact; original target: `coverage-2024.csv`) · 2025 fixtures and gaps (unavailable public artifact; original target: `coverage-2025.csv`) · 2026 fixtures and gaps (unavailable public artifact; original target: `coverage-2026.csv`)

The original independent forward cohort has 45 commitments across 15 games, with zero settled binary grades in this verified return. A separate comparison for Dallas at Seattle reconciled previously issued picks to the strict pre-cutoff snapshot. The 00:55:36 UTC provider snapshot preceded the 01:00:00 UTC cutoff by 264 seconds. Both the saved-law and frozen-leader issues at 00:53:49.737988 UTC matched the selected spread and total tickers. These two pending targets add zero historical grades.

Original forward issue ledger (unavailable public artifact; original target: `independent-forward.csv`) · Dallas–Seattle pending target and original issues (unavailable public artifact; original target: `pending-dallas-seattle.csv`) · [Archived nearest-snapshot result](../v15-odds-api-nearest-pregame-20261207/README.md) · Current game cards (unavailable public artifact; original target: `../../upcoming-game-cards/README.md`)
