# FBS V137 public evidence dashboard

[Open the dashboard](index.html). This additive FBS release presents verified V137 execution readiness and the later recovered V136 game snapshot. It does not launch the owner campaign, issue V137 forecasts, promote a champion, or claim an accuracy gain.

The public data retains all 902 games: 891 completed and 11 upcoming. Point margin and total centers, home and away conference labels, venue names, neutral-site flags, and conference-game flags are available for every game. Schedule labels were recovered from exact verified cached rows; they are disclosed as structural reconstruction, not historical possession. All 11 upcoming winner probabilities remain held, while 9 authentic spread point baselines and 9 structurally qualified primary totals remain separately labeled. The probability roles use an unconditional training prior on 281 completed games per target; those games remain visible. The inherited model scorecards retain their original 824-game cohort.

The 711 native market observations contain 445 term-qualified records on 9 exact-bound games. Of these records, 274 spread probabilities remain held and 171 totals probabilities use the recovered board's final qualification field. The older secondary probability flag disagrees and is preserved explicitly. Early-horizon calibration, current executability, fees, and historical native Kalshi side accuracy are not established.

The forecast snapshot is December 2, 2026, 4:59 PM Pacific. V137 native qualification completed at 10:51 PM Pacific. The two clocks describe different evidence. Public source commits and actual Site deployment have their own receipts; a local page is not proof of publication.

## Contents

- [Public game and market projection](board.json): rounded selected outputs, public game identities, source clocks, population gaps and model aliases.
- [Release readiness](release-status.json): actual V136 counters, typed V137 registered ceilings and the 11 native qualification outcomes.
- [Weekly graphics manifest](weekly-graphics.json) and [card display data](weekly-public-data.json): all 11 upcoming games, split into three overview cards and 11 individual cards.
- [Previous full game board](../v136/index.html): preserved at its earlier snapshot and original status.

The source projection uses an explicit field allowlist. Private cloud paths, licensed raw responses, exact active recipes, fitted states, feature names and owner packages are excluded. FBS changes do not modify another sport's evidence or public surface.

## Rebuild and verify

From the repository root:

```sh
python examples/fbs_contracts/spread_totals/build_v137_board.py --check
python -m unittest discover -s examples/fbs_contracts/tests -p 'test_v137_public_dashboard.py' -v
```

The projector can rebuild `board.json` only with the exact authenticated private input identified by its SHA-256. That input remains outside this public repository. The HTML renderer consumes the already reviewed public projection and cannot fit, calibrate, create a quote or settle a contract.
