# Which saved decisions are needed for the cross-family weekly selector?

The FBS V173 return evaluated the three NFL families referenced by the NCAA men's and women's receiving studies and by NBA register entry 168. Its full-season scorecards include 27 team-error settings, 1,539 archived-confidence gates and 36 point-error settings on line markets. The outright family omits the point-error settings. We counted the fixed-setting cells in the signed 2026 scorecard file.

| Family | 2026 fixed-setting scorecards across panels | Votes summarized by those cards |
|---|---:|---:|
| Team-specific price errors | 297 | 233,982 |
| Confidence gates on archived forecasts | 16,929 | 13,336,974 |
| Paired score errors | 288 | 224,892 |
| Total | 17,514 | 13,795,848 |

The NBA receiver uses the matched market until 32 games from earlier weeks have settled, then chooses a setting across all eligible families. This choice needs each setting’s FBS vote on each eligible earlier and held contract, the true weekly lock, the dated native settlement and stable setting order. Its market warmup differs from the existing FBS selector’s prior-season warmup. The existing FBS selector scored 589/780 on the original exact outright book, 332/658 certified spreads and 292/606 certified totals. Kalshi scored 591, 331 and 300 on the same contracts.

We inspected the 211 members of the verified public FBS V173 production ZIP. It contains the per-setting aggregate table, source and verification digests, portable scorecards, and block intervals. The row-level all-settings decision ZIP, portable decision CSV and original weekly-freeze file were absent from that export and from the inspected public tree. The independent recount identifies their hashes, including `ccb99b895553c339d54c6e633b1fc28a7686c5f042b5b15bb48b7ef70e0af280` for the complete decision ZIP. Reopening those private votes and their clocks would permit an exact market-warmup rerun. The published totals alone cannot determine which settings won earlier weeks.

The three binary-corroborated football tail arms were already evaluated locally in V173. That study counted 1,211 football binary witness pairs and zero authenticated original archive votes bound to its held contracts. Its independent pass recovered 144 cards from 93,330 decisions. For a literal comparison to the later NCAA receiving script, the individually dated official-score receipt, two distinct earlier-market settlement responses and weekly eligibility snapshot must be bound to the same game. The FBS public export includes source summaries and named gaps. The hashed detailed V173 decisions and weekly freeze file are absent. The two basketball divisions’ reported percentages remain independently scoped.

[Original FBS three-family registration and proof](../../v173-nfl-receiving/README.md) · [FBS tail verification](../../v173-ncaa-menu-tail/README.md) · [NBA receiver](https://github.com/alvaromendizabal/sports-edge-lab/tree/46a809cda193ba16e654aa81dc54980fe3be2c75/docs/nba/v15/2026-12-08/transfer-165)
