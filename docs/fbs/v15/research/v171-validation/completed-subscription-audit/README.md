# The three missing observed markets

All 901 fixtures have final scores. Two games lack a paired spread, and one lacks a paired total. The Odds API subscription was queried for each event’s standard and alternate lines with `bookmakers=kalshi`. Each fixture received 2,017 five-minute checks covering the seven days through its verified T−15. Those 6,051 requests returned zero prices in the requested markets and used zero subscription credits.

| Fixture | Missing market | Event snapshots returned | Event unavailable at that time | Two-sided pairs |
|---|---|---:|---:|---:|
| Houston Christian at North Texas | spread | 1359 | 658 | 0 |
| Samford at UAB | spread | 1099 | 918 | 0 |
| North Dakota State at Sacramento State | total | 1838 | 179 | 0 |

Durable receipt SHA-256 `c1557bab130631838ebce42f9b7d689b14b98475289c154a459428441e1e2666`. Earlier timestamps outside these seven days remain outside this check.

[Per-fixture times and counts](summary.json) · [All 6,051 requests](requests.csv.gz) · [Native and subscription coverage](../README.md)
