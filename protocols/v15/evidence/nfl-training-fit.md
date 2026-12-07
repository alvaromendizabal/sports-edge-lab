# NFL no-floor replay and same-season training fit

One bounded decision-tree model per market was registered on December 6, Pacific, before calculating the four results below. The same recipe was used for both tests, with no parameter search. The population is the best observed, two-sided native Kalshi contract at scheduled kickoff minus 900 seconds for each of the 191 completed NFL games through the 4:50 p.m. Pacific snapshot. Every game contributes one decision for each market. The entire-menu best was proven on 177 spreads and 174 totals. These results apply to the best-observed target.

| Market | Evaluation | Correct / graded | Wrong | Accuracy | 95% Wilson | Direct / fallback | Model-only / control-only correct | Additional correct for 70% |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| spread | Training fit | 127/191 | 64 | 66.49% | 59.5–72.8% | 180/11 | 56/28 | 7 |
| spread | Earlier-week replay | 92/191 | 99 | 48.17% | 41.2–55.2% | 148/43 | 30/37 | 42 |
| total | Training fit | 139/191 | 52 | 72.77% | 66.1–78.6% | 180/11 | 66/28 | 0 |
| total | Earlier-week replay | 102/191 | 89 | 53.40% | 46.3–60.3% | 148/43 | 38/37 | 32 |

The training-fit model learned from the settlements of the same games it was scored on. The earlier-week replay refitted on previous weeks with settlements already published before the first current-week cutoff. Each model used only the saved, clock-qualified side probability, the two native purchase asks and the selected strike as inputs. Each fitting pass learned its own continuous-feature transformation. The shorter-payout side supplied missing-input and early-season fallback decisions. Team and game identifiers, final scores and settlement outcomes were excluded from predictors.

On these identical 191 games, the shorter-payout control got 99 spreads and 101 totals correct. The existing registered policies got 103 spreads and 102 totals correct. Both studies are retrospective. The underlying saved models and the research question were already exposed to 2026 results. The week-ordered replay tests the added model under an earlier-label restriction. Independent forward performance still requires freezing the full policy before its future games. Wilson intervals are descriptive and assume independent game outcomes. They do not adjust for training reuse or selection.

Registration SHA-256 `5af45c5d53418f2219707141be64431883364f7dde7a87884dbb090608589fce`. Frozen source SHA-256 `43dc70145e511396c369cfe5d49d9ea151318e9fa2f337d94accf37264af46f2`. [Existing NFL source rows](https://github.com/alvaromendizabal/sports-edge-lab/blob/83b95fa146d1728a43567a5197c2a218d73b95e5/tracks/nfl/current/research/t15-no-floor-20261206/all-fixtures.csv).
