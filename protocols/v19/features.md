# Building new inputs and explaining each model

Follow the [four-venue model and market-error protocol](venue-models.md). Train DraftKings and FanDuel on their own lines. Compare separate DraftKings and FanDuel fits on both exchanges at every cutoff. Keep the original native-history recipes as controls. Follow the [training comparison](venue-models.md#compare-the-two-sportsbooks). Select Polymarket US models, policies, delegates and cutoffs on **Kalshi 2025 only**. Freeze and test on **Polymarket US 2026 only**. Use each other venue’s own quotes for selection and testing. Keep historical, validation and verified forward boards separate.

**[Kalshi coverage first](kalshi.md).** Follow [target construction](target-construction.md) for every season, venue and game. Freeze winner, spread and total prices and gaps at all nine cutoffs before fitting. Refresh before selection. Keep each approved shift at its actual pregame time and repeat the comparison without shifts. Never select on test data.

Combine sport features with [the actual line and both quoted payouts](line-inputs.md) in every new candidate. Reprice every supported target at its decision time. Test movement, freshness, interactions and earlier out-of-fold market errors on matched questions. Report training gaps separately.

[Season rules](seasons.md) · Train on 2020–21 through 2024–25. Validate on 2025–26 only. Freeze before testing on 2026–27. Football uses the starting year. No refit on validation or test.

[Injury impact](injuries.md) · [Algorithm requirements](algorithms.md) · [Stories](stories.md)

## Production lost and recovered

Apply the [injury study](injuries.md) at each information cutoff. Compare the baseline, simple availability, replacement quality, role experience, redistributed workload, returns, continuity, opponent fit and their interactions on the same questions. Carry uncertainty and missingness forward. Report the accuracy change in percentage points separately for spreads and totals. A description of an injury in a story is insufficient to establish pregame availability.

Every project has two jobs. Develop measurements that could change a pick, then test which models can use them. A million fits on the same columns still describe one feature library. A short model with two useful signals may beat the full library. Judge both on the same games.

[Research plan](frontier.md) · [Selection rules](models.md) · [Price clocks](markets.md) · [Dashboard](dashboard.md) · [Acceptance](acceptance.md)

## What to deliver each round

1. Complete the [storage and feature refresh](storage.md) and read the [five-project exchange](exchange.md). Inspect a failure pattern on earlier out-of-fold decisions, a coverage problem or a plausible new mechanism. Give the question, competing explanation, source and a test that could rule the idea out. Record prior exposure, including findings already seen in the current season.
2. Before examining new outcomes, freeze a finite [trial](contracts/trial-template.csv). Name the feature parents, source rights, definition, direction, expected scope, population, release clocks, comparator, matched tuning budget, test family, negative control and stopping rule. Use a private versioned specification. Keep public records at the level of questions and broad groups.
3. **Build and evaluate a genuinely new input and an interaction each research round** wherever evidence permits. Try another supported family when a source fails. Examples include a new matchup contrast, a new uncertainty estimate or a new combination of two measurements computed at prediction time. More seeds, masks, estimator variants, relabeling, quote refreshes and filing an idea do not count as new inputs. If work is blocked, state exactly what failed, what was tried instead and what evidence would allow the test. Report a search-only round honestly.
4. Record separate counts for ideas, new definitions, constructed and time-verified columns, refreshed values, interactions, selection masks, model fits, policies, blends, eligible votes and issued calls. Reuse duplicates by fingerprint. Give attempted and possible scope per group, untried work and coverage by season, venue, market and cutoff. Mark each group as proposed, blocked, built, tested, rejected or retained. Separately document whether it actually reached an active model and this game.
5. Return gains, losses, nulls, missed games and falsifiers to the exchange. Transfer a mechanism and its limits. Rebuild with the receiving sport’s own observations, clocks, definitions and validation. Keep the original locks and election history.

## Information available at the decision

At each of the nine cutoffs, resolve the fixture revision and earlier of the relevant decision, quote eligibility and lock clocks. For each value retain event time, first defensible availability, revision, source, collection evidence, age, missing reason, transformation version, fit horizon and parent identifiers. All components must be available. Rebuild at every historical origin. Later recovery of an archived release belongs in reconstruction. Never backdate a first observation or convert a replay to a signed pick.

- **Availability.** Use timestamped injury reports, confirmed absences, probable participation, projected workload and replacement quality. Separate uncertain, missing, confirmed and late news. Use earlier snaps, routes, attempts, minutes and role changes. Realized participation is an outcome. Retain roster, team, starter and coach effective dates.
- **Markets.** Test matched opening-to-current movement, quote age, alternate-line shape, available depth, price disagreement and implied totals using eligible observations from the four approved venues. Align the contract and strike before comparing. Use no-vig probabilities only for complete compatible sets. Keep movement in points separate from movement in payout. Compare against the fixed market control. Remove movement, freshness and market-error groups in turn while retaining sport features, line and both prices. Never import a later close. Treat bet or handle splits as unavailable without lawful timestamped coverage and scope. Use the evaluated line and both offered payouts as predictors in every new model. Audit grading-only use separately.
- **Ratings.** Freeze opponent-adjusted team, offense, defense, unit and coach ratings using only prior eligible results. Test power rankings, strength of schedule and uncertainty alongside simpler priors. A dated ESPN SP+ release is an FBS candidate only where authorized and verifiably archived. Otherwise report the gap. Distinguish any internally constructed rating by its own name. No current page, revised table or end-of-season rankings in earlier folds.
- **Learning from mistakes.** Generate a chronological prediction ledger with model lineage, side, strike, uncertainty, decision time and result publication. At each origin use only errors from predictions made without that game in training and settled before this decision. Test persistent bias, calibration drift, missed price moves and disagreement by matchup type against a simple historical mean and a version without error feedback. Require support, shrink sparse groups and test delayed labels. Keep contemporaneous games isolated. Preserve the current-season evaluation firewall, with any separately permitted rolling experiment identified as exploratory.

## Who did each team play?

Build two prior-opponent lists as of the decision. Scope by season, team, game order, neutral site, rest and opponent tier. Preserve repeat meetings and the dates of roster or coaching changes. Use ratings available before each historic contest for expected performance. A second comparison can use opponent ratings known at the current decision to judge similarity to today's opponent. Keep those vintages separate.

| Question | Candidate measurement | Essential check |
|---|---|---|
| Whom did they beat? | Quality of wins, losses and close games against strong teams, venue-adjusted margins and efficiency above prior expectation | Include losses and schedule difficulty. Compare to ordinary records and points. |
| What happened against common opponents? | Compare each side’s performance relative to expectation against the same opponents on offense and defense, by venue and time | Report distinct overlaps, repeat counts, days apart and uncertainty. Remove one opponent at a time. |
| What is different about their schedules? | Compare opponents unique to each side by strength, style, pace, availability and difficulty compared with the next opponent | Keep separate support counts for shared and nonshared schedules. Compare to an opponent-agnostic baseline. |
| Have they faced this style? | Contrast how a team performed against prior opponents similar to the current opponent with how its rival fared against comparable teams | Fit profiles and similarity scales inside earlier training folds. Test swapped opponents and irrelevant style matches. |

For no common opponent or no close analogue, record missing support and use the registered prior. Zero games is different from a zero performance difference. Cap repeated-opponent influence using a rule fixed before evaluation. Report team-swapped results. Competitive advantages should reverse sign while expected combined scoring should remain consistent after holding venue effects fixed.

## Earlier games and price changes

At each pregame cutoff test line and payout changes, reversals, quote age and cross-book disagreement using only observations already available. Isolate past in-game paths from pregame inputs. For a completed earlier training game, measure movement after score changes, pressure or weather shifts when both event and market clocks are known. Build lagged team and opponent summaries only after that game settled. Use only earlier training-fold predictions for error features. Exclude the current game’s live path, later forecasts, revised injuries and final conditions. Keep any live-game study on its own clock and ledger.

For football test wind direction and gusts with passing depth, precipitation with ball security, and temperature with pace. Respect roof status and forecast issue times. Compare each addition against the same baseline, one group removed at a time. Report matched changes in correct spreads and totals, coverage and uncertainty by cutoff. Retain failed trials.

## Football research

Use the down, distance, drive, field position, score state and game clock known in prior games. Compare per-play, per-drive and opponent-adjusted versions. Declare denominators, treatment of sacks, accepted and declined penalties, overtime, kneels, garbage time and small samples. Use consistent play definitions across seasons.

| Group | Measurements to investigate | Example matchup test |
|---|---|---|
| Passing and protection | Intended and completed air yards, depth of target, completion above expectation, yards after catch, pressure, time to throw, sack rate per dropback and protection continuity | Deep passing against coverage and pressure, adjusted for quarterback and line availability |
| Run game and disruption | Rush success and explosiveness, yards before contact, short-yardage conversion, tackles for loss and defensive disruption | Blocking losses against front strength on early downs |
| Drives and scoring | Expected points added, success rate, points per drive, pace, field position, red-zone finishing, fourth downs, explosives and special teams | Expected possessions against offensive and defensive efficiency for totals |
| Mistakes and coaching | Turnovers, interception risk, fumbles versus recoveries, penalties by type and yardage, play calling, aggressiveness and coordinator changes | Turnover pressure versus ball security, discipline under an unfamiliar scheme |
| Weather and venue | Pregame forecast vintages for wind and gusts, temperature, precipitation, field surface, elevation, roof status, travel and rest | Wind against deep passing or kicking with outdoor exposure. Compare to enclosed venues and delay the forecast vintage. |

For NFL, separate confirmed inactives and practice news, line continuity and rest after short weeks. Preserve weekly locks, flex versions and Circa. For FBS, test roster turnover, transfers, coaching transitions, uneven competition, FBS–FCS overlap, rivalry travel and bowl availability. Model sparse or uncertain depth charts with an explicit reserve. Use only pregame weather forecasts and known roof decisions.

## Basketball research

Build sport-specific possession and rotation features. Compare per-possession efficiency to pace and count possessions consistently across overtime and competition rules. Prioritize indoor travel and recovery over outdoor weather. A documented disruption can be tested through travel or schedule availability.

| Group | Measurements to investigate | Example matchup test |
|---|---|---|
| Efficiency and shot quality | Adjusted offensive and defensive efficiency, effective field-goal rate, rim and three-point frequency, shot quality, free-throw rate, turnover rate and offensive rebounding | Shot mix against rim protection and perimeter defense |
| Possessions and style | Pace, live-ball turnovers, transition chances, press, zone, half-court efficiency, second chances and foul pressure | Pressure defense against ball handling, expected pace against transition efficiency |
| Players and coaching | Expected minutes, lineup continuity, usage redistribution, bench depth, role replacement, switching, rotations and coach changes | Missing creator against defensive pressure or thin frontcourt against foul pressure |
| Schedule and travel | Days of rest, back-to-backs, games in recent days, travel distance, time zones, altitude, road trips, neutral courts and tournament compression | Short rest after travel against a rested opponent, conditional on rotation depth |

For NBA, test back-to-backs, load management, trades, lineup releases and altitude with time-zone changes. For Division I men and women, each owner fits its own early-season priors, transfers, schedule strength, tournament-site travel, conference quality and rotation availability. Use independent identities and coverage checks. Sparse observations in one competition do not authorize borrowing the other competition’s player values or fits.

## Test the small model too

Use chronological outer evaluation and earlier inner folds for preprocessing, imputation, feature selection, interaction design, hyperparameters, calibration, ensembling and policy decisions. Start with sport inputs, line and both payouts. Add a single signal, sparse pairs and small sets to this base and compare against broad combinations, previous models and control. Add and remove groups and specific interactions under matched opportunities. Compare each interaction to its component inputs added to the same base separately and together. Keep controls for delayed news, shuffled opponents, unavailable inputs and false associations. A successful impossible or late control triggers a leakage review.

Compare scikit-learn linear, bagged and boosted trees with XGBoost, LightGBM, CatBoost, PyTorch and TensorFlow under the existing [method catalog](contracts/methods.json). Retain the required eight-family election. Test simple means, performance-weighted blends and cross-family stacks built only on earlier out-of-fold predictions. Check disagreement, shared errors, family removal and incremental value against each member and the existing votes. A different seed is not a new family. Elected models may use just a few groups. Keep all holdout, [multiplicity](models.md) and [All-Pro Panel](caucus.md) rules.

## What this model uses

Show a plain-language summary beside each model's pick, including each selectable rank and historical version. One or two sentences should describe the most relevant broad input groups supported by the frozen model record. A second sentence may state an important omission or explain who made this call.

- Bind summaries to sport, stable model and version, market, direction, source, cutoff, evidence track and game-specific decision path. Verify the fitted input selection, effective snapshot and any upstream dependencies. A current catalog entry or a candidate list does not prove use. Avoid claims of causal importance or high confidence from turnout.
- Distinguish a fitted input from a strike used solely for pricing, a target defined relative to the market, a calibration adjustment and a fallback decision. Describe any imputed or unavailable group honestly. When a reserve decides, identify it and its own verified groups. When a market fallback decides, explain why the model could not call. If historical input evidence is missing, display “Input details unavailable for this version.”
- For blends and panel votes, summarize contributing approaches with verified eligible participation. Do not attribute a delegate’s feature to every voter. If support is incomplete, disclose it. A tied or empty vote must identify the actual fallback or pending state.
- Use approved broad labels only. Keep exact columns, transformations, lookback lengths, coefficients, private recipes, licensed observations, personal information and source credentials out of public files, hidden page data, download payloads and logs.
- Verify the displayed text follows model switches, selected games, cutoffs, markets, prior versions, direct calls, fallback and abstentions on mobile and desktop. Check GitHub, live and offline editions against the same sanitized public output.

Illustrative football copy for a verified direct call reads “This model compares recent passing efficiency with the defenses each team has faced. It also accounts for pregame wind forecasts.” An illustrative basketball reserve reads “The lineup report was unavailable. The backup model uses team pace and rest after travel.” These examples are fictional. Use them only to judge clarity.
