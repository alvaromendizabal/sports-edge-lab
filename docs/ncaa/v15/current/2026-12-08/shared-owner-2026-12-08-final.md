# Shared NCAA owner release · December 8, 2026

The shared men’s and women’s owner passed 7 qualification cases with 12 division returns on December 8. At 12:17:45 p.m. Pacific, the guarded launcher and release pointers passed independent readback. The production launch is reserved for the owner.

| Verification | Result |
| --- | --- |
| Executable SHA-256 | `09235e129ca08e5cf81e91ba04de0967d89acad731f23d67ef018f2629ab5a89` |
| Executable bytes | 24,096,334 |
| Guarded launcher SHA-256 | `6bce28e7d18d2d719d79b8f078713921e5fa343709e16c63e87af9f6965cd376` |
| Qualification receipt SHA-256 | `6f8705de92475e48668e4ece857309ba08b6eb93d408c9ae5c10f80dcd3a4448` |
| Release inventory | 337 verified package members and 43 passing tests |
| Final provider checkpoint replay | 2,180/2,180 men’s tasks and 860/860 women’s tasks completed, with zero failed or remaining |
| Ready checks | Clean-directory verification, qualification receipt guard, saved scorecard and both promoted pointers passed |

The seven cases cover combined cold and warm starts, interruption, resume, men only, women only and the combined full checkpoint. The dashboard displays completed stages out of 16, returned divisions out of two and processed/total items for each current substage. Each division reports new, reused, failed, deferred and remaining tasks. Independent readback matched all 11,943 game-market rows, 3,981 outright rows, 3,601 Kalshi game identities, six market leader summaries and 7,010 archive scorecards. The last qualification case finished at 12:17:37 p.m. Pacific.

## 2026–27 results and source coverage

There are 2,014 men’s finals and 1,967 women’s finals. Across all 11,943 game-market entries, 5,879 had an eligible selected contract, outcome and matched Kalshi control. The other 6,064 entries each carry an input or identity reason. Sixteen new historical observations came from provider snapshots 4 minutes 24 seconds before the scheduled T−15 cutoff. The saved issue fields were empty for those sixteen. The archive study’s outright season results were 1,451/2,014 men and 1,421/1,967 women. [Full-season all-finals study](../../research/2026-12-08-archive-committees-200/README.md) · [Six directly matched scorecards, weekly elections and all missing games](../../research/2026-12-08-archive-committees-200/campus-16/README.md) · [Market-pair gaps](../../research/2026-12-08-original-cutoff-issues/missing-market-pair-audit.json)

For spread and total selection, the owner compares opposing gross payouts at each eligible quoted alternate. It picks the contract with the highest smaller payout across the two sides, without a floor or cap. Full-menu proof and exact-T−15 quote evidence are published separately from earlier observed pairs. NCAA winners, spreads and totals retain separate denominators for each division.

The executable's native and subscriber issue fields authenticated 137 original sides. The independent audit additionally matched 20 earlier published sides to the selected ticker, including ten men’s spreads, eight men’s totals and two women’s totals. That yields 157 originals on the historical validation contracts. The original market issue clock had to precede or equal the official cutoff. One women’s winner comparison used separately named team-to-win prices on the same provider market. The remaining 156 matched the native instrument. [157 original pre-cutoff sides, matched controls, exact and observed splits, and all issue gaps](../../research/2026-12-08-original-cutoff-issues/README.md)

## Current boards and fixture directory

The frozen executable contains the 11:32 a.m. Pacific issued boards. The later 12:09 p.m. official schedule check returned all 638 fixtures with their original quote and issue times. It preserved all 241 priced decisions and documented 1,673 market-specific gaps. The most recent verified subscriber issue was at 11:32:57 a.m. Pacific. The full-season directory contains 11,877 current NCAA fixtures plus one withdrawal and 9,992 Kalshi listings across 3,601 distinct games. [Current men’s and women’s picks](status-1209/README.md) · [11:32 source receipts and saved forecasts](quotes-1132/README.md) · [Complete NCAA and native listing directories](season-directory/README.md) · [Machine-readable verification](shared-owner-2026-12-08-final-verification.json)
