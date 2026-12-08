# Rechecking the NCAA forecast archive and a new tournament-score blend

[Updated 3,975-final census, 128 reproduced transfer comparisons and 16 blended policy results](updated-census/README.md).

The men's and women's registered evaluations reproduced all 128 published scorecards from 72,240 decisions. I checked each method against the same game, contract, cutoff and settlement as its peers, verified the recorded earlier input clock for each direct decision, and reconciled the eight target populations per division against the separate native and subscription ledgers. The archive's 13,122 scorecards also reconciled on graded counts, direct plus fallback counts and both paired disagreement counts. The eight-price populations overlap. A game contributes once to each applicable scorecard.

## What changed in the archive

In **5,718 men's and 3,590 women's model scorecards**, a candidate with zero matched direct calls was credited with a positive shared direct sample. The earlier export counted that candidate's fallback calls on the games where the other candidates supplied genuine direct calls. The corrected exports require both the shared fixture and a direct decision by the candidate. The three affected fields are the common-direct count, model correct and control correct on that count. The published full-population accuracy and matched leaderboard retain their previously reported values.

| Signed 2026–27 inventory | Men | Women |
|---|---:|---:|
| Signed forecast files examined | 2,497 | 990 |
| Files supplying a direct grade | 1,027 | 73 |
| Additional paired team-score recipes | 18 | 1 |
| Archive scorecards checked | 9,286 | 3,836 |
| Prior receiving scorecards reproduced | 64 | 64 |

The men's archive produced direct decisions for linear, spline/GAM, random forest, Extra Trees, histogram boosting, XGBoost, LightGBM, CatBoost, PyTorch, TensorFlow and calibrated models. The women's 73 files with direct grades comprised 40 calibration files, 12 linear, nine Extra Trees, nine histogram boosting and three random forest. The women's saved XGBoost, LightGBM, CatBoost, PyTorch and spline/GAM candidates had zero timely rows. File counts describe retained evidence. Training-fold selection, add/drop feature arms, ablations, blends, ensembles and policies were screened where the archive retained the inputs. The second historical comparison season still lacks an eligible 2024–25 spread or total market across the audited cohorts.

[Family-by-family counts and input hashes](audit.json) · [Corrected men's scorecards](ncaam-archive-scorecards-corrected.csv.gz) · [Corrected women's scorecards](ncaaw-archive-scorecards-corrected.csv.gz) · [Original signed forecast studies](../2026-12-07-evening/results.md)

## New receiving result

One FBS rule averages an earlier tournament-score probability and the market probability on the same contract. I registered one NCAA adaptation, retained the earlier NCAA four-game paired score distribution and tested both divisions independently. Its comparison kept every game with a resolvable control in each division and evidence class. The scorecards give every provider and exact-time panel, uncertainty, Brier support and paired disagreements. Across 9,030 decisions there were 113 direct blend decisions. The others followed the same shorter-payout control. This retrospective test examined 2026–27 after earlier results had been published. Independent new side issues and base refits both totaled zero.

| Division and market | Native evidence | Blend correct / graded | Kalshi correct / same games | Direct blend calls |
|---|---|---:|---:|---:|
| Men, winner | Verified winner | 586/818 | 586/818 | 8 |
| Men, spread | Certified | 100/198 | 100/198 | 3 |
| Men, spread | Best observed exact T−15 | 670/1,189 | 671/1,189 | 8 |
| Men, total | Certified | 101/189 | 99/189 | 3 |
| Men, total | Best observed exact T−15 | 682/1,206 | 680/1,206 | 8 |
| Women, winner | Verified winner | 156/196 | 156/196 | 10 |
| Women, spread | Certified | 54/102 | 55/102 | 5 |
| Women, spread | Best observed exact T−15 | 247/374 | 248/374 | 11 |
| Women, total | Certified | 40/71 | 40/71 | 1 |
| Women, total | Best observed exact T−15 | 257/377 | 254/377 | 9 |

Men's certified totals gained two calls and women's best-observed totals gained three against Kalshi. The spread rule failed to improve either division's certified score. The existing leaders still lead on each matched line population. A positive current-season result on a few corrected calls supplies insufficient support for promotion. Both blend estimates on independently verified native winners exactly matched the control's number correct. Each provider result retains the actual earlier quote observation time in its decision row.

[Registration committed before grading](registration.json) · [Men's 8 matched scorecards](ncaam-blend-scorecards.csv) · [Women's 8 matched scorecards](ncaaw-blend-scorecards.csv) · [Men's decisions](ncaam-blend-decisions.csv.gz) · [Women's decisions](ncaaw-blend-decisions.csv.gz) · [Eight new shared-register entries reviewed in both divisions](intake.csv) · [Recount and replay code](validate.py)

## Reproduction

The evaluator runs with Python 3.9 or later. Pass three paths, in order, for the downloaded public inputs, the verified owner executable's extracted seeds directory, and the export directory. Input hashes appear in the receipt. The scorecard and decision CSVs come from the [previous receiver return](../2026-12-07-late/README.md). The archive inventories come from the [earlier signed comparison](../2026-12-07-evening/results.md). The two per-division fixture and provider ledgers come from the [current owner return](../../current/README.md). For a division key L, use the names L-rows.csv.gz for validation-rows.csv.gz, L-scorecards.csv, L-archive.csv.gz for archive_model_scorecards.csv.gz, L-inventory.csv.gz for archive_candidate_inventory.csv.gz, L-native.csv.gz for exact-regrade/fixtures.csv.gz and L-provider.csv for provider-targets.csv. The executable supplies seeds/L/validation_assets.json for same-contract winner price receipts. The published decision exports contain derived model values and quote clocks. The original licensed response bodies stay in owner storage.
