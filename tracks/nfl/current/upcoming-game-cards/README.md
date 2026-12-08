# NFL upcoming game cards · December 7–14, 2026

[Run the owner](https://github.com/alvaromendizabal/sports-edge-lab/blob/main/tracks/nfl/current/research/v15-release-7178b26c80e7/README.md) · [Run progress](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/production-task-dispositions/) · [Open the interactive dashboard](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/) · [All 48 markets and clocks](picks.csv) · [Validation chapter](../research/v15-weekly-expert-aggregation-20261207/README.md) · [All 272 regular-season fixtures](season-fixtures-2026.csv)

Issued 10:36:10 PM PT. All 45 upcoming markets have named picks. The paid Kalshi event refresh returned 15/15 fixtures, with 360 paired spreads and 266 paired totals. The owner repriced 28 lines. Indianapolis–Philadelphia moved to Over 41.5. Chargers–Raiders carries the last verified pair and its original issue clock. [Previous 9:45 p.m. board](prior-issues/20261208T054508Z.csv).

For Pittsburgh–Jacksonville, all 27 spread pairs and 19 total pairs matched native contract terms. A registered NFL score/rest model, fitted on 1,693 games through 2025, issued Jacksonville to win (73.1%), Jacksonville −6.5 (51.3%) and Over 40.5 (64.3%). [Pittsburgh–Jacksonville verification](pittsburgh-jacksonville.json) · [Previous issue](prior-issues/20261208T042913Z.csv).

[Download the archived 8:29 p.m. Week 13 cards ZIP](https://github.com/alvaromendizabal/sports-edge-lab/raw/refs/heads/main/tracks/nfl/current/research/v15-release-a10a311fed60/NFL_V15_Week13_Validation_and_Cards.zip). That archived 50-file download includes every card image, validation counts, source code and quote clocks. SHA-256 `f89a99944c11f205c297ff7ca0c443b18f504208702c53928a42da17dda8a92d`.

The Week 14 team-residual challenger issued at 9:47:19 p.m. PT, with 45/45 pregame calls. Select **Team-residual challenger** on the dashboard to see each side, price and original quote. [Download 45 calls](week14-challenger-issues.csv) · [Freeze and source receipt](week14-issue-receipt.json).

## Validation on settled contracts

Across registered studies, the best observed winner scored 139/192 (72.4%). The team-residual policy selected using only earlier settled games scored 138/192 (71.9%), against Kalshi’s 130/192 (67.7%). Its certified record was 137/191 (71.7%), against 129/191 (67.5%). [Validation tables and weekly selections](https://github.com/alvaromendizabal/sports-edge-lab/blob/main/tracks/nfl/current/research/v15-source-confidence-20261207/README.md).

| Market | Best observed | Matched Kalshi | Best certified | Matched Kalshi |
|---|---:|---:|---:|---:|
| Winner | 139/192 (72.4%) | 130/192 (67.7%) | 138/191 (72.3%) | 129/191 (67.5%) |
| Spread | 116/193 (60.1%) | 100/193 (51.8%) | 108/178 (60.7%) | 91/178 (51.1%) |
| Total | 112/193 (58.0%) | 101/193 (52.3%) | 101/175 (57.7%) | 89/175 (50.9%) |

**Reversed totals diagnostic.** The direction was proposed after reviewing 2026. The setting with the most correct after review scored 122/193 (63.21%). The earlier-week chooser scored 106/193 (54.92%). Each faced Kalshi at 101/193 (52.33%). On 175 certified contracts, the corresponding records were 110/175 and 95/175, against 89/175. Independent forward grades for this diagnostic are zero. [NFL gamebook study and validation files](https://github.com/alvaromendizabal/sports-edge-lab/tree/main/tracks/nfl/current/research/v15-gamebook-profiles-20261207/).

Six independent pre-cutoff decisions settled across three Dallas–Seattle contracts. Saved selections were 3/3, frozen selections 1/3 and the control 2/3. All six are observed. Certified forward grades are zero. [Settlement and quote evidence](dallas-settlement/README.md) · [Weekly model validation](https://github.com/alvaromendizabal/sports-edge-lab/blob/main/tracks/nfl/current/research/v15-weekly-expert-aggregation-20261207/README.md)

## Production progress

The 10:21 p.m. Pacific owner run completed 7/7 stages, 41/41 substages and 29,086/29,086 scientific tasks in 7 min 12 sec. It verified 6,733/6,733 files. Runnable work remaining is zero. The 29,687 completed tasks and 675 source dispositions account for all 30,362. [All substage clocks](production-task-dispositions/index.html) · [Every source disposition](production-task-dispositions/tasks.csv) · [27 earlier archive checks](historical-archive-checks.csv) · [Six recovered 2024 provider event IDs and original clocks](historical-provider-identities.csv) · [86 earlier 2025 winner snapshots](historical-2025-winner-checks.csv). Of those 86 snapshots, 85 contained a Kalshi book and none supplied an opposing pair on a single winner contract.

### Run the qualified owner

```bash
cd /home/sagemaker-user && printf '%s  %s\n' a2acda9cbf79421ad864ca603a7e3a5e4295f26097ef76f281ba84fe1e1884e3 nfl_v15_7178b26c80e7.py | sha256sum -c - && python3 -u nfl_v15_7178b26c80e7.py --run-owner
```

Cold and warm each completed 45/45 substages and 27,756/27,756 scientific tasks. Both verified 3,610/3,610 files. Warm reused 27,753 scientific results. Execution failures were zero. [Warm substage timings](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/qualified-release/warm-progress.html) · [Guarded executable](https://github.com/alvaromendizabal/sports-edge-lab/blob/main/tracks/nfl/current/research/v15-release-7178b26c80e7/README.md).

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
| winner | MIN · 51.4% · 1.45× | MIN · 71.7% · 1.45× | Prior paired quote 1:40:56 PM PT · issued 1:41:11 PM PT · MIN YES 1.45× at 10:32:56 PM PT |
| spread | NE +4.5 · 63.1% · 2.04× | MIN -4.5 · 52.8% · 1.92× | Quote 10:32:56 PM PT · issued 10:36:10 PM PT |
| total | Over 39.5 · 58.5% · 1.96× | Over 39.5 · 56.2% · 1.96× | Quote 10:32:56 PM PT · issued 10:36:10 PM PT |

## Sunday, December 13

### Atlanta Falcons at Cleveland Browns · 10:00 AM PT

![Saved pregame picks for Atlanta Falcons at Cleveland Browns](games/2026_14_ATL_CLE.png)

| Market | Saved score model | Frozen leaders | Source and clock (PT) |
|---|---|---|---|
| winner | BAL · 52.4% · 1.79× | BAL · 53.4% · 1.79× | Prior paired quote 1:40:56 PM PT · issued 1:41:11 PM PT · BAL YES 1.79× at 10:32:56 PM PT |
| spread | TB +2.5 · 55.8% · 1.96× | TB +2.5 · 53.1% · 1.96× | Quote 10:32:56 PM PT · issued 10:36:10 PM PT |
| total | Over 43.5 · 53.0% · 2.00× | Over 43.5 · 54.9% · 2.00× | Quote 10:32:56 PM PT · issued 10:36:10 PM PT |

### Chicago Bears at Miami Dolphins · 10:00 AM PT

![Saved pregame picks for Chicago Bears at Miami Dolphins](games/2026_14_CHI_MIA.png)

| Market | Saved score model | Frozen leaders | Source and clock (PT) |
|---|---|---|---|
| winner | CAR · 69.8% · 1.41× | CAR · 74.5% · 1.41× | Prior paired quote 1:40:56 PM PT · issued 1:41:11 PM PT · CAR YES 1.41× at 10:34:52 PM PT |
| spread | NO +6.5 · 50.9% · 1.92× | CAR -6.5 · 50.1% · 2.04× | Quote 10:34:52 PM PT · issued 10:36:10 PM PT |
| total | Over 45.5 · 61.8% · 1.92× | Over 45.5 · 56.6% · 1.92× | Quote 10:34:52 PM PT · issued 10:36:10 PM PT |

### Denver Broncos at New York Jets · 10:00 AM PT

![Saved pregame picks for Denver Broncos at New York Jets](games/2026_14_DEN_NYJ.png)

| Market | Saved score model | Frozen leaders | Source and clock (PT) |
|---|---|---|---|
| winner | CLE · 64.2% · 1.47× | CLE · 75.3% · 1.47× | Prior paired quote 1:40:56 PM PT · issued 1:41:11 PM PT · CLE YES 1.47× at 10:32:56 PM PT |
| spread | ATL +4.5 · 50.6% · 2.00× | CLE -4.5 · 61.2% · 1.92× | Quote 10:32:56 PM PT · issued 10:36:10 PM PT |
| total | Over 36.5 · 63.6% · 1.92× | Over 36.5 · 57.9% · 1.92× | Quote 10:32:56 PM PT · issued 10:36:10 PM PT |

### Houston Texans at Washington Commanders · 10:00 AM PT

![Saved pregame picks for Houston Texans at Washington Commanders](games/2026_14_HOU_WAS.png)

| Market | Saved score model | Frozen leaders | Source and clock (PT) |
|---|---|---|---|
| winner | DET · 89.5% · 1.23× | DET · 86.4% · 1.23× | Prior paired quote 1:40:56 PM PT · issued 1:41:11 PM PT · DET YES 1.23× at 10:32:56 PM PT |
| spread | DET -9.5 · 70.0% · 2.04× | DET -9.5 · 52.2% · 2.04× | Quote 10:32:56 PM PT · issued 10:36:10 PM PT |
| total | Under 54.5 · 59.2% · 2.00× | Over 54.5 · 68.6% · 1.92× | Quote 10:32:56 PM PT · issued 10:36:10 PM PT |

### Indianapolis Colts at Philadelphia Eagles · 10:00 AM PT

![Saved pregame picks for Indianapolis Colts at Philadelphia Eagles](games/2026_14_IND_PHI.png)

| Market | Saved score model | Frozen leaders | Source and clock (PT) |
|---|---|---|---|
| winner | CHI · 70.8% · 1.08× | CHI · 99.0% · 1.08× | Prior paired quote 1:40:56 PM PT · issued 1:41:11 PM PT · CHI YES 1.08× at 10:32:56 PM PT |
| spread | MIA +16.5 · 78.6% · 2.08× | CHI -16.5 · 59.7% · 1.89× | Quote 10:32:56 PM PT · issued 10:36:10 PM PT |
| total | Over 43.5 · 51.2% · 2.08× | Over 43.5 · 56.0% · 2.08× | Quote 10:32:56 PM PT · issued 10:36:10 PM PT |

### Kansas City Chiefs at Cincinnati Bengals · 10:00 AM PT

![Saved pregame picks for Kansas City Chiefs at Cincinnati Bengals](games/2026_14_KC_CIN.png)

| Market | Saved score model | Frozen leaders | Source and clock (PT) |
|---|---|---|---|
| winner | DEN · 68.8% · 1.64× | DEN · 66.2% · 1.64× | Prior paired quote 1:40:56 PM PT · issued 1:41:11 PM PT · DEN YES 1.64× at 10:32:56 PM PT |
| spread | DEN -2.5 · 60.8% · 1.82× | DEN -2.5 · 60.8% · 1.82× | Quote 10:32:56 PM PT · issued 10:36:10 PM PT |
| total | Under 42.5 · 52.9% · 1.96× | Over 42.5 · 62.9% · 1.96× | Quote 10:32:56 PM PT · issued 10:36:10 PM PT |

### New Orleans Saints at Carolina Panthers · 10:00 AM PT

![Saved pregame picks for New Orleans Saints at Carolina Panthers](games/2026_14_NO_CAR.png)

| Market | Saved score model | Frozen leaders | Source and clock (PT) |
|---|---|---|---|
| winner | PHI · 75.6% · 1.64× | PHI · 61.9% · 1.64× | Prior paired quote 1:40:56 PM PT · issued 1:41:11 PM PT · PHI YES 1.64× at 10:32:56 PM PT |
| spread | PHI -3.5 · 65.5% · 2.22× | IND +3.5 · 57.6% · 1.79× | Quote 10:32:56 PM PT · issued 10:36:10 PM PT |
| total | Over 41.5 · 56.1% · 2.00× | Over 41.5 · 55.1% · 2.00× | Quote 10:32:56 PM PT · issued 10:36:10 PM PT |

### Tampa Bay Buccaneers at Baltimore Ravens · 10:00 AM PT

![Saved pregame picks for Tampa Bay Buccaneers at Baltimore Ravens](games/2026_14_TB_BAL.png)

| Market | Saved score model | Frozen leaders | Source and clock (PT) |
|---|---|---|---|
| winner | HOU · 54.3% · 1.67× | HOU · 53.1% · 1.67× | Prior paired quote 1:40:56 PM PT · issued 1:41:11 PM PT · HOU YES 1.72× at 10:32:56 PM PT |
| spread | WAS +2.5 · 54.0% · 2.04× | WAS +2.5 · 54.8% · 2.04× | Quote 10:32:56 PM PT · issued 10:36:10 PM PT |
| total | Over 44.5 · 53.1% · 1.92× | Over 44.5 · 59.4% · 1.92× | Quote 10:32:56 PM PT · issued 10:36:10 PM PT |

### Tennessee Titans at Detroit Lions · 10:00 AM PT

![Saved pregame picks for Tennessee Titans at Detroit Lions](games/2026_14_TEN_DET.png)

| Market | Saved score model | Frozen leaders | Source and clock (PT) |
|---|---|---|---|
| winner | KC · 50.3% · 1.79× | KC · 58.3% · 1.79× | Prior paired quote 1:40:56 PM PT · issued 1:41:11 PM PT · KC YES 1.72× at 10:32:56 PM PT |
| spread | CIN +2.5 · 57.9% · 2.08× | KC -2.5 · 52.6% · 1.89× | Quote 10:32:56 PM PT · issued 10:36:10 PM PT |
| total | Under 47.5 · 56.1% · 2.08× | Over 47.5 · 71.0% · 1.89× | Quote 10:32:56 PM PT · issued 10:36:10 PM PT |

### Los Angeles Chargers at Las Vegas Raiders · 1:05 PM PT

![Saved pregame picks for Los Angeles Chargers at Las Vegas Raiders](games/2026_14_LAC_LV.png)

| Market | Saved score model | Frozen leaders | Source and clock (PT) |
|---|---|---|---|
| winner | LV · 55.0% · 1.56× | LV · 73.5% · 1.56× | Prior paired quote 1:40:56 PM PT · issued 1:41:11 PM PT |
| spread | LAC +3.5 · 56.6% · 1.89× | LV -3.5 · 58.4% · 2.08× | Prior paired quote 1:40:56 PM PT · issued 1:41:11 PM PT |
| total | Under 43.5 · 66.6% · 2.00× | Over 43.5 · 72.5% · 1.89× | Prior paired quote 1:40:56 PM PT · issued 1:41:11 PM PT |

### Los Angeles Rams at San Francisco 49ers · 1:25 PM PT

![Saved pregame picks for Los Angeles Rams at San Francisco 49ers](games/2026_14_LA_SF.png)

| Market | Saved score model | Frozen leaders | Source and clock (PT) |
|---|---|---|---|
| winner | SEA · 75.8% · 1.39× | SEA · 64.8% · 1.39× | Prior paired quote 1:40:56 PM PT · issued 1:41:11 PM PT · SEA YES 1.35× at 10:32:56 PM PT |
| spread | SEA -6.5 · 56.5% · 1.85× | NYG +6.5 · 52.9% · 2.13× | Quote 10:32:56 PM PT · issued 10:36:10 PM PT |
| total | Over 40.5 · 55.8% · 1.96× | Over 40.5 · 57.9% · 1.96× | Quote 10:32:56 PM PT · issued 10:36:10 PM PT |

### New York Giants at Seattle Seahawks · 1:25 PM PT

![Saved pregame picks for New York Giants at Seattle Seahawks](games/2026_14_NYG_SEA.png)

| Market | Saved score model | Frozen leaders | Source and clock (PT) |
|---|---|---|---|
| winner | SF · 71.1% · 1.43× | SF · 77.7% · 1.43× | Prior paired quote 1:40:56 PM PT · issued 1:41:11 PM PT · SF YES 1.39× at 10:32:56 PM PT |
| spread | SF -6.5 · 50.5% · 1.96× | SF -6.5 · 54.1% · 1.96× | Quote 10:32:56 PM PT · issued 10:36:10 PM PT |
| total | Over 46.5 · 51.4% · 1.92× | Over 46.5 · 65.1% · 1.92× | Quote 10:32:56 PM PT · issued 10:36:10 PM PT |

### Buffalo Bills at Green Bay Packers · 5:20 PM PT

![Saved pregame picks for Buffalo Bills at Green Bay Packers](games/2026_14_BUF_GB.png)

| Market | Saved score model | Frozen leaders | Source and clock (PT) |
|---|---|---|---|
| winner | BUF · 65.5% · 1.72× | BUF · 59.8% · 1.72× | Prior paired quote 1:40:56 PM PT · issued 1:41:11 PM PT · BUF YES 1.72× at 10:32:56 PM PT |
| spread | BUF -2.5 · 57.3% · 1.89× | BUF -2.5 · 56.5% · 1.89× | Quote 10:32:56 PM PT · issued 10:36:10 PM PT |
| total | Under 49.5 · 68.0% · 1.92× | Over 49.5 · 69.1% · 2.00× | Quote 10:32:56 PM PT · issued 10:36:10 PM PT |

## Monday, December 14

### Pittsburgh Steelers at Jacksonville Jaguars · 5:15 PM PT

![Saved pregame picks for Pittsburgh Steelers at Jacksonville Jaguars](games/2026_14_PIT_JAX.png)

| Market | Saved score model | Frozen leaders | Source and clock (PT) |
|---|---|---|---|
| winner | JAX · 73.1% · 1.37× | No original issue | NFL score/rest model · paired quote 1:40:56 PM PT · issued 9:45:08 PM PT |
| spread | JAX -6.5 · 51.3% · 1.89× | No original issue | Quote 10:32:56 PM PT · issued 10:36:10 PM PT |
| total | Over 40.5 · 64.3% · 1.89× | No original issue | Quote 10:32:56 PM PT · issued 10:36:10 PM PT |

[Prior 1:41 p.m. Pacific edition](https://github.com/alvaromendizabal/sports-edge-lab/blob/3370dc044c77ccf66f6e2beeeaaf11c50860c75f/tracks/nfl/current/research/v15-20261207-1341/latest-pregame.md) · [The Odds API event markets](https://the-odds-api.com/sports/nfl-odds.html)

[Previous 4:27 p.m. edition](https://github.com/alvaromendizabal/sports-edge-lab/blob/fbdde28adc28b1c0271f8a09819a09ccebf21409/tracks/nfl/current/upcoming-game-cards/README.md) · [4:03 p.m. edition](../research/v15-odds-20261207-1603/README.md) · [Capture and coverage receipt](receipt.json)
