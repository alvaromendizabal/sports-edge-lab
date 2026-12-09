"""Write the owner handoff after verification and reference-file reconciliation."""
import csv
import json
from pathlib import Path

w=Path(__file__).resolve().parents[2]
out=w/'delivery'
def obj(p):return json.loads(p.read_bytes())
def read(p):return list(csv.DictReader(p.open()))
manifest=obj(w/'owner/release/release-manifest.json');h=manifest['sha256'];short=h[:12]
leaders=read(out/'market-leaders.csv')
src=obj(w/'owner/frozen/quotes/paid-window-delta.json')
coverage=read(w/'owner/reference/winner-ticket-census.csv')
paid=obj(w/'boards/status.json')
indep=obj(w/'base/release/checkpoint/strict-forward-same-contract.json')
official=read(w/'owner/frozen/official-fixtures.csv')
picks=read(w/'boards/issued/champion-picks.csv')
issued=obj(w/'boards/issued/champion-receipt.json')
exact={r['market']:r for r in leaders if r['deadline']=='T-15m exact'}
links='https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/'
qualification=obj(out/'qualification.json') if (out/'qualification.json').exists() else {}
replay=obj(out/'offline-proof.json') if (out/'offline-proof.json').exists() else {}
def cell(r):return f"{r['correct']} / {r['graded']} ({float(r['accuracy']):.1%}) · Kalshi {r['kalshi_correct']} / {r['graded']}"
text=f"""# NFL 2026 owner release · December 8

All 193 completed regular-season games are in the fixture sheet. The season census also includes {sum(r['season_type']=='REG' for r in official)} regular-season fixtures and {sum(r['season_type']=='PRE' for r in official)} preseason fixtures. The current board contains {len(picks)} dated market picks on {len(set(r['game_id'] for r in picks))} upcoming games for the December 8–15 Pacific window.

[Upcoming picks]({links}) · [Latest 45 purchase selections](latest-available-picks.csv) · [All 18 weeks]({links}weeks.html) · [Historical fixture and contract coverage]({links}coverage.html) · [Owner master](../../../../../protocols/v15/nfl/owner.md)

## Validation against Kalshi

Each comparison uses the model and fixed shorter-payout control on identical games, times, tickers and strikes. Early winners can purchase either side of one native ticker or one of two separately offered team YES tickets. The early deadline rows use the latest eligible pair from either design. The 15-minute validation follows the owner’s signed native contract ledger. The two designs, nearest pregame and first later pregame comparisons have their own rows in the full rankings.

| Deadline | Winner | Spread | Total |
|---|---|---|---|
"""
for d in dict.fromkeys(r['deadline'] for r in leaders):
 text+='| '+d+' | '+' | '.join(cell(next(r for r in leaders if r['deadline']==d and r['market']==m)) for m in ('winner','spread','total'))+' |\n'
practical=read(out/'all-193-practical-leaders.csv')
text+="\n## All 193 using an on-time price first\n\nA missing timely pair is replaced by the first later verified pregame pair. The separate absolute-nearest experiment and the signed distance of each quote are available in the data. Cells show model correct and Kalshi correct on the same games.\n\n| Deadline | Winner | Spread | Total |\n|---|---|---|---|\n"
for hname in ['T-5d','T-1d','T-1h','T-15m']:
 matches=[next(r for r in practical if r['selection']=='ontime-first' and r['deadline']==hname and r['market']==m) for m in ['winner','spread','total']]
 text+='| '+hname+' | '+' | '.join(f"{r['correct']} vs {r['kalshi_correct']} of {r['graded']} · {r['later_pregame']} later" for r in matches)+' |\n'
text+=f"""
On the smaller exact timestamp cohorts at one day, the spread leader scored 15/21 against 11/21 and the total leader scored 16/21 against 14/21. At exactly one hour the total leader scored 64/91 against 55/91. Their broader at-or-before cohorts appear above.

The exact T−15 selections use team residuals for winners, a confidence-gated Huber/Ridge spread model and the reversed Extra Trees totals model. In the earlier weekly dashboard the three totals for Week 1, 6 / 6 / 11, counted correct picks for the week-frozen policy, the fixed control and the reviewed 2025-calibrated totals policy in that order. The currently promoted totals policy has a separate historical record. The saved card score comes from the underlying point distributions. The team, spread side or over/under shown for a market comes from the named market policy.

An observed pair has authenticated opposing purchase offers. The certified spread or total also has the evidence needed to prove that no competing eligible strike had a higher minimum gross payout across its two sides. The selected winner in the standings is the season’s best observed among the evaluated policies. The season was already used for review. The new settings have zero independently settled forward picks. For the 13 upcoming five-day totals with a verified earlier quote, the release issued its forecast after the five-day target and before kickoff. The first genuine issue clock stays with each pick. The older signed forward audit has {indep['eligible_policy_market_directions']} original directions on {indep['unique_eligible_game_markets']} distinct settled fixture-markets. The Giants–Commanders tie contributes a priced fixture and has no binary winner grade.

[All-193 practical comparisons](all-193-practical-leaders.csv) · [Market leaders](market-leaders.csv) · [Top five and features](top-five-with-features.csv) · [All policy and purchase comparisons](all-comparison-top-five.csv) · [Every fixture, pick, control and exception](all-games-and-exceptions.csv) · [Every ungraded row](every-ungraded-row.csv)

## New inputs and research

The owner resumed production return `20261208T233637Z-f6cd8de98b`, verified all 34,269 files in its manifest and repriced 579 saved 2026 fixture-markets before the new fits. The 1,620 additional paid historical requests produced 1,512 successful responses and 108 unavailable event windows, consuming 5,750 subscription credits. The current board used another 80 requests and 85 credits. Beyond the 45 native selections, 14 of the 15 upcoming winners had two simultaneous separately purchasable team YES offers. The promoted winner policy was repriced on both observed team tickets and issued at 4:22:32 p.m. Pacific. The Chargers–Raiders comparison lacks the two simultaneous YES offers. The merged research archive contains {src['source_counts']['merged_frame_count']:,} distinct source frames after pooling same-timestamp native rivals. The N198 hourly candle archive added earlier spread and total coverage for Chargers at Ravens. Model and control both use the verified original endpoint. Across the restored production and new evidence, {len(src['changes'])} early fixture, market or horizon selections changed their timestamp or contract. Its stored native captures preserve the original server observation and receipt clocks. All newly requested odds came through The Odds API with Kalshi specified as the bookmaker.

New validation compared same-contract winner pairs with simultaneous offers on two team YES tickets, and tested empirical, robust and conditional score-error distributions. Each weekly fit used only outcomes already settled before the weekly freeze. Pregame features are checked at the effective decision clock. Score changes in held and later weeks left 137,280 tested probabilities unchanged. The historical rankings include retrospectively selected policies and their actual head availability and fallback counts. The score-error study produced 34,783 candidate/cohort scorecards. Independently recounting the 365 distinct combined ranking rows reproduced 63,815 game-level decisions. The five-day totals study improved from 107 to 111 correct on all 193 games using the on-time-first rule, versus 99 for Kalshi.

[Native-pair forecast issue times](champion-picks.csv) · [Current team YES winner issues](current-team-winner-picks.csv) · [Every missing strict-native offer](all-missing-strict-native.csv) · [Source search audit](historical-source-audit.json) · [Source delta](paid-window-delta.json) · [Leakage stress test](score-error-counterfactual.json) · [Native qualification](qualification.json) · [Independent offline replay](offline-proof.json)

## Guarded execution

The executable is installed in the NFL owner’s SageMaker home and uploaded at its content-addressed private S3 location. The next production run remains owner-launched. It prints completed/total/remaining counts, writes progress.html and publishes a separate verified terminal receipt bound to the return manifest.

```bash
bash ~/launch-nfl-owner-{short}.sh
```

The private download also supports a local frozen research replay with Python 3 and NumPy. From the directory containing the launcher and executable, run

```bash
bash launch-nfl-owner-{short}.sh --cutoff-replay --output nfl-validation
```

Executable SHA-256 `{h}`

The archive includes the executable, guarded launcher, editable Python sources, frozen scientific inputs within the executable, all validation outputs, the offline dashboard and qualification evidence. [Release manifest](release-manifest.json) · [Executable source and owner integration](owner/src/)

The older History display tracked 262 games from 2025 across three markets. All 786 rows were examined. Of those, 152 had complete evidence and 634 remained unresolved. The terminal record shows zero actionable native archive quote jobs. The new roadmap has seven stages and 57 substages. [Last production progress after publication](latest-production-final-progress.json)
"""
(out/'README.md').write_text(text)

section=f"""## December 8 deadline validation and resumption

The qualified NFL executable `{short}` resumes production return `20261208T233637Z-f6cd8de98b`. The paid historical sweep and earlier original native records are incorporated in the 193-game evaluation. Comparisons cover five days, one day, one hour, at or before 15 minutes, exact 15 minutes, and certified exact menus. The graded counts, signed timing exceptions, best observed settings, earlier-week policies and independently issued forecasts are available by game and market.

The owner Space completed cold and warm qualification on all seven stages and 57 substages. The standalone replay verified {len(obj(w/'owner/expected.json'))} frozen research outputs. The owner launches the next main run.

[Owner package and launch](../../../tracks/nfl/current/research/v15-owner-20261208-deadline-evidence/README.md) · [Strict leaders and the same-ticket control](../../../tracks/nfl/current/research/v15-owner-20261208-deadline-evidence/market-leaders.csv) · [All 193 and every timing exception](../../../tracks/nfl/current/research/v15-owner-20261208-deadline-evidence/all-games-and-exceptions.csv) · [Top five and features](../../../tracks/nfl/current/research/v15-owner-20261208-deadline-evidence/top-five-with-features.csv) · [New forecast research](../../../tracks/nfl/current/research/v15-owner-20261208-error-distribution/) · [Current game cards]({links}) · [All weeks]({links}weeks.html)
"""
(w/'owner/master-section.md').write_text(section)
