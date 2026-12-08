"""Recompute every published scorecard from the compact public decisions."""
import csv,gzip,sys
from collections import Counter,defaultdict
from pathlib import Path
from datetime import datetime
def read(p):
 with (gzip.open if p.suffix=='.gz' else open)(p,'rt') as f:return list(csv.DictReader(f))
def date(s):return datetime.fromisoformat(s.replace('Z','+00:00'))
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent
policies=['neighbors_only','half_neighbors','tail_only','half_tail','archived_vote_else_half_neighbors','archived_vote_else_half_tail']
for l in ['ncaam','ncaaw']:
 raw=read(root/(l+'-decisions.csv.gz'));gaps=read(root/(l+'-missing.csv.gz'));score=read(root/(l+'-scorecards.csv'));expected=defaultdict(Counter)
 keys=lambda row:(row['game_id'],row['market'],row['evidence'])
 assert len({keys(r) for r in raw+gaps})==len(raw)+len(gaps)
 for r in raw:
  yes,no=r['positive'],r['negative']; assert yes!=no and r['actual'] in (yes,no) and r['kalshi'] in (yes,no)
  assert date(r['selected_quote_utc'])<=date(r['cutoff_utc'])
  if r['evidence']!='provider_observed':assert date(r['selected_quote_utc'])==date(r['cutoff_utc'])
  for name in ('menu_quote_utc','saved_deployed_last_input','saved_deployed_points_issue_at','weekly_freeze'):
   if r[name]:assert date(r[name])<=date(r['cutoff_utc'])
  if r['tail_latest_score_utc']:assert date(r['tail_latest_score_utc'])<date(r['weekly_freeze'])
  assert len(r['picks'])==len(r['routes'])==6
  for i,(pc,route) in enumerate(zip(r['picks'],r['routes'])):
   v=yes if pc=='1' else no;assert pc in '01' and route in 'ADF'
   if route=='A':assert i>=4 and v==r['saved_deployed_pick']
   elif route=='F':assert v==r['kalshi']
   else:
    p=float(r['p_neighbors'] if i in (0,1,4) else r['p_tail'])
    if i in (1,3,4,5):p=(p+float(r['selected_p']))/2
    if abs(p-.5)>1.e-8:assert v==(yes if p>.5 else no)
   c=expected[r['market'],r['evidence'],policies[i]];y=r['actual'];k=r['kalshi'];a=r['archive_baseline']
   for col,flag in [('graded',True),('correct',v==y),('kalshi_correct',k==y),('archive_correct',a==y),('model_only',v==y and k!=y),('kalshi_only',v!=y and k==y),('direct',route=='D'),('direct_correct',route=='D' and v==y),('direct_kalshi_correct',route=='D' and k==y),('archive_direct',route=='A'),('archive_direct_correct',route=='A' and v==y),('fallback',route=='F'),('fallback_correct',route=='F' and v==y),('model_only_vs_archive',v==y and a!=y),('archive_only_vs_model',v!=y and a==y),('selected_price_missing',not bool(r['selected_p']))]:c[col]+=flag
 for r in score:
  c=expected[r['market'],r['evidence'],r['policy']]
  for col,x in c.items():assert int(r[col])==x,(l,r['market'],r['policy'],col)
  assert int(r['completed_fixtures'])==int(r['missing'])+c['graded']
  assert int(r['missing'])==sum(x['market']==r['market'] and x['evidence']==r['evidence'] for x in gaps)
  assert abs(float(r['accuracy_pct'])-100*c['correct']/c['graded'])<=.00051
 print(l,len(raw),'graded rows',len(raw)*len(policies),'decisions',len(gaps),'missing rows',len(score),'scorecards')
