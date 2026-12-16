# Refresh NFL historical standings

Call this offline checker next to `rebuild_records.py` once on intake of each accepted final, correction or run export. Verify receipt authenticity, grades, complete official final IDs and the prior freeze independently. Supply the precommitted registry digest from the trusted manifest. Use a new output path for each event and revision. Pass the prior report after the first edition to enforce append-only final IDs.

```sh
python3 refresh_champions.py nfl-r259-top100.csv.gz official-games.csv grades.csv.gz report.json \
  --registry-sha256 "$FROZEN_SHA256" --event-id "$RECEIPT_REVISION" --previous prior.json
python3 -m unittest test_refresh_champions
```

The registry follows the R259 top 100 CSV schema. Only the 2025 configuration ranks and frozen individual slots identify the roster. FanDuel supplies selection for Polymarket US. Other venues use themselves. Registry replay scores are ignored. Supply confirmed 2026 finals only in the 2026 season of the official games table. The checker pins the original 207 plus PIT–JAX by identity.

Group ledger rows by panel such as `kalshi|native|spread|T1D|causal` or `polymarket_us|main|winner|T5M|causal`. Use main for all except Kalshi. Include every rank and every final exactly once. Use the existing grade fields `panel,rank,model,game,graded,late,correct,direct,control_correct,control,pick,deadline,reason`. Rank means configuration rank. Use True or False, signed team lines or Over/Under totals and the exact verified clock. For unsupported calls set graded to False, leave both correctness fields blank and explain the reason. Never infer reserve forecasts from aggregate scores.

Each mode lists correct out of all finals, decisive grades, exclusions, the control on those grades, and matched hits on the intersection across candidates with grades. Strict excludes late calls. Both modes are historical. Descriptive order uses correct count, graded rate and configuration rank. Ungraded candidates cannot lead. Frozen slots remain unchanged. This command prints the report SHA-256 and does not train, issue, deploy or schedule work. Keep the previous edition until the new export and site pass independent review.
