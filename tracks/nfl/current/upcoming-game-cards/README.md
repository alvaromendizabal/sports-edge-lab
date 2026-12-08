# NFL upcoming game cards · December 7–14, 2026

[Run the owner](https://github.com/alvaromendizabal/sports-edge-lab/blob/main/tracks/nfl/current/research/v15-release-a10a311fed60/README.md) · [Run progress](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/production-task-dispositions/) · [Open the interactive dashboard](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/) · [All 48 markets and clocks](picks.csv) · [Validation chapter](../research/v15-weekly-expert-aggregation-20261207/README.md) · [All 272 regular-season fixtures](../research/v15-settled-contract-validation-20261207/season-fixtures-2026.csv)

The 8:29:13 PM PT issue used 333 spread pairs and 247 total pairs across 15 verified future event responses. 26 picks have a freshly verified two-sided pair, and 14 winners have a separately timestamped team YES quote. Each card keeps the original quote and side-issue times.

[Download the Week 13 validation and cards ZIP](https://github.com/alvaromendizabal/sports-edge-lab/raw/refs/heads/main/tracks/nfl/current/research/v15-release-a10a311fed60/NFL_V15_Week13_Validation_and_Cards.zip). The 50-file download includes every card image, validation counts, source code and quote clocks. SHA-256 `f89a99944c11f205c297ff7ca0c443b18f504208702c53928a42da17dda8a92d`.

## Validation on settled contracts

| Market | Best observed | Matched Kalshi | Best certified | Matched Kalshi |
|---|---:|---:|---:|---:|
| Winner | 134/192 (69.8%) | 130/192 (67.7%) | 133/191 (69.6%) | 129/191 (67.5%) |
| Spread | 114/193 (59.1%) | 100/193 (51.8%) | 103/178 (57.9%) | 91/178 (51.1%) |
| Total | 112/193 (58.0%) | 101/193 (52.3%) | 101/175 (57.7%) | 89/175 (50.9%) |

Six independent pre-cutoff decisions settled across three Dallas–Seattle contracts. Saved selections were 3/3, frozen selections 1/3 and the control 2/3. All six are observed. Certified forward grades are zero. [Settlement and quote evidence](dallas-settlement/README.md) · [Weekly model validation](https://github.com/alvaromendizabal/sports-edge-lab/blob/main/tracks/nfl/current/research/v15-weekly-expert-aggregation-20261207/README.md)

## Production progress

7/7 stages, 35/35 substages, 5,029/5,029 science tasks and 4,716/4,716 saved files verified. Of 6,305 total jobs, 5,630 finished. The other 675 have recorded source dispositions. Execution failures were zero. [Substages and progress](production-task-dispositions/index.html) · [Every source disposition](production-task-dispositions/tasks.csv)

### Run the qualified owner

```bash
python3 /home/sagemaker-user/nfl_v15_a10a311fed60.py --run-owner
```

Cold and warm qualification completed 38/38 substages, 3,588/3,588 scientific jobs and 3,547/3,547 verified files each. The warm run reused 3,585 scientific results with zero failures. [All 38 named substages and original timings](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/qualified-release/warm-progress.html) · [Guarded owner guide](https://github.com/alvaromendizabal/sports-edge-lab/blob/main/tracks/nfl/current/research/v15-release-a10a311fed60/README.md)

## Monday, December 7

Seattle beat Dallas 36–10. The original saved picks went 3/3, frozen leaders 1/3 and the shorter-payout control 2/3. The spread and total were issued at 5:12:01 p.m. Pacific.

### Dallas Cowboys at Seattle Seahawks · 5:15 PM PT

![Saved pregame picks for Dallas Cowboys at Seattle Seahawks](games/2026_13_DAL_SEA.png)

| Market | Saved score model | Frozen leaders | Source and clock (PT) |
|---|---|---|---|
| winner | SEA · 71.2% · 1.43× | SEA · 72.4% · 1.43× | Quoted 1:40:56 PM PT, issued 1:41:11 PM PT. Selected team YES 1.41×, 5:09:39 PM PT |
| spread | SEA -5.5 · 54.0% · 1.92× | DAL +5.5 · 51.1% · 2.04× | Quoted 5:09:39 PM PT, issued 5:12:01 PM PT |
| total | Under 50.5 · 68.6% · 2.04× | Over 50.5 · 77.6% · 1.92× | Quoted 5:09:39 PM PT, issued 5:12:01 PM PT |

## Thursday, December 10

### Minnesota Vikings at New England Patriots · 5:15 PM PT

![Saved pregame picks for Minnesota Vikings at New England Patriots](games/2026_14_MIN_NE.png)

| Market | Saved score model | Frozen leaders | Source and clock (PT) |
|---|---|---|---|
| winner | MIN · 51.4% · 1.45× | MIN · 71.7% · 1.45× | Quoted 1:40:56 PM PT, issued 1:41:11 PM PT. Separate team YES 1.45× at 8:25:38 PM PT |
| spread | NE +5.5 · 66.1% · 1.92× | NE +5.5 · 50.2% · 1.92× | Quoted 8:25:38 PM PT, issued 8:29:13 PM PT |
| total | Over 39.5 · 58.5% · 1.96× | Over 39.5 · 58.7% · 1.96× | Quoted 8:25:38 PM PT, issued 8:29:13 PM PT |

## Sunday, December 13

### Atlanta Falcons at Cleveland Browns · 10:00 AM PT

![Saved pregame picks for Atlanta Falcons at Cleveland Browns](games/2026_14_ATL_CLE.png)

| Market | Saved score model | Frozen leaders | Source and clock (PT) |
|---|---|---|---|
| winner | CLE · 64.2% · 1.47× | CLE · 75.3% · 1.47× | Quoted 1:40:56 PM PT, issued 1:41:11 PM PT. Separate team YES 1.47× at 8:27:16 PM PT |
| spread | ATL +4.5 · 50.6% · 2.00× | CLE -4.5 · 60.7% · 1.96× | Quoted 8:27:16 PM PT, issued 8:29:13 PM PT |
| total | Over 36.5 · 63.6% · 1.92× | Over 36.5 · 57.9% · 1.92× | Quoted 8:27:16 PM PT, issued 8:29:13 PM PT |

### Chicago Bears at Miami Dolphins · 10:00 AM PT

![Saved pregame picks for Chicago Bears at Miami Dolphins](games/2026_14_CHI_MIA.png)

| Market | Saved score model | Frozen leaders | Source and clock (PT) |
|---|---|---|---|
| winner | CHI · 70.8% · 1.08× | CHI · 99.0% · 1.08× | Quoted 1:40:56 PM PT, issued 1:41:11 PM PT. Separate team YES 1.08× at 8:28:52 PM PT |
| spread | MIA +16.5 · 78.6% · 2.08× | CHI -16.5 · 60.2% · 1.85× | Quoted 8:28:52 PM PT, issued 8:29:13 PM PT |
| total | Over 43.5 · 51.2% · 2.08× | Over 43.5 · 56.0% · 2.08× | Quoted 8:28:52 PM PT, issued 8:29:13 PM PT |

### Denver Broncos at New York Jets · 10:00 AM PT

![Saved pregame picks for Denver Broncos at New York Jets](games/2026_14_DEN_NYJ.png)

| Market | Saved score model | Frozen leaders | Source and clock (PT) |
|---|---|---|---|
| winner | DEN · 68.8% · 1.64× | DEN · 66.2% · 1.64× | Quoted 1:40:56 PM PT, issued 1:41:11 PM PT. Separate team YES 1.64× at 8:28:52 PM PT |
| spread | DEN -2.5 · 60.8% · 1.82× | DEN -2.5 · 60.8% · 1.82× | Quoted 8:28:52 PM PT, issued 8:29:13 PM PT |
| total | Under 42.5 · 52.9% · 1.96× | Over 42.5 · 62.9% · 1.96× | Quoted 8:28:52 PM PT, issued 8:29:13 PM PT |

### Houston Texans at Washington Commanders · 10:00 AM PT

![Saved pregame picks for Houston Texans at Washington Commanders](games/2026_14_HOU_WAS.png)

| Market | Saved score model | Frozen leaders | Source and clock (PT) |
|---|---|---|---|
| winner | HOU · 54.3% · 1.67× | HOU · 53.1% · 1.67× | Quoted 1:40:56 PM PT, issued 1:41:11 PM PT. Separate team YES 1.72× at 8:28:52 PM PT |
| spread | WAS +2.5 · 54.0% · 2.08× | WAS +2.5 · 53.9% · 2.08× | Quoted 8:28:52 PM PT, issued 8:29:13 PM PT |
| total | Over 44.5 · 53.1% · 1.92× | Over 44.5 · 59.4% · 1.92× | Quoted 8:28:52 PM PT, issued 8:29:13 PM PT |

### Indianapolis Colts at Philadelphia Eagles · 10:00 AM PT

![Saved pregame picks for Indianapolis Colts at Philadelphia Eagles](games/2026_14_IND_PHI.png)

| Market | Saved score model | Frozen leaders | Source and clock (PT) |
|---|---|---|---|
| winner | PHI · 75.6% · 1.64× | PHI · 61.9% · 1.64× | Quoted 1:40:56 PM PT, issued 1:41:11 PM PT. Separate team YES 1.64× at 8:28:52 PM PT |
| spread | PHI -3.5 · 65.5% · 2.22× | IND +3.5 · 57.6% · 1.79× | Quoted 8:28:52 PM PT, issued 8:29:13 PM PT |
| total | Over 41.5 · 56.1% · 2.00× | Over 41.5 · 55.1% · 2.00× | Quoted 8:28:52 PM PT, issued 8:29:13 PM PT |

### Kansas City Chiefs at Cincinnati Bengals · 10:00 AM PT

![Saved pregame picks for Kansas City Chiefs at Cincinnati Bengals](games/2026_14_KC_CIN.png)

| Market | Saved score model | Frozen leaders | Source and clock (PT) |
|---|---|---|---|
| winner | KC · 50.3% · 1.79× | KC · 58.3% · 1.79× | Quoted 1:40:56 PM PT, issued 1:41:11 PM PT. Separate team YES 1.72× at 8:28:52 PM PT |
| spread | CIN +2.5 · 57.9% · 2.04× | KC -2.5 · 51.7% · 1.92× | Quoted 8:28:52 PM PT, issued 8:29:13 PM PT |
| total | Under 47.5 · 56.1% · 2.08× | Over 47.5 · 71.0% · 1.89× | Quoted 8:28:52 PM PT, issued 8:29:13 PM PT |

### New Orleans Saints at Carolina Panthers · 10:00 AM PT

![Saved pregame picks for New Orleans Saints at Carolina Panthers](games/2026_14_NO_CAR.png)

| Market | Saved score model | Frozen leaders | Source and clock (PT) |
|---|---|---|---|
| winner | CAR · 69.8% · 1.41× | CAR · 74.5% · 1.41× | Quoted 1:40:56 PM PT, issued 1:41:11 PM PT. Separate team YES 1.41× at 8:25:38 PM PT |
| spread | NO +6.5 · 50.9% · 1.92× | CAR -6.5 · 50.1% · 2.04× | Quoted 8:25:38 PM PT, issued 8:29:13 PM PT |
| total | Over 45.5 · 61.8% · 1.92× | Over 45.5 · 56.6% · 1.92× | Quoted 8:25:38 PM PT, issued 8:29:13 PM PT |

### Tampa Bay Buccaneers at Baltimore Ravens · 10:00 AM PT

![Saved pregame picks for Tampa Bay Buccaneers at Baltimore Ravens](games/2026_14_TB_BAL.png)

| Market | Saved score model | Frozen leaders | Source and clock (PT) |
|---|---|---|---|
| winner | BAL · 52.4% · 1.79× | BAL · 53.4% · 1.79× | Quoted 1:40:56 PM PT, issued 1:41:11 PM PT. Separate team YES 1.79× at 8:25:38 PM PT |
| spread | TB +2.5 · 55.8% · 1.92× | TB +2.5 · 53.6% · 1.92× | Quoted 8:25:38 PM PT, issued 8:29:13 PM PT |
| total | Over 43.5 · 53.0% · 1.96× | Over 43.5 · 54.9% · 1.96× | Quoted 8:25:38 PM PT, issued 8:29:13 PM PT |

### Tennessee Titans at Detroit Lions · 10:00 AM PT

![Saved pregame picks for Tennessee Titans at Detroit Lions](games/2026_14_TEN_DET.png)

| Market | Saved score model | Frozen leaders | Source and clock (PT) |
|---|---|---|---|
| winner | DET · 89.5% · 1.23× | DET · 86.4% · 1.23× | Quoted 1:40:56 PM PT, issued 1:41:11 PM PT. Separate team YES 1.23× at 8:28:52 PM PT |
| spread | DET -9.5 · 70.0% · 2.00× | DET -9.5 · 52.3% · 2.00× | Quoted 8:28:52 PM PT, issued 8:29:13 PM PT |
| total | Under 54.5 · 59.2% · 2.04× | Over 54.5 · 70.7% · 1.92× | Quoted 8:28:52 PM PT, issued 8:29:13 PM PT |

### Los Angeles Chargers at Las Vegas Raiders · 1:05 PM PT

![Saved pregame picks for Los Angeles Chargers at Las Vegas Raiders](games/2026_14_LAC_LV.png)

| Market | Saved score model | Frozen leaders | Source and clock (PT) |
|---|---|---|---|
| winner | LV · 55.0% · 1.56× | LV · 73.5% · 1.56× | Quoted 1:40:56 PM PT, issued 1:41:11 PM PT |
| spread | LAC +3.5 · 56.6% · 1.89× | LV -3.5 · 58.4% · 2.08× | Quoted 1:40:56 PM PT, issued 1:41:11 PM PT |
| total | Under 43.5 · 66.6% · 2.00× | Over 43.5 · 72.5% · 1.89× | Quoted 1:40:56 PM PT, issued 1:41:11 PM PT |

### Los Angeles Rams at San Francisco 49ers · 1:25 PM PT

![Saved pregame picks for Los Angeles Rams at San Francisco 49ers](games/2026_14_LA_SF.png)

| Market | Saved score model | Frozen leaders | Source and clock (PT) |
|---|---|---|---|
| winner | SF · 71.1% · 1.43× | SF · 77.7% · 1.43× | Quoted 1:40:56 PM PT, issued 1:41:11 PM PT. Separate team YES 1.39× at 8:29:09 PM PT |
| spread | SF -6.5 · 50.5% · 1.96× | SF -6.5 · 54.1% · 1.96× | Quoted 8:29:09 PM PT, issued 8:29:13 PM PT |
| total | Over 46.5 · 51.4% · 1.89× | Over 46.5 · 65.0% · 1.89× | Quoted 8:29:09 PM PT, issued 8:29:13 PM PT |

### New York Giants at Seattle Seahawks · 1:25 PM PT

![Saved pregame picks for New York Giants at Seattle Seahawks](games/2026_14_NYG_SEA.png)

| Market | Saved score model | Frozen leaders | Source and clock (PT) |
|---|---|---|---|
| winner | SEA · 75.8% · 1.39× | SEA · 64.8% · 1.39× | Quoted 1:40:56 PM PT, issued 1:41:11 PM PT. Separate team YES 1.33× at 8:29:09 PM PT |
| spread | SEA -6.5 · 56.5% · 1.82× | NYG +6.5 · 52.1% · 2.17× | Quoted 8:29:09 PM PT, issued 8:29:13 PM PT |
| total | Over 40.5 · 55.8% · 1.96× | Over 40.5 · 60.3% · 1.96× | Quoted 8:29:09 PM PT, issued 8:29:13 PM PT |

### Buffalo Bills at Green Bay Packers · 5:20 PM PT

![Saved pregame picks for Buffalo Bills at Green Bay Packers](games/2026_14_BUF_GB.png)

| Market | Saved score model | Frozen leaders | Source and clock (PT) |
|---|---|---|---|
| winner | BUF · 65.5% · 1.72× | BUF · 59.8% · 1.72× | Quoted 1:40:56 PM PT, issued 1:41:11 PM PT. Separate team YES 1.72× at 8:29:09 PM PT |
| spread | BUF -2.5 · 57.3% · 1.89× | BUF -2.5 · 56.5% · 1.89× | Quoted 8:29:09 PM PT, issued 8:29:13 PM PT |
| total | Under 49.5 · 68.0% · 1.96× | Over 49.5 · 71.3% · 2.00× | Quoted 8:29:09 PM PT, issued 8:29:13 PM PT |

## Monday, December 14

### Pittsburgh Steelers at Jacksonville Jaguars · 5:15 PM PT

![Saved pregame picks for Pittsburgh Steelers at Jacksonville Jaguars](games/2026_14_PIT_JAX.png)

| Market | Saved score model | Frozen leaders | Source and clock (PT) |
|---|---|---|---|
| winner | JAX · 1.37× | Pending | Quoted 1:40:56 PM PT, issued 1:41:11 PM PT. Separate team YES 1.37× at 8:29:09 PM PT |
| spread | Pending | Pending | No same-ticker provider YES/NO offer |
| total | Pending | Pending | No same-ticker provider YES/NO offer |

[Prior 1:41 p.m. Pacific edition](https://github.com/alvaromendizabal/sports-edge-lab/blob/3370dc044c77ccf66f6e2beeeaaf11c50860c75f/tracks/nfl/current/research/v15-20261207-1341/latest-pregame.md) · [The Odds API event markets](https://the-odds-api.com/sports/nfl-odds.html)

[Previous 4:27 p.m. edition](https://github.com/alvaromendizabal/sports-edge-lab/blob/fbdde28adc28b1c0271f8a09819a09ccebf21409/tracks/nfl/current/upcoming-game-cards/README.md) · [4:03 p.m. edition](../research/v15-odds-20261207-1603/README.md) · [Capture and coverage receipt](receipt.json)
