# NFL Week 14 · Five spreads each

The first five spreads on the Janus pregame ranking finished **3–2** against the spread. Jason McIntyre’s five sides on *The Herd* finished **2–3**. The schedules overlap on two games. The Jets covered against Denver and the Chargers beat Las Vegas. The two records compare different cards, so a one-game edge tells us little about future accuracy.

The [ballot replay](week14-ballots.csv) counts three ways. Giving every eligible delegate a vote, giving each decisive family one vote, and weighting families by validation performance all chose the same side wherever a vote was available. In the tables the first count favors the caucus choice.

## Janus ranked spreads

| Rank | Pregame side | Score | Caucus replay | Family vote |
|---|---|---|---|---|
| 1 | Indianapolis +3 · W | IND 27–0 PHI | Indianapolis +3 · W | 11–4 |
| 2 | Las Vegas −3 · L | LAC 41–18 LV | Chargers +3 · W | 11–4 |
| 3 | Miami +15.5 · W | CHI 29–23 MIA | Miami +15.5 · W | 14–1 |
| 4 | Denver −3 · L | DEN 24–22 NYJ | Denver −3 · L | 11–4 |
| 5 | Carolina −5.5 · W | NO 35–52 CAR | New Orleans +5.5 · L | 8–7 |

The caucus also finished **3–2**. It gained one on the Chargers and lost one on New Orleans. An 8–7 vote is a single-family margin. This list uses the first five ranked spreads from the separate Saturday report. The mixed nine-pick card, weekly locks and Circa all have separate records.

## FOX sides

| Game | J-Mac | Score | Caucus replay | Family vote |
|---|---|---|---|---|
| Chiefs at Bengals | Cincinnati outright · W | KC 20–30 CIN | No eligible vote | — |
| Broncos at Jets | Jets +2.5 · W | DEN 24–22 NYJ | Denver −2.5 · L | 11–4 |
| Falcons at Browns | Atlanta +3.5 · L | ATL 13–27 CLE | Atlanta +3.5 · L | 14–1 |
| Rams at 49ers | Rams +6.5 · L | LAR 12–27 SF | Rams +6.5 · L | 14–1 |
| Chargers at Raiders | Las Vegas laying points · L | LAC 41–18 LV | Chargers +3 · W | 11–4 |

Both went **1–3 on the four comparable games**. Cincinnati was J-Mac’s other win. His stated outright pick also covered at the +2.5 comparison line. For Las Vegas the replay uses the Janus −3 line because the segment specifies the favorite without a clear number. At −2.5 the same three rules favored the Chargers, 9–6 by family. The Rams and Jets lines are from the broadcast. Atlanta’s number is from McIntyre’s newsletter.

[Friday broadcast, starting at 26:09](https://www.iheart.com/podcast/1-the-herd-with-colin-cowherd-27332740/episode/the-herd-hour-3-wake-forest-and-jake-dickert-were-untenable-352018964/) · [Atlanta pick](https://jmac.beehiiv.com/p/week-14-atlanta-at-cleveland) · [Official scores](https://www.nfl.com/schedules/2026/by-week/week-14) · [Card comparison CSV](week14-cards.csv) · [Family counts CSV](week14-ballots.csv)

## How the replay works

This is a retrospective question about specific lines. The caucus was assembled after these games. It received **zero signed forward grades**. The replay uses archived predictions and the named spread for each row. It never substitutes the nearest available spread. A positive home voting threshold means the home team must win by more than that many points. Scores enter only after the votes are set.

The [selection and weight rules](vote-methods.md) use 2024 and 2025 validation. The [spread roster](caucus-roster.csv) has 1,767 members across 18 families. A delegate needs a usable forecast at the line and valid feature timestamps. On nine of the ten card rows, 652 delegates from 15 families voted. In Kansas City at Cincinnati no R221 delegate had a valid forecast clock and neither R218 family supplied a ballot. The missing call stays ungraded. Agreement measures ballots, not win probability.

For each fixed line we varied the latest allowed input timestamp across the ten cutoffs from five days to five minutes before kickoff. We also tested December 11 at 17:00 UTC and December 12 at 07:31:36 UTC. All family tallies stayed identical. This checks the archived inputs. It does not establish that a bookmaker offered each line at every cutoff or that the models were issued at those times. Running the original ballot functions on the saved Week 14 requests also reproduced all 470 sets of spread tallies across the archived sources and cutoffs.

The ten rows represent eight different games. Denver at the Jets has two different spreads. The Chargers game appears twice at the same comparison line. No combined ten-game record is appropriate.
