# Original pre-cutoff picks on the selected contracts

The December 8 signed men’s and women’s returns cover 3,981 completed 2026–27 games. For each final, the audit joins the actual issued side to the contract the historical owner selected at T−15. The control uses Kalshi’s two-sided prices at the selected validation snapshot. Each side had to be issued by the official cutoff. This leaves **157 priced comparisons** and **11,786 game-market entries with a specific missing input**.

| Division | Market | Original correct / graded | Kalshi correct / graded | Original accuracy | Missing / finals |
| --- | --- | ---: | ---: | ---: | ---: |
| Men | Winner | 40/54 | 42/54 | 74.1% | 1,960/2,014 |
| Men | Spread | 11/16 | 7/16 | 68.8% | 1,998/2,014 |
| Men | Total | 9/22 | 12/22 | 40.9% | 1,992/2,014 |
| Women | Winner | 39/47 | 39/47 | 83.0% | 1,920/1,967 |
| Women | Spread | 1/6 | 4/6 | 16.7% | 1,961/1,967 |
| Women | Total | 6/12 | 6/12 | 50.0% | 1,955/1,967 |

[All men’s decisions and gaps](ncaam-all-finals.csv.gz) · [All women’s decisions and gaps](ncaaw-all-finals.csv.gz) · [Counts by clock, contract identity and payout proof](scorecards.csv)

## Contract and clock evidence

| Division | Market | Verified exact T−15 original vs Kalshi | Earlier observed original vs Kalshi | Certified best payout or verified winner |
| --- | --- | --- | --- | --- |
| Men | Winner | 40/54 vs 42/54 | 0 graded | 40/54 vs 42/54 |
| Men | Spread | 4/6 vs 2/6 | 7/10 vs 5/10 | 3/5 vs 2/5 |
| Men | Total | 4/14 vs 6/14 | 5/8 vs 6/8 | 1/2 vs 2/2 |
| Women | Winner | 38/46 vs 38/46 | 1/1 vs 1/1 | 38/46 vs 38/46 |
| Women | Spread | 1/5 vs 3/5 | 0/1 vs 1/1 | 0/2 vs 0/2 |
| Women | Total | 4/9 vs 5/9 | 2/3 vs 1/3 | 1/2 vs 1/2 |

The native side register supplied 134 matches. The signed board and subscriber receipt supplied 23 additional matches. In 156 of the 157, both sources identify the same native instrument. For the Stony Brook–Florida Atlantic winner, the original and cutoff records instead identify the same provider event, the same named two-team winner market and its original receipt. Each team had a separate native winner instrument. The strict same-native-instrument women’s winner count is 38/46 for both sides.

Every historical validation quote and chosen snapshot was at or before cutoff, and every accepted side issuance was at or before cutoff. Earlier observations retain their actual quote and snapshot times. An exact native quote can still lack a complete set of prices across the available alternate lines. Certification of the highest smaller payout uses the owner’s separate market-wide evidence flag.

Each ledger gives the original native and published instrument candidates, original issue time, selected quote and snapshot, source digest, winning outcome and matched control. Archived original quote/receipt times are included where supported by the signed issue export. A pregame points projection alone supplies no issued market side. Ticker mismatches, issues after cutoff and unavailable controls remain visible. Earlier as-issued price comparisons use the actual earlier issue’s own control, which can differ from the selected-cutoff comparison here. [December 7 issue-time scorecards](../../current/as-issued-scorecards-dec07-2230.csv) · [December 8 original issue-time prices and grades](../../current/2026-12-08/quotes-1039/dec08-original-market-grades.md)

[Six additional historical games with school-verified tip times and no originally issued market side](school-schedule-reconciliation/README.md)

## Independent reproduction

Run `python grade-original.py --out results`. The standard-library grader pins both public source commits and verifies the byte length and SHA-256 of every consumed input against the signed return manifest. `--source` accepts an optional local copy with `<league>/publication.json` and `<league>/public/` source files.

[Men’s 11:21 a.m. signed return](../../owner-runs/ncaam/20261208T192114433274Z/publication.json) · [Women’s 11:20 a.m. signed return](../../owner-runs/ncaaw/20261208T192036420807Z/publication.json) · [Independent grader](grade-original.py)
