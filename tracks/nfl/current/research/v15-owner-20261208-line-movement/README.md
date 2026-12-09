# NFL · December 8 one-day spread validation

[Current and following-week picks](../../upcoming-game-cards/README.md) · [All 18 weeks](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/weekly-matchups.html) · [193-fixture scorecard](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/season-review.html) · [Run progress](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/#execution)

The strict one-day spread leader scored **106/185 (57.30%)**. The previous leader scored **105/185** and the shorter-payout side scored **97/185**, all on the same games and contracts. The new rule uses earlier and current pregame prices to measure movement in the market-implied point margin. Against the prior leader, 22 calls improved and 21 worsened. The earlier-week election among these candidates scored 97/185. The 2026 season informed the nomination. Independent settled grades for this rule remain zero. All 15 future one-day-model decisions were issued early on December 8 at 8:48:22 p.m. Pacific. Fourteen had an eligible earlier comparison price. One used the fixed market fallback.

[Top five for every market and cutoff](top-five.csv) · [Same-game scores, intervals and distance from 70%](matched-validation.csv) · [Every strict missing grade](missing-grades.csv) · [15 forward one-day spread issues](upcoming-one-day-spreads.csv)

## Headline and common-fixture validation

| Population | Winner | Spread | Total |
|---|---:|---:|---:|
| Observed exact T−15 | 138/191 | 115/192 | 122/192 |
| Matched shorter-payout control | 129/191 | 99/192 | 101/192 |
| Exact T−15 on the same 191 fixtures | 138/191 | 114/191 | 121/191 |
| Matched control on the same 191 | 129/191 | 98/191 | 101/191 |
| Earlier-week selectors on exact targets | 136/191 | 103/192 | 107/192 |
| Exact, certified market population | 138/191 | 108/178 | 111/175 |
| Control on the certified population | 129/191 | 91/178 | 89/175 |
| At or before T−15 | 139/192 | 116/193 | 122/193 |
| Control at or before T−15 | 130/192 | 100/193 | 101/193 |

A tie removes the Giants–Washington binary winner grade. Dallas–Seattle had prices 4 minutes 24 seconds before the exact reference and the following snapshot was 36 seconds late. The priced, nearest-pregame comparison covers all 193 fixtures in each market. The early strict panels retain all missing entries. Sixty new paid historical calls checked 30 fixture/deadline combinations covering 66 missing cells. They yielded zero new admissible pairs. Sixty-four of these cells involve the Chargers and two involve Chicago–Green Bay. The date, event and team identities matched across the league-wide and event-specific lookups.

## Candidate review

The new study tested 45 fixed rules and a chronologically frozen election across 42 market and evidence combinations. It revalidated 39,945 historical top-five ballots, produced 1,932 scorecards, checked 546 weekly freezes and changed five top-five positions. Pregame price features were tested against 24,570 future-price and outcome mutations. No training accuracy enters these results.

The inventory includes 10,264 historical winner settings, 13,908 spread settings and 12,056 total settings. Search counts include settings that produced identical directions. Prior records include 1,040 weekly-policy settings, 193 feature/policy ablations, 108 nested challenger settings and 918 distinct fit tasks. This release reused existing model results and repriced registered contenders. The 239-entry transfer register was read through its latest merged entry. Five FBS adaptations reproduced 210 scorecards and all 39,945 decisions. The separately recovered N231 score distributions yielded 125/191 exact winners, 94/192 spreads and 97/192 totals. No incoming rule displaced an exact leader. Missing 2024 NFL native targets and partial 2025 coverage limit the independent historical comparison.

The three promoted exact-cutoff policies are the team-residual winner model, calibrated Huber/Ridge spread policy and reversed Extra Trees totals policy. The archived score estimate on each upcoming game card has its own issue clock. The 2025-calibrated T−120 ordinary totals forecast went 118/192 across the season, including 11/16 in Week 1. The Week 1 weekly-frozen selector and fixed control each scored 6/16. The reversed totals policy's 122/192 includes 114/180 direct calls and 8/12 fallbacks. Restoring 12 Week 13 head predictions yielded 120/192. Its full-season nomination is selection-exposed.

[Validation and source receipt](validation-receipt.json)

## Qualified owner execution

The installed launcher verifies the complete executable SHA-256 before starting. Cold and warm SageMaker runs each completed 7/7 stages and 61/61 substages. Production remains owner-launched. The preceding production checkpoint completed all 29,414 scientific tasks. Its 675 outstanding source tasks comprise 631 historical price lookups and 44 records requiring additional evidence.

```bash
bash ~/launch-nfl-owner-f9193fd33489.sh
```

Executable SHA-256 `f9193fd33489ef4a177a3b9340bd1857696bac1cdf43da9816c5c3090f51f7b0`. [Native qualification summary](owner-qualification.json)
