# NFL Week 13 — saved early clinical research

The self-contained `index.html` displays **14 saved games and 56 selected rows**: two model horizons, each with a margin and total distribution. All rows retain their real issue time, **December 2, 2026 at 07:50:20 UTC / December 1 at 11:50 p.m. Pacific**. They were issued before both nominal horizons and remain provisional. The 90-minute model label does not mean issuance 90 minutes before kickoff.

The latest partial owner invocation recorded **zero new fits, 112 reused fits and zero optimizer calls**. These counts refer to that invocation, not inherited lifetime execution. The early clinical issue completed before a later current-forecast preparation failure. Publishing it does not imply the full owner run or V13 campaign completed.

The four public aliases identify separate selected clinical-lane roles. Selection used exposed 2026 outcomes within the recorded horizon and a distribution-error objective. These are not newly certified global accuracy leaders. The earlier `n222r3` archive remains unchanged, including its selected-head versus point-display distinction.

Expected margin uses **away minus home**. A positive mean favors the away team. Team-win probabilities are saved **uncalibrated score-law marginals**, not an independently calibrated winner model or a Kalshi probability. The home marginal is derived from one minus away-win mass minus exact equality mass before public rounding. Equality is not split, discarded, renormalized, or offered as a selection. The ranges are the respective model's saved 10th and 90th percentiles, not certified coverage guarantees.

Some inherited inputs are not fresh. The supplied issue has **no horizon-matched market adapter**: no current native Kalshi position, executable price, spread pick, over/under pick, or net return is asserted. Model margins and totals do not invent an offered strike.

## Public boundary and publication

`board.json` contains only the authorized selected rounded forecasts, public fixture identities, original clocks, role aliases and explicit status fields. Private recipe strings, feature transforms, model states, source hashes, cloud paths and raw feeds are excluded. The public image manifest hashes only these public artifacts.

GitHub source preparation and hosted deployment are separate. The live host remains **version 94** until a new successful native deployment is independently recorded. This page does not claim it is live at the hosted URL merely because its source is committed. The existing version-94 verification receipt stays unchanged.

The board is usable without fetching external scripts or styles. Opening a linked phone PNG requires the corresponding bundled file or its published source path. All seven 1080 × 1920 sheets preserve both selected model horizons and the original issue clock.

## Rebuild and verify

```bash
python tracks/nfl/current/research/n222r6/build_public.py
python tracks/nfl/current/research/n222r6/render_phone_cards.py
python tracks/nfl/current/research/n222r6/build_public.py --check
node tracks/nfl/current/research/n222r6/verify_saved.cjs
```

The numeric phone renderer uses Pillow and DejaVu Sans. It performs no model fitting, provider acquisition or AI image generation. Browser verification exercises both horizon views, a matchup whose margin direction changes between views, search, presentation-only sorting, missing search results, source-clock details and mobile overflow. The existing NFL browser suite also invokes this check for the local source build; hosted checks retain the observed deployed version.
