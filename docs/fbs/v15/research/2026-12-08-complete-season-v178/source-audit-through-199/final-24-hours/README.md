# Historical winner quote coverage

This edition was verified at 2026-12-08T19:08:52.921342+00:00. The Odds API returned 3,167 authenticated event/snapshot intervals for the eleven fixtures with outstanding two-sided winner markets. The direct per-event lookup made 2,671 new requests and the provider reported 0 credits. The earlier sport-level pilot used 1,090 credits. Each new request selected Kalshi and the head-to-head winner market.

The audit examined the final 24 hours for 11/11 fixtures and reached the official listing open for 0/11. It found qualifying opposing outright prices for 0/11 fixtures. The provider returned 1 HTTP 404 observations with no individual snapshot clock. The fixture table and timestamp-hole file distinguish authenticated provider clock chains, unclocked event misses and unexamined times.

Each qualified pair must contain both registered opposing contracts with a common bookmaker update, valid gross payouts above one and a positive limit wherever the provider supplies a limit. The quote and snapshot must both fall between the registered market open and the game's T−15 cutoff. A preceding observation retains its actual timestamp.

[Per-fixture coverage](fixture-coverage.csv) · [Timestamp holes](timestamp-holes.csv) · [Verification](verification.json) · [The Odds API historical event documentation](https://the-odds-api.com/liveapi/guides/v4/#get-historical-event-odds)
