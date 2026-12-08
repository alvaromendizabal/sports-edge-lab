# NCAA receiving-competition transfer tests

The men’s and women’s portfolios each tested seven registered variants on certified and best-observed spreads and totals. The 56 scorecards compare each method with the shorter native payout on the same fixtures, selected contracts, timestamps and settled sides. Both versions of native coverage can contain the same game. Each league trained its selection rules separately. No base estimator was refitted. These are chronological replays with zero new forward issues.

Each Monday at midnight Pacific the replays freeze their choices. Training rows require a native settlement strictly before the freeze from the same market and coverage class. A held forecast may use its own timely inputs before its game cutoff. The Brier and score-error variants retain explicit market fallback when earlier qualifying data is inadequate.

| League and market | Native target | Four-way vote | Disagreement route | Weekly choice | Native control | Graded |
|---|---|---:|---:|---:|---:|---:|
| NCAAM spread | certified | 107 | 93 | 93 | 100 | 198 |
| NCAAM spread | observed | 682 | 673 | 672 | 671 | 1189 |
| NCAAM total | certified | 96 | 107 | 107 | 99 | 189 |
| NCAAM total | observed | 670 | 664 | 680 | 680 | 1206 |
| NCAAW spread | certified | 58 | 56 | 57 | 55 | 102 |
| NCAAW spread | observed | 243 | 239 | 248 | 248 | 374 |
| NCAAW total | certified | 40 | 43 | 40 | 40 | 71 |
| NCAAW total | observed | 253 | 259 | 254 | 254 | 377 |

The four-way vote gained 11 correct calls over the market on men’s observed spreads and lost ten on men’s observed totals. Its women’s spread comparison gained three correct calls on certified targets and lost five on observed targets. On women’s totals the earlier-disagreement rule gained three certified and five observed calls.

The eligible saved calibrated component history begins late in the window. The two Brier-pool windows supplied one direct observed spread and one direct observed total for men, with zero direct certified calls. Women had no independently distinct earlier component histories sufficient to trigger either window. Score-error transport also had sparse eligible data. It supplied one direct men’s observed spread and total, three women’s observed spreads and totals, three women’s certified spreads, and one women’s certified total. All other reported grades for these methods used the predefined native fallback. No variant met 70% across both spread and total on the full eligible targets.

Whole-earlier-season single-choice requires comparable predictions for every candidate on previous NCAA native contracts. One previously verified semifinal per league supports the earlier frozen tournament-score test. It cannot qualify a complete prior-season family ranking. The donor intake records a specific source or method gap for every untested translation.

## Files

[Scores, paired disagreements, direct/fallback, Wilson intervals and 70% gaps](receiver-scores.csv) · [Weekly training counts and selected alternatives](freezes.csv) · [86 donor records assessed in both leagues](donor-intake.csv) · [Input hashes](source-inputs.json)

[Men’s target-level decisions](ncaam-choices.csv.gz) · [Women’s target-level decisions](ncaaw-choices.csv.gz) · [Frozen test registration](registration.json) · [Receiver evaluator](receiver_transfer.py) · [Donor register mapping](transfer_intake.py)

The evaluator takes directories of the two exact-regrade ledgers, frozen model-history probability rows and native settlement receipts, plus an output directory. The donor map requires the central ledger with the registered SHA. The [previously published four-policy weekly receiver](../README.md) used a different portfolio and remains separately reproducible.
