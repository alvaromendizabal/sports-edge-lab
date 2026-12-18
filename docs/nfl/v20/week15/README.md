# Week 15 · Janus NFL picks

[Game desk](https://nfl.janusforecast.com/) · [Week 15 picks](Picks.csv) · [Records](Leaders.csv) · [Weeks](Weekly.csv) · [What changed](Changes.csv) · [Thursday grades](Thursday.csv) · [Model coverage](Coverage.csv)

## Best records on the current season

The five-model vote at [Kalshi T−2d](https://nfl.janusforecast.com/#tab=desk&source=kalshi&cutoff=T2D&hrank=0&lineup=joint&game=2026_15_SEA_PHI&market=spread&week=REG-15&basis=causal) now leads spreads with **151 correct and 58 missed**. On the same 209 games it corrected ten misses and gave up six previously correct calls. The prior best at this setting was 147. The previous best across all settings was 149.

These are provisional results from recovered predictions. The same 209 games were used to select and score the models. Verification of the full model archive is pending. There are zero independently verified forward grades. The 75% target requires 157 correct calls in each market.

| Market | Leading setting | Correct | Track A best | Track B best | Short of 75% |
| --- | --- | ---: | ---: | ---: | ---: |
| Spread | [Kalshi T−2d](https://nfl.janusforecast.com/#tab=desk&source=kalshi&cutoff=T2D&hrank=0&lineup=joint&game=2026_15_SEA_PHI&market=spread&week=REG-15&basis=causal) | 151/209 (72.25%) | 149/209 | 151/209 | 6 |
| Total | [Polymarket US T−5m](https://nfl.janusforecast.com/#tab=desk&source=polymarket_us&cutoff=T5M&hrank=0&lineup=joint&game=2026_15_SEA_PHI&market=total&week=REG-15&basis=causal) | 149/209 (71.29%) | 146/209 | 149/209 | 8 |
| Winner | [DraftKings T−30m](https://nfl.janusforecast.com/#tab=desk&source=draftkings&cutoff=T30M&hrank=0&lineup=joint&game=2026_15_SEA_PHI&market=winner&week=REG-15&basis=causal) | 154/209 (73.68%) | 152/209 | 154/209 | — |

Track A trains from 2020–21 through 2024–25 and reserves 2025–26 for validation. Track B adds 2025–26 to training and uses 2026–27 for selection. Each track competes by venue, market and time before kickoff. The incumbent stays in place on a tie. Winners are scored separately.

## Changes since the previous desk

| Market | Improved settings | Additional correct calls across settings | Changed directions in remaining games |
| --- | ---: | ---: | ---: |
| Spread | 6 of 36 | 16 | 18 of 540 |
| Total | 7 of 36 | 32 | 50 of 540 |
| Winner | 0 of 36 | 0 | 0 of 540 |

A setting combines a venue and a cutoff. The same games appear in multiple settings. Sixty-eight of 1,620 remaining game selections changed direction. Five Thursday replays changed after the game. The original Thursday calls and their timestamps remain available. At ranking time, 1,500 previews had open deadlines and 120 selections for unplayed games were already past their cutoff.

## How model selection changes the result

From Week 7 through Week 14, we chose a Track B individual model using only results through the prior week. We compared that method with choosing after seeing Week 14. The percentages average 36 settings per market on the same 115 games. This check measures selection effects for individual models. It does not estimate the future accuracy of the five-model vote.

| Market | Earlier weeks only | Market benchmark | After seeing results |
| --- | ---: | ---: | ---: |
| Spread | 50.68% | 52.29% | 60.12% |
| Total | 50.65% | 50.10% | 61.81% |

The latest checkpoint accounts for 189,378 fits in each training window. Both windows cover the same designs. The comparison includes the effects of rest, sustained drives, matchups and late scoring. [Coverage](Coverage.csv) retains the prior two fully verified studies and excludes the provisional checkpoint.

## Reading the desk

Choose a week or a postseason round in the calendar. W and L mark a winning or losing weekly record. An equal sign marks an even record. P indicates a push and T indicates a tie. The replay percentage keeps every official game in its denominator. The decisive percentage excludes pushes and ties. Pending games have no grade. Select a team to see its record and the model’s earlier picks, signed lines, final scores and results. Change teams or markets inside that dialog.

The Week 15 heading follows the active market and cutoff. Click its quote to see both sides at every supported deadline and compare the venues at that same time. Exchange prices are in cents. Sportsbook figures show gross return including the original unit. Each side is evaluated at the destination’s own terms. The automatic setting can choose a different next deadline for each game. An explicit deadline applies to every game.

The last exchange refresh was Dec 18, 2026 at 1:25 AM PT. The open Kalshi and Polymarket US offers were checked. The previous DraftKings and FanDuel observations remain in place with their original times. Quote time, calculation time, ranking time and deadline are recorded separately in Picks.csv. A later replay does not change the original decision.

San Francisco beat the Los Angeles Chargers 31–21 in the [official gamebook](https://static.www.nfl.com/image/upload/v1797568233/gamecenter/ac413e34-4feb-11f1-abca-2c54536568a9.pdf). Thursday.csv compares the previous and current replays. [Original record](Supplement.csv) preserves the previously recorded selection. The game is counted once.

Porcelain is the default. [Black & Amber-Gold](https://nfl.janusforecast.com/?theme=gold) uses mint and coral grades. [Carbon & Amber](https://nfl.janusforecast.com/?theme=carbon59) uses blue and peach grades on pure black. [Ivory & Brass](https://nfl.janusforecast.com/?theme=brass59) uses dark brass on a warm background. All are options in the same desk.

[Original Polymarket US two-hour spread comparison](https://nfl.janusforecast.com/#tab=desk&source=polymarket_us&cutoff=T2H&hrank=0&lineup=pm-five&game=2026_15_SF_LAC&market=spread&week=REG-15&basis=causal) · [Methods](../../../../protocols/v20/nfl/owner.md)
