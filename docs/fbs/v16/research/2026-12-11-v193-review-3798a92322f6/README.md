# FBS V193 · V16 reviewed results

[Open the interactive FBS board](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site/)

The current release evaluates 1024 registered contenders on all 901 final fixtures, retaining all 35 cutoff, market and population views. Missing native contracts remain visible. The owner main has not been launched.

The joint inventory retains 976 prior contenders and tests 48 preregistered joint forecast policies across 12 fit configurations. These counts are candidate policies, not counts of freshly fitted estimators.

## Matched current-season results

Each row compares the model with Kalshi on identical native target rows. Winner pairs made from two opposing YES contracts are a separate population. Current-season leaders are selection-exposed retrospective results; independent forward outcomes are zero.

| Population | Cutoff | Market | Model correct | Kalshi correct | Missing / 901 |
|---|---|---|---:|---:|---:|
| opposing_yes | Strictly before T−15 | winner | 581/762 | 578/762 | 139 |
| opposing_yes | Exact native T−15 | winner | —/0 | 0/0 | 901 |
| opposing_yes | T−1 day | winner | 582/760 | 570/760 | 141 |
| opposing_yes | At or before T−1 hour | winner | 581/761 | 576/761 | 140 |
| opposing_yes | At or before T−30 minutes | winner | 580/761 | 577/761 | 140 |
| opposing_yes | At or before T−45 minutes | winner | 581/761 | 576/761 | 140 |
| opposing_yes | T−5 days | winner | 529/695 | 524/695 | 206 |
| opposing_yes | At or before T−5 minutes | winner | 581/762 | 577/762 | 139 |
| primary | Strictly before T−15 | spread | 524/901 | 507/901 | 0 |
| primary | Strictly before T−15 | total | 485/901 | 454/901 | 0 |
| primary | Strictly before T−15 | winner | 649/841 | 646/841 | 60 |
| primary | Exact native T−15 | spread | 497/895 | 458/895 | 6 |
| primary | Exact native T−15 | total | 484/890 | 443/890 | 11 |
| primary | Exact native T−15 | winner | 621/814 | 618/814 | 87 |
| primary | Preferred T−15 | spread | 498/901 | 461/901 | 0 |
| primary | Preferred T−15 | total | 489/901 | 447/901 | 0 |
| primary | Preferred T−15 | winner | 655/850 | 652/850 | 51 |
| primary | T−1 day | spread | 507/901 | 483/901 | 0 |
| primary | T−1 day | total | 494/901 | 467/901 | 0 |
| primary | T−1 day | winner | 645/838 | 637/838 | 63 |
| primary | At or before T−1 hour | spread | 525/901 | 515/901 | 0 |
| primary | At or before T−1 hour | total | 499/901 | 470/901 | 0 |
| primary | At or before T−1 hour | winner | 650/841 | 644/841 | 60 |
| primary | At or before T−30 minutes | spread | 516/901 | 504/901 | 0 |
| primary | At or before T−30 minutes | total | 487/901 | 459/901 | 0 |
| primary | At or before T−30 minutes | winner | 649/841 | 646/841 | 60 |
| primary | At or before T−45 minutes | spread | 517/901 | 499/901 | 0 |
| primary | At or before T−45 minutes | total | 485/901 | 459/901 | 0 |
| primary | At or before T−45 minutes | winner | 650/841 | 644/841 | 60 |
| primary | T−5 days | spread | 322/565 | 295/565 | 336 |
| primary | T−5 days | total | 363/665 | 320/665 | 236 |
| primary | T−5 days | winner | —/0 | 0/0 | 901 |
| primary | At or before T−5 minutes | spread | 497/901 | 461/901 | 0 |
| primary | At or before T−5 minutes | total | 480/901 | 448/901 | 0 |
| primary | At or before T−5 minutes | winner | 657/852 | 654/852 | 49 |

## Interpretation and coverage

The board keeps each selected model’s own historical and current pick. An early current prediction remains a preview until that cutoff is reached and an explicit verification receipt is present. The week/date filter changes the displayed evaluation subset while preserving the frozen full-season model ranking.

Nominal Wilson intervals in the scorecard describe binomial sampling uncertainty only. They do not adjust for model selection, repeated games across cutoffs, or dependence between games. The full matched denominator, direct/fallback split, and original clock provenance remain available.

The new quote search is finite. It does not prove archive exhaustion, and unavailable five-day, exact-time or winner NO quotes are never filled with later quotes or a different population. Repaired source schedule episodes are explicitly preserved in the target evidence.

## Files

- [Matched scorecards](matched-scorecards.csv)
- [Five own models per cutoff and market](top-five-models.csv)
- [Every announced fixture](fixture-census.csv)
- [Every fixture and cutoff](fixture-cutoffs.csv.gz)
- [Unresolved source cells](missing-ledger.csv.gz)
- [Coverage accounting](coverage.json)
- [Qualified executable and actual sixteen-gate receipts](qualified-release.json)

## Separate unpriced winner forecasts

Each of the retained five selected outright models has its own historical and upcoming forecasts. These forecasts never count as native Kalshi coverage. Point forecasts retain unavailable confidence; future rows remain previews.

- [Unpriced winner scorecards](unpriced-winner-scorecards.csv)
- [All five own outright forecasts](unpriced-winner-picks.csv.gz)

## New policies on the same current targets

0 of the primary panels have a new-policy correct-pick leader above the best retained policy. 4 panels include a new policy among the five selected distinct ballots. These are selection-exposed historical comparisons; independent forward outcomes remain zero. The comparison reads all 1,024 saved policy ballots on the current target seal, including any admitted coverage extension, and recomputes these counts.

- [All 35 new-policy comparisons](new-policy-comparison.json)
- [Every selected model’s own historical ballot](selected-model-replays.json.gz)
- [Current predictions and original issue receipts](current-model-issues.csv.gz)
- [All reviewed model scorecards](all-reviewed-models.csv.gz)
- [Scorecards by week](weekly-scorecards.csv)
- [Each week’s five selected models](weekly-top-five-models.csv)

## Five-day source recovery

The original 56 schedule gaps were investigated. Three historical schedule episodes were recovered, and this qualified release incorporates 2 additional primary target cells from the separately sealed extension. Source targets were selected with outcomes excluded. The subsequent 53-game pass authenticated 164 historical catalog bodies and 94 event-odds responses. None established additional eligible five-day pairs; all 94 event responses were EVENT_NOT_FOUND. Six games still need an authenticated provider event identity. These finite results do not prove archive exhaustion.

- [Per-game source coverage, exact queried cutoffs, and remaining cursors](coverage-search.json)
