# NFL game and run updates

Apply [target construction](../target-construction.md) and this checklist on receipt of each official final, corrected settlement or completed NFL run. Do not launch training, buy data, establish a recurring monitor or shut down the Space to refresh grades.

1. Verify the issuing source, game ID, starting season, schedule revision and official final. For a run verify the completion manifest, inputs, checksums, failures and protocol. Keep each prior cut immutable. Deduplicate by event ID and revision. Record the digest of a superseded correction.
2. Join every original model, reserve, fallback, delegate, vote and control to its own frozen question and clock. Use both exact sides of the venue quote, original line and settlement rule. Record a reason for each gap, including pushes and refunds. No cross-strike grading. Keep missing, late, pending and verified separate. A reconstructed pick never becomes a forward issue.
3. Rebuild from the game ledger. Reconcile unique finals to the schedule and each model’s decisive grades plus excluded final IDs to all finals. Rebuild 108 panels across nine cutoffs, three markets and four venues, team pages, weekly totals, switches, comparisons, matched controls and coverage. Preserve prior selections and label older studies by release and cohort. Append only genuinely unseen signed issues to the forward record.
4. Recheck all switches, model IDs, counts and gap explanations on both the live build and its self-contained download. Verify the approved Stories, Cutback #53, Porcelain default and reset, deep links, Circa and weekly locks. Display the current grading timestamp separately from each forecast clock.
5. Publish the verified public package to GitHub and the NFL site, and regenerate the offline HTML. Advance the site edition sequence in the HTML and its matching nfl-edition.json together. Record the new cohort, event IDs, public record and application SHA-256 values. Read back all surfaces before declaring the update complete. Keep the last good edition on any failure and retry only the failed publication step.
6. The game desk checks for an accepted edition when a visitor opens or returns to the tab. This is a delivery check. The final or run intake still needs to supply an approved release. Do not turn a client refresh into an automated permission to run models.

[View the published example](../../../docs/nfl/v18/game-desk/README.md)

## Keep both training sources on the desk

For all nine deadlines, check the [Kalshi comparison](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=latest&hrank=0&lineup=train-best) and [Polymarket US comparison](https://nfl.janusforecast.com/#tab=week15&source=polymarket_us&cutoff=latest&hrank=0&lineup=train-best). These links open Week 15. Follow the current week as the schedule advances. Keep **DraftKings trained**, **FanDuel trained** and **Best of both** switchable on the same offer. Check spreads and totals on both venues and winners only where paired forecasts are supported. Keep US winner picks on their existing basis until both states and terms have been verified.

Compare each saved state on the original 208 and separately on the latest complete schedule. Show both sources’ 2025 Kalshi scores and their 2026 venue results. Report direct calls, control substitutions, disagreements, game coverage and the calculation time. Switching source cannot change the exchange, deadline or line. Confirm that corrections update the relevant replay ranks without rewriting any historical issues or the original 2025 election.

## Refresh the top 100

At each final or correction, regrade up to 100 frozen models per venue, market and cutoff. Rank the five historical leaders by correct calls over all official finals, then matched accuracy and original rank. Keep validation ranks, earlier locks and independently verified forward records separate. No display rank can alter an election.

Show the latest verified lines first. Label early previews with their observation time and warn that the line can change. Let the reader choose a cutoff and see its actual line, signed sides and payouts. Show the five-model majority only when five picks answer the same question. Show each pick, model record, features and both teams’ histories directly below. Keep older calls with their own lines and dates. Put validation in a separate expandable section. Explain missing picks in plain language.

Run the [champion ledger checker](../../../docs/nfl/v18/game-desk/refresh_champions.md) on accepted grades for each final, correction or run. Confirm the registry digest and preserve the earlier cohort, including PIT–JAX as number 208. Require one row per rank per final. Keep 2025 selection slots fixed. Recompute the descriptive top five by correct calls out of every final, then matched accuracy. Show unavailable reserve grades explicitly. Reconcile all family counts, votes, stacks, unsupported calls and controls before publishing. Preserve the earlier publication when a source or release check fails. Keep the new sequence in the shell and release manifest synchronized.

## Rebuild the legacy five-slot comparisons

Use [rebuild_records.py](../../../docs/nfl/v18/game-desk/rebuild_records.py) at the grade export stage, after confirming each verified final or run receipt. Run once for each frozen registry. The release input is the authenticated NFL game ledger with one row for every final, panel and original slot. The finals CSV must contain only confirmed 2026 finals for this season and any other seasons listed separately. The reference files are the [role manifest](../../../docs/nfl/v18/game-desk/roles.csv) and [208-final result](../../../docs/nfl/v18/game-desk/replay-208.csv).

```sh
python3 rebuild_records.py official-games.csv roles.csv desk-208.csv.gz replay-208.csv
```

For each subsequent edition substitute its final census, frozen role list, graded calls and new destination. Keep the old ledger. Preserve missing calls as rows with a reason and empty results. The checker rejects duplicate or dropped game slots and inconsistent lines. It writes matched control and model results for strict and inclusive panels. Compare these totals to every rendered card before release. This script does not infer grades, issue picks, make network calls or publish an unreviewed package.

## New-game eligibility and reproducible replay

Use the [event regrader](../../../docs/nfl/v18/r260-results/postgame/README.md) with the verified election and official final receipts. A game without a frozen forecast must still increment every panel’s official count. Do not turn a missing call into a loss. Reconcile the All-Pro Panel and model-level fallback counts before publication. A late correction creates a new revision.

Future elections must preserve the original trained pipeline before validation. Store the transformations, fitted parameters, calibration, fallback and ensemble states privately with a versioned input schema and digests. Restore them in a clean process and prove equivalence against the frozen reference predictions. Add new fixtures to the inference ledger without changing fit inputs. At each deadline, require an eligible same-venue pair, as-of features and independent receipt. If any is missing, keep the question unissued. A later preview cannot replace an expired decision.
