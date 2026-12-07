# NFL Sunday cutoff replay reader

This version rebuilds the 33 winner, spread and total decisions for the 11 games that had reached their cutoff in the December 6, 2026 Sunday snapshot. It reads a previously captured archive entirely offline. The cutoff is the scheduled kickoff minus 900 seconds. Winner markets have no payout floor. For spreads and totals, both unrounded gross reciprocal-ask payouts must be at least 1.86 with no upper cap.

## Inputs

| Input | Identity and use |
|---|---|
| Sunday supplement ZIP | SHA-256 `71cd68b96e72e288d7dee67f2e2b72ba4fcb969cc85302a66e1fbea7a2f6a478`. Contains the custody manifest, native catalog and candle responses, archived selections, settlement records and timestamped official schedule. |
| Original R11 package sources | Owner project package SHA-256 `f78221abed7bd096636b518347d4b3a350be7cbc2eb6edd3dcb33d80685ffee9`. The module imports the original market, score, and issued-distribution implementations. Put this verified source directory on `PYTHONPATH`. |
| R11 return part 1 | SHA-256 `4cd3590552022d9ac47d1bf3256ce92af8175f1341d59e68c6c904e35c090f26`. Combined with the earlier issued-distribution evidence from the verified source directory, this enables probability and model-grade revalidation. |

The authorized project provides the archives and original dependencies. The source-only release consists of this input contract, the reader, the regression tests and a file hash manifest. It contains no original model inputs, saved models, quote archives or credentials.

## Reading the archive

With `PYTHONPATH` set to the extracted R11 source directory, invoke `python t15_sunday_reuse.py "$NFL_SUNDAY_ARCHIVE"` to reconstruct targets and matched market-control grades. To reproduce model picks, add `--r11-part1 "$NFL_R11_RETURN_PART1" --verified-source-dir "$NFL_R11_SOURCE_DIR"`. The module reads its input files without updating them and issues no network requests. It performs no model fits or launches.

The integration function `load_sunday_supplement(path, issued_laws=laws)` returns a dictionary keyed by game ID and market. Use `verified_issued_laws(source_dir, r11_part1)` to obtain independently checked laws. Each record contains the fixture, normalized menu, original target and status, archived pick where available, verified prediction where a law is supplied, and separate model and market-control grades. Missing grades use `None`. The official score joins only after all targets have been sealed. Model grades represent retrospective line selections using forecasts issued before cutoff.

A target requires both native catalog paths with complete pagination and symbol-specific source proof. The reader rebuilds paired closing asks at the cutoff, checks whole-interval floor exclusions against native candle bytes, normalizes contract terms and repeats the original selector. It rejects a changed archive, native body, menu, target or quote binding. A market-control grade requires an official NFL final that agrees with a finalized exchange settlement. A model grade also requires successful repricing of the original pre-cutoff forecast. This snapshot retains open games and targets with missing evidence. Later finals require a separately verified overlay.

## Regression checks

Set the three input path variables in the table above as `NFL_SUNDAY_ARCHIVE`, `NFL_R11_SOURCE_DIR` and `NFL_R11_RETURN_PART1`, then run `python test_sunday_reuse.py -v` with the same `PYTHONPATH`. The tests verify genuine grades, archive and raw-body corruption, an absent historical catalog, a changed opposing purchase ask, and missing model provenance. In the pinned snapshot, 28 targets selected a contract, three menus proved no qualifying pair, and two decisions remained unresolved. Seven winner, six spread and five total selections had both final sources at capture.
