# FBS validation of the new NFL and NCAA receiving methods

Ten registered rules produced 86,660 held FBS decisions in 2026 and 17,040 in 2025. We repriced the saved ridge and tree score distributions from the verified V169 production return first. There were zero base-model refits. An independent verifier rebound every decision to the source contract and recounted all 160 scorecards. Rows in different price populations can describe the same game.

## Highest observed within the ten new rules

| 2026 assessment | Market | Receiving method | Correct / graded | Fixed football | Matched Kalshi | Direct | Fallback |
|---|---|---|---:|---:|---:|---:|---:|
| Latest observed by T−15 | Winner | Earlier weekly choice | 677/874 | 644/874 | 677/874 | 0 | 874 |
| Latest observed by T−15 | Spread | Earlier disagreement rule | 469/899 | 447/899 | 460/899 | 825 | 74 |
| Latest observed by T−15 | Total | 160 comparable errors | 466/900 | 426/900 | 446/900 | 794 | 106 |
| Proven exact pair or established winner | Winner | Earlier weekly choice | 591/780 | 558/780 | 591/780 | 0 | 780 |
| Proven exact pair or established winner | Spread | Four-way majority | 333/658 | 330/658 | 331/658 | 437 | 221 |
| Proven exact pair or established winner | Total | Earlier weekly choice | 294/606 | 284/606 | 300/606 | 39 | 567 |
| Subscription observed | Winner | Earlier weekly choice | 578/765 | 559/765 | 578/765 | 0 | 765 |
| Subscription observed | Spread | Earlier weekly choice | 328/630 | 312/630 | 330/630 | 453 | 177 |
| Subscription observed | Total | Paired errors, half market | 392/765 | 364/765 | 383/765 | 641 | 124 |

On the combined observations, the disagreement rule corrected 191 spread calls missed by Kalshi and gave back 182. The 160-comparable-game total correction won 191 disagreements and lost 171. The weekly winner rule selected Kalshi throughout and earned exactly the control's 677/874. On subscription-only totals, mixing the transported paired score errors with the normalized market price gained nine correct calls, 392/765 against 383/765. Seven hundred and eighty established winner prices had exact original comparable controls. Later source work expanded the combined matched winner count to 874.

The highest receiving method on the certified spreads was 333/658 and the highest certified total was 294/606. The earlier FBS archive still leads with 354/658 and 336/606 on those contracts. The prior archive's combined observed leaders also remain ahead at 483/899 and 478/900. Only winners clear 70%. These rankings depend on observed 2026 outcomes. Independent forward grades and promotions are zero.

[All scorecards with Wilson intervals, direct calls and paired disagreements](receiving-scorecards.csv) · [Every evaluated policy decision](receiving-decisions.csv.gz) · [Every missing observed market](../v168-provider-validation/missing-matched-games.csv) · [Every disputed exact market](../v169-validation/exact-market-gaps.csv.gz) · [Full archive and feature studies](../v169-validation/README.md)

## How the six new registry entries were handled

The intake froze the 99-entry transfer ledger before the new FBS evaluation. The men's and women's NCAA paired-policy entries share seven procedures. FBS evaluated the weekly four-choice rule, earlier-disagreement selection, direct four-family vote, expanding and 42-day inverse-Brier pools, and two corrections based on earlier errors from saved point forecasts. Each study used football model outputs and kickoff clocks. NCAA cards originally cover spreads and totals; the FBS experiment also evaluated winner orientation at zero margin.

The new NFL entry added three paired-score-error procedures. Each projected both clubs from their last ten matured scores, used four prior observations for shrinkage and required 40 eligible paired forecast errors. The three rules used all errors, up to 160 comparable errors, and the same comparable errors blended equally with the normalized market price. Native controls used both executable prices on the same signed contract. The 2025 season now supplies dated errors to the start of 2026.

The two NCAA separate-team total entries reproduce the same three weekly tail rules already tested on FBS in V169. The new NCAA men's school-witness entry supplies basketball kickoff evidence for its existing family-vote rule. FBS has its own fixture and clock witnesses for that same rule. Their receiving scorecards are linked below.

[Preregistration](registration.json) · [2025 source addendum](2025-source-registration.json) · [Earlier FBS tests for the shared methods](../v169-validation/ledger-93-crosswalk/README.md) · [NFL donor](../../../../../tracks/nfl/current/research/v15-nba-score-residuals-20261207/README.md) · [NCAA donor](../../../../ncaa/v15/research/2026-12-07/receiver-panel/README.md)

## Timing and coverage

The study recovered 17 prior-week 2025 scoreboard editions and reused 15 independently verified editions for 2026. It reconciled each final score with the FBS owner and an authenticated native settlement. Each scoring record matured after kickoff plus 48 hours and the corresponding settlement. Earlier weekly scores were visible in the edition published before the Monday Pacific freeze. The priced target stayed sealed during each held week. Across the two seasons there were 36 score-history freezes and 269 policy-population freezes. The 2024 FBS native archive supplies zero matched outcomes. It provides no validation for these rules.

For binary grades, abstentions were replaced by the common native control wherever a matched contract existed. A feature without an earlier publication or a series without the preregistered minimum history used its stated fallback. There were 901 completed 2026 fixtures, including the 27 winners without a matched pair, two missing observed spread selections and one missing observed total. No new acquisition requests or scheduled tasks were needed for this historical comparison.

[Weekly frozen choices and settlement clocks](receiving-weekly.csv) · [Archived weekly score editions](receiving-score-sources.json) · [Decision seal and input hashes](receiving-proof.json) · [Independent readback and count checks](receiving-checks.json)

## Reproducibility

The evaluator takes the verified V169 logical member reader, score vintages reconstructed from the pinned public editions, and the SHA-checked V158 football distribution archive. Source copies of the established V168 observed-price scorer must be on the Python import path. Run the source recovery script to recreate the weekly data. Calling the evaluator returns the decision, scorecard, weekly and proof bytes. The verification script takes this directory and the reconstructed V169 return ZIP and independently verifies all population counts and matched calls.

[Receiving evaluator](receiving-implementation.py) · [Recover the pinned score editions](recover-scores.py) · [Independent verifier](receiving-verify.py)
