# FBS 2026 held-game validation

[Live FBS dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Reviewed policies and weekly top five](../research/2026-12-08-v181-ranked-serving/README.md) · [All 949 fixtures by week](../weekly/README.md) · [V180 cross-sport results and 217-method register](../research/2026-12-08-v180-registered-receivers/README.md) · [Launch qualified V181](../owner-runs/v181-qualified/README.md) · [V180 release](../owner-runs/v180-qualified/README.md) · [V179 release](../owner-runs/v179-qualified/README.md) · [V178 release](../owner-runs/v178-qualified/README.md) · [All-season winner comparison and model audit](../research/2026-12-08-complete-season-v178/README.md) · [Every signed model leader](../research/2026-12-08-observed-before-cutoff/registered-bounds/README.md) · [Latest pregame picks](../forward/week.md)

<!-- FBS_ACTIVE_COMPARISON -->
**Latest two-sided prices at or before T−15**

| Market | Fixed on matched | Highest observed on matched | Kalshi on matched | Missing finals | Extra correct for 70% (highest) |
|---|---:|---:|---:|---:|---:|
| Winner | 659/890 | 695/890 | 692/890 | 11 | 0 |
| Spread | 448/901 | 488/901 | 460/901 | 0 | 143 |
| Total | 427/901 | 480/901 | 447/901 | 0 | 151 |

Twelve registered winner settings tied at 695/890. Seven archive-confirmation settings, four confidence settings and the forecast-only preseason stack produced five distinct sets of picks. The stack was calibrated on 2025 FBS outcomes. All 65 previously unresolved comparisons that could have tied or exceeded a leader have been graded.

The highest observed policies were ranked on 2026 outcomes. Independent validation has yet to establish a best model.

The registered preseason stack with a saved football fallback scored **706/901** on all outright outcomes. It retained all 890 paired decisions (695 correct) and supplied 11 correct calls on the remaining games. [All 901 directions and evidence](../research/2026-12-08-three-market-matched/README.md)

On all 901 finals, native calibration and `ridge2020/half_book_margin/192` each scored **704/901** on their archived team picks. Kalshi scored **703/901** using the same last-positive-volume-trade rule in every game. The 11 games without opposing winner asks are included in this directional comparison. [All-season validation, source rule and matched disagreements](../research/2026-12-08-complete-season-v178/README.md)

[All 14 leading settings and the completed comparison](../research/2026-12-08-observed-before-cutoff/registered-bounds/README.md) · [All 12,482 signed leader picks and grades](../research/2026-12-08-observed-before-cutoff/registered-bounds/all-leading-game-decisions.csv.gz) · [Every official fixture and active market status](../current/season-active.csv) · [Validation and missing games](../research/2026-12-08-observed-before-cutoff/README.md)

**V173 locked decisions and exact-price proof**

The following table preserves the contracts in the December 8 production checkpoint.
<!-- /FBS_ACTIVE_COMPARISON -->

| Market | Price evidence | Fixed model | Highest observed | Overall leader on matched | Highest matched-only | Kalshi on matched |
|---|---|---:|---:|---:|---:|---:|
| Winner | V173 locked observed | 670/901 | 704/901 | 678/874 | 680/874 | 677/874 |
| Spread | V173 locked observed | 447/899 | 488/899 | 488/899 | 488/899 | 460/899 |
| Total | V173 locked observed | 426/900 | 479/900 | 479/900 | 479/900 | 446/900 |
| Spread | Market-wide best proven at exact T−15 | 330/658 | 359/658 | 359/658 | 359/658 | 331/658 |
| Total | Market-wide best proven at exact T−15 | 284/606 | 336/606 | 336/606 | 336/606 | 300/606 |

Models are ranked retrospectively on 2026 validation. A unique model champion requires independent confirmation. Exact line certification requires proof across every eligible native contract.

[Every missing matched game](missing-matched-games.csv) · [Every unresolved exact line](missing-exact-lines.csv) · [Every season fixture on the active comparison](season-active.csv) · [V173 locked fixture register](season.csv) · [Latest pregame picks](subscribed-week.csv) · [Original native-only cohort](native-only-README.md)

## The Odds API subscription alone

The 2026 model and Kalshi favorite share each game, selected contract and result. Each spread and total maximizes the smaller gross payout across the two available sides.

| Market | Fixed | Highest observed | Kalshi | Missing games | More correct for 70% on graded |
|---|---:|---:|---:|---:|---:|
| Winner | 559/765 | 583/765 | 578/765 | 136/901 | 0 |
| Spread | 312/630 | 340/630 | 330/630 | 271/901 | 101 |
| Total | 364/765 | 415/765 | 383/765 | 136/901 | 121 |

[Scores and model names](subscription-only-scorecards.json) · [Every missing subscription comparison](subscription-only-missing.csv)

[Exact winner scorecard](v173-exact-winner-scorecard.json) and [each missing exact winner](v173-exact-winner-missing.csv).

