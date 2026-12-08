# NFL season census

The runner accepts a privately stored, authenticated paid-source receipt ZIP or the existing NFL owner's subscribed client. It reads the complete NFL event inventory and checks every event for winner, standard spread, standard total and both alternate groups. The source directory keeps raw licensed responses separate from the four derived public CSVs.

## Replay a saved capture

Run from the directory containing this README. Replace the capture path with the owner's private receipt ZIP. The official fixture export, native contracts, derived score forecasts and current issue ledger are in the parent directory. Use the board's actual issue cutoff or a later as-of time to include its rows.

```sh
python3 replay_census.py \
  --snapshot /path/to/private/evidence.zip \
  --official ../official-fixtures.csv \
  --native-contracts ../native-season-contracts.csv.gz \
  --prior-issues ../week-picks.csv \
  --score-projections ../all-upcoming-score-projections.csv \
  --direct-receipts ../week15-direct-event-check.json ../week16-18-direct-event-check.json \
  --output ./checked
```

Pass archived season and provider aggregate grade ledgers with `--history path1.csv path2.csv` to populate their evidence columns. For live operation, replace `--snapshot` with `--owner-pyz /path/to/qualified-native.pyz --owner-sha256 EXPECTED_HASH --private-cache /private/owner-cache`. Add `--archived-ids ../archived-future-provider-ids.csv` to check previous event IDs missing from the unfiltered inventory. The native owner applies its existing subscribed-source credential and credit/backoff controls. `season_paid_pairs.py` decodes same-ticker purchases, sorts the unrounded lower and higher displayed gross payouts, then breaks ties by canonical ticker. `forecast_remaining.py` consumes the original prior-season scoring fit and signed team histories to issue score-only forecasts. `render_season.py` rebuilds the dated season page from exported CSVs and receipts.
