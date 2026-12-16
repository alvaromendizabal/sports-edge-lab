# NCAA Division I women’s basketball · V19 execution prompt

[Owner guide](owner.md) · [Target rules](../target-construction.md) · [Venue rules](../venue-models.md) · [Site maintenance](../site-maintenance.md) · [All prompts](../short-prompts.md)

[Kalshi](../kalshi.md) · [Line inputs](../line-inputs.md) · [Features](../features.md) · [Algorithms](../algorithms.md) · [Injuries](../injuries.md) · [Stories](../stories.md)

Copy this block into the matching project chat.

```text
Follow https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v19/ncaaw/owner.md, https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v19/target-construction.md and https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v19/venue-models.md in full.

Resume Division I women’s basketball only in ~/Janus/ncaaw/. Keep independent IDs, fits, locks and grades. Include small programs, neutral sites, conference tournaments and national postseason. Check jobs, apply V57 and refresh stale data and features.

Kalshi first. Archive winner, spread and total for every game on Kalshi, DraftKings, FanDuel and Polymarket US at T−2d, T−1d, T−2h, T−1h, T−45m, T−30m, T−15m, T−10m and T−5m. Use exact or latest eligible earlier pairs. Record approved later decisions separately at their actual times. Freeze coverage by season, venue, market and cutoff. Obtain approval for unresolved training gaps before fitting. Recheck before selection.

Train 2020–21 through 2024–25 with expanding 2022–24 folds by starting year. Train each book on itself. Add eligible native history to DraftKings for Kalshi and FanDuel for Polymarket US. Compare both books separately and together, native-only and pooled sources. Audit global Polymarket separately. Combine sport features with exact predicates, signed lines and both payouts. Test movement, freshness, interactions, out-of-fold errors, opponent matchups, injury ablations, pace, opponent-adjusted efficiency, rotations, travel, rest, sparse data and venue effects.

Rebuild changed targets and dependent fits. Attempt 28 methods. Tune 25+ distinct scikit-learn algorithms per spread and total plus five external families. Test compatible subsets, stacking and three votes.

Save all fitted states before validation. For Polymarket US, validate and select exclusively on Kalshi 2025–26. Label that basis. Test only on Polymarket US 2026–27. Other venues use their own prices. Freeze models, policies, delegates and cutoffs before testing. Never refit. Beat each venue and target 75% per market.

Regrade up to 100 frozen models per venue, market and cutoff after each final. Separate historical leaders, validation ranks and signed forward picks. Show correct over all finals, matched controls, five switchable leaders, features and team histories. Verify picks, results and failures on ncaaw.janusforecast.com, GitHub and offline. Preserve approved Stories, Cutback #53 and Porcelain default/reset.

Apply site maintenance at https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v19/site-maintenance.md on each authorized refresh. Preserve the existing layout. Show descriptive names and dates. Keep run numbers, model versions, internal IDs and pipeline labels private.

Verify cost and worker limits. Use all qualified cores. Report leaders, inputs and progress every 10–15s. Create no unattended jobs. Qualify, upload and return one SHA-256-guarded command. I launch the main. Launch only if I explicitly delegate this run.
```
