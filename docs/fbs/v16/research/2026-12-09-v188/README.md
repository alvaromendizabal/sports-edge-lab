# FBS V188: coverage and matched validation proof

## Official season and new evidence

**The official census contains 949 fixtures: 901 finals, 41 named upcoming fixtures and seven CFP slots with participants still pending.** FBS–FCS fixtures, conference finals, bowls and CFP games remain in scope. Conditional provider listings attach to their existing CFP slots and do not increase this census. [1]

New historical acquisition used **3,500 authenticated HTTP responses from The Odds API with `bookmakers=kalshi`**, including alternate spreads and totals. The run processed 3,509 request receipts, reused nine cached responses, used 70,710 provider credits and recorded zero request errors or rate limits. Ten concurrent workers completed the fixed acquisition in 172 seconds. Native API reads recovered settlement metadata only. The fixed budget included 314 earlier-response recovery steps; this is a finite recovery result, not a claim that the entire provider archive has been exhausted. [1]

Compared with the preserved cache edition, the final target edition contains **4,937 changed target identities, 576 changed contract identities, 2,193 changed payout pairs and 3,118 closer observations**. These categories overlap. Existing recovery evidence remains preserved. Contract selection was sealed before grading or model predictions. Eligible spread and total native pairs are ranked by their lower gross payout across both sides, without a floor or cap. [1, 3]

## Eight cutoffs: model versus Kalshi on identical contracts

Every cell reports **model correct/graded versus Kalshi correct/graded** on the same games and selected native contract. The final column gives missing winner/spread/total counts out of 901 finals. These are validation-only, best-observed current-season results after retrospective selection; independent forward proof that a candidate is best has not been established. [2]

| Cutoff | Winner | Spread | Total | Missing W / S / T |
|---|---:|---:|---:|---:|
| T−5 days | No eligible native pair | 301/549 vs 286/549 | 352/647 vs 313/647 | 901 / 352 / 254 |
| T−1 day | 590/776 vs 581/776 | 463/830 vs 443/830 | 458/830 vs 432/830 | 125 / 71 / 71 |
| At/before T−1 hour | 648/840 vs 643/840 | 524/898 vs 514/898 | 491/898 vs 468/898 | 61 / 3 / 3 |
| At/before T−45 minutes | 648/840 vs 643/840 | 516/898 vs 498/898 | 489/898 vs 457/898 | 61 / 3 / 3 |
| At/before T−30 minutes | 649/841 vs 646/841 | 515/899 vs 503/899 | 487/899 vs 458/899 | 60 / 2 / 2 |
| Strictly before T−15 minutes | 649/841 vs 646/841 | 524/900 vs 506/900 | 485/900 vs 453/900 | 60 / 1 / 1 |
| Verified exact T−15 minutes | 623/816 vs 620/816 | 498/897 vs 458/897 | 484/892 vs 444/892 | 85 / 4 / 9 |
| At/before T−5 minutes | 657/852 vs 654/852 | 497/901 vs 461/901 | 475/901 vs 448/901 | 49 / 0 / 0 |

The available native winner cohorts exceed the 70% target. **No reviewed spread or total cutoff leader reaches 70%.** The highest spread rate in these eight views is 524/898 (58.35%) at or before T−1 hour; the highest total rate is 458/830 (55.18%) at T−1 day. Different cutoff cohorts and contracts must not be treated as one common denominator. [2]

### Preferred T−15 summary

This separate summary uses a verified exact-T−15 target when available, otherwise the closest eligible earlier target. It does not add exact and strictly-earlier denominators together. [1, 2]

| Market | Reviewed model | Matched Kalshi | Exact / earlier targets | Missing finals |
|---|---:|---:|---:|---:|
| Winner | 657/852 (77.11%) | 654/852 (76.76%) | 816 / 36 | 49 |
| Spread | 498/901 (55.27%) | 460/901 (51.05%) | 897 / 4 | 0 |
| Total | 487/901 (54.05%) | 447/901 (49.61%) | 892 / 9 | 0 |

### Separate opposing-YES winner contracts

These are a separate native contract construction, with their own matched comparison. They are not merged into the single-binary winner scorecard above. At T−5 days they provide the available winner comparison. [2]

| Cutoff | Model correct/graded | Kalshi correct/graded | Missing of 901 |
|---|---:|---:|---:|
| T−5 days | 510/672 | 508/672 | 229 |
| T−1 day | 571/749 | 561/749 | 152 |
| At/before T−1 hour | 579/759 | 574/759 | 142 |
| At/before T−45 minutes | 579/759 | 574/759 | 142 |
| At/before T−30 minutes | 578/759 | 575/759 | 142 |
| Strictly before T−15 minutes | 580/761 | 577/761 | 140 |
| Verified exact T−15 minutes | No verified exact pair | — | 901 |
| At/before T−5 minutes | 580/761 | 576/761 | 140 |

## Clock, menu and settlement proof

The census is evaluated in 31,535 fixture/market/view cells: 21,624 across the eight primary views, 2,703 in the preferred-T−15 summary and 7,208 separate opposing-YES winner cells. **27,317 cells have paired quotes and verified native grading; 4,218 are explicitly missing.** Repeated views do not create additional games. Native grading has zero missing settlements and zero disagreements between the native contract predicate and the official score. [1, 3]

Missing cells comprise 1,072 where the fixture was not established by that historical deadline, 999 lacking verified exact native state, 946 lacking the single-binary construction while an opposing-YES pair exists, and 1,201 where an eligible source pair was not recovered. Every missing fixture/market/view is retained in the gap ledger. [1]

Observed-before-cutoff, exact-time state, full native-menu proof and positive-size proof are separate facts. Exact T−15 has 816 winner, 897 spread and 892 total targets; complete-menu certification covers 816, 658 and 606 respectively. At/before T−5 minutes has **zero verified exact-at-T−5 observations**: an earlier exact-T−15 source can support this later view with its actual age, but does not become an exact-T−5 quote. Unsupported menu or size proof remains visible. [2, 3]

## Provider reconciliation

All **49 current provider events are accounted for**: 41 named official fixtures plus eight conditional CFP scenarios attached to four existing quarterfinal slots. All eight authenticated scenario source bodies returned empty bookmaker books, so their 24 winner/spread/total entries retain explicit no-offer states with no invented quote, issue time, contract or pick. Their observation times are evidence-retrieval times, not quote times. The other three pending CFP slots remain in the official census. [1]

The historical catalog contains 907 provider event IDs. All six IDs beyond the completed-game mapping are resolved: empty alternate listings with inconsistent start times for Cal Poly–San José State, Mercyhurst–New Mexico, Houston–Texas Tech and Northern Illinois–San José State; and the already-retained future Navy–Army and Delaware–Miami (OH) fixtures. No start time was reassigned to force a match. Of 936 occurrences with native terms absent from the completed mapping, 882 were observed after T−5 and 54 belong to future Navy–Army. **Zero eligible completed-game offers remain unmatched on this basis.** [1]

Independent conditional-market integration checks passed 16 source-backed acceptance and mutation cases, including valid pending-slot acceptance and rejection of wrong slots, changed matchups or clocks, fabricated quotes/picks, missing scenario sources and changes to the official census. [4]

## Evidence bindings

These digests bind this aggregate proof to the underlying evidence without disclosing model recipes or private storage locations.

| Reference | Evidence | SHA-256 |
|---|---|---|
| [1] | Aggregate coverage and event reconciliation | `a23254bcccefecf0d63407fc36051668efb5fe4a9cb1c841da27578fe9c236c1` |
| [2] | Matched validation coverage and scorecards | `4244368078287ca492856699b2bdd4470c7530376fa6b60bac005963a171c78a` |
| [3] | Sealed final target manifest | `c1f61894871fb9372cb29043814d06438d19a08244141b578ef11b1fa6139392` |
| [3] | Authenticated historical source archive | `1d61ca41ef3947cb90e7c57c6e3d622b831056b0c90707bb2ce05a5cee3dcf19` |
| [3] | Complete native settlement evidence | `57fc07430429d448c492f9f8c16b84281177c6020ea48605ddc7da57cb08dcca` |
| [4] | Independent conditional integration review | `dca66ba1f07dfd56d784afca24fd350a1222d2e83a010fe26c4a2ad94f59a5db` |

## Registered research and serving review

The review evaluates 340 registered prior recipes plus 12 preregistered calibration settings across 33 nonempty matched panels (352 candidates per panel). The finite new batch contains 327,804 setting-by-target predictions, with 0 positive, 0 tied and 33 negative panel comparisons against the strongest prior registered candidate. Negative outcomes are retained rather than discarded. All same-game predictions are held out of their own fitting; current-season selection remains exposed.

All-policy portability passed 33,588 sampled calls across 33 panels, with a maximum probability difference of 2.13e-08. The independent top-five historical replay covers 495 cases with maximum difference 0. Each supported policy retains its own serving identity and clock-bound issue. Incomplete candidates and 2 nonconverged fits remain explicitly visible.

## Fresh board and qualified prepared release

[Open the shareable dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site). The subscribed Kalshi capture was checked at **2026-12-10T05:01:06.926234+00:00** and the reviewed issue was created at **2026-12-10T05:02:33.804091+00:00**. Individual picks retain their actual quote and issue times. The board provides all eight cutoffs, each official week, switchable top-five policies, separate early-pick ranks and explicit unavailable contracts. For completed games, the five frozen complete leaders per matched panel have separate rounded derived calls under opaque public aliases. These are labeled retrospective replays with blank original issue times. The unrestricted candidate forecast grid and active recipes remain private. Final desktop interaction passed. The final narrow-viewport browser check remains unverified because the temporary browser test tab became unavailable.

The board is bound to Git commit `64c8f46add20a0d7ae93facc22b9855f8f45d016` and public data SHA-256 `1e763c279a0bfe81935cae3cf91c266ee347960dbccc823679e46adddb92fff1`. The prepared V188 executable passed **15 native launcher gates** and was uploaded privately. Its owner main has not been launched. The latest verified completed production owner remains **V187**, run `056e21fec9934e1a9810996e2f8ebaf8`, completed at 2026-12-10T03:10:42.016856+00:00. Qualification preserved its production markers.

Executable SHA-256: `372918a29c5a419ed3ac3ea9eccd6f2876c5b311b5b6e2704eaa5014712df69c`. [Release qualification metadata](qualified-release.json) · [Matched coverage](coverage.csv) · [Every missing target](missing-targets.csv.gz) · [Official fixtures](fixtures.csv.gz) · [Receiving-method results](receiving-results.csv).
