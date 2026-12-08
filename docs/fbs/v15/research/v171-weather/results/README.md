# Pregame weather and 2026 FBS accuracy

The full weather rule scored **433/900** on observed totals. The saved model scored **426/900**, an intercept-only correction scored **443/900**, and Kalshi scored **446/900** on those same contracts. The weather rule scored 287/606 on certified totals and 317/658 on certified spreads. All results are retrospective.

Six registered policies reused the existing football score forecasts. Each venue was matched to a dated pregame schedule, outdoor status and an archived airport forecast within 50 km. The latest valid forecast known by the game cutoff supplied prevailing wind speed, gust increment and precipitation at kickoff. The airport forecast is a geographic proxy for stadium conditions.

The archive supplied usable forecasts for **506/934** fixtures in 2025 and **660/901** in 2026. Coefficients for 2026 were frozen using 332 eligible, earlier-settled 2025 games. Each other fixture retained its frozen call. The saved local score distribution reproduced all 10,286 baseline decisions where a dated distribution existed. The full comparison comprises 62,220 decisions and 96 scorecards.

## Held 2026 results

| Price evidence | Market | With weather | Fixed model | Intercept only | Kalshi | Contracts with direct weather score |
|---|---|---:|---:|---:|---:|---:|
| latest available including cached native | winner | 644/874 | 644/874 | 641/874 | 677/874 | 637/874 |
| latest available including cached native | spread | 446/899 | 447/899 | 441/899 | 460/899 | 656/899 |
| latest available including cached native | total | 433/900 | 426/900 | 443/900 | 446/900 | 658/900 |
| native certified or established | winner | 558/780 | 558/780 | 555/780 | 591/780 | 569/780 |
| native certified or established | spread | 317/658 | 330/658 | 318/658 | 331/658 | 486/658 |
| native certified or established | total | 287/606 | 284/606 | 297/606 | 300/606 | 447/606 |

[All six rules, ablations and discordant counts](weather-scorecards.csv) · [All source and coverage dispositions](weather-fixtures.csv.gz) · [Decision by contract](weather-decisions.csv.gz) · [Training rosters](weather-training-rosters.json) · [Independent verification](weather-verification.json)

## Sources and reproduction

The venue coordinates are from the July 14, 2025 team file, before the first held season. Game venue and kickoff must agree with a schedule edition published before T−15. Historical ESPN venue records establish outdoor status. National Weather Service airport forecasts are archived by Iowa State University. The source register identifies each station-season request. The associated raw bulletin and publication time are preserved for each eligible fixture. All model comparisons reuse exactly the signed games and Kalshi contracts in the V170 return.

[Original registration](https://github.com/alvaromendizabal/sports-edge-lab/blob/9f1c37ad4018b552e282055930c442333e8aafd6/docs/fbs/v15/research/v171-weather/registration.json) · [Stadium coordinates](https://github.com/semmertime/cfb_historical_games/blob/a7af2bcc321090480641852be12aa31c15cc6051/teams.csv) · [NWS text archive](https://mesonet.agron.iastate.edu/cgi-bin/afos/retrieve.py?help) · [Station and venue receipts](weather-sources.json)

The coefficient and roster files record every earlier-week fit, including the single preseason freeze for all 2026 decisions. The decision file identifies archived sides with missing weather inputs and preserves the source quote and input freeze. Lower observed accuracy for the full weather model than the intercept-only total model leaves weather unsupported for promotion.
