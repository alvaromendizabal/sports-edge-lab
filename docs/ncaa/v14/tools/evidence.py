from pathlib import Path
from fractions import Fraction
import json
def write(root):
 lines=['# Selected spread evidence','','[Season scorecard](README.md) · [Men’s full leaderboard](ncaam/saved_leaderboard.csv) · [Women’s full leaderboard](ncaaw/saved_leaderboard.csv)','','## Verified contracts','','Each comparison uses the same real contract for every model. The native one-minute closing YES ask and YES bid establish the purchase prices at the cutoff. Buying NO costs one dollar minus the YES bid. Gross payouts include stake and exclude fees. The observed timestamp preserves when that historical evidence was actually retrieved.']
 for l in ['ncaam','ncaaw']:
  rows=json.loads((root/l/'selected_evidence.json').read_bytes())
  for r in rows:
   c=r['selected'];z=r['settlement'];ra=c['rank'];lines+=['',f"### {r['away']} at {r['home']}",'',f"Scheduled {r['scheduled_start']}. Cutoff {r['cutoff']}. Quote effective {c['source_time']}, retrieved {c['observed_at']}. Recovered native event menu contained {r['menu_member_count']} members across listing times. {r['qualifying_pairs']} qualified at the cutoff.",'','| Side | Team and handicap | Purchase ask, USD | Gross payout |','|---|---|---:|---:|',f"| YES | {c['yes_team']} {c['yes_handicap_display']} | {float(Fraction(c['yes_ask'])):.4f} | {c['yes_payout']} ({float(Fraction(c['yes_payout'])):.5f}×) |",f"| NO | {c['no_team']} {c['no_handicap_display']} | {float(Fraction(c['no_ask'])):.4f} | {c['no_payout']} ({float(Fraction(c['no_payout'])):.5f}×) |",'',f"Raw native YES ask {c['yes_raw_ask']} and YES bid {c['raw_yes_bid']}. Selected ranking tuple `({ra[0]}, {ra[1]}, {ra[2]})`. Final score {r['away']} {z.get('away_score')}–{z.get('home_score')} {r['home']}. Native {z['result']} settled at {r['native_settlement_utc']}. [Kalshi market]({r['native_public_url']})"]
 lines+=['','## Current-season search','','Models were compared on the entire settled selected population within each league. A missing prediction remains in the denominator for coverage. Stable policy identifiers, all attempted policies, direct/fallback/missing counts and 95% intervals appear in the CSVs.','','| Policy family | Men’s current-season best | Women’s current-season best |','|---|---|---|']
 summaries={l:json.loads((root/l/'spread_summary.json').read_bytes()) for l in ['ncaam','ncaaw']}
 for name,key in [('Trained','best_trained'),('Sport only','sport-only'),('Sport plus market','sport-plus-market'),('Pure market','pure-market'),('Hybrid','hybrid'),('Unrestricted','unrestricted')]:
  vals=[]
  for s in summaries.values():
   leader=s['leaders'].get(key)
   if not leader:vals.append('Unavailable');continue
   z=leader['result'];lo,hi=z['wilson95_low'],z['wilson95_high'];vals.append(f"{z['correct']}/{z['graded']}, 95% interval {100*lo:.1f}–{100*hi:.1f}%, {leader['number_tied']} tied")
  lines.append('| '+name+' | '+' | '.join(vals)+' |')
 lines+=['',f"Men’s registered models and controls {summaries['ncaam']['models_and_controls_registered']:,}. Full coverage {summaries['ncaam']['models_and_controls_with_full_target_coverage']:,}. Women’s zero-denominator comparisons are unavailable. The two independent historical validation seasons cannot support the frozen 50/50 ranking or its weighting sensitivity. A policy selected from the current season remains exploratory.","","[Men’s original issues](ncaam/as_issued.json) · [Latest prospective cutoff test](ncaam/forward-vanderbilt-california.json)"]
 (root/'targets.md').write_text('\n'.join(lines)+'\n')
