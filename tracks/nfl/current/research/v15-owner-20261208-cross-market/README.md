# NFL season scorecard and owner release

[All 193 fixtures and 210 ranked models](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/season-review.html) · [Current picks](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/) · [All 18 weeks](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/#weeks) · [Run progress, stages and substages](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/#execution)

## New validation

The season scorecard compares three markets on the same purchased contracts as the fixed shorter-payout control. It contains 8,106 fixture, market and timing rows. Six strict or certified views and eight full-coverage timing views account for 42 market comparisons. The all-193 views cover each game and retain the official binary winner tie. They support team search, weekly filters, late prices, missing grades and individual quote, issue and kickoff clocks. Every one of the 7,997 priced rows displays both gross purchase offers.

The new cross-market study repriced 7,989 graded decisions before fitting any challengers. It used 1,693 historical finals, 4,308 possible price anchors, 144 fixed strategies and earlier-settlement weekly elections. Across 42 comparable populations it produced 6,090 scorecards and 468 frozen weekly nominations. Altering held and future scores left 51,120 checks unchanged. All 355 later-quote checks passed. This season-selected family has zero independently settled forward grades.

**Nearest one-day spread** improved from 109/193 to **110/193 (56.99%)** against **99/193** for Kalshi. The improved model combines its reversed team scoring distribution at 65% and the target-market probability at 35%. The football inputs are the teams’ last eight scores, opponent points allowed and home advantage. The best variant omitted the other-market prices. Adding other current market prices on their own scored 96/193, using an earlier target-market price instead scored 101/193, and including both scored 109/193. The improvement comprised 38 gains and 37 losses against the previous leader. The weekly election selected using earlier settled games earned 100/193. The nearest quote came after the one-day deadline in 169 games. The median signed offset was 36 seconds. Strict one-day spread validation remains 105/185 against 97/185.

Four new settings entered the combined top fives, including a five-day spread challenger in third on timely prices (97/181) and fourth on the on-time-first all-193 view (105/193). [All rank entries](../../upcoming-game-cards/cross-market-combined-top-five.csv) · [All candidate scorecards](scorecards.csv) · [Challenger decisions](../../upcoming-game-cards/cross-market-selected-picks.csv.gz) · [Source code](source/)

## Season performance and coverage

Each cell gives model correct/graded, followed by control correct on the same tickets.

| Price | Winner | Spread | Total |
|---|---:|---:|---:|
| At/before five days | 125/184 · 122 | 98/181 · 81 | 112/181 · 95 |
| At/before one day | 128/185 · 123 | 105/185 · 97 | 120/185 · 91 |
| At/before one hour | 130/185 · 122 | 121/191 · 109 | 122/191 · 109 |
| At/before 15 minutes | 139/192 · 130 | 116/193 · 100 | 122/193 · 101 |
| Exact 15 minutes | 138/191 · 129 | 115/192 · 99 | 122/192 · 101 |
| Exact 15 minutes, certified | 138/191 · 129 | 108/178 · 91 | 111/175 · 89 |

The exact leaders use team residuals for winners, confidence-gated Huber/Ridge for spreads and reversed Extra Trees for totals. On the common 191 exact fixtures, they scored 138, 114 and 121 against controls of 129, 98 and 101. The weekly policies frozen on earlier settled games scored 136/191, 103/192 and 107/192. The ordinary 2025-calibrated T−120 totals model was the 11 in the Week 1 totals display of 6/6/11 and earned 118/192 on the season. The promoted reversed Extra Trees policy earned 122/192 including 114/180 direct grades and 8/12 fallback grades. Restoring all 12 archived Week 13 direct forecasts gives 120/192. Its season-selected rules have zero settled independent forward grades.

The official inventory includes 193 regular-season finals, 79 other regular-season fixtures, 49 separately tracked preseason games and 13 unassigned postseason slots. Dallas–Seattle lacks a verified exact-15-minute pair. Giants–Washington is an official tie. All 193 games have verified winner, spread and total quotes by allowing the latest price at or before 15 minutes. Earlier deadlines have 66 missing fixture-market prices, 64 involving the Chargers and two for Chicago–Green Bay’s five-day spread/total. Another 346 archived windows, 30 historical event-index lookups and 12 grouped odds requests supplied zero newly eligible observations. [All individual missing early prices](../../upcoming-game-cards/strict-coverage-audit.csv) · [Paid source audit](../../upcoming-game-cards/historical-coverage-extension.json) · [Every missing grade](../../upcoming-game-cards/every-ungraded-row.csv)

## Issued forecasts

For December 8–15, 45 primary decisions cover all 15 games. Paid capture at 6:56:18–20 p.m. Pacific checked 79 known future event IDs, plus the event listing. The 42 refreshed calls were issued at 6:57:11 p.m. The Chargers–Raiders quotes are from December 7 at 1:40:56 p.m. Pacific. Those three reviewed issues retain their December 8 1:32:58 p.m. clocks. Outside the window, 15 Week 15 winners were issued on paired team YES offers. The census preserves the sixteenth fixture, SF–LAC, and the missing Week 15 line pairs.

The 15 supplemental spreads issued December 8 at 7:05:19 p.m. use the newly reviewed nearest-to-one-day model and their individual authentic pregame prices. Their one-day deadlines lie ahead. Seven of 15 agree with the main spread board. The displayed point estimates retain their separate archived score distribution and dated issue.

[45 primary picks](../../upcoming-game-cards/latest-available-picks.csv) · [15 early one-day spreads](../../upcoming-game-cards/upcoming-nearest-one-day-spreads.csv) · [Week 15 winner coverage](../../upcoming-game-cards/further-out-winners.csv)

## Guarded launch

Cold and warm SageMaker qualification each completed 7/7 stages and 59/59 substages with zero failed tasks. The standalone replay verified 135 earlier outputs and the 21-file score-analogue study, then reproduced all 6,090 new cross-market scorecards. The completed parent is `20261209T023656Z-dcf93728b4` with 44,559 verified returned files. The parent completed 7/7 stages, 58/58 substages and 30,014/30,689 task records. The remaining 675 are availability dispositions, including 631 past-season price tasks and 44 unavailable evidence tasks. Zero tasks failed. 235 of the 675 records already have grades through another verified source.

Run this command in the owner Space to start the new main. The launcher enforces the SHA-256 check, 42-worker ceiling, $200 compute limit and unbuffered progress reporting. The owner starts production.

```bash
bash ~/launch-nfl-owner-97799ee992f0.sh
```

Executable SHA-256 `97799ee992f00ced6d50c420388edb9bd7b6fb7ceceb69b37cbfa166c73e0ce5`. [Release manifest](release-manifest.json) · [Native qualification](qualification.json) · [Standalone verification](offline-proof.json) · [Guarded launcher](launch-nfl-owner-97799ee992f0.sh)

The optional one-day spread command independently applies the current reviewed one-day policy to the latest verified owner prices. It preserves original clocks on unchanged tickets. Its native qualification reproduced all 15 issues. In its changed-price test, only the affected pick acquired a new issue and a retry produced zero duplicates.

```bash
bash ~/issue-nfl-one-day-ccf6a3851ab2.sh --latest-owner
```

[One-day executable manifest](one-day-release.json) · [One-day qualification](one-day-qualification.json)
