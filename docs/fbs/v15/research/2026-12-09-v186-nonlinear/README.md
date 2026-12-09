# V186: 18 nonlinear receiving challengers and the reviewed one-day spread upgrade

The new reviewed T−1 day spread policy scores **329/616 (53.409%)**, versus **323/616** for the prior selected rule and **298/616 (48.377%)** for Kalshi on the identical games, native contracts and source snapshots. It gains 145 and loses 139 decisions against the prior rule, a net 6; against Kalshi it wins 130 disagreements and loses 99, a net 31. Its Brier score is 0.249477774795 versus 0.250974364346 for normalized native asks. It requires 103 additional correct decisions in this cohort to reach 70%.

The selected ID is `v186_nonlinear/hgb7/native/r0.5`, displayed as **Earlier-week native-price gradient boosting · 50% residual correction**. This is the best observed policy in the expanded registered comparison. Selection used the retrospectively reviewed 2026 outcomes, so it is selection-exposed; independently graded prospective decisions are 0. It is not a proven out-of-sample superiority claim. No other serving market/horizon leader changes.

## What was actually new

The preregistration was written at2026-12-09T23:19:59.721594Z, before this study's new fits or grades. SHA-256:`c49ad3c8e3d7326a607affe8d02172f50df4ae677fd1d902aabce494b93aec44`. Existing 2026 results were already known; preregistration does not erase that exposure. The current transfer register was checked through row 243, blob`642e6d96bc2ac65e836efbe316aa878d90519c82`; row 243 was the existing V185 FBS receiver, with no newly registered external donor method beyond 240–242. This is an additional locally tested FBS nonlinear extension, not a claim that another fresh cross-sport result was discovered.

The fixed grid has 18 settings: three nonlinear regressors × three feature packs × two residual strengths(1 and 0.5). ExtraTrees uses 64 trees, either depth 3/minimum leaf 16 or depth 5/minimum leaf 24, all features, no bootstrap, squared-error loss, seed 18601. Histogram gradient boosting uses 40 iterations, learning rate 0.05, at most 7 leaves, minimum leaf 24, L2 penalty 10,255 bins, no early stopping, squared-error loss, seed 18601. There are no hyperparameter elections inside held weeks.

For each horizon/market separately, each fit uses only its own authenticated selected contracts that settled strictly before the cutoff week's Monday 00:00 Pacific. The game cutoff and its earlier cutoff-week must also precede that freeze. A fit requires 64 prior eligible rows; otherwise that held game uses the current native probability. The target is native YES outcome minus normalized native YES probability. The predicted residual is multiplied by the registered strength and added to current native probability, clipped to[0.001,0.999], rounded to 12 decimals, with YES selected only above 0.5.

This produced 1,188 new small weekly calibrators across 180 frozen weekly states. A separate refit with all held and future labels inverted was performed at every state: all 1,188 exported calibrators were identical. Independent sklearn and portable NumPy tree traversal had maximum prediction difference 0.0. Original football base models were not refit. The replay uses 8,805 already signed input rows, yields 167,295 decisions,342 scorecards across 18 reporting panels, and 324 matched feature ablations. No new provider requests were needed for this study.

## Features and ablations

The seven native features are normalized YES probability, its log odds, native overround, signed handicap or total line(winner 0), quote age, snapshot age, and YES-side orientation. The football pack adds the three original dated FBS family probabilities, their differences from native probability, minimum, maximum, disagreement, vote share, and availability flags. The movement pack additionally uses an earlier authenticated price on the identical native contract, signed movement, elapsed time and an availability flag. All 24 values precede the evaluation cutoff. No season-selected policy ballot is a predictor. The selected spread model uses only the native seven; it does not depend on a football score family or supply a team-score head.

The ablation table compares removal of football and movement inputs on the same rows, contracts, outcomes and clocks. Features from original saved football families are reused, not represented as newly refit football models. The complete losses remain published, including weaker near-T−15 and certified-exact challengers. None improves the existing late leader.

## Top five and the forward model

Each early panel now carries 288 registered policies, up from 270. All 162 new early candidate ballots are bound to the replayed probabilities. The 135 season/week top-five panels are recomputed after removing identical signed decision sequences, retaining existing representatives for tied duplicate ballots.27 panels change. Season changes are limited to the T−1 day spread ranking and one added 509/672 candidate in the T−5 days winner top five; the T−5 days winner leader stays 510/672.

| T−1 day spread rule | Correct / graded |
|---|---:|
| Native gradient boosting,50% residual |329/616|
| Native + football + movement gradient boosting,50% residual |328/616|
| Native + football + movement gradient boosting,100% residual |327/616|
| Native + football gradient boosting,100% residual |326/616|
| Prior football score advantage of3 points |323/616|

The actual prospective scorer is exported with the same model definition. Its current head is frozen at Monday2026-12-07T08:00:00Z, with 328 earlier authenticated contracts and latest training settlement2026-12-06T05:18:29.139080Z. Selection was frozen at2026-12-09T23:32:33.293081Z. Every one of 616 historical native feature vectors is rederived from signed contract sources and rechecked against the held policy. An independent refit of the final 328-row head reproduces the portable head exactly on all 616 rows. A fixed synthetic future fixture verifies the T−1 day forward dispatch; it is a qualification case and is never published as a real market pick. The live implementation supplies a spread probability and side. Existing football point estimates remain explicitly labeled reference estimates.

The unchanged V185 receiver is replayed against its own frozen 270-rule registry. The first 270 rows in the active 288 registry are checked byte-for-byte against that baseline. Original V185 source and result hashes remain intact. This avoids silently rewriting the earlier negative result when adding the new challenger.

## Reviewable evidence

[All 342 scorecards](scorecards.csv), [matched 324 ablations](ablations.csv), [180 weekly freezes](weekly-freezes.csv), [every missing fixture by reporting panel](missing-fixtures.csv), [merged early top fives](top-five.csv), [rank merge receipt](merge-receipt.json), [registration](registration.json), [feature source bindings](feature-evidence.json), [sealed replay manifest](verification.json), [integrated verification](integration-verification.json), [forward routing qualification](dispatch-verification.json).

The executable contains the sealed input rows, all exported weekly trees, final forward tree, numerical conventions, and deterministic verifier. The main pipeline does not require sklearn to replay or serve this policy; its portable implementation uses NumPy. No future game, market or settlement waiting is part of this receiving work.
