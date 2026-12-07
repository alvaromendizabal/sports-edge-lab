# NBA V15 spread check on seven previously graded games

The December 5 NBA V14 handoff had seven graded 1.86-floor spreads. This check revisited all seven at their official scheduled tipoff minus 900 seconds. Selection used the two exhausted native catalog partitions and exact T−15 paired asks, with the V15 no-floor ranking. The sample was selected by the earlier V14 filter and excludes other season fixtures.

| V15 comparison | Selected / audited | Market control correct | Wrong | Accuracy |
| --- | ---: | ---: | ---: | ---: |
| Best observed T−15 pair | 7/7 | 4 | 3 | 57.14% |
| Market-wide best proven | 6/7 | 3 | 3 | 50.00% |

The six certified games each had paired quotes for all 33 active native contracts. Philadelphia–Orlando had exact pairs for 31 of 33 contracts. Its two missing prices leave the market-wide ranking open under this check. The control chooses the shorter gross payout and uses native NO on a tie. Each control grade was checked against native finalized settlement and the final score. Reaching at least 70% requires one additional correct call on the seven observed pairs and two on the six certified pairs.

For Utah at Memphis, official NBA game ID `22600089`, scheduled tipoff was October 22, 2026 at 00:00 UTC. The cutoff was October 21 at 23:45 UTC (4:45 p.m. Pacific). The verified V15 contract was `KXNBASPREAD-26OCT21UTAMEM-MEM2`, Memphis −1.5 versus Utah +1.5. The shorter-payout control selected Memphis. Memphis won 123–103 and native YES settled. All 33 contracts had exact cutoff pairs.

Milwaukee–Miami changed strikes, from Miami −12.5 under V14 to Miami −11.5 under V15. The December 5 control was 5/7 on the V14 lines. A V14 model vote at the old strike cannot transfer to the new one. Reprice the saved, time-valid score distribution and verify its orientation and original transforms. Trained-model V15 accuracy on this sample and full-season V15 NBA accuracy are unavailable from this check. The check performed no new fits.

The schedule trace was the December 5 full-fixture ledger, whose selected games carry the prepublished official-game-ID/team/time match. For the Memphis example, native live and historical catalog response hashes were `f2bb8cafebac08ec24b4e25c9d39af1f0cd907ccdf9be5b23a316af2b48da49a` and `50699ea1db13415ea46ec367dcfa58decd9660083271c5dc061561f38337fbac`. The native event candle response hash was `1fbf11296147a80c71d32269269b2eafdaf9c4c2f302b5c1b54c59e29e7689c6`. [Kalshi native event candle endpoint](https://docs.kalshi.com/api-reference/events/get-event-candlesticks)
