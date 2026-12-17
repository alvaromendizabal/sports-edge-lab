# NFL Week 15 by venue

**December 17, 2026 · Pacific time** · [Game desk](https://nfl.janusforecast.com/) · [Kalshi projections](../week15-20261217-1234/) · [Season results](../../results/r283/)

DraftKings and FanDuel quotes were observed at 12:37 PM. Polymarket US display quotes were observed at 12:38 PM. The models calculated these previews at 12:54 PM. These are unsigned previews with **zero verified forward grades**.

Each venue covers 16 games and 426 market and deadline combinations. The two earlier deadlines for San Francisco at the Chargers had passed, so their six markets per venue receive no new picks. The next open deadline at the snapshot was two hours before kickoff for that game and two days before kickoff for the other 15 games.

## San Francisco at the Chargers

| Venue | Spread | Total | Winner | 2025 validation |
| --- | --- | --- | --- | --- |
| DraftKings | LAC +10 | Under 50.5 | SF | DraftKings |
| FanDuel | SF -10.5 | Over 50.5 | SF | FanDuel |
| Polymarket US | LAC +9.50 | Over 50.5 | SF | Kalshi |

## How to read the files

- [NFL-Week15-Other-Projections.csv](NFL-Week15-Other-Projections.csv) gives one row for each game on each venue. The columns labeled “2026 leader pick” show the highest-scoring eligible individual. The columns labeled “projection” and “votes out of five” describe the separate five-model majority.
- [NFL-Week15-Other-Details.csv](NFL-Week15-Other-Details.csv) covers all 1,278 pending previews. Each row includes the individual record, the comparison lineup, the 2025 selection, delegate votes, market results, actual grading denominators and quote times.
- [SHA256SUMS](SHA256SUMS) lists checksums for this page and the two files.

## Model selection and limits

Each venue, market and deadline has three distinct lists frozen using 2025 results. They include the general list and two weekly profiles with 102 and 142 inputs. After duplicates were removed, 200 individual models per group could use the available weekly data. The leader has the most correct calls on the known 2026 outcomes. Ties use matched accuracy, then original validation position, then list order. Ranks refer to the named list. The five-model comparison uses the highest eligible ranks on the general list wherever five were available. The details identify the list used.

DraftKings and FanDuel each used their own validation and replay prices. The separate Polymarket US election used Kalshi alone for 2025 validation. Its 2026 records and current previews use Polymarket US prices. These are display observations with neither executable depth nor individual side update times verified. No global Polymarket quotes were substituted.

Each replay covers 208 finals with ties and pushes excluded from decisive grades. These known outcomes were used to rank the leaders and can overstate future accuracy. The same games recur across venues and deadlines. Current injuries and weather do not enter these picks. Some lagged team snapshots extend only through November 24 UTC and some tendencies use the 2021 season. Lines can change.
