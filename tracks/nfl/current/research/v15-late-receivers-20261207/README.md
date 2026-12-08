# NFL validation of frozen prior-season calibrations and paired playoff scores

Two receivers used 193 completed NFL fixtures. The policies were registered before these replays. The 2026 contracts had previously been studied. Independently issued and graded predictions for both new receivers total zero.

| 2026 observed | FBS-style 2025-frozen selector | NBA-style two prior playoff games | Kalshi matched control |
| --- | --- | --- | --- |
| Winner | 130/192 | 131/192 | 130/192 |
| Spread | 90/193 | 99/193 | 100/193 |
| Total | 101/193 | 102/193 | 101/193 |

| Certified contract selection | FBS-style 2025-frozen selector | NBA-style two prior playoff games | Kalshi matched control |
| --- | --- | --- | --- |
| Winner | 129/191 | 130/191 | 129/191 |
| Spread | 83/178 | 91/178 | 91/178 |
| Total | 89/175 | 91/175 | 89/175 |

The FBS receiver tested six fixed NFL variants and one 2025-selected route. It repriced archived NFL scoring means using the empirical residuals of 272 prior 2024 regular-season games. It fitted the local intercept and score offsets using only native-priced, dated settlements, with 138 winners, 47 spreads and 32 totals in 2025. The score arm had usable probabilities on 138, 45 and 31 of those contracts. Policy selection used 2025 prequential accuracy, then Brier score, then stable policy ID. Winners and totals selected the shorter-payout control. Spreads selected the raw NFL score probability. Across the six alternatives, the highest observed held counts were 130 winners, 100 spreads and 108 totals, including the control. The FBS donor’s 227-model matrix also contained sport-specific archive votes, alternate-curve and postseason calibrators. This receiving result covers the preseason selector and market/score offsets. The [earlier NFL alternate-menu study](../v15-alternate-menu-20261207/README.md) reports the NFL alternative-line and archive routes.

The NBA receiver tested six earlier-playoff rules. Each team's most recent two or four postseason games had to carry both a mature official score and a native settlement before the held weekly decision. The retrospective roster covers 26 playoff games across 2024 and 2025. The native settlement archive confirmed all 13 of the 2025 playoff games and zero of the 13 from 2024. The two-game rule could act directly on 13 current fixtures per market. Four-game rules retained the market on every current row because both teams' required histories did not qualify. One tied Giants–Commanders winner remains ungraded for every policy.

The 2025 and 2026 nflverse schedule editions agree on all 285 final scores from 2024. The source capsule includes the original score and settlement metadata needed for the two receivers. The native archive recovery retained only finalized contract identity, settlement timestamps, outcomes and signed thresholds. The prior 2026 contract ledger supplies each observed quote, the shorter-payout control and original issue clock. Original fixture issue times do not establish that these new policies were issued prospectively.

## Reproduce the 117 scorecards

Download and extract the [runnable supplement](receivers.zip). From the extracted directory run the following against the verified owner's public return. This is a stand-alone replay.

```bash
python late_receivers.py /path/to/return/public late-assets
```

- [Preregistration](https://github.com/alvaromendizabal/sports-edge-lab/commit/457aa141b1a3da69afb44935ce42ce768fd1ede8) and [download SHA-256](receivers.sha256)
- [All scorecards](scorecards.csv), [2025 selection](2025-selection.csv) and [39 weekly freezes](weekly-freezes.csv)
- [All 7,514 paired decisions](decisions.csv.gz), [579 fixture-market rows](coverage.csv.gz), [prior playoff games and individual missing clocks](prior-playoff-roster.csv) and [output digests](receipt.json)
- [Two source publications, immutable timestamps and digests](source-inputs.json) and [cross-sport register records 132 and 133](../../../../../protocols/v15/transfer-ledger.jsonl)
