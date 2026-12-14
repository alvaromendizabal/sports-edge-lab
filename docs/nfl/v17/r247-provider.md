# NFL historical price coverage after the December 13 games

[Cutoff counts](r247-provider-coverage.csv) · [Fixture clocks and lines](r247-provider-clocks.csv.gz)

At 10:44 AM Pacific on December 14, the audit checked the 13 newly completed Week 14 games at ten deadlines and revisited 12 earlier five-day gaps. Each game and deadline has 12 questions across four venues and three markets. The 1,704 questions below supplement the earlier history. They add no signed picks and do not revise the weekly locks or Circa.

## Which prices were available?

| Venue | Requested snapshot | Earlier snapshot only | Neither | Total |
|---|---:|---:|---:|---:|
| DraftKings Sportsbook | 408 | 18 | 0 | 426 |
| FanDuel Sportsbook | 408 | 18 | 0 | 426 |
| Kalshi via provider | 343 | 19 | 64 | 426 |
| Polymarket US via provider | 175 | 118 | 133 | 426 |
| All venues | 1,334 | 173 | 197 | 1,704 |

The requested snapshot is the provider’s latest returned snapshot at or before the deadline. It can precede the deadline by several minutes. A price requires both sides at the same line, event, venue and observation. Earlier-only entries retain their original times. Neither means the audit found no qualifying earlier pair in the available evidence. Provider listings alone cannot verify exchange terms, settlement or executable quantity.

For the 13 new games, both sportsbooks supplied 13 spread pairs at the requested one-hour snapshot and nine total pairs at the requested five-minute snapshot. The remaining four totals had earlier pairs. Kalshi’s provider feed supplied 12 spread pairs and eight total pairs at those snapshots, with four earlier total pairs. It had no eligible pair at either deadline for the Chargers at the Raiders. Across the 12 older games, the provider supplied no Kalshi spread or total pair by the five-day deadline.

## Historical comparisons and late quotes

The clock file separately selects the closest available pregame observation, preferring the earlier one on ties. It checks the schedule’s availability, the source update time and whether an earlier observation had expired. A positive offset means the observation arrived after the question’s deadline. Retrieval occurred separately, often after the game. None of these historical observations establishes when a prediction was made.

| Venue | Nearest by deadline | Nearest after deadline | Missing |
|---|---:|---:|---:|
| DraftKings Sportsbook | 273 | 153 | 0 |
| FanDuel Sportsbook | 273 | 153 | 0 |
| Kalshi via provider | 227 | 140 | 59 |
| Polymarket US via provider | 195 | 202 | 29 |

Both files also include 13 auxiliary times marked `asof` for checking the new games against earlier model inputs. These 156 extra questions are excluded from both tables. Nearest lines use the home team or Over as the positive side. A winner pair from an exchange feed can refer to opposing team offers and carries no same-contract certification.

The Odds API audit reused 169 distinct historical requests from verified receipts and completed 73 additional requests, with zero request failures. It excluded 49 invalid or conflicting menus, including 47 alternate markets. Main and alternate markets remain separate.
