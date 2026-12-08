# NFL V15 · Forecasts across pregame cutoffs

Finals cover 193 regular-season fixtures. The tied winner is recorded and excluded from straight-up accuracy. This release re-evaluates the signed T−15 roster and earlier-horizon source laws, then adds price movement, sports forecasts, and prior-week calibration trained across game groups. Existing 2026 outcomes and historical leaders were previously reviewed. Independent graded observations for the newly elected settings total zero.

## Strict deadline validation

Entries show correct picks by the best retrospective policy, followed by correct picks by the shorter-payout market on the identical contracts. A missing authentic native contract has no grade.

| Deadline | Winners, model · market | Spreads, model · market | Totals, model · market |
|---|---:|---:|---:|
| Five days | 0 graded | 98/181 · 81/181 | 102/181 · 95/181 |
| One day | 0 graded | 104/183 · 97/183 | 117/183 · 89/183 |
| One hour | 1/1 · 1/1 | 120/191 · 110/191 | 123/191 · 110/191 |
| Latest by 15 minutes | 139/192 · 130/192 | 116/193 · 100/193 | 122/193 · 101/193 |
| Exactly 15 minutes | 138/191 · 129/191 | 115/192 · 99/192 | 122/192 · 101/192 |
| Complete native T−15 market | 138/191 · 129/191 | 108/178 · 91/178 | 111/175 · 89/175 |

Each ranking groups exact duplicate decisions and lists up to five distinct sets. N202 denotes the prior-trained Huber margin and Extra Trees total. N205 denotes the original no-market XGBoost empirical margin. N231 denotes archived clinical margin and total score laws. Their feature and actual issue clocks determine where they can contribute. The fixed shorter-payout fallback remains in the denominator. [Top five](frontier-top-five.csv) · [Direct and fallback source coverage](frontier-source-summary.csv) · [Individual decisions](frontier-game-picks.csv.gz)

## What the new candidates changed

| Deadline | Market | Best retained | Best new | Earlier-week combined election | Control |
|---|---|---:|---:|---:|---:|
| Five days | spread | 97/181 | 98/181 | 92/181 | 81/181 |
| Five days | total | 102/181 | 100/181 | 93/181 | 95/181 |
| One day | spread | 104/183 | 98/183 | 85/183 | 97/183 |
| One day | total | 117/183 | 105/183 | 108/183 | 89/183 |
| One hour | winner | 1/1 | 1/1 | 1/1 | 1/1 |
| One hour | spread | 120/191 | 118/191 | 109/191 | 110/191 |
| One hour | total | 123/191 | 117/191 | 111/191 | 110/191 |
| Latest by 15 minutes | winner | 139/192 | 132/192 | 137/192 | 130/192 |
| Latest by 15 minutes | spread | 116/193 | 114/193 | 104/193 | 100/193 |
| Latest by 15 minutes | total | 122/193 | 113/193 | 107/193 | 101/193 |
| Exactly 15 minutes | winner | 138/191 | 131/191 | 136/191 | 129/191 |
| Exactly 15 minutes | spread | 115/192 | 113/192 | 103/192 | 99/192 |
| Exactly 15 minutes | total | 122/192 | 113/192 | 107/192 | 101/192 |
| Complete native T−15 market | winner | 138/191 | 131/191 | 136/191 | 129/191 |
| Complete native T−15 market | spread | 108/178 | 103/178 | 95/178 | 91/178 |
| Complete native T−15 market | total | 111/175 | 100/175 | 95/175 | 89/175 |

Cross-horizon price comparisons first match the actual native ticker or translate another genuine earlier strike using a logistic scale measured on pre-2026 football scores. Every source is identified by actual observation time. The strict comparison excludes all prices later than its requested cutoff. Huber and Extra Trees are only repriced where original prequote source inputs are established. The early time does not justify moving later features backward. [Feature and source receipts](frontier-feature-evidence.csv.gz) · [Frozen elections](frontier-weekly-freezes.csv)

The new individual-source logistic model uses the current price as its offset. It standardizes only on earlier football weeks with settled contracts before the weekly lock. A game quoted at several deadlines receives total training weight one. Duplicate receipts are removed. Market-specific regressions study current prices, earlier movements, football source disagreement and availability. Fixed blends and all numerical settings are in the preregistration. Direct-versus-inverse Extra Trees election from NBA receiving entry 233 was tested with the NFL total head. [Weekly training and counts](frontier-fit-folds.csv) · [Receiving scorecards](frontier-donor-direction.csv)

## Full 193-game comparison at real observation times

These two panels use the source information available when the actual paired quote was observed. A quote captured after the nominal milestone remains listed with its signed time difference. Each line reports the strongest distinct policy across the owner’s retained roster and the newly registered frontier. The merged table checks identical fixture IDs, signed terms, quote clocks, native outcomes and controls before ranking.

| Selection | Nominal time | Winner | Spread | Total |
|---|---|---:|---:|---:|
| Nearest pregame | Five days | 133/192 | 103/193 | 105/193 |
| Nearest pregame | One day | 133/192 | 103/193 | 110/193 |
| Nearest pregame | One hour | 133/192 | 116/193 | 115/193 |
| Nearest pregame | 15 minutes | 133/192 | 112/193 | 114/193 |
| On time first, then pregame fallback | Five days | 133/192 | 104/193 | 106/193 |
| On time first, then pregame fallback | One day | 133/192 | 103/193 | 111/193 |
| On time first, then pregame fallback | One hour | 133/192 | 118/193 | 117/193 |
| On time first, then pregame fallback | 15 minutes | 133/192 | 113/193 | 115/193 |

[Combined top five](actual-combined-top-five.csv) · [Combined game picks](actual-combined-game-picks.csv.gz) · [New closest-source leaders](actual-nearest-top-five.csv) · [On-time-first leaders](actual-ontime-first-top-five.csv) · [Actual clock and target offsets](actual-nearest-game-picks.csv.gz)

## All-fixture sports forecasts and score errors

The sports-only track excludes market prices from its predictions. It forecasts the winner and scoring projections by each nominal deadline. The diagnostic then asks what those forecasts say about the real selected contract, even when that strike first appeared later. A later strike is a retrospective payoff test. It does not turn the market control into an on-time trade.

| Nominal cutoff | Straight-up winner | Spread on observed strike | Total on observed strike |
|---|---:|---:|---:|
| Five days | 126/192 | 94/193 | 96/193 |
| One day | 125/192 | 96/193 | 106/193 |
| One hour | 125/192 | 110/193 | 105/193 |
| 15 minutes | 125/192 | 102/193 | 109/193 |

F is the prior-season shared score/rest model. R combines earlier team scoring and opponent defense. O also adjusts for the defenses faced in those teams’ earlier games. Joint empirical scoring residuals supply winner probabilities for these models. A pair of original N202 or N231 location forecasts can give explicit mean away and home points. A single margin head has no standalone team-points prediction. The per-game output identifies F fallback and its timing. [Every game and model](sports-all-games.csv.gz) · [Season results and mean absolute errors](sports-season.csv) · [Named-strike diagnostics](sports-strikes-top-five.csv)

## Separate two-team YES purchases and reproduction

Two real team YES contracts allow a named-team comparison even when no native single-ticker binary price was available. The shorter of the two team YES payouts supplies that study’s control. Both actual team contract IDs and prices follow each pick. [Team YES rankings](frontier-team-yes-top-five.csv) · [Team YES decisions](frontier-team-yes-game-picks.csv.gz)

The owner executes the saved source and checkpoint. The evaluation freezes at 23:15:00 UTC on December 8. The first durable complete generation of new research decisions was recorded at 23:18:48.681175 UTC. The receipt records the input digests, output hashes and chronology checks. Upcoming rows distinguish original preserved issue clocks from new research previews. [Execution source](code/frontier.py) · [Input and output hashes](frontier-verification.json) · [Issue custody](frontier-issue-custody.csv)

~~~bash
python code/frontier.py --base-code frozen/scripts --previous validation --assets frozen/assets.json.gz --ranking frozen/ranking-input.json.gz --ledger current/asof-t15-ledger.csv --quotes-dir quotes --fixtures season-fixture-census.csv --nearest nearest-coverage.csv --ontime-first ontime-first-coverage.csv --live champion-picks.csv --output results --as-of 2026-12-08T23:15:00Z --issued-at 2026-12-08T23:18:48.681175Z
~~~
