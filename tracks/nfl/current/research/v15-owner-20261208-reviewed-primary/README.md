# NFL owner release · December 8, 2026

[Today's picks and the next seven days](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/) · [Model comparison](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/rankings.html) · [All 18 weeks](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/weeks.html) · [Every fixture](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/season.html)

The three market leaders supply the displayed picks. The board issued 45 decisions across 15 games at 1:32:58 p.m. Pacific on December 8. It retains the selection time, original snapshot, provider receipt time, feature time and actual issue time for each call. For Atlanta at Cleveland the calls are Cleveland, Atlanta +4.5 and Under 35.5. For Chicago at Miami they are Chicago, Chicago −16.5 and Over 42.5. The separate team-score projection remains available as a scoring reference.

[Signed issue ledger](champion-picks.csv) · [Issue provenance](champion-receipt.json) · [Every named side on each historical contract](../v15-owner-20261208-ranking/validation/ranked-game-picks.csv)

## Matched validation

| Market | Selected rule | Observed model / Kalshi | Exact T−15 model / Kalshi | Certified model / Kalshi |
|---|---|---|---|---|
| Winner | Team residual, prior weight 2 and multiplier 1 | 139/192 · 130/192 | 138/191 · 129/191 | 138/191 · 129/191 |
| Spread | Calibrated Huber/Ridge, 75% model, price-confidence cutoff 0.525, alternate-price fallback | 116/193 · 100/193 | 115/192 · 99/192 | 108/178 · 91/178 |
| Total | Inverted Extra Trees, 100% model and 0.45 decision threshold, shorter-payout fallback | 122/193 · 101/193 | 122/192 · 101/192 | 110/175 · 89/175 |

The fixed control always takes the shorter-payout side of the same native contract. The spread and total lines maximize the lower gross payout across the two sides, including eligible alternates and without a payout floor or cap. The observed group uses the latest available verified quote at or before the cutoff. Exact requires a verified native snapshot at kickoff minus 15 minutes. Certification also requires enough evidence for every potentially competing line to establish the selected contract across the market.

The table ranks archived policies including their declared fallbacks. With the recovered original fitted scores available throughout the exact cohort, the same spread rule scores 111/192 and the same total rule scores 120/192. All 15 current totals use Extra Trees. Twelve spreads use Huber/Ridge and three follow its price fallback. The transformed totals score equals one minus the model's Over probability. The rule picks Over when that score exceeds 0.45. It is a decision score, so the board identifies it accordingly.

The review compared 36,228 settings and retained five distinct decision patterns per market. Historical ties have full game-level records. The previously published calibrated ordinary total scored 118/192. In Week 1 it scored 11/16. The newly promoted inverted total also scored 11/16. On the original table, “6 / 6 / 11” meant six for the prior weekly policy, six for the fixed control, eleven for the reviewed model. The new weekly table names each role. A separate selector fitted only to eligible earlier-settled weeks scores 136/191 winners, 103/192 spreads and 107/192 totals on the exact cohort.

Winners exceeded 70% on these completed games. At 192 grades the spread leader needs 20 more correct decisions and the total leader needs 13. The 2026 season supplied the comparison that selected these rules. The 45 promoted issues are prospective and have zero settlements at publication. One earlier independently issued fixture yields three observed grades for different policies and zero exact grades. A proven-best forward model has yet to be established.

[Ranking and feature documentation](../v15-owner-20261208-ranking/validation/README.md) · [Settings, all 15 leaders and intervals](../v15-owner-20261208-ranking/validation/top-five.csv) · [All scorecards](../v15-owner-20261208-ranking/validation/all-candidates.csv.gz) · [Contract-level exclusions](../v15-owner-20261208-ranking/validation/population-exceptions.csv) · [Earlier-only weekly locks](../v15-owner-20261208-ranking/validation/weekly-freezes.csv)

## Schedule and coverage

The board covers 272 regular-season fixtures including 193 finals, 49 preseason fixtures and the 13 postseason slots. The Kalshi catalog contains full-game listings for 224 regular-season games and all 49 preseason games. The paid preseason check found zero two-sided Kalshi menus in the available at-or-before-cutoff snapshots. The saved earlier sweep checked 196 additional snapshots across all 49 games, including the preceding provider frame and one, six and 24 hours before kickoff. Those checks also yielded zero paid Kalshi pairs. [Preseason earlier search](preseason-earlier-receipt.json) · [Rows for every fixture](preseason-earlier-frames.csv) The Giants–Commanders winner tied. The three Cowboys–Seahawks contracts have earlier observed quotes. Fourteen additional exact spreads and seventeen additional exact totals have incomplete evidence about competing lines. The signed ledger identifies each game, market and reason.

The Odds API sweep checked all 79 remaining regular-season event IDs with the five requested market keys and bookmaker Kalshi. Thirty-one returned an event, 48 returned HTTP 404. Twenty-eight published calls use a fresh pair and 17 retain an earlier verified two-sided price. Quotes and issue clocks remain individually visible. The native catalog supplied contract identities. All newly acquired prices came from the paid source.

[Season fixture and contract inventory](../../upcoming-game-cards/season-fixture-census.csv) · [Provider checks](../../upcoming-game-cards/latest-provider-checks.csv) · [Ranked validation by week](../v15-owner-20261208-ranking/validation/ranked-weekly.csv)

## Guarded owner launch

In the existing NFL SageMaker Space, run the installed launcher once.

```sh
bash /home/sagemaker-user/launch-nfl-owner-ad882e155178.sh
```

Executable SHA-256 `ad882e1551783133b4810b886cb1d9eceb6319ce2f7a377af9a9996b3f77c7b5`. The launcher checks that digest before execution. The private delivery contains the same executable, the launcher, readable Python sources and an offline reproduction script. Qualification uses bounded inputs and exits after publishing the verified return. The next main run belongs to the owner.

Cold and warm qualifications on the existing owner Space both completed 7/7 stages, 50/50 substages, 27,769/27,769 scientific tasks and all 13 registered studies. Runtime was 147 seconds cold and 72 seconds warm. Thirteen deterministic results matched. Both runs verified 3,790 return members and rechecked 45 issued calls. The separate native market-census audit checks the promoted and original score selections by contract and issue clock. [Native market selections](native-market-picks.json)

The interrupted 1:00 p.m. run completed 579 saved repricings. A sparse history progress event raised a KeyError in its heartbeat thread. The paid work continued through 757/757 menus until the operator interrupted the run. The new package handles sparse messages, gives separate coverage and job counts, and resumes the newest verified partial checkpoint with the previous signed grading ledger. That earlier return has a complete season ledger even though its own terminal status records unresolved source evidence. The old 152/786 display counted resolved 2025 fixture-market rows covering 262 fixtures. The remaining 634 included six evidence gaps and 628 rows without a grade in the available archive. The resolved rows comprised 117 winners, 25 spreads and 10 totals. That lane made zero live quote requests. The run log now distinguishes archive rows examined, rows resolved, paid probes completed, HTTP requests and saved cache hits.

[Guarded launcher](launch-nfl-owner-ad882e155178.sh) · [Release hashes](release-manifest.json) · [Native cold and warm tests](qualification.json) · [Sparse progress and tampered-resume checks](history-regression.json) · [Independent historical ranking checks](ranking-verification.json)
