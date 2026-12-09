# NFL 2026 forecast accuracy by decision time

This report covers the 193 completed regular-season fixtures through Week 13. The table reports the highest retrospective accuracy across distinct eligible ballots. Each model was graded against the shorter-payout Kalshi control using the same contract choices and quote time. The outright winner market leaves the official tie ungraded. The spread and total comparisons include all 193 final scores wherever a pregame native pair was available.

| Decision time | Market | Model | Kalshi | Accuracy | Reviewed policy |
|---|---|---:|---:|---:|---|
| T-5d · on time first, then earliest later pregame | Winner | 131/192 | 127/192 | 68.23% | Team residual / 0d / 2 / 2 |
| T-5d · on time first, then earliest later pregame | Spread | 107/193 | 88/193 | 55.44% | Earlier-settled weekly team residual selector |
| T-5d · on time first, then earliest later pregame | Total | 110/193 | 100/193 | 56.99% | Error distribution / F / empirical / location / prior 32 / sport 1 / YES 0.50 / inverted sport |
| T-1d · on time first, then earliest later pregame | Winner | 134/192 | 128/192 | 69.79% | Team residual / 0d / 2 / 2 |
| T-1d · on time first, then earliest later pregame | Spread | 112/193 | 103/193 | 58.03% | N202 / original / sport 0.25 / YES 0.4 / max price confidence 0.515 / fixed |
| T-1d · on time first, then earliest later pregame | Total | 121/193 | 93/193 | 62.69% | N202 / inverted / sport 0.75 / YES 0.45 / max price confidence 0.65 / alternate half |
| T-1h · on time first, then earliest later pregame | Winner | 135/192 | 127/192 | 70.31% | Team residual / 0d / 2 / 2 |
| T-1h · on time first, then earliest later pregame | Spread | 122/193 | 110/193 | 63.21% | N231issued / original / sport 1 / YES 0.4 / max price confidence 0.515 / alternate half |
| T-1h · on time first, then earliest later pregame | Total | 122/193 | 111/193 | 63.21% | N202 / inverted / sport 0.75 / YES 0.45 / max price confidence 0.55 / prior logistic |
| T-15m · on time first, then earliest later pregame | Winner | 139/192 | 130/192 | 72.40% | 2025 bank and portfolio / team residual 0d/2/1 / other books: frozen sports selector |
| T-15m · on time first, then earliest later pregame | Spread | 116/193 | 100/193 | 60.10% | Confidence / Alternate-curve half-market / 0.525 / spread / football_control/huber_ridge/calibrated / 3/4 / 1/2 / ORIGINAL / other books: frozen sports selector |
| T-15m · on time first, then earliest later pregame | Total | 122/193 | 101/193 | 63.21% | Confidence / Fixed Kalshi / 0.515 / total / football_control/extra_trees/raw / 1 / 9/20 / INVERTED_NEGATIVE_CONTROL / other books: frozen sports selector |
| T−15m · exact native snapshot | Winner | 138/191 | 129/191 | 72.25% | team-residual / Sensitivity / 0 / 2 / 1.0 |
| T−15m · exact native snapshot | Spread | 115/192 | 99/192 | 59.90% | Confidence / Alternate-curve half-market / 0.525 / spread / football_control/huber_ridge/calibrated / 3/4 / 1/2 / ORIGINAL |
| T−15m · exact native snapshot | Total | 122/192 | 101/192 | 63.54% | total / football_control/extra_trees/raw / 1 / 9/20 / INVERTED_NEGATIVE_CONTROL |

## New score-error results

The new family fits the distribution of earlier forecast errors and reprices that distribution at each selected Kalshi strike. Five location forecasts, two calibrated distributions, three residual weighting rules and two prior strengths were registered before grading. The controls include the unadjusted point forecasts. Each week fitted its parameters using earlier settled fixtures, with 72 hours of embargo from kickoff for final-score features. Every historical candidate remains retrospective. The ranked candidates have 0 independently settled forecasts in this release.

| Source and deadline | Market | New | Previous leader | Kalshi | Weeks better / tied / worse |
|---|---|---:|---:|---:|---:|
| nearest · T-5d · actual | total | 110/193 | 106/193 | 99/193 | 5 / 4 / 4 |
| ontime-first · T-5d · actual | total | 110/193 | 107/193 | 100/193 | 5 / 4 / 4 |
| strict · T-1h · exact | spread | 41/59 | 40/59 | 39/59 | 1 / 7 / 0 |
| strict · T-5d · observed | total | 105/181 | 102/181 | 95/181 | 4 / 5 / 4 |

Replacing every score from each held week onward reproduced 137,280 of 137,280 probabilities in Weeks 4, 8 and 13 at five days and 15 minutes. The test covers every registered setting on the selected contracts at those two horizons. The weekly freeze file lists the historical cutoff, eligible training count and latest admitted market settlement for each fold.

## Reading the files

- **error-top-five.csv** contains up to five distinct pick vectors per market and timing population, with feature descriptions, training method, grade denominator, paired disagreements, direct and fallback counts, and Wilson intervals. Set `roster=combined` for overall reviewed ranks. Set `roster=new score errors` for the registered challengers. The rank is a retrospective selection across the season.
- **error-improvement.csv** compares the strongest new candidate with the previous leader on identical rows and shows the frozen weekly election.
- **error-future.csv** lists eligible upcoming picks from the new family, with source, quote, fit and issue times, the offered ticket and purchased side. A combined rank of one marks a joint incumbent/challenger leader in that time cohort.
- **error-game-picks.csv.xz** contains every game decision underlying the combined top five. The purchased ticker and native side are explicit. A purchase on a second team YES contract remains a YES buy.
- **error-candidate-scores.csv.xz** is the full new candidate grid before removal of identical decision vectors. The three weekly and fold CSV archives preserve the week-by-week comparison, the chronological model nominations and their dated training evidence.
- **winner-ticket-census.csv** counts real native pairs and simultaneous separate team YES tickets, on-time and later pregame prices and ungraded ties. The strict lane admits observed prices through the deadline. The exact lane requires equality with the deadline. The certified native lane additionally uses the owner’s market-wide menu eligibility flag.

Files ending in `.xz` contain UTF-8 CSV. Read them with Python `lzma.open(path, "rt")` or extract with `xz -dk FILE.csv.xz`. The complete executable includes the source, original input clocks and replay hashes.

Source cutoff 2026-12-09T00:12:36.526127+00:00. Forecast issue reference 2026-12-09T00:15:03.521707+00:00. Incumbent ticket-and-time decisions reconciled across ranked panels 63,415.
