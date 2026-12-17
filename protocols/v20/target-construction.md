# Game coverage, two clocks and records

## One question, two tracks

Keep all 108 questions per game. Use winner, spread and total at Kalshi, DraftKings, FanDuel and Polymarket US for T−2d, T−1d, T−2h, T−1h, T−45m, T−30m, T−15m, T−10m and T−5m. Two tracks generate separate forecasts on one common target ledger. Keep [target construction](../v19/target-construction.md), signed lines, predicates, both payouts, revisions, closes and settlement rules. Preserve the 44 previously approved exclusions only on their affected training pairs. Report new gaps with exact identities and support.

**Quote time** shows when the displayed pair was actually confirmed. Use exact or latest eligible earlier prices, never a synthetic pair. Show cutoff, venue, time zone and age. An approved later price has its own actual decision time. A missing timestamp stays unknown. **Prediction time** shows when the model calculated its pick, even hours or months later. Keep the model’s actual calculation or batch-completion clock, publication time and verified issue receipt separately. A later calculation on the historical offer is allowed. Label it retrospective. Never backdate it or turn it into an on-time forecast.

## Information available at the cutoff

Rebuild only changed dependencies. Follow the [feature rules](../v19/features.md). Require genuine availability by the target time for every quote, report, weather forecast and injury update. Test wind and gusts with passing depth, rain with ball security, temperature with pace, roof status, injury replacements, line movement, price changes and opponent matchups. Learn earlier market and model errors from prior settled out-of-fold training predictions. For in-game fluctuations, use only eligible earlier games with verified clocks and lagged summaries. The target game’s in-play path, closing data after the cutoff, revised forecasts and final result are prohibited pregame inputs. Verify each family with matched removal tests.

## Every model and week

Store an immutable prediction record for every model, game, market, cutoff and offer. Retain the track, book, state identity, week, home and away teams, chosen side, signed line, price time, prediction time, score, grade, fallback and evidence class. Keep official weeks, flex updates, byes, postseason and cross-year identity.

At each model, make every week selectable. Show wins, losses, pushes or voids, unresolved and missing games, graded accuracy, correct over official finals, market comparison and season-to-date record. A bye or pending game contributes no loss. Never sum the same game across deadlines or tracks. Rebuild from individual decisions after corrections.

On each team’s model history show the selected team and **the signed handicap it took**. For example, a home favorite −3.5 and its opponent +3.5 are opposite offers. If the pick was the opponent +3.5, keep that pick and sign on both teams’ pages. Show the final, covered or missed by how many points, W/L or settlement exception, and running record. At pick’em show PK. For totals show Over or Under and the actual threshold. For winners show the contract and chosen side. Exclude the selected game and later outcomes from earlier history. Preserve the same model when ranks change.
