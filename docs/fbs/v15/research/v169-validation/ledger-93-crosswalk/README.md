# Five incoming ledger entries and their FBS receiving tests

The ledger had 93 entries at 3e18bac0c460e8576b058e7bc9f619b4ef1af841. Five late entries describe three distinct procedures. Twenty-one matched 2026 scorecards cover 15,993 held decisions. No models were refitted. These results remain retrospective and selection-exposed. There are zero independently issued grades and zero model promotions.

| Frozen ledger entry | Source-to-FBS relationship | Receiving test |
|---|---|---|
| NFL_V15_FBS_V166_SEPARATE_TEAM_TOTALS_R1 | The original FBS V166 test used both teams’ last eight totals and strengths 2, 5 and 10. NFL froze the earlier current-season tape weekly and required a previously published final. | Each strength was replayed on both signed native FBS total panels. At the original FBS per-game cutoff, certified scores for 2, 5 and 10 were 279, 287 and 281 of 606 against 300. |
| NCAA_V15_ARCHIVE_FAMILY_VOTE_20261207_R1_NCAAM | The FBS V165 predecessor counted each available family’s majority sign. Its fallback used the frozen football policy. | Each available raw family contributes its fraction of YES votes, with equal weight across families. Ties or absent calls use Kalshi on that contract. |
| NCAA_V15_ARCHIVE_FAMILY_VOTE_20261207_R1_NCAAW | Same rule, applied to an independent women’s archive in the donor sport. | Same FBS replay and tapes as the men's row. |
| NCAA_V15_COMPONENT_AGREEMENT_GATE_20261207_R1_NCAAM | The older FBS two-point gate used one score-law median on spreads and totals. The newer FBS representative gate compared Brier and accuracy representatives. | Replay both distinct decisions with FBS coefficients. Compare mean calibrated local laws with the five-pseudo-game earlier score rule, and gate on distance of the saved equal-weighted score point to the market, including zero margin on winners. |
| NCAA_V15_COMPONENT_AGREEMENT_GATE_20261207_R1_NCAAW | Same two donor formulas, calibrated on the women’s own components. | Same FBS rules and denominator. Basketball coefficients and team predictions are league-specific. |

## Matched 2026 validation

Each scorecard uses identical target hashes, cutoff, signed side, paired native asks and final settlement for both contestants. All reported calls use archived FBS predictions or earlier-published game scores. Ties or ineligible calls use the side with the higher verified native ask, with NO on tied asks. The matched winner panel has 780 contracts in the established 901-game cohort. Certified spread and total apply the owner's exact market-wide proof. The observed spread and total panels include the best evidenced native pair at the cutoff where market-wide optimality can remain unresolved. These panels overlap.

| Market and panel | Receiving rule | Model correct / graded | Kalshi identical contracts | Direct | Fallback |
|---|---|---:|---:|---:|---:|
| Spread certified | Fractional archive-family vote | 333/658 | 331/658 | 92 | 566 |
| Spread certified | Calibrated mixture and score-shrinkage agreement | 338/658 | 331/658 | 362 | 296 |
| Spread certified | Two-point distance from the saved weighted score | 324/658 | 331/658 | 459 | 199 |
| Spread observed | Fractional archive-family vote | 465/897 | 458/897 | 121 | 776 |
| Spread observed | Calibrated mixture and score-shrinkage agreement | 455/897 | 458/897 | 505 | 392 |
| Spread observed | Two-point distance from the saved weighted score | 450/897 | 458/897 | 634 | 263 |
| Total certified | Fractional archive-family vote | 306/606 | 300/606 | 86 | 520 |
| Total certified | Calibrated mixture and score-shrinkage agreement | 285/606 | 300/606 | 403 | 203 |
| Total certified | Two-point distance from the saved weighted score | 289/606 | 300/606 | 355 | 251 |
| Total certified | NFL weekly total with ten pseudo-games | 287/606 | 300/606 | 476 | 130 |
| Total certified | NFL weekly total with two pseudo-games | 275/606 | 300/606 | 476 | 130 |
| Total certified | NFL weekly total with five pseudo-games | 281/606 | 300/606 | 476 | 130 |
| Total observed | Fractional archive-family vote | 451/892 | 444/892 | 121 | 771 |
| Total observed | Calibrated mixture and score-shrinkage agreement | 420/892 | 444/892 | 610 | 282 |
| Total observed | Two-point distance from the saved weighted score | 430/892 | 444/892 | 540 | 352 |
| Total observed | NFL weekly total with ten pseudo-games | 432/892 | 444/892 | 684 | 208 |
| Total observed | NFL weekly total with two pseudo-games | 413/892 | 444/892 | 684 | 208 |
| Total observed | NFL weekly total with five pseudo-games | 423/892 | 444/892 | 684 | 208 |
| Winner established | Fractional archive-family vote | 587/780 | 591/780 | 115 | 665 |
| Winner established | Calibrated mixture and score-shrinkage agreement | 577/780 | 591/780 | 462 | 318 |
| Winner established | Two-point distance from the saved weighted score | 575/780 | 591/780 | 680 | 100 |


## Forecast provenance

The archived FBS ballots use the raw checkpoint-qualified decision flags and exact contract bindings in the authenticated V164–V167 panels. The NCAA archive admits prior hash commitments. The FBS archive certifies historical availability and labels these aggregate decisions retrospective. The FBS receipt cannot establish a separately committed live binary decision for each raw archive file. The cleanly prospective count stays zero.

The score-mixture implementation reuses the three saved FBS ridge/tree points and their local residual laws. A tie at calibrated probability 0.5 chooses the home team on winners and YES on spreads and totals. The agreement reference gives each club’s offense and defense five pseudo-games at the earlier league mean, and uses the archived nonneutral venue when recorded. Exact point equality on native spreads or totals maps to NO for that reference. Score history is limited to the last weekly edition available before the held week began. Every source score also agrees with the FBS owner’s final and has a verified native settlement plus a 48-hour kickoff maturity guard. The NFL rule needs 24 league games and one prior game per team. Its last-eight observations are ranked by maturity then game ID, with the older season excluded. The original NCAA team weights and the NCAA men's and women's historical row sets stay specific to their respective sports.

[Pre-score registration](registration.json) · [Scorecards and source vintages](results.json) · [Per-contract decisions and outcomes](decisions.csv.gz) · [Receiving replay](replay.py) · [Immutable score source acquisition](score_sources.py) · [Independent row and hash checker](verify.py) · [File hashes](SHA256SUMS)

The standalone replay takes the verified V168 return ZIP, V167/V168/V158 executables and the score-vintage witness file from score_sources.py. The replay_helpers.py dependency contains the previously published native target binding checks. The input and decision digests are in results.json. For a fresh source reproduction, use the pinned date/commit list in results.json. The bounded study adds no price requests or scheduled work.
