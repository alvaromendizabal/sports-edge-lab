# NFL owner executable and validation · December 8, 2026

[Weekly dashboard](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/) · [All 45 picks and their issue times](../../upcoming-game-cards/week-picks.csv) · [Validation and progress](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/validation-and-progress.html) · [Every historical game and contract](../v15-validation-20261208/all-historical-game-markets.csv.gz) · [Every coverage exception](../v15-validation-20261208/coverage-exceptions.csv)

## Launch on the owner machine

The complete private download supplied to the owner includes the archived score distributions, native engine and replay evidence. Extract the delivery ZIP and run `bash launch-owner.sh` in that directory. That script verifies the private executable against SHA-256 `3bf2fbc4daf2ca9ee2ea76322b47bb717b52e3abe9d96d71dd3e230cbc4c1a15` before launch.

The following Linux command downloads the public executable from an immutable GitHub commit. It can refresh the paid board on the configured owner machine, reuse supported installed distributions, retain earlier issued prices when a same-contract pair is unavailable, and run the public validation studies. The private edition supplies the full saved forecasts on a clean machine.

```bash
(
  set -eu
  pkg=NFL_V15_Standalone_Owner.pyz
  curl -fLsS --retry 2 -o "$pkg" https://raw.githubusercontent.com/alvaromendizabal/sports-edge-lab/0c68c584685e31b1b62c7b28bc6510c51625cd4c/tracks/nfl/current/research/v15-owner-repair-20261208/NFL_V15_Standalone_Owner.pyz
  printf '%s\n' "3c74ec19236324eb88ba0be14181b93ddf091f3c6d52125bb85605df224684d6  $pkg" | sha256sum -c -
  python3 -u "$pkg" --run-owner --cores auto --max-workers 42 --max-compute-cost-usd 200 --max-wall-minutes 1380
)
```

For an offline qualification, add `--qualify` to the Python command. For just the numbers, use `python3 NFL_V15_Standalone_Owner.pyz --validation-only`. The owner output includes `progress.html`, `progress-events.jsonl`, the hashed return manifest and a sanitized publication request. The campaign exits after the available inputs have been processed. No timer or scheduled job is installed.

## Execution checks

The prior public launcher rejected the standard four resource flags and required a separately installed engine. The replacement accepts all four flags. We tested the normal entry point against a simulated paid HTTP transport, with one inventory request and 14 event responses. A separate private replay used 14 authentic archived paid responses. The public binary downloaded back from the pinned commit also passed the guarded qualification command.

| Cold and warm checks | Public edition | Private edition |
|---|---:|---:|
| Stages | 5/5 | 5/5 |
| Named substages | 14/14 | 16/16 |
| Files verified per return | 30/30 | 47/47 |
| Scientific studies reused on the second pass | 3/3 | 5/5 |
| Assets checked | 24/24 | 40/40 |

Both tests were run locally. Live SageMaker qualification, private S3 readback and a new paid capture for this release require an authenticated AWS session. The last established production checkpoint is `20261208T062122Z-629683e3b9`. The earlier native release has a separate on-Space qualification. A repeated simulated checkpoint restore retrieved the newer signed ledger and rejected a same-size corrupted member. [Qualification and measured progress](proof/qualification.json) · [Checkpoint test](proof/checkpoint-restore-test.json) · [Launch script](launch-owner.sh) · [Execution code](source)

## Validation through 193 completed games

The weekly policy was chosen using earlier settled games. Across each row the model, retrospective high and Kalshi control use the same gradeable signed contracts. The retrospective high is the strongest ordinary model seen after examining this season. The 70% comparison rounds up to the next whole correct pick.

| Contracts | Market | Weekly policy | Matched Kalshi | Retrospective high |
|---|---|---:|---:|---:|
| Exactly T−15 | Winner | 137/191 (71.73%) | 129/191 | 138/191 |
| Exactly T−15 | Spread | 103/192 (53.65%) | 99/192 | 115/192 |
| Exactly T−15 | Total | 111/192 (57.81%) | 101/192 | 111/192 |
| At or before T−15 | Winner | 138/192 | 130/192 | 139/192 |
| At or before T−15 | Spread | 104/193 | 100/193 | 116/193 |
| At or before T−15 | Total | 112/193 | 101/193 | 112/193 |
| Certified native menu | Winner | 137/191 | 129/191 | 138/191 |
| Certified native menu | Spread | 96/178 | 91/178 | 108/178 |
| Certified native menu | Total | 101/175 | 89/175 | 101/175 |

An independently registered Monday-freeze spread policy scored 105/192 versus 99/192, winning 37 disagreements and losing 31. It needs 30 additional correct picks for 70%. That is a separate tested challenger. [Monday-freeze scorecards](../v15-validation-20261208/line-transfer/scorecards.csv)

The weekly exact spread and total would need 32 and 24 additional correct decisions respectively on these same denominators. A post-hoc reversed totals diagnostic reached 122/192, falling to 106/192 under the earlier-week selector. Among independent settled issues there was one game. Dallas–Seattle produced three saved and three weekly-policy calls, with 3/3 saved, 1/3 weekly and 2/3 matched Kalshi on the three common contracts. All three quote observations preceded exact T−15. The certified forward denominator is zero. No market has a proven-best model.

The N.Y. Giants–Washington tie gives no binary winner grade. Dallas–Seattle contributes three earlier quotes. Another 14 exact spreads and 17 exact totals lack full menu certification. The complete game-by-market ledger also records 855 historical quote gaps for 2024 and 440 for 2025. [Season fixture ledger](../v15-validation-20261208/all-2026-fixtures.csv) · [Earlier source and challenger census](../v15-validation-20261208/README.md)

[All matched standings with paired wins and losses and 95% intervals](verified-nfl-reference-standings.csv)

## Challenger validation

All 176 entries in the frozen shared register have a disposition. Some are contract or execution precedents. A predictive replay requires the corresponding NFL inputs and the signed held contract. [Row-by-row transfer inventory](challenger-inventory-176.csv)

The 119-setting, nine-family ensemble produced 2,312 held decisions. Its primary rule scored 128/191 winners, 102/192 spreads and 109/192 totals on exact contracts. The score-tail transfer used 179 official finals with two independent contract witnesses. Its mandatory weekly selector scored 96/192 spreads and 102/192 totals. A broader NBA/NCAA Monday selection across 23,913 candidates scored 136/191, 104/192 and 96/192. Its different clock policy matters when comparing it with the owner incumbents. All of these comparisons reuse the 2026 season. New prospective grades from these studies are zero.

[Family ensemble rules, code and scores](family-committee/) · [Native score and alternate-line receiver](witnessed-tail/) · [Monday selection on the historical archive](mandatory-weekly/) · [Earlier regular-season and playoff selection](prior-phase/)

## Upcoming game cards

The December 8–15 Pacific board contains 15 fixtures, 45 saved picks and 45 challenger picks. The last successful paid capture finished December 7 at 10:34:55 p.m. Pacific. It returned 28 same-contract pairs plus 14 separate team YES offers. All three Chargers–Raiders markets retain their earlier issue. The frozen-policy board has 42 issued picks and explicitly names its three Pittsburgh–Jacksonville gaps. The cards preserve actual quote and issue clocks. [Week cards](../../upcoming-game-cards/) · [Projected scores](../../upcoming-game-cards/score-projections.csv) · [Offer status by market](../../upcoming-game-cards/offer-status.csv)
