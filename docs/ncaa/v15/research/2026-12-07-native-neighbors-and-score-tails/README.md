# NCAA validation of neighboring contracts and team score histories

Six frozen policies produced 54,210 decisions across 9,035 held contract/cohort rows. Men and women have independent scorecards, prior score distributions and weekly training sets. A fixture with a certified spread also belongs to the observed spread cohort. Each row below gives the best result among these six policies on its own eight-way cohort partition.

| Division | Market | Evidence | Correct / graded | Accuracy | Matched Kalshi | Matched saved control | Missing completed games |
|---|---|---|---:|---:|---:|---:|---:|
| Men | winner | verified | 589/818 | 72.0% | 586 | 582 | 1,196 |
| Men | winner | provider observed | 919/1,246 | 73.8% | 920 | 920 | 768 |
| Men | spread | certified | 106/198 | 53.5% | 100 | 101 | 1,816 |
| Men | spread | observed | 686/1,189 | 57.7% | 671 | 674 | 825 |
| Men | spread | provider observed | 618/1,124 | 55.0% | 618 | 618 | 890 |
| Men | total | certified | 102/189 | 54.0% | 99 | 94 | 1,825 |
| Men | total | observed | 670/1,206 | 55.6% | 680 | 666 | 808 |
| Men | total | provider observed | 719/1,354 | 53.1% | 707 | 707 | 660 |
| Women | winner | verified | 159/196 | 81.1% | 156 | 152 | 1,767 |
| Women | winner | provider observed | 153/179 | 85.5% | 153 | 153 | 1,784 |
| Women | spread | certified | 61/102 | 59.8% | 55 | 60 | 1,861 |
| Women | spread | observed | 249/374 | 66.6% | 248 | 240 | 1,589 |
| Women | spread | provider observed | 91/152 | 59.9% | 89 | 89 | 1,811 |
| Women | total | certified | 39/71 | 54.9% | 40 | 41 | 1,892 |
| Women | total | observed | 243/377 | 64.5% | 254 | 253 | 1,586 |
| Women | total | provider observed | 151/260 | 58.1% | 144 | 144 | 1,703 |

Every spread and total in this table finished below 70%. The six policies were registered after this season had already been exposed in earlier studies. Proven-best remains unestablished.

## Selection and validation

The original owner selected the spread and total with the highest smaller binary payout across eligible offers. Native observed selections have a verified exact-cutoff pair. The certified subset also establishes the full-menu maximum. Provider observations use the latest historical The Odds API Kalshi snapshot on or before cutoff and retain their own quote times.

The NFL neighboring-contract method holds out the selected economic threshold and uses the nearest authenticated lower and upper thresholds. Prior-tournament score mass determines the interpolation weight. The winner extension estimates the probability of a positive home margin from the spread menu. The priors contain 125 men’s and 114 women’s tournament scores. Each native candle ends at the cutoff, uses paired asks from one non-synthetic bar, and matches verified native rules. The owner supplied 1,225 original and 1,484 independently sealed duplicate menus. Another 319 men’s and 118 women’s menus lacked a matching retrievable book. Those rows remain in the graded comparisons through the registered fallback when a donor needs that book.

The NFL team-tail donor uses the latest eight eligible games per team, shrunk toward the latest 272 witnessed league games with five prior observations. Each division’s history freezes at its first scheduled cutoff each Pacific ISO week. Eligible games have two native score witnesses, official numerical agreement and at least 48 hours since tip. Pure donor, equal donor–market blend, and saved deployed vote followed by that blend give three policies for each source. The two controls are the matched Kalshi favorite and the saved deployed vote with matched market fallback.

California’s 86–61 win at LMU adds eight missing target/cohort entries. The historical provider catalog and bulk response contained no corresponding event at or before cutoff. The signed market ledgers supplied no exact native target.

## Files and reproducibility

- [Men’s scorecards](ncaam-scorecards.csv), [decisions](ncaam-decisions.csv.gz), [missing fixtures](ncaam-missing.csv.gz) and [training clocks](ncaam-training-clocks.csv).
- [Women’s scorecards](ncaaw-scorecards.csv), [decisions](ncaaw-decisions.csv.gz), [missing fixtures](ncaaw-missing.csv.gz) and [training clocks](ncaaw-training-clocks.csv).
- [All ties and highest observed policies](best-observed.csv), [registration](registration.json), [frozen saved-opinion choice](archive-policy.json), [receipt recovery rule](evidence-recovery.json) and [source counts](receipt.json).

The decision columns encode six policies in registration order. In picks, 1 represents the named positive side and 0 the named negative side. In routes, D represents an available donor decision, A the original archived vote, and F the matched market fallback, including an exact tie. Each graded row records original issues, latest training-input and quote clocks, proof digest, numerical donor probabilities and input gaps. The scorecards report direct, saved-vote and fallback counts, correct counts, and paired wins and losses against each control.

Run python verify.py in this directory to reconstruct all 96 scorecards from the decision files. [Scoring](score.py), [input preparation](prepare_inputs.py) and [receipt recovery](recover_menus.py) reproduce the study from the owner inputs. The menu extractor uses the earlier [provider cache parser](../2026-12-07-alternate-lines/receiver.py) and the signed owner’s native terms checker.
