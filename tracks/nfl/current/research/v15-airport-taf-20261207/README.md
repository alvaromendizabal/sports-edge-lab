# Issued airport forecasts on the 2026 NFL contracts

The full airport weather policy scored **122/192 winners, 86/193 spreads and 90/193 totals** through the 193rd final. Kalshi's shorter-payout side scored **130/192, 100/193 and 101/193** on exactly those contracts. The best observed results among the six registered variants were 122/192, 87/193 and 91/193. Each fell below 70%.

| Population | Winners · policy / Kalshi | Spreads · policy / Kalshi | Totals · policy / Kalshi |
| --- | --- | --- | --- |
| All observed | 122 / 130 of 192 | 86 / 100 of 193 | 90 / 101 of 193 |
| Verified exact T−15 | 121 / 129 of 191 | 86 / 99 of 192 | 89 / 101 of 192 |
| Certified market-wide selection, exact T−15 | 121 / 129 of 191 | 80 / 91 of 178 | 81 / 89 of 175 |

The 105 fixtures with usable forecasts included the Giants–Commanders tie. That tie accounts for the one ungraded winner. The six policies cover every other eligible contract. The original score receiver alone graded 120/192, 85/193 and 90/193. All weather results are retrospective. The number of independently issued 2026 weather-policy picks is zero.

## How each forecast was selected

Two dated nflverse schedule editions identify scheduled outdoor US venues. A historical stadium coordinate and the Iowa Environmental Mesonet airport inventory locate the nearest US TAF airport with a pre-2025 archive within 50 km. For 2026 Buffalo, the new stadium lacked a verified coordinate in the retained inventory. The archive contained 32,313 NWS products across 40 station-season requests. For each supported site and quote clock, the receiver uses the latest valid bulletin already issued and the prevailing wind, gust increment and precipitation forecast applicable at kickoff. An airport forecast is a geographic proxy. Station metadata was retrieved during this study and carries historical archive start dates.

The saved three season-held score forecasts supplied the NFL scoring means. Six preregistered variants tested the saved receiver, an outdoor intercept, wind–gust–precipitation together and each of the three feature removals. The receiver trained separate margin and total corrections on 158 of 272 mature 2025 regular-season games, retaining the saved call for every game without usable weather. It used the same 2025-only coefficients for all 13 held 2026 weeks. Ties in model projection use the fixed control. The 39 market/week locks preserve the saved NFL score heads' earlier-settled training rules.

The FBS donor used a different score distribution and residual calibration. This is a local NFL receiving test of issued weather information. Selecting a result after comparing these six policies adds 2026 selection exposure. The winning direction, signed threshold and settlement were taken from each archived NFL contract and the original fixture issue clocks remain in the coverage file.

## Evidence and execution

- [Preregistration commit](https://github.com/alvaromendizabal/sports-edge-lab/commit/9d59b7ddfe73f93afb1d5569c812dbb3353237e4)
- [All 72 scorecards](scorecards.csv), [39 weekly freezes](weekly-freezes.csv) and [output hashes](receipt.json)
- [All 579 game-market coverage rows and original issue clocks](coverage.csv.gz) and [all 3,468 paired decisions](decisions.csv.gz)
- [Weather archive URLs and source digests](source-index.json), [issue-clock capsule builder](build_capsule.py) and [download code](sources_collect.py)
- [Executable scoring module](weather_transfer.py) and [source registry intake through record 131](intake.json)

The owner executable supplies the compressed weather capsule and the current saved NFL score tape. To reproduce the research module separately, use the following with its public checkpoint directory and the executable’s extracted weather assets.

```bash
python weather_transfer.py /path/to/return/public /path/to/extracted/weather-assets
```
