# NFL transfer of earlier team scores and neighboring alternate lines

The native price curve estimated totals better than the recent score history. The earlier-week selector picked 102/192 exact-T−15 totals, against 101/192 for Kalshi. On spreads it picked 96/192 against 99/192. The selector never used a current-week settlement. Neither difference is resolved by the week-resampled 95% interval.

| 2026 market | Earlier-week selector | Same-contract Kalshi | Highest reviewed fixed rule | Previously verified ordinary leader |
|---|---:|---:|---:|---:|
| Spread, all observed | 97/193 | 100/193 | 103/193 | 116/193 |
| Spread, exact T−15 | 96/192 | 99/192 | 102/192 | 115/192 |
| Spread, market-wide certified | 88/178 | 91/178 | 94/178 | 108/178 |
| Total, all observed | 102/193 | 101/193 | 107/193 | 112/193 |
| Total, exact T−15 | 102/192 | 101/192 | 106/192 | 111/192 |
| Total, market-wide certified | 90/175 | 89/175 | 94/175 | 101/175 |

The reviewed spread rule required agreement between the signed native strike curve and each team's earlier scores. On exact spreads it improved nine Kalshi misses and gave up six Kalshi wins. Three curve variants tied at 106/192 exact totals. The pure curve won 26 disagreements and lost 21. The half-market curve won 14 and lost nine. The pure recent-score tail scored 94/192 spreads and 92/192 totals. No independent issue supports a promotion for any study arm. Exact weekly accuracy had 95% Wilson intervals of 43.00–57.00% for spreads and 46.07–60.05% for totals.

The transfer revisits registrations from NCAA men, NCAA women and FBS. Each prior needed a dated NFL Game Center final plus two different native market responses whose spread and total settlements independently agreed with that game's numerical score. Every witness had to be available before the weekly freeze, at least 48 hours after kickoff. Of 193 checked original Game Center files, 192 contained a final. We recovered 179 distinct three-source prior games. The attached exception ledger names the other 14. All 193 fixtures still received held spread and total decisions. The recent-score rule used at most eight prior games per team and five league prior observations. The price curve excluded the selected strike and interpolated from its two nearest native strike neighbors using the earlier NFL playoff distribution. The native strike archive covers 191 of the 193 fixtures. Missing inputs triggered each rule's registered market fallback.

The eight fixed candidates and one earlier-week chooser produced 3,474 held decisions and 54 matched scorecards. Reversing the November 30 week's outcomes and changing its numeric scores preserved all 252 decisions for that week. Original issued votes were accepted only with matching signed contracts and by-cutoff issue clocks. The expanded study used no new model fits or historical API credits.

The owner's private replay archive includes the input projection and Python source. Run `python3 replay.py --evidence evidence.json.gz --output checked` to rebuild the scorecards and locks from the signed projection.

[All scorecards](scorecards.csv) · [Weekly locks](weekly-locks.csv) · [Historical witnesses](triangulated-scores.csv) · [Missing witnesses](missing-witnesses.csv) · [Registration](registration.json) · [Verification](verification.json)

## Other registered transfers tested in this review

The NBA/NCAA mandatory weekly selector compared 23,913 archived NFL candidates across the three markets. On exact contracts it reached 136/191 winners, 104/192 spreads and 96/192 totals when it could use the later pregame inputs of the chosen component. The earlier-season phase comparison replayed five fixed price curves on 415 contracts from the 2025 season. All regular-season, playoff and equal-phase selectors returned the matched control. The fixed archived curves used the market on every 2025 contract. [NBA/NCAA mandatory weekly selection](../mandatory-weekly/README.md) · [Prior-season phase comparisons](../prior-phase/README.md)

Among ordinary reviewed settings, NFL season highs remain 138/191 winners, 115/192 spreads and 111/192 totals at verified exact T−15. Kalshi recorded 129/191, 99/192 and 101/192. Model-only / Kalshi-only wins were 11/2, 45/29 and 48/38 respectively. The original earlier-week NFL winner selector recorded 137/191, winning nine disagreements and losing one. The diagnostic totals reversal was 122/192 after choosing the setting in hindsight and 106/192 under its earlier-week selector. Its direction was proposed after examining the season. There is no independently proven best model. [Observed, exact and certified standings with paired counts](../verified-nfl-reference-standings.csv) · [Disposition of the 176 source register entries](../challenger-inventory-176.csv)
