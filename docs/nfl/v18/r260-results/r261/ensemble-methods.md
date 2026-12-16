# NFL R261 · How the All-Pro Panel learns

The panel has three voting rules and nine probability combinations. A delegate is a candidate from one algorithm. Multiple settings of a single algorithm do not increase the number of families represented. A method can contribute to a trained blend even if the family loses a validation vote.

## Two new combinations

| Model | What changes from game to game | What the model learns from earlier held-out games |
|---|---|---|
| `oof_team_specialist` | An uncertain game where the families disagree uses different weights from a confident game where they agree. | Which methods have lower probability error under each of four combinations of confidence and disagreement. |
| `oof_team_reliability` | Each family’s probability is corrected according to how often forecasts near that level succeeded. | Whether each method has historically been overconfident or underconfident, then how to combine those corrected estimates. |

The shared starting weights discount families with nearly identical forecasts while reserving some weight for every eligible family. The specialist uses soft membership across four groups, so a small probability change cannot flip a game into a completely different group. Each group borrows the equivalent of 125 games from the overall blend. The reliability method estimates a correction at six probability levels with 60 prior observations per level favoring zero correction. These settings were fixed before the run.

## Other comparisons

- The popular vote gives every eligible delegate a vote. The equal-family vote gives each participating method one vote. Validation points weight family decisions by their results on the assigned 2025 source.
- Four combinations use one forecast per qualifying family. They average probabilities, weight lower Brier error more heavily, select a pair with complementary mistakes, or train a ridge regression on held-out forecasts.
- Three more combine up to three distinct settings per method. They use a simple mean, nonnegative weights that sum to one, or logistic regression with disagreement interactions.
- An additional family member must use a different feature mask, disagree with every earlier member on at least 5% of preceding training decisions and improve pooled Brier loss when added. Validation delegates use a separate election of up to 100 per algorithm. The top 100 individual candidates per market, venue and cutoff form another separate list.

## Safeguards and interpretation

The predictions used to learn weights come from expanding folds for 2022 through 2024. The 2023 and 2024 combination checks each use only earlier folds. Final weights for use on 2025 and later games are estimated once from eligible training folds. FanDuel’s election is the sole validation basis for Polymarket US. Test grades remain sealed until selections freeze.

Every probability combination has a leave-one-method-out comparison. Check the number of matched decisions and held games before interpreting gains. Near-identical methods can make the same mistake even when thousands of settings were tried. Their votes do not create independent observations. Repeated cutoffs and games also produce dependent comparisons.

Local checks used synthetic scores after the freeze. They verified roster invariance, transfer eligibility, missing-input holds, positive weights, family-removal comparisons and historical ranking. They do not estimate genuine prediction accuracy.
