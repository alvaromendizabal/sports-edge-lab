# NFL 2026 · Forecast cutoffs and owner execution

[Latest issued picks](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/) · [Compare model rankings and features](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/cutoffs.html) · [All 18 weeks](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/weeks.html) · [Fixtures and coverage](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/season.html) · [Run log](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/progress.html)

## Launch in the owner SageMaker Space

```bash
bash /home/sagemaker-user/launch-nfl-owner-caffe014a207.sh
```

The launcher verifies the full SHA-256 before starting Python. The native acceptance ran the bounded qualification twice. The next main research run is owner-launched.

- Executable `NFL_V15_FULL_OWNER_caffe014a207.pyz`
- SHA-256 `caffe014a207f07ef17d515867876a14d54092ef9227e1d36ea7c5703b895e8d`
- Signed recovery checkpoint `20261208T215116Z-8f4372bd28`
- [Guarded launcher](launch-nfl-owner-caffe014a207.sh) · [Release manifest](release-manifest.json) · [Cold and warm qualification](qualification.json) · [Independent score and contract recount](independent-decision-audit.json)

[Read the complete scientific comparison and six executable validation modules](https://github.com/alvaromendizabal/sports-edge-lab/tree/f9a5b9582458074c0f0854a2eb7bd60535bcf231/tracks/nfl/current/research/v15-owner-20261208-multi-horizon/validation).

The downloadable owner contains its Python source, signed ranking inputs, source observations and native continuation code. To reproduce the released scorecards locally using Python 3.11+ and NumPy, place the launcher and executable together in the same directory, then run

```bash
bash launch-nfl-owner-caffe014a207.sh --cutoff-replay --output reproduced
```

## Validation on the 2026 season

Each cell gives the highest observed correct/graded result and the fixed shorter-payout Kalshi control on the same fixtures and terms. The cutoff views rank distinct decision vectors. Ties and direct-versus-fallback counts are available per candidate. Earlier milestones use the most recent eligible observed quote on or before the target. The exact 15-minute view requires independent quote evidence at the target. Full-menu certification adds proof of market-wide native line selection.

| Cutoff | Native winner | Spread | Total | Winner on two team YES offers |
|---|---|---|---|---|
| T-5d at or before | No graded contracts | 97/181 (53.59%) vs 81/181 | 102/181 (56.35%) vs 95/181 | 123/181 (67.96%) vs 120/181 |
| T-1d at or before | No graded contracts | 104/183 (56.83%) vs 97/183 | 118/183 (64.48%) vs 89/183 | 126/181 (69.61%) vs 121/181 |
| T-1h at or before | 1/1 (100.00%) vs 1/1 | 105/183 (57.38%) vs 98/183 | 121/183 (66.12%) vs 105/183 | 129/181 (71.27%) vs 120/181 |
| T-15m at or before | 139/192 (72.40%) vs 130/192 | 116/193 (60.10%) vs 100/193 | 122/193 (63.21%) vs 101/193 | Separate study covers earlier milestones |
| T-15m exact | 138/191 (72.25%) vs 129/191 | 115/192 (59.90%) vs 99/192 | 122/192 (63.54%) vs 101/192 | Separate study covers earlier milestones |

On the exact-target subset with full native menu certification, the promoted models score 138/191 winners, 108/178 spreads and 110/175 totals. Kalshi scores 129/191, 91/178 and 89/175. Ranking the entire candidate set solely on that certified population yields a different totals policy, with 111/175. The complete release includes its top five, individual picks, and the runnable certified-cohort comparison.

The in-season review chooses models retrospectively. The separately published weekly selector fits or chooses configurations using outcomes settled before its weekly lock. The promoted selections have zero independent post-promotion completed games at release. The future board records every actual issue time. A pick issued after its milestone while the game is still upcoming appears as a later issue.

One native spread and one native total maximize the smaller of the two offered gross payouts across all eligible observed strikes and alternates, without a minimum or maximum payout filter. The fixed control takes the shorter payout on that same ticker. Two separate team YES offers form a distinct straight-up comparison. Tied games have no winning team and do not enter the binary winner denominator.

[Compare identical games and tickers across cutoffs](cutoffs-matched-horizons.csv) · [Quote age at each cutoff](cutoffs-quote-distances.csv) · [Research registration](https://github.com/alvaromendizabal/sports-edge-lab/pull/951) · [Two-team YES registration](https://github.com/alvaromendizabal/sports-edge-lab/pull/953)

The frozen comparison used the shared transfer register through item 230. The later FBS item 231 was tested separately on 18 matched orientation scorecards and returned to the shared register as item 232. [Cross-sport scorecards and weekly elections](https://github.com/alvaromendizabal/sports-edge-lab/tree/8503b49e2634c6a97b541d49cb5288156c3552d8/tracks/nfl/current/research/v15-owner-20261208-multi-horizon/validation/transfer).

## Reproduce the certified-only comparison

The complete ZIP includes the source and inputs for a separate full-menu-only reranking. From the extracted ZIP run

```bash
python3 source/cutoffs/certified_cohort.py --ranking validation/inputs/ranking-input.json.gz --ledger validation/inputs/ledger.csv --output reproduced-certified
```

## How to read the picks and progress

The projected score estimates each team's points. The winner, spread and total cards name market-specific reviewed policies. At exact T−15 the promoted selections are the team-residual winner, confidence-gated Huber/Ridge spread, and inverted Extra Trees total. The previous ordinary totals leader was the 2025-calibrated score model. In the earlier Week 1 cell “6 / 6 / 11”, the 11 was its reviewed correct total, the first 6 was the week-frozen policy, and the middle 6 was Kalshi, all over the same 16 games.

The archived 2025 history queue registered 786 fixture-market records. The latest checkpoint had reviewed all 786, of which 152 had usable historical records and 634 lacked the required evidence. Of those, 628 had no recoverable grade in this archive and six had a documented unresolved gap. The 2026 season denominators are independent of that display. The owner now reports assessed / registered at each stage, available records and source gaps, alongside separate live provider work and remaining counts.

A first overlapping qualification encountered the owner lock while the preceding package was finishing its checks. The lock preserved that invocation. The final executable then completed cold and warm qualification sequentially, seven stages and 52 substages each. The return archives and guarded package were read back and hashed. The qualified owner resumes cached work, updates due milestones and exits at the end of its bounded invocation.
