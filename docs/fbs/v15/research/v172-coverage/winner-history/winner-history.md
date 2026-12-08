# Historical winner evidence for 2026 FBS

All 901 completed games have a model winner and a settled result. The previous return had 874 opposing Kalshi price pairs eligible for a like-for-like comparison. This verification matched all 27 remaining games to their subscription event IDs and checked each available five-minute request time backwards from scheduled kickoff minus 15 minutes, through one week or the first recovered pair. We also followed each previously unchecked predecessor or successor timestamp advertised by the provider in that window.

| Archive check | Result |
|---|---:|
| Event/time queries | 54,636 |
| Successful responses | 48,409 |
| Event unavailable at requested time (HTTP 404) | 6,227 |
| Additional two-sided winner pairs | 0 |
| Games still missing a comparable winner price | 27/901 |

After the search, the fixed football winner model scored **644/874**, versus **677/874** for Kalshi on identical games. The same model scored 670/901 against all settled results. An event in the schedule or a successful subscription response establishes a price comparison only when eligible prices identify both opposing teams.

[Every searched game](v172-winner-gaps.csv) · [Matched scorecard](v172-new-control-cards.csv) · [Counts and game-level dispositions](v172-winner-outcomes.json) · [Registration](../registration.json)
