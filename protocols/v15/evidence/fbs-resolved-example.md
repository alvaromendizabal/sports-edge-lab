# Texas Tech at Utah · V15 certified spread

**One verified fixture.** The no-floor selector chose Utah −1.5 against Texas Tech +1.5 at **4:45 p.m. Pacific on December 4, 2026**. Utah won 34–33. Texas Tech +1.5 won the spread. The shorter-payout control picked Texas Tech. A retained model subsequently replayed Utah −1.5 and missed. This example establishes one target and settlement. Season-wide V15 accuracy requires the other fixtures.

## Target proof before grading

| Item | Verified value |
| --- | --- |
| Competition, fixture and target | FBS · 401869533 · `V15_T15_SPREAD_MAXIMIN_CERTIFIED_R1` |
| Scheduled start | December 5 at 01:00:00 UTC. Schedule witnessed at 00:16:54.275392 UTC |
| Cutoff | December 5 at 00:45:00 UTC |
| Native contract | `KXNCAAFSPREAD-26DEC04UTAHTTU-UTAH2` |
| YES | Utah −1.5, $0.50 ask, gross payout 2× |
| NO | Texas Tech +1.5, $0.51 ask, gross payout 100/51× (about 1.960784×). The native YES bid was $0.49 |
| Exact V15 asks rank, ascending | `(51/100, 1/2, KXNCAAFSPREAD-26DEC04UTAHTTU-UTAH2)` |
| Exact payout priorities, descending | Lower payout 100/51×, then higher payout 2× |
| Quote provenance | Genuine one-minute close ending at cutoff, retrieved December 5 at 01:12:37.538925 UTC. SHA-256 `3fd5bb4c4b2448cdedf024f157f7f234c8844416c52d8676b62592c4efbd11f4` |

The as-of catalog listed **31 distinct tickers**. Twenty-two had exact pairs at cutoff. The selected pair had a higher ask of $0.51. The next-best exact pairs each had a higher ask of $0.54. Two additional tickers had native state evidence that they were unavailable at cutoff. The remaining seven had authenticated enclosing quote ranges. For each, the higher ask at cutoff could be no lower than the maximum of the minimum YES ask and one dollar less the maximum YES bid.

| Remaining ticker suffix | Lower bound on its higher ask |
| --- | ---: |
| TTU11 | $0.81 |
| TTU12 | $0.81 |
| TTU15 | $0.86 |
| TTU8 | $0.75 |
| UTAH12 | $0.79 |
| UTAH17 | $0.85 |
| UTAH18 | $0.87 |

Every bound exceeds $0.51. Thus all seven lose on the first V15 criterion for every feasible pair, even though their exact cutoff prices are unknown. This recomputation used the original catalog, terms, quote evidence and clocks without model choices or outcomes. The exact quotes and bounds account for all 29 offered contracts. Catalog SHA-256 `756d4e3ec89645fbb981244d6f2ed2676aa6c37e06c91783c4afc94e7fac0c14`.

## Settlement and prediction clock

The contract resolved native NO on December 5 at 05:18:39.114702 UTC. Settlement SHA-256 `660040aa6a1d867688116e5621ef3f3c44f25dfc70d1ecdfae23170eac9377bd`. The deterministic control picked NO because $0.51 was the higher ask. The saved disagreement-CDF model's direct replay picked YES at this same strike. The recorded replay time was **December 6 at 20:03:20.872278 UTC**, after settlement. Its original side-issue timestamp is empty. Count this call only in retrospective results.

The source archive matched the public V158 qualification checksum `55db0f9a3c3ee7fcab2562ffab88b610e05950dcf713cdaadd43303bcb8812d8`. This example reuses its native records under a new selector. The V14 result and original timestamps retain their historical identity.

[Immutable contract, quote and settlement record](https://github.com/alvaromendizabal/sports-edge-lab/blob/bdaa20c6f8d44d38b823903041b3fa0f413ee742/docs/fbs/v14/examples/texas-tech-utah-2026-12-04.json) · [Verified qualification archive receipt](https://github.com/alvaromendizabal/sports-edge-lab/blob/bdaa20c6f8d44d38b823903041b3fa0f413ee742/docs/fbs/v14/research/v158-qualification.json)
