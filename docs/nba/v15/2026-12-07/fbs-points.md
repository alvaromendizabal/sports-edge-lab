# FBS team scoring on exact NBA contracts

The half-market team-eight forecast got 152 of 257 proven-best spreads correct. Kalshi got 146 on those same contracts. The two forecasts disagreed on 114 games. The model was right on 60 and the market was right on 54. The model and market made 193 and 182 correct calls on all 336 best-observed spreads. Across the previously reported studies, the NFL receiving method remains ahead on this larger population at 195/336.

| Current-season target | Highest score in this study | Matched market | Earlier-season choice applied to 2026–27 |
|---|---|---:|---|
| Winner | 224/336 · Team eight + market | 223/336 | 224/336 · Team eight + market |
| Spread · proven best | 152/257 · Team eight + market | 146/257 | 141/257 · Opposite score edge |
| Spread · best observed | 193/336 · Team eight + market | 182/336 | 193/336 · Team eight + market |
| Total · proven best | 126/248 · Team eight + market | 138/248 | 123/248 · Points eight |
| Total · best observed | 172/336 · Opposite score edge | 189/336 | 172/336 · Opposite score edge |

The two-season, 50/50 weighted winner selection chose the half-market team-eight forecast. Each of the four additional historical weights chose the same method. For spread and total, earlier selection used the 2025–26 season alone because 2024–25 had no eligible native lines. The current-season maximum uses observed outcomes for selection. Every number is a reconstructed held-game result.

The receiver used the original FBS V160 team-eight scoring tail, its equal mixture with the paired NBA asks, two point forecasts with and without four passes of opponent adjustment, and the expanding and 42-day Brier-weighted pools. The two pools use previously saved NBA ridge probabilities for the local fixture and selected line. A seventh comparison applied the FBS panel’s fixed opposite-edge rule to NBA spread and total prices. All seven rules use NBA inputs. The six learned FBS panel models have their own coefficients and feature requirements.

At UTC Monday midnight, each score history admitted prior NBA finals only after a matching native settlement was available and at least seven days had elapsed since tip. The latest confirming settlement set the bound where several were present. The NBA target records omitted venue status, so the FBS function used its unknown-venue rule. Independent execution of the original FBS program reproduced the decisions from the saved NBA source receipts.

| Evaluation coverage | Count |
|---|---:|
| Score-confirmed games across three NBA seasons | 1,587 |
| Eligible NBA fixture contracts with a saved local ridge probability | 5,155 |
| Weekly market and proof-population snapshots | 201 |
| Registered scorecards with direct evidence | 74/102 |
| Held policy decisions on overlapping populations | 34,621 |
| New base-model fits or prospective settled issues | 0 |

[All scorecards](fbs-points-validation.csv) · [Earlier-season choices](fbs-points-historical-choices.csv) · [Week-level input clocks and weights](fbs-points-freezes.csv) · [Per-contract decisions](fbs-points-decisions.jsonl.gz) · [Registered procedures](fbs-points-registration.json) · [Independent donor-code replay](fbs-points-source-parity.json)
