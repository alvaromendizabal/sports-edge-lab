# Expanded NBA native market research

All 336 completed 2026–27 fixtures were repriced on the selected native contract exactly 15 minutes before scheduled tip. The expanded menu contained 65,668 listed contract records and 16,259 usable exact-cutoff pairs. Among the 336 fixtures, 258 had a proven market-wide spread and 126 had a proven market-wide total. Every fixture had an observed spread, an observed total and a matched winner contract.

Contract selection maximized the smaller of the two gross payouts with no floor or cap. “Proven best” means every unresolved competing strike was eliminated. “Best observed” restricts selection to the available two-sided prices. Five observed total tickers changed when the additional listings and quotes were recovered.

| Exact target | Saved base | Matched Kalshi | Highest tested | Direct / fallback | Model only / Kalshi only |
|---|---:|---:|---:|---:|---:|
| Winner | 220/336 | 223/336 | 230/336 | 110 / 226 | 17 / 10 |
| Spread · proven best | 145/258 | 147/258 | 153/258 | 258 / 0 | 60 / 54 |
| Spread · best observed | 180/336 | 182/336 | 195/336 | 336 / 0 | 82 / 69 |
| Total · proven best | 70/126 | 72/126 | 74/126 | 126 / 0 | 30 / 28 |
| Total · best observed | 180/336 | 192/336 | 200/336 | 110 / 226 | 28 / 20 |

The winning choices in this table were ranked after their 2026–27 results were known. The proven spread leader was the FBS team-eight half-market rule. The observed spread leader was the NFL eight-game half-market rule. The winner and observed total B101 leaders used the recorded-pregame input lane and supplied 110 direct calls with 226 market fallbacks each. The proven total B101 leader used the chronological archive. No current-season scientific maximum was promoted.

The observed spread result needs 41 additional correct calls to reach 70%. The observed total needs 36. The proven populations need 28 and 15 additional correct calls, respectively.

[Completed games](completed-fixtures.csv) · [Exact targets and missing inputs](target-ledger.csv.gz) · [Native menu coverage](season-market-coverage.csv.gz) · [Strike-by-strike archive](exact-cutoff-strikes.csv.gz) · [Signed scientific regrade](scientific-verification.json)

## Canonical prior-season ranking

The owner’s canonical ranking uses equal annual accuracy from 2024–25 and 2025–26. It breaks accuracy ties by lower equally weighted Brier score for probability-complete models, then by stable policy ID. The sensitivity tables apply 40/60, 30/70, 20/80 and 10/90 to the same saved forecasts. The 50/50 winner rank selects the shorter-payout market control on 68 earlier matched games and 1,060 later matched games, with weighted accuracy 64.58% and weighted Brier 0.21782.

Canonical spread and total rankings are provisional. The earlier 2024–25 archive has zero matched native line contracts. The later 2025–26 archive has 179 proven and 1,071 observed spreads, plus 198 proven and 1,066 observed totals. These historical denominators are separate from the expanded 2026–27 census.

[Canonical five-weight rankings and probability scores](canonical-prior-season-ranking.csv)

## Supplemental choices frozen on earlier NBA seasons

A separately registered retrospective selector compared 14,408 stable source-table and policy identities across 18 source tables. It selected by accuracy on earlier fully matched native cohorts, gave the fixed shorter-payout control priority on ties, and used a stable policy name for other ties. These are retrospective results from an experiment registered after study-level current-season results were known.

| Held population | Training seasons | Correct | Matched Kalshi | Direct / fallback |
|---|---|---:|---:|---:|
| Winner | 2025–26 | 224/336 | 223/336 | 336 / 0 |
| Winner | 2024–25 and 2025–26, equal weights | 223/336 | 223/336 | 336 / 0 |
| Spread · best observed | 2025–26 | 159/336 | 182/336 | 319 / 17 |
| Spread · proven best | 2025–26 | 146/258 | 147/258 | 258 / 0 |
| Total · best observed | 2025–26 | 192/336 | 192/336 | 0 / 336 |
| Total · proven best | 2025–26 | 64/126 | 72/126 | 126 / 0 |

The 2024–25 archive supplied an eligible winner population. It had no eligible native spread or total population. The two-earlier-season line-market comparisons are therefore recorded as unavailable. Independent integer ranking in SQLite reproduced every frozen choice, all seven supported held scorecards and all eight missing training or held comparisons.

[All nominees, ties and populations](full-historical-choices.csv) · [Held scorecards](full-historical-validation.csv) · [SQL verification](full-historical-source-parity.json) · [Previous registered procedures, including all B101 scorecards](earlier-registered-scorecards.zip)

## Cross-project receiving studies

| Receiving procedure | NBA evaluation | Evidence |
|---|---|---|
| FBS earlier team scores and pools | Six earlier-score and pooling procedures plus the fixed opposite-edge comparison. The half-market team score had 153/258 on proven spreads and 193/336 on observed spreads. | [Scorecards](fbs-points-validation.csv) · [Donor-code regrade](fbs-points-source-parity.json) |
| FBS signed-margin grid | All 1,485 source spread rules. The 2025–26-only choices had 145/258 proven and 172/336 observed in 2026–27. The highest exposed rules had 149/258 and 186/336. | [All settings](fbs-grid-validation.csv.gz) · [Frozen choices](fbs-grid-historical-choices.csv) · [Game ballots and signed margin inputs](fbs-grid-ballots.json.gz) |
| NFL earlier-week mixtures | 56 physically archived NBA CDF representations, four mixture weights and five thresholds. The original first-four-week market warmup and inverse-total diagnostic are identified per market. The best eligible weekly winner had 229/336. | [Weekly results](nfl-week-grid-validation.csv) · [Fixed settings](nfl-week-grid-settings.csv.gz) · [Selection clocks](nfl-week-grid-weeks.csv) |
| FBS archive ensembles | All six original pooling rules used the explicitly mapped NBA ridge, opponents and source families. Their current exposed best total was 73/126 on proven contracts and 179/336 on observed contracts. | [All rules](fbs-archive-pool-validation.csv) · [Weekly nominees](fbs-archive-pool-weeks.csv) · [Donor-code regrade](fbs-archive-pool-source-parity.json) |
| FBS disagreement routing | A separately registered post-freeze supplement used ten NBA source families, two historical clocks, two disagreement rules and one-family-at-a-time removals. All 221,496 held decisions were graded. Current exposed spreads reached 147/258 proven and 189/336 observed. The 2025–26-selected settings had 147/258 and 183/336. | [506 scorecards including benchmarks](v166-routing-validation.csv) · [Historical choices](v166-routing-historical.csv) · [Ballots](v166-routing-ballots.json.gz) |

The originally signed football nominees and training periods stay tied to their donor sport. Each NBA receiver records its own source models, quote timestamps, eligible populations and fallback rules. The bounded regrade made no original prospective issue and fitted no new underlying score model. The existing registered earlier-week challenger also evaluated its prescribed weekly fits.

[FBS and NFL grid independent comparison](fbs-nfl-grid-parity.json) · [Independent individual-vote recheck](independent-scalar-verification.json) · [Post-freeze intake through record 79](post-freeze-donor-intake.json) · [Scientific artifact hashes](publication-receipt.json)


## Shared donor record

The qualified release pins 73 reviewed records, starting from the original 63-record intake. This separate receiving publication reviewed the 79-record GitHub snapshot. It contains 53 locally tested methods, two previously tested NBA parent procedures, 13 source audits, two repricing operations, four donor-specific designs, one implementation reference, one partially covered method and three records with missing source inputs.

The three input gaps concern dated lineup changes with fitted NBA effects, football EPA with a validated NBA possession mapping, and the matched historical DraftKings and preseason FBS conference inputs for the football residual experiment. The partially tested earlier-settled panel has a graded fixed opposite-edge rule. Six additional learned arms require locally fitted coefficients. The owner re-reads the shared ledger on future runs and writes the disposition of each incoming entry.

[Catalog comparison and remaining inputs](registry-reconciliation.json) · [Five post-freeze records](post-freeze-donor-intake.json)
