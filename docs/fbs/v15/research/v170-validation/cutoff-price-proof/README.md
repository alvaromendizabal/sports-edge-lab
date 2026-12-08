# What the exact T−15 price evidence proves across 901 FBS finals

The 2026 archive establishes the highest lower payout on 658 spreads and 606 totals. On another 239 spreads and 286 totals there is an exact two-sided quote, but at least one rival contract could outrank it. Four spreads and nine totals have no verified executable pair at the cutoff. Each model and Kalshi receive the same possible winning contract in the comparisons below.

| Market | Frozen football policy | Certified model | Matched Kalshi | Model correct across 901, lower–upper | Kalshi correct across 901, lower–upper | Paired model minus Kalshi across 901 |
|---|---|---:|---:|---:|---:|---:|
| Spread | 2020 ridge | 330/658 | 331/658 | 403–495 | 338–572 | −146 to +130 |
| Spread | 2016 ridge | 321/658 | 331/658 | 394–491 | 338–572 | −156 to +127 |
| Spread | 2020 trees | 329/658 | 331/658 | 398–491 | 338–572 | −153 to +129 |
| Total | 2020 ridge | 284/606 | 300/606 | 356–487 | 306–589 | −199 to +139 |
| Total | 2016 ridge | 275/606 | 300/606 | 349–471 | 306–589 | −213 to +139 |
| Total | 2020 trees | 302/606 | 300/606 | 389–499 | 306–589 | −177 to +170 |

The full-season columns are bounds. Each unresolved fixture contributes its lowest and highest feasible outcome. A fixture without a proven eligible pair can contribute either zero or one to these bounds. Its accuracy grade remains missing. All three frozen football models fall short of the 631 correct required for 70% even at their upper bounds. The differences allow either sign, so the published prices cannot establish a full-season advantage for any of these three policies.

## Eight additional Kalshi grades

Each disputed rival must beat the exact observed incumbent on the smaller payout, the other payout, and finally the ticker tie-break. On authenticated cent grids we enumerated the two sides’ feasible buy asks inside their retained intervals and applied the native positive bid–ask spread. Some ticks let a contract win only when a particular side has the higher ask. Applying this constraint narrowed the possible Kalshi side on 75 rivals and established the result of two additional spread picks and six additional total picks. Each market-wide selection retains its original proof status. No price floor or cap was applied.

Two independent implementations agreed on 1,944 candidate contracts, including 1,419 conditional price grids, and 1,614 fixture–model bounds. The signed difference preserves the pairing within each contract. Subtracting two independently optimistic headline scores would give different, wider bounds.

[Preregistration](registration.json) · [Full scorecards](joint-scorecards.json) · [Each missing fixture and its feasible grades](fixture-proof.csv.gz) · [Per-contract bounds](contract-proof.csv.gz) · [Independent reproduction](verification.json) · [Computation](cutoff_proof.py) · [Independent checker](verify_proof.py)

## Official result versus exchange settlement

Every selected native spread and total with a verified settlement agreed with the signed contract and the official final score on both certified and observed panels. We also checked 2,321 candidates from unresolved menus. Two Middle Tennessee alternate spreads against Western Kentucky on November 7 paid NO according to the archived exchange record. Middle Tennessee won 51–42, which implies YES at −4.5 and −5.5 under the archived contract text. The two contracts remain flagged and the uncertainty calculation allows either outcome. Neither conflict was a selected graded contract.

[Settlement comparison, native rules and hashes](settlement-comparison.json) · [Reproduction](settlement_audit.py) · [Middle Tennessee official box score](https://goblueraiders.com/sports/football/stats/2026/western-ky-/boxscore/15802) · [Western Kentucky official box score](https://wkusports.com/sports/football/stats/2026/middle-tennessee/boxscore/13432)

## The three missing observed line markets

The Odds API historical event-odds endpoint queried both the standard line and its alternates together, with `bookmakers=kalshi`. For each fixture, 73 five-minute request times cover the cutoff and preceding six hours. Nine earlier requests extend to seven days before cutoff. The 246 event-time checks returned 243 content-verified responses with zero requested Kalshi outcomes and three HTTP 404 event-unavailable responses. Seventy-two successful responses came from the verified cache. The 171 new successful responses used zero subscription credits. The combined observed population remains at 899 spreads and 900 totals.

| Game | Missing market | Historical event-time checks |
|---|---|---:|
| Houston Christian at North Texas | Spread | 82 |
| Samford at UAB | Spread | 82 |
| North Dakota State at Sacramento State | Total | 82 |

[Each request time, fixture, result and source digest](historical-line-requests.csv) · [Subscription recovery code](gap_source.py) · [Full fixture census with all three markets](../../v168-provider-validation/coverage-by-fixture.csv)
