# Earlier-season test of four alternate-line policies

The adaptive curve called 51 of 96 matched men’s regular-season spreads correctly in 2025–26. Kalshi called 43 correctly on the same contracts. On the independent men’s tournament sample, both called 17 of 34 correctly. The result gives the 2026–27 spread study a second comparison cohort. The 2024–25 sample supplied zero executable pairs, so a two-season champion remains unproven.

The four policies used fixed or event-adaptive scales, alone or blended equally with the selected price. All four were registered before running this test. They reuse the same alternate-line receiver evaluated for 2026–27 and estimate the historical scales separately for each division from score recaps published before October 1 of the evaluated season. Those inputs covered 65 men’s and 54 women’s games for the 2025–26 replay. This is retrospective validation. Original prediction issue times are blank. [Registration](registration.json) · [Frozen receiver](../2026-12-07-alternate-lines/receiver.py)

## 2025–26 provider observations

Each cell shows adaptive-curve correct, Kalshi correct and the common denominator. The full table also gives direct calls, fallbacks, individual policy performance, disagreement counts, Wilson intervals and the shortfall to 70%. The regular-season sample covers December 7, January 7 and February 7 in each season. Each tournament contains all 67 fixtures.

| Division and cohort | Winner, model vs. Kalshi | Spread, model vs. Kalshi | Total, model vs. Kalshi |
|---|---:|---:|---:|
| Men, regular season | 79 vs. 78 / 111 | 51 vs. 43 / 96 | 56 vs. 58 / 104 |
| Men, tournament | 26 vs. 25 / 38 | 17 vs. 17 / 34 | 13 vs. 16 / 36 |
| Women, regular season | 16 vs. 16 / 19 | 0 vs. 0 / 0 | 0 vs. 0 / 0 |
| Women, tournament | 38 vs. 38 / 46 | 16 vs. 16 / 28 | 25 vs. 27 / 52 |

All 19 women’s regular-season winner decisions used the registered Kalshi fallback. Among the women’s tournament challengers, the fixed curve reached 19/28 on spreads against 16/28, and the half-adaptive blend reached 29/52 on totals against 27/52. These are comparisons across the four registered policies on the same evaluation games. [All 120 scorecards](scorecards.csv)

## Contract and clock checks

The archive contains 775 regular-season fixtures and 268 tournament fixtures across both divisions and both seasons. For each selected market, the replay read the authenticated historical The Odds API response with the Kalshi bookmaker filter, verified its SHA-256, and checked the returned provider clock against the official T−15 cutoff. Uncapped spread and total selection came from each cohort’s sealed maximin contract ledger. Every direct spread or total decision also required the held native ticker and signed threshold in the eligible snapshot and at least two other strikes with a common quote update. Equal probabilities and missing model inputs returned the Kalshi side. Ten 2025–26 tournament events, comprising 24 previously paired markets, had a provider tip that differed from the previously published official tip. The gap ledger preserves those market rows, both clocks and their source hashes.

The independent native audit spans two prior semifinal games, each with three held contracts. For Illinois–UConn, the adaptive method and Kalshi missed the winner and correctly called the certified spread and total. For South Carolina–UConn, the eligible sibling prices were missing and the Kalshi fallback missed all three. Each native cell therefore has one game per division. Provider rows remain a separate observed-price population. [Per-game decisions](decisions.csv.gz) · [Every missing market](missing-games.csv.gz) · [Archive hashes and counts](receipt.json)

Run `python verify_public.py` from this directory to check all published policy counts and clocks. The source replay accepts `--inputs` for the authenticated fixture, contract and quote archives, `--recaps` for the prior-score archive, `--receiver` for the linked frozen receiver and `--out` for the results directory. [Checks](verify_public.py) · [Historical replay](historical_replay.py)
