# NFL V16: all-cutoff validation review

The sealed review retains **285 official fixture slots** and **193 completed fixtures**. Every market and cutoff keeps the full fixture census; accuracy is reported only on its explicit contract-specific binary graded population.

The native single-ticker winner contract and the separate opposing-team YES design have independent target manifests and controls. The preferred fifteen-minute view uses verified exact state first, otherwise the closest strictly earlier usable observation. It never substitutes a later quote.

## Native same-contract results

| Cutoff | Market | Best reviewed | Strongest ordinary head | Fixed control | Earlier-only weekly | Additional correct for 70% |
| --- | --- | --- | --- | --- | --- | --- |
| T5D | winner | 9/14 (64.29%) | Unavailable | 7/14 | 7/14 (50.00%) | 1 |
| T5D | spread | 96/178 (53.93%) | 85/178 (47.75%) | 80/178 | 79/178 (44.38%) | 29 |
| T5D | total | 100/178 (56.18%) | 99/178 (55.62%) | 95/178 | 95/178 (53.37%) | 25 |
| T1D | winner | 19/27 (70.37%) | Unavailable | 18/27 | 18/27 (66.67%) | 0 |
| T1D | spread | 107/182 (58.79%) | 107/182 (58.79%) | 94/182 | 84/182 (46.15%) | 21 |
| T1D | total | 119/183 (65.03%) | 99/183 (54.10%) | 91/183 | 105/183 (57.38%) | 10 |
| T1H | winner | 19/27 (70.37%) | 18/27 (66.67%) | 18/27 | 18/27 (66.67%) | 0 |
| T1H | spread | 111/185 (60.00%) | 104/185 (56.22%) | 98/185 | 95/185 (51.35%) | 19 |
| T1H | total | 122/185 (65.95%) | 96/185 (51.89%) | 106/185 | 111/185 (60.00%) | 8 |
| T45M | winner | 19/27 (70.37%) | 18/27 (66.67%) | 18/27 | 18/27 (66.67%) | 0 |
| T45M | spread | 110/185 (59.46%) | 101/185 (54.59%) | 101/185 | 100/185 (54.05%) | 20 |
| T45M | total | 118/185 (63.78%) | 92/185 (49.73%) | 103/185 | 109/185 (58.92%) | 12 |
| T30M | winner | 19/27 (70.37%) | 18/27 (66.67%) | 18/27 | 18/27 (66.67%) | 0 |
| T30M | spread | 109/186 (58.60%) | 101/186 (54.30%) | 98/186 | 91/186 (48.92%) | 22 |
| T30M | total | 119/185 (64.32%) | 92/185 (49.73%) | 98/185 | 106/185 (57.30%) | 11 |
| T15_BEFORE | winner | 19/27 (70.37%) | 18/27 (66.67%) | 18/27 | 18/27 (66.67%) | 0 |
| T15_BEFORE | spread | 110/186 (59.14%) | 101/186 (54.30%) | 95/186 | 95/186 (51.08%) | 21 |
| T15_BEFORE | total | 117/185 (63.24%) | 92/185 (49.73%) | 97/185 | 105/185 (56.76%) | 13 |
| T15_EXACT | winner | 134/191 (70.16%) | 130/191 (68.06%) | 129/191 | 128/191 (67.02%) | 0 |
| T15_EXACT | spread | 113/192 (58.85%) | 104/192 (54.17%) | 99/192 | 101/192 (52.60%) | 22 |
| T15_EXACT | total | 121/192 (63.02%) | 96/192 (50.00%) | 101/192 | 109/192 (56.77%) | 14 |
| T5M | winner | 135/192 (70.31%) | 131/192 (68.23%) | 130/192 | 129/192 (67.19%) | 0 |
| T5M | spread | 114/193 (59.07%) | 105/193 (54.40%) | 105/193 | 99/193 (51.30%) | 22 |
| T5M | total | 121/193 (62.69%) | 96/193 (49.74%) | 96/193 | 107/193 (55.44%) | 15 |
| T15_PREFERRED | winner | 135/192 (70.31%) | 131/192 (68.23%) | 130/192 | 129/192 (67.19%) | 0 |
| T15_PREFERRED | spread | 114/193 (59.07%) | 105/193 (54.40%) | 100/193 | 102/193 (52.85%) | 22 |
| T15_PREFERRED | total | 121/193 (62.69%) | 97/193 (50.26%) | 101/193 | 109/193 (56.48%) | 15 |

## Separate opposing-team YES winner design

| Cutoff | Best reviewed | Fixed control | Earlier-only weekly | Graded / finals |
| --- | --- | --- | --- | --- |
| T5D | 123/180 (68.33%) | 119/180 | 120/180 (66.67%) | 180/193 |
| T1D | 127/182 (69.78%) | 121/182 | 123/182 (67.58%) | 182/193 |
| T1H | 128/183 (69.95%) | 121/183 | 123/183 (67.21%) | 183/193 |
| T45M | 128/183 (69.95%) | 121/183 | 123/183 (67.21%) | 183/193 |
| T30M | 129/183 (70.49%) | 122/183 | 122/183 (66.67%) | 183/193 |
| T15_BEFORE | 129/183 (70.49%) | 123/183 | 122/183 (66.67%) | 183/193 |
| T15_EXACT | Unavailable | 0/0 | Unavailable | 0/193 |
| T5M | 129/183 (70.49%) | 123/183 | 123/183 (67.21%) | 183/193 |
| T15_PREFERRED | 129/183 (70.49%) | 123/183 | 122/183 (66.67%) | 183/193 |

## What the new receiving comparison found

The registered receiving comparison retained **123 positive, 565 null and 176 negative** matched age-removal comparisons across the separate design/cutoff/market panels. These counts describe registered comparisons, not new independent games. The accompanying aggregate file compares the best receiving policy with the strongest retained local policy on exactly the same target rows.

The original 48 fits and 96 raw/calibrated variants were reconstructed from authenticated states. No new estimator was fitted. Each candidate supplies its own probability or explicitly labeled decision score, side and registered fallback. Missing contracts stay missing; unavailable feature inputs do not borrow another model’s direct prediction. Private cards preserve exact features, recipe, calibration, source clocks, direct/fallback counts and own ballots.

## How to interpret the ranks

The unrestricted leader and the ordinary unflipped head are separate findings on the same contracts. The top five use distinct full graded ballot patterns. Accuracy sorts first; Brier breaks a tie only when every tied candidate supplies comparable probabilities, followed by the registered stable order. Small exact or certified subsets do not establish whole-season 70% accuracy.

Weekly policies use only earlier weeks with settlements strictly before the earliest five-day deadline and any earlier represented observation. Their retrospective eligibility locks do not manufacture original issues. Future weekly selections are previews until their actual freeze and issue. Season-selected leader previews use their actual selection and issue times.

Reported intervals include Wilson accuracy bounds and paired 2,000-replicate week-block differences against the fixed control. These intervals do not remove current-season search exposure. **Independent forward graded count is 0.** A proven-best future claim is unavailable. The historical nominee remains provisional without complete authentic paired 2024 and 2025 market cohorts.

Every missing final, void/tie, absent quote, unavailable feature input and incomplete menu remains in the separate coverage evidence. The aggregate JSON reports disjoint graded, tied/nonbinary, unpriced, unresolved binary, unresolved eligibility and pending counts. Worst/best accuracy bounds add only known eligible binary outcomes with unresolved settlement; unknown market eligibility and the winner tie are not added to that denominator. Circa remains under its own authentic contest-line ledger.

Scientific receipt SHA-256: `270c0bed0e8336822cb673027ef103eb23aacf0de037f7e7a92f82b0fa2b1e5e`. Independent verification receipt SHA-256: `0ec1550a790261ff077e1edc07e08bcc33f281d1a12b3435c9f515eaec5ac797`.
