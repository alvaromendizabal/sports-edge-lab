## Week 14 and Week 15 · R246 results

[Open the game center](https://nfl.janusforecast.com/#tab=sunday) · [Matched tests](r246-comparison.md) · [Ballots](r246-caucus.md) · [Week 15](r246-week15.md) · [Offline edition](Janus-NFL-V17.html)

**The published 2026 Kalshi replays held at 124/194 on spreads and 130/198 on totals.** R246 improved earlier weekly totals validation. We kept the published leaders after checking all new methods against the same lines. These records include season selection. There are zero independently signed grades.

| Question | By deadline | Market control | First count at 75% | Gap | All 207 finals including late calls |
| --- | --- | --- | --- | --- | --- |
| Spread one hour before kickoff | 124/194 · 63.92% | 106/194 | 146/194 | 22 | 129/207 |
| Total five minutes before kickoff | 130/198 · 65.66% | 98/198 | 149/198 | 19 | 135/207 |

The gap counts decisions that would have to change on that fixed set. On the original 194 total questions, the record is 128/194. Four additional timely decisions added two wins. The 648 locked election records and the separate Circa five remain intact.

### What changed between rounds

| Round | What we tested | Best weekly spread validation to date | Best weekly total validation to date |
| --- | --- | --- | --- |
| [R243](round-243.md) | A diverse vote with up to 100 models per family | 59.48% | 59.58% |
| [R244](r244-challenge.md) | The first four configurations per feature subset | 60.48% | 59.58% |
| [R245](round-245.md) | The other twelve configurations and models that can work without a weekly line | 60.48% | 60.95% |
| [R246](r246-validation.csv) | A new way to combine correlated inputs and limit the influence of extreme scores | 60.48% | 61.74% |

Selection weighted 2024 and 2025 equally, with 2026 outcomes hidden. The spread leader from R244 scored 149/250 and 154/251. The new totals leader scored 151/248 and 159/254, two more correct in each season than its predecessor. The paired totals comparison was 101 wins against 97 losses on disagreements. This small difference is uncertain. [Paired validation](r246-validation-pairs.csv)

R246 ran 656,000 annual fits across eight model families, including shuffled checks. Each family tested all 1,023 nonempty subsets of ten feature groups. The analysis checked 352 matched blends and 15,697,920 comparisons that added or removed a group while holding the other choices fixed. Multiple tests of the same fixture draw on the same outcome. [Feature results](r246-effect.md) · [Coverage](r246-coverage.csv)

The [error review](r246-diagnosis.md) found a tendency to favor home teams and Overs. Where it could calculate directly, the R246 spread leader chose home 120 times in 179 games and 79 home teams covered. Its totals counterpart chose Over 112 times and 94 games went Over. These are diagnostics on selected games. A new method must improve on a fresh comparison before promotion. R247 tests price estimates learned from earlier seasons and a broader classifier and regression search. It launched at 10:00 a.m. Pacific on December 14. No R247 result is included here.

### Monday night · Pittsburgh at Jacksonville

The updated Kalshi observation at 9:58 a.m. Pacific left Jacksonville −6.5 and 37.5 unchanged. The [Monday ledger](pregame-prices.csv) contains 464 calls across 500 original positions. There are 35 DraftKings line mismatches and one Kalshi abstention. Eight provider price pairs changed. No call switched at the same line. Only 322 positions are early previews. The remaining 142 were calculated after their target time. No new call qualifies as a signed issue.

The first direct spread model takes Pittsburgh +6.5 and the other four take Jacksonville −6.5. All five take Over 37.5. The original five show Under. Only 12 of 800 spread delegates and two of 800 total delegates could vote. The R246 caucus remains exploratory. [Direct calls](r246-direct.json) · [Vote coverage](r246-vote-coverage.csv) · [Agreement study](r246-support.md)

The latest weekly model snapshot dates to November 24 Pacific. Each team played twice afterward. [Current form](r246-current-form.md) includes those games separately through December 13. A fresh price does not update the underlying form. [Input clock review](r246-feature-age.md) · [Original pick review](r246-input-check.csv)

### The next 15 games

The four-source review found 177 of 180 Week 15 price pairs in the next seven days. San Francisco at Los Angeles Chargers lacks three Kalshi pairs. The two sportsbooks provide 90 questions and 450 direct selections. Ten views of one early quote still count as a single observation. Exchange pairs without verified native identity remain price-only. All ten cutoffs are selectable. [Deadline ledger](r246-week15.csv.gz)
