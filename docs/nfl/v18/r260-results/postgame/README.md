# NFL postgame refresh

Run [regrade.py](regrade.py) once for each authenticated final or official score correction. A completed election starts its own output history. This local Python 3.11+ tool uses the standard library and POSIX file locking. It creates historical standings. It makes no network calls, fits, selections, issues, publications or scheduling changes.

## Intake

The operator or trusted event handler must verify the official source, game identity, final status, schedule revision and election completion. Pass the approved SHA-256 digests separately from these files. A digest checks file integrity and cannot authenticate a score provider.

- The election directory holds the sealed R260-style manifest, public validation top 100 and all registered private frozen prediction files. The R260 election manifest SHA-256 is `9206fed7ede417b54d9b2ba27930cc37662f3a51f6b378b6d4b8d792cde55da4`.
- The finals JSON is a complete, accepted 2026 census keyed by official game ID. Every object needs integer `home_score` and `away_score`. The original 207 are pinned by ID and PIT–JAX must appear at 208. Later games also need `status` equal to `final`, `kickoff_utc` and `final_utc` with UTC offsets. Keep prior rows unchanged except for authorized corrections.
- Choose an access-controlled history directory outside the web root. Use a unique receipt ID per revision. Keep the printed receipt digest for the next event.

```sh
python3 -B regrade.py "$ELECTION" "$FINALS" "$HISTORY" \
  --election-sha256 "$ELECTION_SHA" --finals-sha256 "$APPROVED_FINALS_SHA" \
  --event-id "$RECEIPT_REVISION" --previous "$PRIOR_RECEIPT_SHA"
```

Omit `--previous` for the first edition. Add `--correct GAME_ID` for each authorized revision to an existing row. Exact repeat deliveries return the original receipt digest after checking the saved output hashes. Stale parents, missing games, duplicate keys, mismatched hashes, future clocks, changed cutoffs and unauthorized corrections fail closed. Each successful edition appears atomically in a new directory. Earlier editions remain intact.

## Outputs

| File | What it contains |
|---|---|
| `individuals.csv` | 12,000 standings across four venues, three markets and ten cutoffs. Preserve 2025 validation ranks. Filter historical ranks 1–5 for descriptive leaders. |
| `all-pro.csv` | The three votes and every frozen stack, including model family and delegate counts. |
| `games.csv` | One row per final per panel with the original quote clocks, question fingerprint, grade or hold, control, turnout and all pick codes. |
| `receipt.json` | Parent hash, event ID, coverage, per-game and output hashes, grading time and All-Pro order. |

After the leading `P`, each character in the game record represents one pick. Individuals follow validation rank and All-Pro follows `all_pro_order`. Codes 0 and 1 mean direct negative and positive. Codes 2 and 3 mean fallback negative and positive. The outcome and control use the original negative and positive side mapping. Blank grades stay unscored.

Every panel keeps the full final count. Matched accuracy uses decisive grades. Correct per official uses all finals. Ranking uses correct count, breaking ties by frozen validation rank because candidates share the same eligible games. Polymarket US uses FanDuel selection and its own replay prices.

R260 covers 208 game IDs. Later finals enter every R260 panel as `no_frozen_forecast` until a separately verified election supplies eligible calls. Unsigned previews cannot fill these gaps. A trusted intake service, signed forward-issue ledger, release pipeline, website, GitHub and offline readback remain separate. Never expose the private input archive or automatically promote replay ranks.

## Verification

Run `python3 -B test_regrade.py -v`. [The tests](test_regrade.py) include signed spread, push, clock and duplicate-key checks. The integration test additionally requires the protected R260 mirror under `NFL_TEST_ROOT` with `nfl/finished260`, `nfl/r257/finals207.json` and `nfl260/repair/src/finals208.json`. It skips when the mirror is absent. It verifies the baseline, PIT–JAX append, all 12,000 replay rankings and 1,200 combinations against the original report, then checks synthetic correction, repeat delivery, dropped final, future result and uncovered game handling. Test data never enter production.
