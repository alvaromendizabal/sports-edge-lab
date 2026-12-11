# Janus Forecast · NFL 2026

[Weekly picks](https://nfl.janusforecast.com/) · [Download the offline board](https://github.com/alvaromendizabal/sports-edge-lab/raw/refs/heads/main/docs/nfl/v17/Janus-NFL-V17.html) · [Previous edition](https://nfl.janusforecast.com/v16.html)

**V17 R1** covers all 285 schedule slots. The 194 finals include one tie. The other 91 slots include 13 postseason games. The latest source collection ended on December 11, 2026 at 2:21:42 pm Pacific (22:21:42 UTC). The board was generated at 2:33:33 pm Pacific (22:33:33 UTC). Individual quotes, calculations, calls and source revisions keep their own times.

Choose the week, game, source, market and cutoff. Select a model to isolate its vote, compare two or restore all five. A model keeps its own identity across questions. A missing companion call stays blank. The two confidence lists rank games, while the model controls compare five different policies on one game. An upcoming call is a preview until an original issue can be verified.

## What the models got right

These are **season-selected replays** of prices available at the decision. Each row compares the leader with the fixed shorter-payout control on the same games. The figures in parentheses give the direct and fallback counts. Kalshi winner here uses both sides of one contract.

| Cutoff | Winner vs control | Spread vs control | Total vs control |
| --- | --- | --- | --- |
| Five days | 11 vs 10 of 17 (17 + 0) | 99 vs 83 of 182 (179 + 3) | 105 vs 96 of 182 (179 + 3) |
| One hour | 126 vs 120 of 179 (179 + 0) | 121 vs 106 of 194 (17 + 177) | 120 vs 106 of 194 (176 + 18) |
| Fifteen minutes | 136 vs 131 of 193 (193 + 0) | 115 vs 100 of 194 (113 + 81) | 120 vs 101 of 194 (191 + 3) |
| Five minutes | 136 vs 131 of 193 (193 + 0) | 115 vs 109 of 194 (141 + 53) | 124 vs 96 of 194 (189 + 5) |

At five minutes, the winner model reached 70.5% on binary finals. Its 95% Wilson interval spans 63.7% to 76.5%. Spread and total needed 21 and 12 more correct calls to reach 70%. The reversed totals leader beat its paired original 124 to 96. The strongest ordinary total scored 107. The original earlier-only weekly choices scored 130/193, 103/194 and 106/194 on this edition’s five-minute targets.

At one hour, all 70 displayed Kalshi spread previews across 14 games use declared fallbacks. The earlier-only weekly spread ballot scored 101/194 against 106/194 for the control. Season selection lifts the observed score to 121 but gives no independent evidence that this lead will persist. The next comparison holds the selected policy and input vintage fixed before each eligible issue.

[All 260 comparisons](matched.csv) · [Five distinct roles per supported panel](top-five.csv) · [Prior-season validation](validation.md) · [Coverage exceptions](exceptions.csv.gz) · [Study results](study-register.jsonl) · [File hashes](manifest.json)

## What changed

- The one-hour Kalshi contract, observation and line matched the previous production review on every graded game. The revised start check rejected stale feature snapshots for Las Vegas at San Francisco, Pittsburgh at Philadelphia and Jacksonville at the Giants. The previous total leader switched from 179 direct calls to 176. Two fallback decisions changed from right to wrong, moving the record from 122 to 120. The spread leader switched from 18 direct calls to 17 with no side change. The winner stayed at 126/179.
- Five-day same-contract winners had 177 later-only observations. At one hour, 14 were later only and one was a tie. The five-day point markets each lack 12 timely pairs. The closest historical comparison permits later pregame prices and breaks equal distances toward the earlier one. It grades 193 winners, 194 spreads and 194 totals at each cutoff. At five days 189, 17 and 17 of those respective grades use later observations. The separate opposing-team YES design cannot fill the single-contract winner gaps.
- Reconciliation of three provider event clocks added 240 sportsbook observations without shifting official deadlines. Regular DraftKings and FanDuel each paired all 194 finals at five days and one hour. Book results are score-derived with pushes excluded. The Polymarket US contract and settlement evidence remains incomplete. Its 60 comparisons are unavailable, and no four-venue claim is possible. The archive remains incomplete and executable size and fees are unverified.
- The 648 frozen weekly elections and 6,548 original decision rows remain separate. Of 508 legacy records reviewed, 472 settled references all concerned Minnesota at New England. All 465 with an identified policy reproduced. Seven lacked a selected policy. No independent V17 issue or grade exists. Circa Week 14 has five frozen selections, one win and four pending. A push earns half a point. No contest entry was submitted.

## How to read the files

The two evidence bases share the 34,200 primary source cells. Opposing-team YES supplies one extra winner design. The 260 panels span both bases and all ten cutoffs. In the downloads, causal means available by the cutoff and closest means nearest pregame. Each unavailable row in the exception file retains its reason and any known neighboring clocks. Blank values mean unavailable. The graded cohort hash binds the selected question, observation and rules. The 360,240 evaluations count policies across panels, including repeated policies and equivalent ballots. The first five distinct side vectors on each supported panel appear in rank order. Accuracy breaks first, then Brier when comparable across the whole tie group, then stable order.

The matched file reports the unrestricted leader, strongest ordinary policy and strongest new or restored challenger. The Wilson and paired week-block intervals are descriptive after selection. No current-season contrast cleared the conservative full-search correction. The public version omits raw quotes, private model probabilities and recipes. This is a partial evidence release. The signed issue history, selection-exposed replays and historical validation answer separate questions.
