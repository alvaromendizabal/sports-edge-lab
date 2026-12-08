# Joint NFL score probabilities from alternate spreads and totals

The new model used the same native spread and total menus together to price an NFL final score. Its best reviewed 2026 settings picked **131/192 winners (68.23%), 96/193 spreads (49.74%) and 106/193 totals (54.92%)**. The fixed shorter-payout controls scored 130/192, 100/193 and 101/193. Earlier NFL studies retain the higher full-cohort results.

| 2026 observed market | Fixed primary | Earlier-settled weekly chooser | Best reviewed fixed setting | Matched Kalshi |
|---|---:|---:|---:|---:|
| Winner | 130/192 | 130/192 | 131/192 | 130/192 |
| Spread | 96/193 | 93/193 | 96/193 | 100/193 |
| Total | 100/193 | 100/193 | 106/193 | 101/193 |

| Native market-wide certified | Fixed primary | Earlier-settled weekly chooser | Best reviewed fixed setting | Matched Kalshi |
|---|---:|---:|---:|---:|
| Winner | 129/191 | 129/191 | 130/191 | 129/191 |
| Spread | 87/178 | 84/178 | 88/178 | 91/178 |
| Total | 88/175 | 88/175 | 94/175 | 89/175 |

The fit begins with 1,693 actual NFL final scores from 2020–25, forming 794 distinct pairs of home and away scores. One prior uses those score frequencies directly. Another emphasizes pairs near three previously fitted NFL season-forecast heads. At each 2026 contract the model leaves the selected strike out and reweights the 794 paired scores toward probabilities quoted at alternate strikes. It separately tests own-market constraints, joint constraints, and a half blend with the original price. A direct fully paired menu was available for 191 winners, 192 spreads and 192 totals. Each model retains the full denominator. Exact native and market-wide certification have separate rows in the scorecards.

All 13 weeks used a freeze at the earliest eligible weekly quote or cutoff. The chooser could learn from a prior contract only after it settled. Pricing each of the 578 matched held targets before reading its settlement yielded the same prediction digest as the full evaluation. Inverting all 42 Week 13 settlement labels preserved all 10,982 decisions and all 39 weekly choices. The best reviewed settings have selection exposure. Independent forward grades for this newly studied family total zero.

The signed registration is available with its hash and server receipt. The linked owner contains the required seed evidence and the 2026 ledger carries original issues, actual quotes and grading clocks. Acquiring zero additional paid quotes sufficed for this replay.

[Registration](registration.md) · [Registration timestamp and SHA-256](registration-receipt.json) · [All 171 scorecards](joint-score-scores.csv) · [All 10,982 held decisions](joint-score-held.csv.gz) · [All 39 freezes](joint-score-freezes.csv) · [Independent recount](independent-recount.json)

## Run the validation

Extract the study package. The owner path is the qualified NFL .pyz and the public path is the public directory of its verified production return. A single CPU thread runs the dense moment calibrations.

```bash
OPENBLAS_NUM_THREADS=1 python3 replay_joint.py --owner /path/to/NFL_OWNER.pyz --public /path/to/return/public --out ./joint-results
```

[Program](joint_score_menu.py) · [Replay command](replay_joint.py) · [Output and input hashes](joint-score-receipt.json) · [NFL owner master](../../../../../protocols/v15/nfl/owner.md)
