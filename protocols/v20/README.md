# Janus Forecast · V20 NFL

[Short prompts](short-prompts.md) · [NFL directive](nfl/owner.md) · [Training and ranking](venue-models.md) · [Coverage and clocks](target-construction.md) · [Release checks](acceptance.md)

**Which eligible model got the most calls right on the same 2026 games at this deadline?** Put that model and its pick first. Include both training windows, both sportsbook sources for the exchanges and all supported historical candidates. Show the original model’s actual record, even if the model was created after the games. Explain when a retrospective leader cannot produce a new pick.

| Track | Train by NFL season start | Validation | 2026 evidence |
| --- | --- | --- | --- |
| A · through 2024 | 2020–24 | 2025, 285 games including playoffs | Exposed replay for the showcase. Keep the frozen 2025 selections. |
| B · through 2025 | 2020–25 | 2026 to date, starting with 208 finals | Same 2026 grades used for validation and the showcase. No independent test yet. |

V20 changes the [NFL rules](../v19/nfl/owner.md) for the second track, cross-track ranking, two visible timestamps, weekly and team histories, and the preferred host. Retain all compatible V19 requirements and every dated result under its original rules. Other competitions stay on their existing protocols. A specification is a requirement for future work, not evidence that an experiment has run.
