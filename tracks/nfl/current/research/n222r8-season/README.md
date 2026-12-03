# Recovered R8 full-season selected forecast replay

The complete 272-game manifest retains 179 saved completed outcomes and 93 upcoming games. Selected winner accuracy is 113/179 (63.12849%); the actual tie remains in the denominator without correct-win credit. Margin MAE is 9.559761879951244 and total MAE is 11.007866642650013, computed from original unrounded forecasts before public display rounding.

This is retrospective reconstruction with prior 2026 exposure. It is not untouched test performance or original pregame issuance. Selection used 2024/2025. Each game retains its source cutoff; 11 clocks equal kickoff and no original nominal-horizon validation is claimed. The latest cutoff applies to the saved Week 13 context, not every historical row.

All native winner/spread/total fields remain unavailable: 816 missing game–target cases. No sportsbook line is substituted. This publication performs zero model inference, fits, source refreshes or trades.

Static verification is `node verify_saved.cjs`. The browser verifier exports an async function accepting `{browser,output,url,reportLabel}` and covers 1440px/390px, filters, search, tie treatment and overflow. A prepared verifier is not a hosted verification receipt.
