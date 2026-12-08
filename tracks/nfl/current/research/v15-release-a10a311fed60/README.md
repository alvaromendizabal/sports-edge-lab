# NFL owner release after the Dallas–Seattle final

[Download the verified offline dashboard, all 16 card images, 993-grade ledger and Python driver](https://github.com/alvaromendizabal/sports-edge-lab/raw/refs/heads/main/tracks/nfl/current/research/v15-release-a10a311fed60/NFL_V15_Week13_Validation_and_Cards.zip) · [Verify the dashboard ZIP checksum](board-bundle-sha256.txt)

[2026 validation on every completed fixture](../v15-weekly-expert-aggregation-20261207/README.md) · [Weekly cards](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/) · [Cold qualification log](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/qualified-release/cold-progress.html) · [Warm qualification log](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/qualified-release/warm-progress.html)

Run the installed command in your NFL owner SageMaker terminal.

```bash
python3 /home/sagemaker-user/nfl_v15_a10a311fed60.py --run-owner
```

The driver verifies the executable’s SHA-256 before launching. The owner program starts with the newest verified checkpoint and saved forecasts, obtains new Kalshi prices through The Odds API including alternates, completes available work and exits. The worker ceiling is 42, the compute budget is $200 and the wall limit is 1,380 minutes.

| Native SageMaker qualification | Cold | Warm |
|---|---:|---:|
| Stages completed | 7/7 | 7/7 |
| Named substages completed | 38/38 | 38/38 |
| Scientific jobs completed | 3,588/3,588 | 3,588/3,588 |
| Scientific jobs reused | 346 | 3,585 |
| New scientific jobs | 3,242 | 3 |
| Scientific jobs failed or outstanding | 0 | 0 |
| Returned files verified | 3,547/3,547 | 3,547/3,547 |

The warm run reused all six studies and reproduced their 29 output files. The six studies contain 4,773 scorecards. The driver’s offline audit passed, the valid executable passed and an intentionally modified archive was rejected. Twelve price and settlement checks, plus 17 cache and input checks, passed. Calibration and forecast correctness were graded on held games. The independent forward record covers one game. [Native qualification receipt](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/qualified-release/receipt.json)

The most recent production checkpoint was `20261208T041414Z-bdd5f2e446`. Its 4,716 files were verified. Cold and warm qualification ran separately in the same SageMaker Space. The production main remains owner-launched. Run `python3 /home/sagemaker-user/nfl_v15_a10a311fed60.py` for the offline audit and `python3 /home/sagemaker-user/nfl_v15_a10a311fed60.py --check-owner` for the integrity check.

Executable SHA-256 `a10a311fed6086a0b9d3d8c3ae636ff4c7a8041244d5da438f4c594fa977ca51`. Portable driver SHA-256 `845716f95278a11102394d2c7039e6eb5c98e5027beafc303c0859ded2eef2ca`.

[All historical missing fixture-markets](../v15-weekly-expert-aggregation-20261207/missing-games.csv) · [Registered challenger scorecards](../v15-weekly-expert-aggregation-20261207/all-matched-comparisons.csv.gz) · [NCAA five-minute quote supplement](../v15-three-season-held-scores-20261207/ncaa-receiving-results.md)

[Download the verified portable Python execution code](nfl_v15.py)
