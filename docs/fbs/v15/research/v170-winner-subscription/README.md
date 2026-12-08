# FBS historical winner controls and the Army–Navy price archive

All 901 final scores and saved winner calls are present. The verified owner had paired prices for 874 of them. We requested each of the other 27 games by its actual The Odds API event ID with `bookmakers=kalshi` and `markets=h2h`. Each five-minute request in the six hours before its game’s verified T−15 used the most recent available subscription snapshot. Checks at 8, 10, 12, 16, 20, 24, 48, 72 and 168 hours looked for an earlier pair. A discovered earlier pair triggered a continuous search back from the six-hour point. Responses carry the bookmaker, club orientation, event identity, source digest and original quote time wherever present.

| Winner check | Correct/graded |
|---|---:|
| Fixed FBS winner, all outcomes | 670/901 |
| Fixed FBS, original matched set | 644/874 |
| Kalshi, original matched set | 677/874 |
| Fixed FBS, including recovered historical pairs | 644/874 |
| Kalshi, identical expanded games | 677/874 |

The sweep verified 2,214 event requests over 27 games, with 0 cache hits and 0 subscription credits used. It recovered 0 previously missing comparisons. The exact T−15 proof retained its original population. Earlier priced snapshots and their recorded update times are visible in the fixture ledger. A 404 records a provider event that was unavailable at the requested time. A response containing a game can still have zero Kalshi offers.

[All 27 fixtures and their outcomes](winner-gaps.csv) · [All dated requests and response digests](winner-source-receipts.csv.gz) · [All missing-event HTTP readbacks](404-response-readbacks.json) · [Verified selection receipts](winner-paired-targets.json) · [Validation counts](winner-source-summary.json)

## Forward check for December 7–14 Pacific

At 6:51 p.m. Pacific, the subscription returned no live two-sided books for the 41 named games. The archived subscription issued 41 winners, five spreads and one total. Army–Navy is the only scheduled game in the week. We then checked all 80 game-specific five-minute snapshots from the latest subscribed quote through 6:50 p.m. Pacific. All three latest subscription prices carried the December 7 12:15:58 p.m. Pacific quote time. The native event offered one winner pair, 17 spread pairs and 17 total pairs in its last observed priced snapshot. The subscription picks remain Navy, Army +1.5 and Over 36.5. The archived direct Kalshi quote at 4:49:29 p.m. supported Over 37.5. The full archive sweep used 200 subscription credits. The game and market clocks are retained in both editions.

[Every weekly price, pick and issue time](../../forward/subscribed-owner/editions/0afa7f3bcc1d31d71aece2b26576489a56b434ec24fedca1e4f517ed1d4072d1/README.md) · [Every forward archive observation](weekly-alternate-history.json) · [Reproduce winner prices](winner-source.py) · [Reproduce weekly alternate prices](weekly-source.py) · [Verify and grade](grade.py)
