# Kalshi coverage of the 49 NCAAF provider listings

At 8:37:46 a.m. Pacific on December 8, the sport catalog contained 49 event IDs. Each received one request through The Odds API with the Kalshi bookmaker and all five winner, spread, total and alternate market keys. The 49 requests used 53 credits. Every request returned successfully.

The first 41 IDs match official games with both teams named. The other eight represent two possible opponents for each of the four quarterfinals. At 8:42:16 a.m. Pacific, all eight returned zero Kalshi markets and zero priced outcomes. Those eight requests used zero additional credits. The official season has seven remaining CFP slots with undecided participants, counting the two semifinals and the title game.

| Quarterfinal team | Possible opponent in the provider catalog |
|---|---|
| Utah | Miami Hurricanes or Texas Tech Red Raiders |
| Notre Dame | Iowa Hawkeyes or Tennessee Volunteers |
| Georgia | BYU Cougars or Indiana Hoosiers |
| Wake Forest | Boise State Broncos or Texas Longhorns |

The [event catalog](event-catalog.csv) gives the official fixture assignment, market availability and check time for each listing. The 41 named games have 38 current two-sided winners, five spreads and one total. Three other winner issues retain their earlier quote and issue times.

The private download was read back by SHA-256 for all 1,449 distinct historical responses referenced by the completed-game edition and all 49 current event responses. Reopening the cache recovered the last 693 historical objects with zero new provider requests. The complete response archive preserves the original snapshot clocks. Unquoted outcomes and unproven exact-cutoff states retain their published coverage status. [Response archive verification](response-verification.json)
