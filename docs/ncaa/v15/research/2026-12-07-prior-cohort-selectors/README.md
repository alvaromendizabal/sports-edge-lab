# Can the earlier season choose a curve that beats Kalshi in 2026–27?

The men’s adaptive spread curve won 51/96 regular-season comparisons in the 2025–26 sample against 43/96 for Kalshi. Selected using those games alone, it tied Kalshi at 17/34 in the later tournament. On the 2026–27 certified spreads it called 102/198 correctly against 100/198. On the broader best-observed spread cohort it called 669/1,189 against 671/1,189. Its improvement depended on the cohort.

For women, the earlier regular-season sample contained zero matched spread or total contracts. The frozen fallback selected Kalshi. Using the earlier tournament alone selected the fixed curve on spreads and the half-adaptive blend on totals. Those choices scored 50/102 against 55/102 on certified spreads and 36/71 against 40/71 on certified totals. This is evidence against adopting either earlier tournament winner on the current NCAA season.

| Frozen test | Eligible decisions | Scorecards | Choice was made on |
|---|---:|---:|---|
| 2025–26 tournament | 234 | 6 | Earlier regular-season games in the same division and market |
| 2026–27 season | 27,162 | 48 | 2025–26 regular season, tournament, or an equal average of the two |

The competition included the shorter-payout Kalshi control and four previously registered fixed, adaptive and half-market curve policies. Each policy kept the same game, native contract, selected line and settlement. A selector’s own original issue time is blank because the replay occurred after the games. The component quote clocks, earlier point issues and market evidence classes accompany the decisions. The 2024–25 samples supplied zero eligible priced contracts. A two-season champion remains unproven. These tests are retrospective, and the component policies’ current-season results had already been published before this registration. The newest signed returns added 19 observed contracts after registration. Their exact provider menus supplied 18 usable curve predictions. Both historical-selection inputs stayed frozen.

[Registered selection rules](registration.json) · [All choices and exact scores](prior-selection.csv) · [48 current-season cards](current-scorecards.csv) · [Every current decision](current-decisions.csv.gz) · [Six earlier tournament cards](tournament-forward-check.csv) · [Tournament decisions](tournament-forward-decisions.csv.gz)

[Current common targets and 22,762 missing fixture, market and evidence rows](../../current/paired-validation-dec07/README.md) · [Historical inputs, cutoffs and missing games](../2026-12-07-historical-curves/README.md) · [Frozen component decisions](../2026-12-07-alternate-lines/README.md)

Run `python verify.py` in this directory to reconcile each scorecard against the per-game records. To reproduce the choices and decisions from their source studies, run `python replay.py --historical ../2026-12-07-historical-curves --current ../2026-12-07-2230-repricing --pairs ../../current/paired-validation-dec07 --out .` within this immutable edition. [Independent check](verify.py) · [Replay](replay.py)
