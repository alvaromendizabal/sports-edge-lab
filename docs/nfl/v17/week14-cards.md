# NFL Week 14 · Five spreads each

The Janus ranked five finished **3–2** against the spread. Jason McIntyre’s five sides on *The Herd* finished **2–3**. The schedules overlap on two games. The Jets covered against Denver and the Chargers beat Las Vegas. These small cards cover different games, so the one-game difference tells us little about future accuracy.

## Correction to the voter counts

The previous replay allowed some delegates to vote when the weekly market inputs had a timestamp but lacked required data. The corrected replay checks the archived values and availability flags. On each covered row, it excludes 365 previously counted delegates. **The two original cards and their scores are unchanged.** The correction changes the equal-family and weighted choices for Colts–Eagles from Indianapolis to Philadelphia. The popular vote still favored the Colts.

[Corrected card grades](week14-cards.csv) · [Corrected family ballots](week14-ballots.csv) · [Earlier card grades](week14-cards-v240.csv) · [Earlier ballots](week14-ballots-v240.csv)

## Janus ranked spreads

| Rank | Pregame side | Score | Equal families | Family vote | Popular vote | Validation weights |
|---|---|---|---|---|---|---|
| 1 | Indianapolis +3 · W | IND 27–0 PHI | Philadelphia −3 · L | 7–6 | Indianapolis +3 · W | Philadelphia −3 · L |
| 2 | Las Vegas −3 · L | LAC 41–18 LV | Chargers +3 · W | 9–5 | Chargers +3 · W | Chargers +3 · W |
| 3 | Miami +15.5 · W | CHI 29–23 MIA | Miami +15.5 · W | 14–0 | Miami +15.5 · W | Miami +15.5 · W |
| 4 | Denver −3 · L | DEN 24–22 NYJ | Denver −3 · L | 11–2 | Denver −3 · L | Denver −3 · L |
| 5 | Carolina −5.5 · W | NO 35–52 CAR | New Orleans +5.5 · L | 8–6 | New Orleans +5.5 · L | New Orleans +5.5 · L |

**Equal families and validation weights went 2–3. The popular vote went 3–2.** On the Colts, 150 delegates favored Indianapolis and 137 favored Philadelphia. Philadelphia won seven families to six, with one family tied. Philadelphia also led 4,273 to 3,407 in validation points. The first count in the family column supports the equal-family pick.

These ranks come from the Saturday spread report. The mixed nine-pick card, weekly elections and Circa each have separate records.

## FOX sides

| Game | J-Mac | Score | All three voting rules | Family vote |
|---|---|---|---|---|
| Chiefs at Bengals | Cincinnati outright · W | KC 20–30 CIN | No eligible vote | — |
| Broncos at Jets | Jets +2.5 · W | DEN 24–22 NYJ | Denver −2.5 · L | 12–2 |
| Falcons at Browns | Atlanta +3.5 · L | ATL 13–27 CLE | Atlanta +3.5 · L | 14–0 |
| Rams at 49ers | Rams +6.5 · L | LAR 12–27 SF | Rams +6.5 · L | 14–0 |
| Chargers at Raiders | Las Vegas laying points · L | LAC 41–18 LV | Chargers +3 · W | 9–5 |

J-Mac and all three voting methods went **1–3 on the four comparable games**. Cincinnati was J-Mac’s other win. His stated outright pick also covered at the +2.5 comparison line. For Las Vegas the replay uses Janus’s −3 line because the segment specifies the favorite without a clear number. At −2.5 the same three rules favored the Chargers, 7–6 by family with one tie. The Rams and Jets lines are from the broadcast. Atlanta’s number is from McIntyre’s newsletter.

[Friday broadcast, starting at 26:09](https://www.iheart.com/podcast/1-the-herd-with-colin-cowherd-27332740/episode/the-herd-hour-3-wake-forest-and-jake-dickert-were-untenable-352018964/) · [Atlanta pick](https://jmac.beehiiv.com/p/week-14-atlanta-at-cleveland) · [Official scores](https://www.nfl.com/schedules/2026/by-week/week-14)

## How the replay works

This is a retrospective question about specific lines. The caucus was assembled after these games. It earned **zero signed forward grades**. The replay applies archived forecasts to the specified lines. A positive away spread is the margin the home team must exceed. Scores enter only after the votes are set.

The [selection and weight rules](vote-methods.md) use 2024 and 2025 validation. The [spread roster](caucus-roster.csv) has 1,767 members across 18 families. Each delegate needs a usable forecast at the line and valid feature timestamps. A delegate using weekly market data also needs a positive timestamp no later than the observation and before kickoff, both archived levels, and all three finite market values with their availability flags. This matches the [eligibility audit](market-gate.csv). If that check fails, every feature mask with the weekly market bit set is excluded before counting. Missing members cast zero votes. Tied families receive no vote or points.

On nine of the ten card rows, 287 delegates from 14 families participated. Either 13 or 14 families chose a side. In Kansas City at Cincinnati no R221 delegate had a valid forecast clock and neither R218 family supplied a ballot. The missing call stays ungraded. Vote share measures agreement only.

For each fixed line we varied the latest allowed input timestamp across the ten cutoffs from five days to five minutes before kickoff. We also tested December 11 at 17:00 UTC and December 12 at 07:31:36 UTC. The family tallies stayed identical. These checks do not establish that a bookmaker offered the line at every cutoff or that forecasts were issued at those times. We reproduced all 470 saved sets of Week 14 spread tallies before and after applying the availability check. The ten card positions represent eight distinct games. Denver at the Jets has two spreads. The Chargers game appears twice at the same comparison line.
