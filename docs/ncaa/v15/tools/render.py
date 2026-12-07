"""Render the public validation summary and eight daily Pacific boards from the verified NCAA export."""
from pathlib import Path
from datetime import datetime,timedelta
from collections import Counter
from fractions import Fraction
from zoneinfo import ZoneInfo
import csv,json,sys
PT=ZoneInfo('America/Los_Angeles')
NAMES={'ncaam':'Men','ncaaw':'Women'}
MARKETS={'winner_verified':'Winner','spread_certified':'Spread · certified','spread_observed':'Spread · best observed','total_certified':'Total · certified','total_observed':'Total · best observed'}
POLICIES={'frozen_residual_else_market':'Saved distribution with market fallback','frozen_residual_distribution':'Saved distribution','timely_saved_points':'Original pregame score, repriced','issued_else_market':'Original score with market fallback','earlier_date_score_shrink5':'Earlier-game score model','T15_shorter_native':'Shorter Kalshi payout','score5_plus_market_close':'Score and market hybrid','score5_else_market':'Earlier-game score with market fallback','reverse_score5_total_else_market':'Reversed totals with market fallback','earlier_date_score_shrink2':'Earlier-game score, shrinkage 2','earlier_date_score_shrink10':'Earlier-game score, shrinkage 10'}
def table(cols,rows):
 def fmt(x):return str(x).replace('|','&#124;').replace('\n',' ')
 return '\n'.join('| '+' | '.join(map(fmt,row))+' |' for row in [cols,['---']*len(cols),*rows])
def percent(x):return '—' if x is None else f'{100*x:.1f}%'
def grade(a):
 return f"{a['correct']}/{a['graded']} ({percent(a['accuracy'])})" if a['graded'] else 'Unavailable'
def interval(a):return '—' if not a['wilson95'] or a['wilson95'][0] is None else '–'.join(f'{100*x:.1f}' for x in a['wilson95'])+'%'
def local(t):return datetime.fromisoformat(t.replace('Z','+00:00')).astimezone(PT)
def clock(t):return local(t).strftime('%-I:%M %p') if t else 'TBD'
def board_day(day,records,league):
 rows=[]
 for r in records:
  def market(k):
   p=r.get(k+'_pick');status=r.get(k+'_issue_status','')
   if p:
    kind={'original pregame winner':'pregame','later V15 reprice of saved points':'repriced'}.get(status,status)
    pr=r.get(k+'_pick_probability');confidence=' ('+f'{100*float(pr):.1f}%'+')' if pr else ''
    label='Early forecast · ' if not r.get(k+'_frozen_side') and r.get(k+'_frozen_route')=='pending target' else ''
    return label+p+confidence+(' · '+kind if kind else '')
   condition=r.get('conditional_home_spread_rule' if k=='spread' else 'conditional_total_rule') if k in ('spread','total') and ('pending' in status.lower() or 'tbd' in status.lower()) else None
   return (status or 'Pending')+(' · score preview · '+condition.replace('; ', ', ') if condition else '')
  scores='—'
  if r.get('predicted_away_score') and r.get('predicted_home_score'):
   scores=f"{float(r['predicted_away_score']):.1f}–{float(r['predicted_home_score']):.1f}"
  rows.append([r['away']+' at '+r['home'],clock(r.get('scheduled_start')),clock(r.get('cutoff_utc')),scores,market('winner'),market('spread'),market('total')])
 return f"# NCAA Division I {NAMES[league].lower()} · {day}\n\n{len(rows)} fixtures. Times are Pacific. The projected score lists the visiting team first. Each spread and total has its own T−15 selection. Pending picks share the deadline shown.\n\n"+table(['Game','Tip','T−15','Projected score','Winner','Spread','Total'],rows)+"\n\n[Issue timestamps, UTC deadlines, prices and settlements](week.csv) · [Validation scorecard](README.md)\n"
def render(out):
 out=Path(out);league=out.name;name=NAMES[league]
 j=json.loads((out/'coverage.json').read_bytes())
 with (out/'week.csv').open(newline='') as f:week=list(csv.DictReader(f))
 now=local(j['as_of_utc']);today=now.date()
 links=[]
 for i in range(8):
  day=str(today+timedelta(days=i));r=[x for x in week if x['date_pacific']==day];f='board-'+day+'.md'
  (out/f).write_text(board_day(day,r,league));links.append(f"[{day[5:]} ({len(r)})]({f})")
 upcoming=sorted(((local(x['cutoff_utc']),x) for x in week if x['cutoff_utc'] and x['status']=='upcoming' and local(x['cutoff_utc'])>now), key=lambda item:(item[0],item[1]['game_id']))
 next_text='No future timed fixture in the board.' if not upcoming else 'Next scheduled T−15 is '+upcoming[0][0].strftime('%a %b %-d, %-I:%M %p Pacific')+' for '+', '.join(v['away']+' at '+v['home'] for t,v in upcoming if t==upcoming[0][0]).rstrip('.')+'.'
 lines=[f'# NCAA Division I {name.lower()} · 2026–27 validation',f"Schedule and results through {now.strftime('%B %-d, %Y at %-I:%M %p Pacific')}. The ledger contains **{j['official_fixtures']:,} announced fixtures**, including **{j['completed_fixtures']:,} completed games**. Unassigned postseason matchups enter the ledger when announced.",'## Saved forecasts at the V15 line','The score forecast existed before the cutoff. The spread and total sides below are retrospective repricings on the frozen contract. The control takes the shorter payout on that same contract and selects native NO on a tie. A certified row also counts in best observed.']
 data=[]
 for k,label in MARKETS.items():
  c=j['coverage'][k];a=j['policy_scorecards'][k]['timely_saved_points']
  data.append([label,c['completed_selected'],c['native_graded_target'],c['completed_without_grade'],grade(a),interval(a),f"{a['matched_model_correct']} vs {a['matched_control_correct']} / {a['matched_control']}",f"{a['model_only_correct']} / {a['control_only_correct']}",a['additional_correct_for_70_fixed_denominator'] if a['graded'] else '—'])
 lines.extend([table(['Market','Finals with target','Settled & verified','Finals without grade','Saved correct/graded','95% Wilson interval','Matched correct, model vs Kalshi / n','Model-only / Kalshi-only','More correct for 70%'],data),'## Validation with broader coverage','All rows below use the same selected contract for that game. The nine registered policies use a pregame forecast, an expanding history of earlier games whose final scores were already available, a market rule, or a registered combination. Current-season policy comparisons are selection-exposed. Intervals are unadjusted for policy search and repeated teams.'])
 data=[]
 for k,label in MARKETS.items():
  for policy in ['issued_else_market','earlier_date_score_shrink5','T15_shorter_native','score5_plus_market_close']:
   a=j['policy_scorecards'][k][policy];data.append([label,POLICIES[policy],grade(a),interval(a),f"{a['direct']} / {a['fallback']} / {a['missing']}",f"{a['matched_control_correct']}/{a['matched_control']}",f"{a['model_only_correct']} / {a['control_only_correct']}"])
 lines.extend([table(['Market','Policy','Correct/graded','95% interval','Direct / fallback / missing','Matched control','Model-only / control-only'],data),'[All policy scores and fixed-denominator goals](validation.csv) · [Matched three-market and common-row comparisons](matched.csv) · [Every policy decision](validation_rows.csv.gz) · [Coverage and missing reasons](coverage.json)'])
 extra=j.get('additional_saved_policy_comparisons',{}).get('per_target',{})
 if extra:
  pts=[]
  for k,pols in extra.items():
   for policy,a in pols.items():
    pts.append([MARKETS[k],'Saved distribution' if policy=='frozen_residual_distribution' else 'Saved distribution with market fallback',grade(a),interval(a),f"{a['direct']} / {a['fallback']} / {a['missing']}",f"{a['matched_control_correct']}/{a['matched_control']}",a.get('brier_direct') if a.get('brier_direct') is not None else '—'])
  lines.extend(['## Recovered pregame scoring distributions','The two additional comparisons retain each league’s fitted residual distribution, original integer rounding and mixture weights. The score-model training and uncertainty calibration ended in spring 2026. Brier scores cover direct predictions with a verified probability.',table(['Market','Policy','Correct/graded','95% interval','Direct / fallback / missing','Matched control','Direct Brier'],pts)])
 lines+=['## Pacific game boards',next_text,' · '.join(links),'[Eight-day board and original issue clocks](week.csv) · [Full fixture ledger](fixtures.csv.gz) · [Native contract examples](target_examples.json) · [Historical validation](../historical.md) · [Both competitions](../README.md)']
 (out/'README.md').write_text('\n\n'.join(lines)+'\n')
 return dict(league=league,as_of=now.isoformat(),next_capture=next_text,board_counts=dict(Counter(x['date_pacific'] for x in week)))
if __name__=='__main__':render(sys.argv[1])
