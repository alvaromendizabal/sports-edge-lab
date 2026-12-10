# The actual current NFL winner policy, on historical contracts

The dashboard's unchanged winner source rule grades **139/192 correct (72.40%)**, versus **130/192 (67.71%)** for the fixed shorter-payout control on the same selected contracts. All **193 completed fixtures** have an authenticated price at or before T−15; one tied game remains ungraded. The paired comparison contains 11 model-only correct decisions and two control-only correct decisions.

This is retrospective validation of the actual publication rule. Its complete mixed-contract population is **not labeled exact or certified**, and its independent forward graded count is **zero**. A 72.40% observed historical result is not a guarantee of future accuracy.

[Current selected recipes by week](../../upcoming-game-cards/weekly-matchups.html?basis=active&winner=hybrid) · [All 193 winner contracts](../../upcoming-game-cards/winner-recency-evidence/all-fixtures.csv) · [Independent verification](../../upcoming-game-cards/winner-recency-evidence/independent-verification.json)

## What the dashboard actually selects

The `owner_issues()` normalizer uses the two-team-YES forecast only when that forecast has an issued choice and its quote is at least as recent as the native winner quote. Otherwise it uses the native forecast. Equal quote times prefer the two-team-YES forecast. This source rule was already present; this audit does not change it.

The two purchase designs remain explicit:

- **Native YES/NO:** buy either side of one native Kalshi winner ticker.
- **Two team YES tickets:** compare two independently purchasable team YES contracts, then purchase YES on the selected team's ticket. A logical second-side choice is still an actual YES purchase.

Both use `winner/team-residual/half0-shrink2-mult1` and the actual native issuer's earlier-settled weekly training state. The source choice is conditional on the authentic quote clocks. It is therefore incorrect to construct the historical policy by simply combining the 132-correct pure two-team-YES result with nine native fallback games.

## Keep the populations separate

| Record | Priced | Model correct / graded | Same-contract control | Timing and design |
|---|---:|---:|---:|---|
| Actual source-recency policy | 193 | **139/192** | 130/192 | Mixed native and two-team-YES, at or before T−15 |
| Pure native with the same issuer locks | 193 | 139/192 | 130/192 | Native YES/NO, at or before T−15 |
| Exact native subset | 192 | **138/191** | 129/191 | Exact T−15 native YES/NO |
| Pure two-team YES with inherited issuer locks | 184 | **132/183** | 123/183 | Two-team YES, at or before T−15 |
| Preserved pure two-team-YES audit | 184 | **132/183** | 123/183 | Separate conservative earlier-settled locks |

The historical source predicate selects **192 native books and one two-team-YES book**. Dallas–Seattle is the single two-team-YES choice: its quote at `2026-12-08T00:15:36Z` is newer than the native quote at `2026-12-07T21:40:56Z`. Both precede the T−15 target at `2026-12-08T01:00:00Z`. Both designs select Seattle, so the hybrid and pure-native aggregate scores happen to agree despite buying different contracts on that fixture.

The exact, certified native component has 191 graded games. Those component flags do not certify the remaining two-team-YES contract or the entire mixed policy. The dashboard exposes the full population and its source components separately.

The two pure two-team-YES rows also share a score without sharing identical ballots. Repricing with the inherited native issuer locks changes the Week 3 Minnesota–Tampa Bay and Philadelphia–Chicago directions relative to the preserved conservative-freeze audit. One gain and one loss leave the total at 132/183. Each record retains its own training-state, input and population identities.

Historical source availability differs from the upcoming board. A future issue can contain mostly two-team-YES quotes even though the historical recency rule selected mostly exact native quotes. The current issue bridge checks the actual published choices and input identities; the historical source mix is shown so that this difference remains visible.

## Weekly states and original clocks

The registration was frozen before replay. The audit binds 330 genuine historical training rows to the verified native ledger, reconstructs 13 weekly training states, matches 377 candidate probabilities to the actual owner implementation, and checks the exact source predicate on all 193 fixtures. Each training outcome comes from 2025 or a strictly earlier 2026 week and settled before its corresponding training freeze. Mutating excluded outcomes leaves the states unchanged.

The current recipe is evaluated retrospectively. An earlier training-state freeze does not mean that a globally reviewed recipe was originally selected before that historical week. The all-weeks view labels these current-policy replays separately from the preserved original forecast records.

Where the underlying source forecast has an original issue receipt, that clock is retained as **archived source forecast issue**. It is not relabeled as an issue time for this current recency-policy replay. The current retrospective `issue_utc` remains empty. Later source retrieval, quote time, training freeze and audit completion are separate clocks.

## Source identity and verification

The policy validation identity is `8d4ddd4878f7bf3c5f113caba927c7448bea5970515da1e4876ebf58b8a12e50`. The independent verifier checks every selected contract, side, quote, payout, settlement and control. The exact `owner_issues()` function text and syntax tree have separate hashes, so unrelated page styling changes do not silently alter the audited selection rule.

The owner `season-picks` export applies native champions. The dashboard normalizer applies the quote-recency source rule described here. Those two publication surfaces must not be assumed to contain identical winner contracts.

No model, parameter or source-selection rule was changed by this audit. It performed no new base-model fit, no provider request and no owner main run. A newly captured board must pass its own current-issue bridge before this historical record is attached to those exact live choices.

## Public evidence

- [All 193 hybrid decisions](../../upcoming-game-cards/winner-recency-evidence/all-fixtures.csv), including both alternative quote clocks, the selected source, purchased side, settlement and component timing flags.
- [Separate population scorecards](../../upcoming-game-cards/winner-recency-evidence/scorecards.csv) and [13 earlier-settled training freezes](../../upcoming-game-cards/winner-recency-evidence/weekly-freezes.csv).
- [Native versus two-team-YES differences](../../upcoming-game-cards/winner-recency-evidence/paired-differences.csv), [pure native records](../../upcoming-game-cards/winner-recency-evidence/pure_native_shared_issuer_freeze.csv), and [pure two-team-YES records with the inherited freeze](../../upcoming-game-cards/winner-recency-evidence/pure_two_yes_shared_issuer_freeze.csv).
- [Source predicate proof](../../upcoming-game-cards/winner-recency-evidence/recipe-source-proof.json), [function identity bridge](../../upcoming-game-cards/winner-recency-evidence/function-identity-bridge.json), [completion receipt](../../upcoming-game-cards/winner-recency-evidence/receipt.json), and [independent verification](../../upcoming-game-cards/winner-recency-evidence/independent-verification.json).
- [All 579 current-policy fixture records](../../upcoming-game-cards/current-active-hybrid-historical-picks.csv), [per-week counts](../../upcoming-game-cards/current-active-hybrid-weekly-summary.csv), and [normalization verification](../../upcoming-game-cards/current-active-hybrid-receipt.json). The spread and total rows in this view use the newly selected recipes with 112/192 and 121/192 exact-T−15 grades; archived leaders remain a separate view.

The complete executable audit, original source snapshot and authenticated input capsule are retained in the private owner delivery. This public packet contains derived decisions, evidence identities and verification receipts.
