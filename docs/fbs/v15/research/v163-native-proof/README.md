# Historical native contract proof

The December 6 KacData catalog covers 9,312,241 entries. Among 2,065 candidate 2026 ticker records checked against native event identity and catalog date range, 1,882 matched (791 spreads, 1,000 totals and 91 winner contracts). The October 24 FBS order-book object required archival credentials and returned HTTP 401. The seven-series public sample included NFL and MLB and had no FBS series. These catalog matches supply zero historical asks or settlement grades.

[Catalog count, SHA-256 and date-range audit](archive-catalogue.json) · [Native batch source retry](../v162-production/after-production-retry.json)

## Native evidence for rivals at the original cutoff

The audit checked 313 native rival contracts. Official historical bid and ask extrema bounded the possible T−15 quotes for 266 of them. For the other 47, the source supplied no qualifying interval. The evidence changed 69 menus and certified the highest lower-paying native pair for 9 additional fixture markets. The selected pair already had both asks at the exact original cutoff. The enclosing interval limits a competing quote if executable depth existed. The interval itself supplies no fill and no exact pair.

For Houston–Utah on October 24, 2026, the native Over and Under 57.5 asks at T−15 were $0.50 and $0.51. The last rival with a possible better pair was 75.5. The historical quote bounds placed its NO ask at $0.84 or higher, so that rival could not produce a higher minimum gross payout. The fixed model and the matched Kalshi control both picked Under 57.5 and both were correct.

| Season | Market | Newly certified native ticker | Exact cutoff UTC |
|---|---|---|---|
| 2025 | total | `KXNCAAFTOTAL-25NOV22MERAUB-50` | 2025-11-22T18:45:00+00:00 |
| 2025 | spread | `KXNCAAFSPREAD-25NOV08TLSAFAU-FAU3` | 2025-11-08T19:45:00+00:00 |
| 2025 | total | `KXNCAAFTOTAL-25NOV08TLSAFAU-62` | 2025-11-08T19:45:00+00:00 |
| 2026 | total | `KXNCAAFTOTAL-26OCT24HOUUTAH-58` | 2026-10-25T02:00:00+00:00 |
| 2025 | total | `KXNCAAFTOTAL-25SEP20NIUMSST-49` | 2025-09-20T20:00:00+00:00 |
| 2025 | total | `KXNCAAFTOTAL-25SEP20WYOCOLO-44` | 2025-09-21T02:00:00+00:00 |
| 2025 | total | `KXNCAAFTOTAL-25AUG28NEBCIN-51` | 2025-08-29T00:45:00+00:00 |
| 2025 | total | `KXNCAAFTOTAL-25AUG28ECUNCST-61` | 2025-08-28T22:45:00+00:00 |
| 2025 | spread | `KXNCAAFSPREAD-25OCT25ULLTROY-TROY7` | 2025-10-25T22:45:00+00:00 |

[All newly certified contracts, selected-source fingerprints and menu digests](native-bound-summary.json) · [Qualification fixed and matched scores](../v163-qualification/README.md) · [Recovery checks](recovery-checks.json)

## Newly certified settlement results

The market selection was sealed before final scores were joined. Seventy potentially superior rivals were ruled out across both seasons. This table grades only the nine newly certified fixture markets.

| Season | Market | New grades | Fixed model correct | Matched Kalshi correct |
|---|---|---:|---:|---:|
| 2025 | spread | 2 | 1 | 1 |
| 2025 | total | 6 | 5 | 6 |
| 2026 | total | 1 | 1 | 1 |

[313 rival contracts and revised bounds](checked-rivals.csv) · [Nine settled targets and side-by-side results](settled-new-targets.json)
