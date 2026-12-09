# FBS V186: all 901 completed-game winner ledger

The complete season winner ledger contains **706 correct predictions out of 901 completed games (78.36%)**. This is a retrospective composite: the 890 reviewed, paired-price winner decisions are unchanged, and the eleven remaining fixtures use an archived V148 football forecast. The matched Kalshi comparison is available on **890 games**, where the model scores **695/890 (78.09%)** and Kalshi scores **692/890 (77.75%)**.

| Population | Model correct / graded | Matched Kalshi correct / graded | Evidence |
|---|---:|---:|---|
| Reviewed paired observed-price winner decisions | 695/890 · 78.09% | 692/890 · 77.75% | The existing 878 near-T−15 pairs plus twelve separately documented older native bid/ask observations |
| Archived football fallback for the remaining fixtures | 11/11 · 100.00% | Unavailable | Dated pregame inputs; original forecast issue and commitment times are unverified |
| Complete season composite | **706/901 · 78.36%** | **No 901-game matched score** | The two components above, with their evidence classes retained per row |

**[Download all 901 winner decisions and official scores](all901-winner-ledger.csv)** · [Eleven fallback source records](fallback11-proof.csv) · [Machine-readable summary](summary.json) · [SHA-256 verification](verification.json)

## Registered rule and validation scope

Registration `FBS_V186_ALL901_ARCHIVED_WINNER_FALLBACK_R1` preserves each existing paired winner decision. It fills only the eleven ungraded winner rows from the archived **V148 football ridge, local score distribution** forecast. The audit verifies every composite pick against the official winner and final scores. It also reconciles all 890 paired decisions without changing their selected teams, native contracts or grades.

All eleven fallback inputs are dated one hour before kickoff. Their original issue and commitment times are absent from the retained evidence. Those timestamps remain blank in the proof files. This supports a retrospective reconstruction from dated pregame inputs; it does not establish that the predictions were originally issued or committed before the games.

This update performs **zero new model fits, zero new provider requests and zero new price-pair recovery**. It has **zero independently graded future games**. The policy is selection-exposed through retrospective analysis, and independently proven predictive superiority remains unestablished. The result does not alter any of the five cutoff scorecards or their eligibility rules.

## The eleven remaining paired-price gaps

Each fixture below has an archived football winner prediction, but still lacks an eligible pair of opposing Kalshi purchase prices in the retained evidence. Native winner markets are listed. Every successful saved provider event response for these gaps omitted Kalshi. Last-trade directions are separate evidence and are excluded from the paired comparison.

| Game | Kickoff UTC | Dated football input UTC | Archived pick |
|---|---|---|---|
| Ball State at Ohio State | 2026-09-05 16:30 | 2026-09-05 15:30 | Ohio State |
| Tennessee State at Georgia | 2026-09-05 19:00 | 2026-09-05 18:00 | Georgia |
| Missouri State at Texas A&M | 2026-09-05 23:00 | 2026-09-05 22:00 | Texas A&M |
| Norfolk State at Virginia | 2026-09-11 23:00 | 2026-09-11 22:00 | Virginia |
| Grambling at TCU | 2026-09-13 00:00 | 2026-09-12 23:00 | TCU |
| Portland State at Oregon | 2026-09-19 02:30 | 2026-09-19 01:30 | Oregon |
| Kent State at Ohio State | 2026-09-19 16:00 | 2026-09-19 15:00 | Ohio State |
| Buffalo at Penn State | 2026-09-19 16:00 | 2026-09-19 15:00 | Penn State |
| Murray State at Oklahoma State | 2026-09-19 23:00 | 2026-09-19 22:00 | Oklahoma State |
| Delaware State at South Florida | 2026-09-19 23:00 | 2026-09-19 22:00 | South Florida |
| Central Arkansas at Florida State | 2026-09-26 19:00 | 2026-09-26 18:00 | Florida State |

The separate [FCS catalog coverage check](../2026-12-09-v186-fcs-catalog/README.md) completed 37 catalog calls, consuming 36 subscription credits. It returned 154 unique provider events and no additional matches to the FBS-involved fixture manifest. That bounded negative result leaves all eleven paired-price gaps open; it does not establish that a price never existed at another time.

## Keep the comparison populations distinct

The [older observed winner audit](../2026-12-09-older-observed-winners/README.md) explains the twelve older paired observations and their price-age, depth and execution limits. The [five-cutoff scorecards](../../weekly/README.md) retain their own contracts and denominators, including the separate certified exact-T−15 population. The 706/901 composite is an all-games winner reconstruction, and is not a certified exact-T−15 result or a matched Kalshi result across all 901 fixtures.

[V186 validation update](../v186/README.md) · [Current pregame picks](../../forward/week.md) · [Shareable FBS forecast desk](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site/)
