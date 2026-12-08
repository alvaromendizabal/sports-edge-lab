# NFL archive representatives tested on FBS

The four registered rules produced 15,332 held decisions across 75 weekly market comparisons. The 42-day Brier rule called **335/658 certified spreads** and **303/606 certified totals**, four and three more than Kalshi on the same contracts. The winner agreement rule called **583/780** against Kalshi’s **591/780**. Selection among the four rules uses 2026 results.

| Matched 2026 panel | Fixed FBS model | Kalshi | Expanding Brier | Last 42 days Brier | Accuracy vote | Agreement |
|---|---:|---:|---:|---:|---:|---:|
| Winner, established with both asks | 558/780 | 591/780 | 556/780 | 558/780 | 581/780 | **583/780** |
| Spread, exact market-wide selection proven | 330/658 | 331/658 | 327/658 | **335/658** | 327/658 | 327/658 |
| Total, exact market-wide selection proven | 284/606 | 300/606 | 289/606 | **303/606** | 279/606 | 280/606 |
| Spread, best observed at exact cutoff | 446/897 | 458/897 | 449/897 | **457/897** | 441/897 | 446/897 |
| Total, best observed at exact cutoff | 422/892 | 444/892 | 425/892 | **451/892** | 419/892 | 422/892 |

On certified spreads, the 42-day rule won 154 games Kalshi missed, and Kalshi won 150 it missed. On certified totals those counts were 123 and 120. The rule used the shared market fallback on 74 certified spreads and 70 certified totals. Winner calls cleared 70%. Every spread and total procedure fell short.

The original FBS archive work reached NBA and then NFL. This receiving study applies the four NFL procedures to FBS’s saved forecasts. Each Monday at 00:00 UTC, the rule ranked experts using only earlier weeks settled before that timestamp. A representative needed at least 25 earlier direct decisions. Ranking included eight prior observations and used the archived policy ID to resolve ties. The FBS archive supplied up to 48 accuracy candidates for winner and spread, 16 for total, and seven eligible Brier candidates from three football families. The forecasts, calibrations and signed strikes came from the verified V168 return. Base refits were zero.

All 20 panel-specific decision sequences differed from the other registered procedures and from the admitted frozen expert sequences after applying the common market fallback. Some sequences earned the same correct count. An independent rational-arithmetic replay checked every held side and scorecard. These retrospective results support research comparison. Independent evidence for deployment remains outstanding.

[Preregistration](registration.json) · [All scorecards, paired disagreements and Wilson intervals](scorecards.csv) · [Weekly freezes and representative IDs](weekly-representatives.json) · [Held decision rows and source target hashes](decisions.csv.gz) · [Replay source](replay.py) · [Verification](verification.json)
