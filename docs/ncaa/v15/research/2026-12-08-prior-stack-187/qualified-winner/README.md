# Men’s provider winners after the full qualification replay

West Virginia’s 76–70 win at Auburn raised the men’s provider-winner cohort from 1,436 to **1,437 games**. On that expanded population the highest reviewed receiving rule called **1,046/1,437 (72.79%)** correctly against **1,043/1,437 (72.58%)** for Kalshi. It used a 28-day team-residual half-life, pseudocount 24 and multiplier 2. It won 18 head-to-head disagreements and lost 15. Its unadjusted Wilson 95% interval was 70.43% to 75.03%. This retrospective result includes a newly reconstructed vote and zero new original issues. [All 38 scorecards and paired counts](scorecards.csv)

| Policy | Correct / graded | Matched Kalshi | West Virginia–Auburn decision |
| --- | ---: | ---: | --- |
| Highest reviewed team-residual rule | 1,046/1,437 | 1,043/1,437 | West Virginia |
| Full preceding-season stack | 1,029/1,437 | 1,043/1,437 | West Virginia |
| Earlier-settled weekly selector | 1,036/1,437 | 1,043/1,437 | West Virginia |
| Earlier choice between fixed and weekly curves | 1,037/1,437 | 1,043/1,437 | Auburn |
| Saved score with earlier-score fallback, signed owner implementation | 999/1,435 | 1,043/1,435 | West Virginia |

The owner’s saved-score policy lacked a model decision on two of the 1,437 eligible contracts. For West Virginia it used earlier games’ scores. No original forecast issue predates this contract’s cutoff. The selected two-sided winner prices were Auburn at 48/25 gross and West Virginia at 2. The individual native ticker suffixes were AUB and WVU. The Odds API’s Kalshi quote time was 04:40:28 UTC on November 18, 2026, and its enclosing snapshot was 04:40:36 UTC. The official 04:59 UTC start put T−15 at 04:44 UTC. The quote is an earlier observed price. [Exact source clocks and normalized inputs](source-row.csv) · [Two qualified owner votes and their original issue fields](new-return-policies.csv)

All 54,568 registered votes on the original 1,436 men’s provider-winner contracts reproduced. We then reran the same 38 rules with the new contract. Twenty-five voted West Virginia and 13 voted Auburn. The three earlier-season coefficient sets were identical to the original fits on 85 dated men’s winner outcomes. Every previous held pick and direct/fallback route stayed the same. One weekly election changed after the outcome became available. The signed official result clock was December 4 at 20:28:12.424421 UTC. The December 7 Monday lock then admitted 1,416 prior outcomes and elected the 28-day, pseudocount-8, multiplier-0.5 residual rule in place of the forecast-only stack. Those two choices voted identically on the previously held December 7 contracts. Inverting the final week’s outcomes preserved every fitted coefficient, election and held decision. [Every weekly change](weekly-comparison.csv) · [All 54,606 held calls and clocks](held-decisions.csv.gz) · [Verification](verification.json)

The qualified full replay covered all 3,978 finals across eight populations per division. Men contributed 7,895 matched and 8,217 missing combinations. Women contributed 1,845 matched and 13,867 missing. All 304 originally registered scorecards for each division were reproduced. This supplemental re-election updates 38 of those comparisons for one expanded panel. The remaining fifteen populations retain their previous results. [All 118 qualified native and provider policy scorecards](qualified-owner-scorecards.csv) · [5,974 same-contract saved-score and earlier-score decisions with original clocks](qualified-saved-and-earlier-score-decisions.csv.gz) · [All 9,740 matched rows and every one of the 22,084 missing entries](../../../current/2026-12-08/paired-validation-0956/README.md) · [Original 608-card comparison](../README.md)

The two SHA-256-qualified return archives and the exact compressed provider-validation members are identified in the source receipt. This is a postqualification analysis of the prior signed checkpoint. [Return IDs and SHA-256 digests](source-returns.csv) · [Replay program](replay_addition.py)

From the original research directory, reproduce the supplement with Python and NumPy.

```sh
python qualified-winner/replay_addition.py . /tmp/qualified-winner-replay
```
