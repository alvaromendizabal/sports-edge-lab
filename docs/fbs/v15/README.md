<!-- FBS_V15_VALIDATION -->
## FBS football · 2026 season validation

[Latest verified owner export](owner-runs/README.md) · [Rolling pregame board](forward/week.md)

As of December 08, 09:33 AM PST, the owner has 901 completed games, 41 scheduled games with named teams and 7 open postseason slots.

**Latest two-sided prices at or before T−15**

| Market | Fixed on matched | Highest observed on matched | Kalshi on matched | Missing finals | Extra correct for 70% (highest) |
|---|---:|---:|---:|---:|---:|
| Winner | 659/890 | 695/890 | 692/890 | 11 | 0 |
| Spread | 448/901 | 488/901 | 460/901 | 0 | 143 |
| Total | 427/901 | 480/901 | 447/901 | 0 | 151 |

Twelve registered winner settings tied at 695/890. Seven archive-confirmation settings, four confidence settings and the forecast-only preseason stack produced five distinct sets of picks. The stack was calibrated on 2025 FBS outcomes. All 65 previously unresolved comparisons that could have tied or exceeded a leader have been graded.

The highest observed policies were ranked on 2026 outcomes. Independent validation has yet to establish a best model.

In a separate all-901 outright comparison, the two original model leaders each scored 704/901. Kalshi scored 703/901 when 11 positive-volume last trades supplemented the 890 two-sided controls.

[Registered leaders and completed bounds](research/2026-12-08-observed-before-cutoff/registered-bounds/README.md) · [All signed leader picks and grades](research/2026-12-08-observed-before-cutoff/registered-bounds/all-leading-game-decisions.csv.gz) · [Every official fixture and active market status](current/season-active.csv) · [Validation and missing games](research/2026-12-08-observed-before-cutoff/README.md)

**V173 locked decisions and exact-price proof**

| Market | Price evidence | Fixed model on matched | Highest on matched | Kalshi on matched | Missing of all finals |
|---|---|---:|---:|---:|---:|
| Winner | Verified exact T−15 | 587/816 | 623/816 | 620/816 | 85 |
| Spread | Market-wide best proven at exact T−15 | 330/658 | 359/658 | 331/658 | 243 |
| Total | Market-wide best proven at exact T−15 | 284/606 | 336/606 | 300/606 | 295 |
| Winner | Latest observed at or before T−15 | 644/874 | 680/874 | 677/874 | 27 |
| Spread | Latest observed at or before T−15 | 447/899 | 488/899 | 460/899 | 2 |
| Total | Latest observed at or before T−15 | 426/900 | 479/900 | 446/900 | 1 |

Each comparison grades the same games and contracts. Highest scores use retrospective 2026 selection. Independent evidence has yet to establish a best model.

Across all graded outright outcomes the highest record was 704/901.

The preseason winner rule scored 616/816, the weekly rule scored 618/816, and Kalshi scored 620/816.

**Picks · 2026-12-09 through 2026-12-16, Pacific**

No FBS-involved game is scheduled for 2026-12-09.

| Game | T−15 Pacific | Winner | Spread | Total | Issue |
|---|---|---|---|---|---|
| Navy vs Army | Dec 12, 11:45 AM PST | Navy 50.9% · quoted Dec 08 09:33:15 PST · issued Dec 08 09:33:51 PST | Army +1.5 51.2% · quoted Dec 08 09:33:15 PST · issued Dec 08 09:33:51 PST | Over 37.5 81.9% · quoted Dec 08 09:33:15 PST · issued Dec 08 09:33:51 PST | The Odds API / Kalshi |
| Kennesaw State vs Tulsa | Dec 15, 02:15 PM PST | Kennesaw State 53.7% · quoted Dec 08 09:33:15 PST · issued Dec 08 09:33:51 PST | no reported live pair; no two-sided Kalshi price with a frozen issue is available | no reported live pair; no two-sided Kalshi price with a frozen issue is available | The Odds API / Kalshi |
| Buffalo vs North Texas | Dec 15, 05:45 PM PST | Buffalo 53.7% · quoted Dec 08 09:33:15 PST · issued Dec 08 09:33:51 PST | no reported live pair; no two-sided Kalshi price with a frozen issue is available | no reported live pair; no two-sided Kalshi price with a frozen issue is available | The Odds API / Kalshi |
| South Alabama vs Fresno State | Dec 16, 04:15 PM PST | South Alabama 58.5% · quoted Dec 08 09:33:15 PST · issued Dec 08 09:33:51 PST | no reported live pair; no two-sided Kalshi price with a frozen issue is available | no reported live pair; no two-sided Kalshi price with a frozen issue is available | The Odds API / Kalshi |

**Six registered V160 challenger methods** · Best of six registered challengers on held-out games. The choice among the six uses 2026 validation outcomes.

- Spread · 328/658 (49.8%). Matched model 328/658, Kalshi 331/658.
- Total · 302/606 (49.8%). Matched model 302/606, Kalshi 300/606.

[Production feature-removal comparisons](current/held-week-ablations.json) · 76 of 76 completed on held weeks. The last recorded comparison computed 0 and reused 76.

[December 7 held-week classifier study](research/held-week-panel-20261207/README.md). On 2026 certified totals the score-distribution classifier got 294/558 right. The matched Kalshi control got 270/558 right. Independently issued grades for this classifier: 0.

[Held-week tests, uncertainty and transfer results](research/v160/README.md) · [Live dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Latest verified owner export](owner-runs/README.md) · [Season scorecards](current/README.md) · [Every fixture](current/season.csv) · [Forward issues](forward/week.csv) · [Proof and coverage gaps](current/coverage-gaps.csv.gz)
<!-- /FBS_V15_VALIDATION -->

# FBS 2026 · forecast desk and validation

**[Open the shareable FBS dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site/)** · [Today + seven days](forward/week.md) · [Executable and qualification](owner-runs/README.md)

## Current results

The weekly dashboard is the maintained public entry point. It contains the complete fixture census, all season weeks, winner/spread/total calls, five historical cutoff views and each game's price and issue clocks. The scorecards and model ranks live with the same publication data, so a landing-page summary cannot silently retain an older leader.

| Open | Contents |
|---|---|
| [Five-cutoff scorecards](weekly/README.md) | Model and matched Kalshi correct/graded counts, every schedule group and missing finals |
| [Top five](weekly/horizon-top-five.csv) | Market-specific ranks at every cutoff, features, decision rules and direct/fallback counts |
| [Every fixture and cutoff](weekly/horizon-fixtures.csv) | Games played and scheduled, contract identity, price clocks, decisions and individual gaps |
| [Coverage and ranking proof](weekly/horizon-proof.csv) | Observed leaders, ties, full-denominator bounds and tested alternative counts |
| [Same games across all markets](weekly/same-fixture-scorecards.csv) | A shared fixture cohort for winner, spread and total |
| [Same games across all cutoffs](weekly/all-cutoffs-scorecards.csv) | The common cohort for all five cutoffs and all three markets |
| [Current pregame issues](forward/week.md) | Today and the next seven Pacific days, preserving quote and issue times |

## Interpretation

The five historical views are T−5 days, T−1 day, at or before T−1 hour, just before T−15, and verified exact T−15. Completed-game exact validation and nearby observed quotes retain separate targets. Spread and total selection independently maximize the lower gross payout of a native two-sided contract without a floor or cap. Models and Kalshi are graded on identical games and contracts within each comparison.

Best-observed rankings may use retrospective 2026 selection. Independently established best performance requires additional evidence beyond choosing the highest result on that same season. No training accuracy is presented as validation accuracy. A saved forecast's input clock, original issue clock and later retrospective reprice remain distinct.

Every FBS-involved fixture remains in the inventory, including FBS–FCS games, neutral venues, conference championships, bowls and CFP slots. The 2026 postseason remains part of the 2026 season when games are played during 2027. Missing market evidence is shown per fixture and does not remove the game from the inventory.

## Execution and preserved research

[Latest verified completed main run](execution-latest.md) · [Next owner package and qualification](owner-runs/README.md) · [V15 owner master](../../../protocols/v15/fbs/owner.md) · [V156–V158 recovery evidence](../v14/owner-status.md)

[Reviewed five-cutoff scientific evidence](research/2026-12-08-v184-reviewed-frontier/README.md) · [Exact-clock versus market-wide proof](research/2026-12-08-v183-cutoff-recovery/exact-observed-ballot-ranking.md) · [Registered historical and cross-sport work](research/2026-12-08-v180-registered-receivers/README.md)

The prior landing page is preserved as [README-pre-v185.md](README-pre-v185.md). Its dated scorecards retain their original cohorts and target definitions.

## V186 validation update

[Read the new validation, observed-price recovery and publication changes](research/v186/README.md). The current scorecards and issue ledger remain the maintained sources for model accuracy, fixture coverage and the latest quote clocks.
