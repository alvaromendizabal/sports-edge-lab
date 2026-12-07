# Prior bowl and CFP scores on held FBS games

The men's and women's NCAA projects previously tested an equally weighted four-game tournament score projection. V164 identified the concept but lacked the football comparison. Here the input is each team's final scores in its four most recent bowls or CFP games from earlier seasons. Both schools must have four qualifying games. An eligible home scoring sample combines its previous points scored with its opponent's previous points allowed. The away sample uses the reciprocal calculation. Each pair of scores is evaluated on the same winner, signed spread or total contract used by the fixed FBS model. Missing history invokes the fixed FBS forecast. The original NCAA studies have separate one-game outcomes. [Original donor records](postseason-registration.json)

The schedule search found 859 distinct postseason games between 2002 and 2025. All 356 historical final scores needed for either evaluation season were corroborated with evidence dated before the relevant held games. The evidence included 284 dated ESPN game recaps, 51 timestamped final plays, 15 public versioned box scores and six dated revision records matching both teams and their final scores. Final score availability is distinct from issuing a V15 market-specific pick. This historical study has zero independently settled forward issues. [Source audit](postseason-source-audit.json)

| 2026 comparison | Model | Kalshi on matched games | Direct / fallback |
|---|---:|---:|---:|
| Four-bowl distribution, certified spread | 332/658 | 331/658 | 455 / 203 |
| Previous points allowed only, certified spread | 337/658 | 331/658 | 455 / 203 |
| Earlier-settled weekly choice, certified spread | 335/658 | 331/658 | 455 / 203 |
| Four-bowl distribution, certified total | 288/606 | 300/606 | 433 / 173 |
| Two prior bowls, certified total | 308/606 | 300/606 | 469 / 137 |
| Earlier-settled weekly choice, certified total | 295/606 | 300/606 | 456 / 150 |
| Equal four-bowl and market probabilities, winner | 671/901 | model 559 vs. Kalshi 591 on 780 | 592 / 309 |

Removing prior points scored improved certified spread accuracy by five calls over the original four-bowl model. Using two earlier games improved certified totals by 20. The fixed FBS forecast scored 330/658 spreads and 284/606 totals. The gains over Kalshi for the best two variants were six and eight correct calls. Paired weekly resampling gave 95% intervals of −21 to +34 and −18 to +35 calls respectively. The candidate maxima were chosen after examining 2026. Selecting the recipe from 2025 alone yielded 325/658 spreads and 286/606 totals. The complete 2024 native contract population is unavailable for the canonical two-season selection. [Every policy and annual scorecard](postseason-scorecards.csv)

The registration covers 15 fixed or earlier-settled approaches in each of five market and proof groups. The expanded target ledger produced 150 annual scorecards and 86,385 row decisions across 2025 and 2026. The fixed models required zero refits. The independent check reconstructed all annual scores from the decision rows, recalculated the donor's direct probabilities from the underlying game scores, and verified that altering later or current-week outcomes preserved the affected earlier predictions. [Reproduction and information-clock checks](postseason-reproduction.json)
