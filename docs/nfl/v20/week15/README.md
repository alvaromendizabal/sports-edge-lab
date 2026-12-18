# NFL Week 15 · Game desk

[Next game](https://nfl.janusforecast.com/) · [Black and amber-gold](https://nfl.janusforecast.com/?theme=gold) · [Thursday total](https://nfl.janusforecast.com/#tab=desk&week=REG-15&game=2026_15_SF_LAC&source=draftkings&market=total&cutoff=T1H&basis=causal&design=native&hrank=0&lineup=joint) · [Polymarket US two-hour spread](https://nfl.janusforecast.com/#tab=desk&source=polymarket_us&cutoff=T2H&hrank=0&lineup=pm-five&game=2026_15_SF_LAC&market=spread&week=REG-15&basis=causal)

[Week 15 picks](Picks.csv) · [Rankings through Week 14](Leaders.csv) · [Thursday grades](Supplement.csv) · [Weekly records](Weekly.csv) · [Family coverage](Coverage.csv) · [Prior edition](https://github.com/alvaromendizabal/sports-edge-lab/tree/c6890d1014f40068fc58c49ced84affa7dd079c5/docs/nfl/v20/week15) · [V20 guide](../../../../protocols/v20/nfl/owner.md)

## The Thursday pick changed after the game

San Francisco won 31–21 in Los Angeles. The [official gamebook](https://static.www.nfl.com/image/upload/v1797568233/gamecenter/ac413e34-4feb-11f1-abca-2c54536568a9.pdf) gives 52 total points. That distinction matters for two of the 108 comparisons on this game.

At DraftKings one hour before kickoff, the [earlier edition](https://github.com/alvaromendizabal/sports-edge-lab/tree/c6890d1014f40068fc58c49ced84affa7dd079c5/docs/nfl/v20/week15/Picks.csv) showed Under 50.5. It lost. Its running record is 145/209. A new group won the comparison on the first 208 games and replayed Thursday as Over 50.5. That makes 147/209 in hindsight. The FanDuel 15-minute total also switched from Under 50.5 to Over 50.5. Both changes came after the final was verified. Open **Prices** and expand **Previous featured pick** on the Thursday game to inspect the earlier selection. Neither change earns forward credit.

The highest-ranked spread, Chargers +9.5 on Polymarket US at ten minutes, missed by half a point. Its record stays at 149 correct on 209 games. Track B reached 147/209 at that same deadline.

## What changed for the 15 games ahead?

The [updated choices](Through-Thursday.csv) use all 209 results to compare the existing lineups. Adding Thursday could only put a previously tied challenger ahead of a losing leader. We examined 166,714 entries and checked the exact offers for all 113 candidates in those featured ties. The leaders held in 106 of 108 settings. Two FanDuel lineups moved ahead by one win.

- At 30 minutes, a different Track B spread vote moved ahead 139 to 138. Three of its 15 picks differ.
- At 10 minutes, a Track A total vote moved ahead 135 to 134. Eight of its 15 picks differ.

The updated picks carry the original quote time, the calculation time and a separate review time. The [initial slate](Picks.csv) and its grades remain intact. The best spread and total records across venues were unchanged.

## Replay records including Thursday

The best records below use the leaders ranked on the original 208 games. Each row shows the best deadline or deadlines for each market after Thursday's grade. A push remains in the denominator. On 209 games, 140 correct reaches 66.9%, 147 reaches 70% and 157 reaches 75%. Prices and settlement rules can differ across venues.

| Venue | Spread | Total |
| --- | --- | --- |
| Kalshi | 144/209 (68.90%), T−2d, B<br>144/209 (68.90%), T−1d, B<br>144/209 (68.90%), T−10m, B | 141/209 (67.46%), T−45m, B |
| Polymarket US | 149/209 (71.29%), T−10m, A | 143/209 (68.42%), T−10m, A |
| DraftKings | 138/209 (66.03%), T−30m, B | 147/209 (70.33%), T−1h, B |
| FanDuel | 143/209 (68.42%), T−1h, B | 137/209 (65.55%), T−1h, B<br>137/209 (65.55%), T−45m, B |

Track A trained on 2020–24 and validated on 2025. Track B trained on 2020–25, including the postseason ending in 2026. It used completed 2026 games for model selection. The site chooses the strongest eligible replay at each venue, market and deadline from either track. The selected method applies to the full slate. There are **zero verified forward grades**. Selecting from many designs on a known season can substantially inflate these records.

## What changed on the original 208 games

Five of 36 total settings improved, with no change to the best spread or winner scores. Kalshi moved from 135 to 136 at two days and 134 to 136 at one hour. FanDuel moved from 135 to 136 at 45 minutes and 132 to 134 at 15 minutes. DraftKings at one hour improved from 145 to 146, versus 103 for the price rule. That one extra correct call came from seven improvements and six regressions. There are 36 settings per market, with each game appearing in more than one setting.

Each training window added 32,742 new designs across 33 model families. All 356,888 designs in the recovered inventory now have a paired result. The inventory cannot establish that every early experiment survives. Models pooling two books and models reweighting games were compared separately. No design failed, repeated or remained unpaired in this batch.

We compared 23 feature sets by changing one block or selection rule at a time. For Track B, the smaller selected set averaged 0.99 more correct spreads and 1.05 more correct totals per 208 than its matched alternative on Kalshi and Polymarket US. Removing price movement cost 0.91 correct totals on average. None of the 88 feature comparisons met the 5% threshold after accounting for multiple comparisons and grouping results by week.

## How did the longer training history do a week later?

We used only earlier weeks to select a common model configuration for both tracks and froze it for the next week. Across Weeks 7–14, the longer training history raised average total accuracy from 49.71% to 52.71%, versus 50.10% for the price rule. Spreads averaged 48.99% for A and 48.86% for B, both below 52.29% for price. These percentages average the same 115 games across 36 overlapping settings. The difference on totals did not clear the adjusted significance threshold. The roster was developed with this season already visible.

## Working with the desk

Select a week to see the record and W, L or push labels. All 18 regular-season weeks and four playoff rounds are available. Upcoming games stay pending. Select a team for its earlier scores, club record, selected model's record and last five. Change **Spread**, **Total** or **Winner** to update the matchup list and two-sided prices together. Select a deadline or inspect **Both sides** for all nine. The best eligible pick and the other ranks carry their own clocks and records.

Offers from Kalshi and Polymarket US were checked at 8:43 p.m. Pacific on December 17 for the 15 remaining games. The sportsbook quotes retain their 7:30 p.m. capture. All 132 elapsed offers keep their original terms. Seven choices reversed when we repriced the previous lineup. Reranking changed another 23. A calculation made after its deadline is retrospective. The quote, calculation, ranking and deadline times appear separately in [Picks.csv](Picks.csv).

Use the amber switch on the desk for black and amber-gold. [Slate](https://nfl.janusforecast.com/?theme=slate56) offers ice blue on charcoal. [Scorecard](https://nfl.janusforecast.com/?theme=paper56) uses ink on warm ivory. Both pair blue and orange with letter grades. Search the theme menu by team or color. Reset restores Porcelain. The [jersey guide](Jersey-Colors.csv) distinguishes official digital references from historical estimates.

[Earlier model groups, results and vote tests](https://github.com/alvaromendizabal/sports-edge-lab/tree/c6890d1014f40068fc58c49ced84affa7dd079c5/docs/nfl/v20/week15/README.md) remain available with their original evaluation periods.
