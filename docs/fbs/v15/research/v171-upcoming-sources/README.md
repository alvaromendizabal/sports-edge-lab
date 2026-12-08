# FBS upcoming market coverage

The Odds API reported 41 of 41 named FBS games. The current check finished Dec 07 at 08:21:28 PM PST. All prices were requested with `bookmakers=kalshi`. Both standard and alternate spread and total markets were included.

The dated board has 41 winner picks, five spreads and one total. At the time of the check the subscription returned zero live two-sided pairs. The latest usable saved observations retain their original quote and issue times.

[Current weekly picks and original clocks](../../forward/subscribed-owner/editions/ad9b92a8660aace4bce4040ea1140a4ff4afae08877047de67ab99a29c7c79dd/README.md)

## Earlier event-level books

Across 40 fixtures, 76 missing spread and total markets received individual historical event-level checks. These returned 11,320 responses (9,350 event snapshots and 1,970 requests where the event was unavailable at that time). The source returned 0 raw outcomes for these missing markets and 0 additional usable market pairs.

Requests cover each five-minute cutoff from 2026-12-07T07:50:59+00:00 through 2026-12-08T02:45:59+00:00, plus three-hour samples back to 2026-11-30T15:50:59Z and the latest archive time. A snapshot may report an empty Kalshi menu even when the event is listed. The register gives the actual returned snapshot time, status and raw response digest for each successful request. Historical requests returning HTTP 404 are counted separately. Earlier unsampled timestamps remain outside this check.

[Every missing market](upcoming-missing-markets.csv) · [Request register CSV, gzip](subscribed-request-register.csv.gz) · [Counts and as-of times](forward-source-result.json)

## Remaining official schedule

All 48 remaining ESPN fixture IDs and kickoff times match the owner calendar. Forty-one games have both participants. Four CFP quarterfinals have one participant announced. The semifinal and championship slots await both participants. The NCAA feed has 50 individual listings for 45 of these fixtures, including five duplicate listings. ESPN carries the other three playoff slots. Navy at Army is the only game on the December 7–14 Pacific schedule.

[Every fixture with NCAA and ESPN identifiers](official-upcoming-fixtures.csv) · [Ten official schedule receipts](official-fixture-check.json)
