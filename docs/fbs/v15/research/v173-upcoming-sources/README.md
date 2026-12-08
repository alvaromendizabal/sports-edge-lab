# FBS upcoming market coverage

The Odds API reported 41 of 41 named FBS games. The current check finished Dec 07 at 10:29:36 PM PST. All prices were requested with `bookmakers=kalshi`. Both standard and alternate spread and total markets were included.

The dated board has 41 winner picks, five spreads and one total. At the time of the check the subscription returned zero live two-sided pairs. The latest usable saved observations retain their original quote and issue times.

[Current weekly picks and original clocks](../../forward/week.md)

## Earlier event-level books

Across 40 fixtures, 76 missing spread and total markets received individual historical event-level checks. These returned 20,130 responses (17,403 event snapshots and 2,727 requests where the event was unavailable at that time). The source returned 0 raw outcomes for these missing markets and 0 additional usable market pairs.

For each event, requests cover every five-minute archive point from the last observed prelisting absence before its first successful response to the archive close at 2026-12-08T06:25:59+00:00. Each market row gives its individual start and end times. In addition, three-hour early checks extend back to 2026-11-30T15:50:59Z. The register includes the actual returned snapshot time, status and raw response digest for each successful request. Historical requests returning HTTP 404 are separately identified. Earlier unsampled timestamps remain outside the measured interval.

[Every missing market](upcoming-missing-markets.csv) · [Request register CSV, gzip](subscribed-request-register.csv.gz) · [Counts and as-of times](forward-source-result.json)

## Remaining official schedule

All 48 remaining ESPN fixture IDs and kickoff times match the owner calendar. Forty-one games have both participants. Four CFP quarterfinals have one participant announced. The semifinal and championship slots await both participants. The NCAA feed has 50 individual listings for 45 of these fixtures, including five duplicate listings. ESPN carries the other three playoff slots. Navy at Army is the only game on the December 7–14 Pacific schedule.

[Every fixture with NCAA and ESPN identifiers](official-upcoming-fixtures.csv) · [Ten official schedule receipts](official-fixture-check.json)

## Pregame score projections

Pregame football forecasts cover all 41 named fixtures. The game sheet lists the model's expected home and away scores, home scoring margin, total points and winner probability. It also gives the spread or total pick and original quote and issue times wherever The Odds API returned a two-sided Kalshi line. Empty cells identify the 36 missing spreads and 40 missing totals. Seven postseason slots still await opponents.

The saved score distributions reproduced all 47 previously issued subscription picks, including their sides and exact probabilities. The score projections are ungraded. A projected margin or total does not constitute a quoted contract.

[Game projections and original clocks](game-projections.csv) · [Replay counts and owner digest](projection-verification.json)

This check extended the previous 19,730 event lookups with 400 more five-minute lookups. Those additional lookups returned 0 qualifying pairs and used 0 subscription credits.
