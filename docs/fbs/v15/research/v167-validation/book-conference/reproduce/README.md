# Reproduce the FBS bookmaker and conference study

The study evaluated three saved football score models on identical native contracts. Its 57 combinations test whether earlier games with similar football projections, DraftKings handicaps and conference matchups supply more representative score errors. Across the five winner, spread and total populations, the independent implementation verified 570 annual scorecards and 328,263 decisions, including 312,303 direct calls and 15,960 fixed fallbacks. [Registration](../registration.json) · [Independent verification](../independent-verification.json)

## Recount the public 2026 results

Run this Python 3 snippet from the `docs/fbs/v15/research/v167-validation/book-conference` directory in a checkout of the repository. It reads the public per-game CSV, checks for duplicate signed targets, and independently counts the calls selected on 2025 and their matched Kalshi control.

```python
import csv
import gzip
from collections import Counter, defaultdict

counts = defaultdict(Counter)
seen = set()
with gzip.open("held-2026-decisions.csv.gz", "rt", newline="") as source:
    for row in csv.DictReader(source):
        target = row["sha256"]
        assert target not in seen
        seen.add(target)
        group = counts[row["kind"], row["proof"]]
        correct = row["prior_side"] == row["native_result"]
        assert int(row["prior_correct"]) == int(correct)
        group["graded"] += 1
        group["correct"] += correct
        group["direct"] += int(row["prior_direct"])
        if row["control"] in ("YES", "NO"):
            group["matched"] += 1
            group["matched_model"] += correct
            group["kalshi"] += row["control"] == row["native_result"]

for key, group in sorted(counts.items()):
    print(key, dict(group))
```

| 2026 population | Correct / graded | Matched model / Kalshi | Matched games | Direct calls |
|---|---:|---:|---:|---:|
| Winner | 693/901 | 579 / 591 | 780 | 866 |
| Certified spread | 333/658 | 333 / 331 | 658 | 626 |
| Certified total | 288/606 | 288 / 300 | 606 | 577 |
| Observed spread | 450/897 | 450 / 458 | 897 | 863 |
| Observed total | 428/892 | 428 / 444 | 892 | 857 |

The 2026-selected half-bookmaker-margin winner scored 704/901, with 590 correct against Kalshi's 591 on the original 780 matched games. On the expanded 816-game winner control it scored 621 against 620. The 2025-selected recipe and the 2026-selected maximum answer different selection questions. [Full annual scores](../all-annual-scorecards.csv) · [Later prospective Navy–Army issue](../prospective-issue.json)

## Rebuild the forecasts on the owner Space

Use the original V166 return with manifest SHA-256 `dba15a616efa664e0430037c36164d0df27f6d5116af80f4ad680785a44b166a` and the immutable V158 football source executable. Verify the SHA-256 of each compressed member before decoding its records.

| Input | Owner member | SHA-256 |
|---|---|---|
| Pregame football score forecasts, model identities and completed historical scores | V158 `evidence/v148_sport_residuals.json.gz` | `e7b4906873df58feceee4150cc9741b92ed56554b1873e237f7893953962ca4f` |
| Cross-model identities and fixture mapping | V158 `evidence/football_blend.json.gz` | `517298b515ac1ff612ff2caf817ccbf267aed307c97479b7df0872fcfacbb520` |
| DraftKings home handicap and source clock | V158 `evidence/paired_margin_panel.json.gz` | `edc26e5671295a35eb66f9ee46989c2ef8bbc53014cb2cb24c37d3c04e43c89e` |
| Verified native targets | V166 `targets.jsonl` | `c917b598c5cddeeda6af8a028c6d906ed1eaa3a9cfadc9165fefd38523f16f66` |
| Native settlements | V166 `settlements.jsonl` | `a70b0b063c367798ed796ff16e5124baa13eeaebd42b249bc19743a4336f631d` |
| Common fixed forecast | V166 `VALIDATION_PICKS.csv.gz` | `4131a66e8d02f1d11cd5d8d4b6ed81862c61e30d6ea05c652a64e1a2b75e0362` |

Use the exact preseason membership editions below. The SHA-256 identifies the archived compressed source bytes, so a newly serialized download may have a different byte digest. Each revision URL identifies the original table and its effective publication date.

| Season | Published UTC | FBS programs | Immutable revision | Archived member SHA-256 |
|---|---|---:|---|---|
| 2022 | 2022-07-13 | 131 | [1097983173](https://en.wikipedia.org/w/index.php?oldid=1097983173) | `ddc49a1c8e91e19bc2f9ff417d4c513649b0269ebdff6311ba35cc8965b50827` |
| 2023 | 2023-04-11 | 133 | [1149245194](https://en.wikipedia.org/w/index.php?oldid=1149245194) | `b66be1573ae55b883b19037bd2e409e443a2b37dee5d7a44ffe556e914269ce4` |
| 2024 | 2024-07-25 | 134 | [1236489155](https://en.wikipedia.org/w/index.php?oldid=1236489155) | `1c084c07583075d402a15f3bcaa9e3eae2eebd5bb9983dd6fe9d665860999c60` |
| 2025 | 2025-07-19 | 136 | [1301374733](https://en.wikipedia.org/w/index.php?oldid=1301374733) | `984837b38552604848e0867fc46870ab40ce2a90d4a64307e7cd4112e61edfcb` |
| 2026 | 2026-07-14 | 138 | [1364099737](https://en.wikipedia.org/w/index.php?oldid=1364099737) | `27148b9210cc21749a0d9cce482336b224fb2e9a47c0d2108296c21aa6d0558a` |

1. Bind each current game by season, fixture ID, home and away team, native ticker, cutoff and target hash. Join the forecast using its fitted-model identity. A completed game's reference target is its sealed native contract at scheduled kickoff minus 900 seconds. The sportsbook line enters the feature vector.
2. For a held year, draw score residuals from the preceding two seasons. Require the archived model fit to predate its forecast, the bookmaker and football information to be available by cutoff, and the earlier kickoff plus seven days to precede the first held-season cutoff. Keep the football and bookmaker clocks separate. Verify each fold's earlier game IDs, scales and latest eligibility time against the [fold commitments](../validation-summary.json).
3. On the earlier rows only, scale each numeric distance by its interquartile range, floored at one point. Apply the registered conference-type comparison and sort equal distances by historical game ID. Test 64 and 192 neighbors, the global residual pool, the two bookmaker-margin blends, and paired removals. Preserve the paired residuals when reconstructing each team's rounded, nonnegative score. Evaluate the resulting distribution on the signed native predicate. Choose native NO at exactly 50%. An unavailable required predictor uses the common fixed side on that same verified contract.
4. Seal predictions before joining the native settlement. Require matching target, game and ticker, with a settlement later than cutoff. Compare Kalshi only where both native asks support a control; use the higher ask and choose NO on an equal pair. For the prior-season selection, admit only 2025 outcomes settled before the first held 2026 week. The official two-season canonical selection additionally requires 2024 native grades.
5. Check the complete six-fold replay against registration SHA-256 `72a58bc827cd0837fc3b3df491d70f21f5771b03f26cfdeef414e30b3ff0b462`, ordered contract SHA-256 `ca621e4ec931a2399dd70100dfbe9d4f9ce2835bb26e846a6ff3d75b5a982113`, and private decision archive SHA-256 `03186a4b564d2ae65985801e62273482363b3abd7c6e90c197e50520acb2bc43`. The public CSV supports the game-by-game recount above; the owner archives supply the earlier score and bookmaker inputs for rebuilding the forecast.

Adding the two sportsbook features to the primary recipe gained 28 winners and eight certified spreads, and lost ten certified totals. Adding conference matchup type cost three winners, 14 certified spreads and ten certified totals. Each removal keeps the estimator, eligibility, neighborhood size and target population fixed. [Paired ablations](../paired-ablations.csv) · [Conference subgroups](../conference-subgroups.csv)
