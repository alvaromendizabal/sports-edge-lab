# NFL · How far behind is the weekly form?

The 2026 Kalshi replay remains 124/194 on spreads at one hour and 130/198 on totals at five minutes. Updating a price changes the line used to evaluate a pick. It leaves the team history in that forecast unchanged.

**Pittsburgh and Jacksonville have each played twice since the latest weekly snapshot.** That snapshot was available on November 24 at 6:39 p.m. Pacific. The last game kickoff in the weekly form history was November 23 at 5:15 p.m. Pacific. Pittsburgh subsequently played Denver and Houston. Jacksonville played Tennessee and Chicago. Those four games fall outside this snapshot at all ten Monday deadlines. By Monday kickoff the snapshot will be almost 20 days old.

Of 207 completed games, 44 kicked off after the last weekly update. At one hour before kickoff, 28 of those 44 involved at least one club with an intervening kickoff. This count uses schedule times. It does not establish when a final score, a team statistic or a full weekly input set became available to a model.

## Input coverage across the 207 finals

| Time before kickoff | All nine nonmarket groups ready | All ten groups ready |
| --- | ---: | ---: |
| Five days | 28 | 15 |
| Two days | 187 | 174 |
| One day | 191 | 178 |
| Two hours through five minutes, each of seven deadlines | 192 | 179 |

The ten-group test requires every group clock by the deadline, finite weekly levels and all three weekly price flags. All 15 Week 14 games lack that complete weekly market input, including Monday. Fourteen still have all nine nonmarket groups available. A schedule change for Kansas City at Cincinnati leaves only the prior and lag inputs eligible for that matchup. Each model has its own requirements. A model can use fewer groups, and an eligible input can still be old.

These checks cover reach and timing. They do not establish how a model would have performed with fresher weekly inputs. No historical selection, weekly lock, contest entry or signed issue changed.

[Ten-cutoff counts](r246-feature-availability.csv) · [Game and cutoff ledger](r246-feature-age.csv)

The ledger includes 207 finals and one scheduled game at ten deadlines each. An empty age cell means the recorded weekly timestamp was unavailable or later than the selected deadline. A revised kickoff can invalidate an earlier feature set even if the archived clock looks timely. The two columns at the end list team games that kicked off between the archive update and the deadline, excluding the selected game. The three populations in the counts file overlap.
