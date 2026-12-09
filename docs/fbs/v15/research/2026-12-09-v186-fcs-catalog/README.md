# FBS V186: separate FCS catalog coverage check

Completed December 9, 2026 at 23:24:22 UTC (3:24:22 p.m. Pacific).

The provider documents separate `americanfootball_ncaaf_fcs` coverage beginning with the 2026/27 season. The existing FBS missing-winner audit used `americanfootball_ncaaf`. This bounded test checked whether the other catalog explains the eleven retained winner gaps.

## Fixed scope and result

The registration was saved before the calls. For each of the eleven missing fixtures, query its T−5 day, T−1 day, T−1 hour and T−15 catalog, with shared timestamps requested once. The 44 fixture/cutoff checks required 36 unique historical catalog calls plus one current catalog. The separate sport-list discovery was free.

The queries returned 786 event observations representing 154 unique FCS events. **No returned event matched a missing provider event ID or a pair of teams in the 949-row FBS fixture manifest.** All 37 catalog calls succeeded. The historical catalog calls consumed 36 subscription credits; the current catalog consumed zero. No quote request was warranted and no forecast or graded population changed.

The raw catalog responses and their request receipts are preserved privately with SHA-256 verification. The owner package replays the mapping and all 37 response identities without making another provider request. [Per-query counts and source hashes](queries.csv) and [all 44 fixture/cutoff checks](missing-fixture-checks.csv) keep the negative result inspectable.

This tests the stated catalog snapshots. It does not prove a price never existed at some other instant. The eleven missing opposing-price pairs remain visible in the winner ledger. No synthetic prices, sportsbook substitutes, or postgame quotes were introduced.

## References

- [The Odds API college football documentation](https://the-odds-api.com/sports/ncaaf-odds.html): separate FCS sport key from the 2026/27 season.
- [Historical snapshot documentation](https://the-odds-api.com/historical-odds-data/): closest snapshot at or before the requested date, and historical coverage limits.
- [Registration](registration.json) · [Verified result](summary.json)
