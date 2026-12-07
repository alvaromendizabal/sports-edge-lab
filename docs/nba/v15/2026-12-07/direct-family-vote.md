# Direct-only family voting on archived NBA decisions

On the 336 observed 2026–27 totals, raw-family unanimity graded **198/336** against **189/336** for the matched native control. It made 91 direct choices and used the control for 245 games. The registered comparison includes 270 scorecards across three seasons and two timing lanes, 198 with graded games and 144 with at least one direct choice. There were 92,790 held choices, zero new fits and no original forward grades.

The FBS donor admits only directly available experts, votes inside each model family, and gives every voting family one ballot. Tied families abstain. The three rules require a strict majority of families, unanimity among at least two families, or a strict majority of experts. A tie or insufficient quorum uses the matched market side. Each archived NBA model retains its own forecast family, direct mask and original issue lane. The raw-only and calibrated-only tests use the archived policy tags. The complete test includes all eligible transformations and fixed blends. Twenty-four negative-control recipes are excluded.

These are the highest graded cells within each current-season target after looking at this season. They do not establish a new combined leader or replace the live forecast.

| Current target | Family result | Matched Kalshi | Direct | Fallback | Direct correct / Kalshi on those games | Rule · data |
|---|---:|---:|---:|---:|---:|---|
| Winner | 225/336 | 223/336 | 73 | 263 | 43 / 41 | family unanimity · all, recorded pregame |
| Spread, best observed | 179/336 | 182/336 | 79 | 257 | 43 / 46 | family unanimity · all, recorded pregame |
| Spread, proven best | 143/257 | 146/257 | 78 | 179 | 48 / 51 | family unanimity · raw, recorded pregame |
| Total, best observed | 198/336 | 189/336 | 91 | 245 | 53 / 44 | family unanimity · raw, recorded pregame |
| Total, proven best | 143/248 | 138/248 | 63 | 185 | 35 / 30 | family unanimity · raw, recorded pregame |

The CSV reports full, direct, fallback and matched results, Wilson intervals and discordant wins for every registered season and rule. The low-bit-first YES and direct masks are keyed to the archived contract order. The ballot file records how many experts and families voted for each side on every fixture, so the decision can be reconstructed without fitting any model. Cold and warm execution returned identical validation and ballot bytes, with all 30 cached scopes reused.

[Registration written before evaluation](direct-family-vote-registration.json) · [All 270 scorecards](direct-family-vote-validation.csv) · [30,930 fixture ballots](direct-family-vote-ballots.jsonl.gz) · [Ordered native contracts](b101_contract_order.csv.gz) · [Original B101 model outputs](b101_all_scorecards.csv.gz) · [Scope and cache keys](direct-family-vote-summary.json) · [FBS donor registration](../../../fbs/v15/research/v165-validation/family-consensus-registration.json)

An independent scalar implementation checked all 30,930 ballots, 92,790 rule decisions, and 270 scorecards against the signed source masks. Raw unanimity won 53 of the 91 direct observed-total decisions, compared with 44 for Kalshi. The recorded-pregame result had 26 model-only wins and 17 market-only wins. The chronological version produced 189/336 for both methods. [Independent verification](direct-family-vote-independent.json)
