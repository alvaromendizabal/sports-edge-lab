# Q242 · Eight-family vote

This secondary election asks what the new nonlinear models would have chosen on earlier NFL questions. The [original Week 14 card grades](week14-cards.md) and earlier 18-family election stay separate. These votes were reconstructed after the games. They earned **zero independent grades**.

## Week 14 comparison

| Card | Original | Popular vote | Equal families | Validation points |
|---|---:|---:|---:|---:|
| Janus | 3–2 | 3–2 | 2–2 (1 ungraded) | 2–3 |
| J-Mac | 2–3 | 3–2 | 3–2 | 3–2 |

| Card | Original side | Popular vote | Equal families | Validation points | Eligible voters |
|---|---|---|---|---|---:|
| Janus 1 | IND +3 · W | PHI -3 · L | PHI -3 · L | PHI -3 · L | 330 |
| Janus 2 | LV -3 · L | LV -3 · L | LV -3 · L | LV -3 · L | 330 |
| Janus 3 | MIA +15.5 · W | MIA +15.5 · W | MIA +15.5 · W | MIA +15.5 · W | 330 |
| Janus 4 | DEN -3 · L | NYJ +3 · W | NYJ +3 · W | NYJ +3 · W | 330 |
| Janus 5 | CAR -5.5 · W | CAR -5.5 · W | No call | NO +5.5 · L | 330 |
| J-Mac 1 | CIN +2.5 · W | CIN +2.5 · W | CIN +2.5 · W | CIN +2.5 · W | 1 |
| J-Mac 2 | NYJ +2.5 · W | NYJ +2.5 · W | NYJ +2.5 · W | NYJ +2.5 · W | 330 |
| J-Mac 3 | ATL +3.5 · L | CLE -3.5 · W | CLE -3.5 · W | CLE -3.5 · W | 330 |
| J-Mac 4 | LA +6.5 · L | LA +6.5 · L | LA +6.5 · L | LA +6.5 · L | 330 |
| J-Mac 5 | LV -3 · L | LV -3 · L | LV -3 · L | LV -3 · L | 330 |

**Only one delegate could vote on Kansas City at Cincinnati.** Its two inputs were available in time. The other 799 lacked complete, timely inputs. That single ballot carried all three methods for Cincinnati, with 1,565 of 10,000 points cast. On the other four FOX games each method went 2–2. The separate 18-family election had no qualifying Cincinnati ballot.

The original comparison uses Cincinnati +2.5 to grade J-Mac’s outright pick. It uses Las Vegas −3 for his Raiders pick because the broadcast number was unclear. The teams overlap on two games. The Denver lines differ by half a point and the Chargers game appears twice at the same line. See the [original sources and grading notes](week14-cards.md) and [new counts by game](q242-card-votes.csv).

The new comparison used the fixed card lines and inputs available five minutes before kickoff. It makes no claim that those lines were still offered at that time. An overall tie or an empty vote leaves that game ungraded.

## Election

Each market had 43,296 candidates across eight families. Each family tried 1,353 fitted configurations with four decision rules apiece. The search pooled Q241 and Q242 ordinary checkpoints. It excluded shuffled controls and evaluated ensembles separately. The same fixture can generate many correlated votes.

| Market | Seats filled | Vacancies | Seats sharing another family’s validation ballot | Available points |
|---|---:|---:|---:|---:|
| Spread | 800 | 0 | 0 | 10,000 |
| Total | 800 | 0 | 0 | 10,000 |

The election used equal-season accuracy in 2024 and 2025, mean Brier loss, then stable identity. The weekly validation sample contained 250 and 251 spread decisions and 248 and 254 total decisions. There was one seat per feature subset in each family, up to 100. Every delegate had to disagree with every earlier seat in its family on at least 5% of the validation questions. The [family breakdown](q242-vote-coverage.csv) records the counts and exclusions.

The popular vote counts eligible delegates. Equal voting gives one vote to each family with a strict majority. For validation points we add 50 neutral wins and 50 losses to each annual delegate record. Only the weaker of a family’s two annual medians above 50% earns points. Allocation is proportional, capped at 2,000 of 10,000 points per family. A tied or missing family casts no points. The same seasons selected the voters and assigned their weights. Vote shares measure agreement and should never be interpreted as win probabilities.

## Matched 2026 replay

We tested 120 historical panels spanning three venues, two markets, ten cutoffs and two timing rules. The at-or-before-deadline comparisons and nearest pregame comparisons stay separate. Polymarket US lacked comparable verified graded panels in this archive. A missing or late input abstains. The market control supplies the call if the final vote ties or is empty. These fallback rules apply to the historical panels only.

| Kalshi by deadline | Vote | Correct | Direct | Fallback | Published leader | Market control |
|---|---|---:|---:|---:|---:|---:|
| Spread · 1 hour | Popular vote | 91/194 | 194 | 0 | 124/194 | 106/194 |
| Spread · 1 hour | Equal families | 92/194 | 190 | 4 | 124/194 | 106/194 |
| Spread · 1 hour | Validation points | 90/194 | 194 | 0 | 124/194 | 106/194 |
| Total · 5 minutes | Popular vote | 90/194 | 180 | 14 | 128/194 | 96/194 |
| Total · 5 minutes | Equal families | 89/194 | 180 | 14 | 128/194 | 96/194 |
| Total · 5 minutes | Validation points | 89/194 | 180 | 14 | 128/194 | 96/194 |

None of the [360 comparisons](q242-caucus.csv) beat the corresponding published leader. We adjusted the paired tests for multiple comparisons with the Holm method. The 69,165 individual decisions include repeated games. We used a two-sided exact test on disagreements, 2,000 week-block resamples for the change in accuracy, and 2,000 within-week outcome permutations with predictions held fixed. Each vote table includes missing, late and eligible voter counts, family ties and total points cast. Turnout repeats across rules for the same panel.

We checked the archived feature clocks, market flags and strike identities, independently reconstructed all 16 leading delegates’ votes, checked 752 questions with a separate tally and recomputed every reported decision against its original outcome. This analysis does not change weekly elections, Circa or public model ranks.
