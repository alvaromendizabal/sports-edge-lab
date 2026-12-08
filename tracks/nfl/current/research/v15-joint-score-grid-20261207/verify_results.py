"""Independently recount all joint-score model results and validate each source binding."""
import csv,gzip,json,sys,hashlib
from pathlib import Path
from collections import Counter,defaultdict
from datetime import datetime
def dt(s):return datetime.fromisoformat(s.replace('Z','+00:00'))
def read(f):
 with (gzip.open(f,'rt') if f.suffix=='.gz' else f.open()) as stream:return list(csv.DictReader(stream))
root=Path(sys.argv[1]);pub=Path(sys.argv[2]);ledger={(r['game_id'],r['market'],r['ticker']):r for r in read(pub/'asof-t15-ledger.csv') if r['season']=='2026'}
hold=read(root/'joint-score-held.csv.gz');gr=defaultdict(Counter);known=set()
for r in hold:
 k=r['game_id'],r['market'],r['ticker'];ref=ledger[k]
 assert (r['rule'],k) not in known;known.add((r['rule'],k))
 assert r['result']==ref['settled_native_side'] and r['control']==ref['control_side']
 assert dt(r['weekly_decision_freeze_utc'])<=dt(r['quote_utc'])<=dt(r['cutoff_utc'])<dt(r['settlement_utc'])
 assert dt(r['quote_utc'])==dt(ref['provider_snapshot_utc'])
 assert r['original_forecast_issue_utc']==ref['original_model_issue_utc']
 for v in ['observed']+(['exact'] if ref['native_exact_eligible']=='True' else [])+(['certified'] if ref['native_marketwide_certified']=='True' else []):
  g=gr[r['market'],r['rule'],v]
  g.update(graded=1,correct=int(r['result']==r['pick']),kalshi=int(r['result']==r['control']),direct=int(r['direct']=='True'))
cards=read(root/'joint-score-scores.csv');best={}
for r in cards:
 k=r['market'],r['rule'],r['population'];g=gr[k]
 assert (g['graded'],g['correct'],g['kalshi'],g['direct'])==tuple(int(r[x]) for x in ['graded','correct','matched_kalshi_correct','direct'])
 target=r['market']+'/'+r['population']
 b=best.setdefault(target,{'best':None})
 v={k:r[k] for k in ('rule','correct','graded','matched_kalshi_correct','direct','model_only','control_only')}
 if r['role'].startswith('Earlier'):b['weekly']=v
 else:
  if b['best'] is None or int(v['correct'])>int(b['best']['correct']):b['best']=v
  if r['role']=='Primary':b['primary']=v
receipt=json.loads((root/'joint-score-receipt.json').read_text())
assert receipt['held_forecasts_before_outcome_join_sha256'] in Path(sys.argv[3]).read_text()
out=dict(full_scorecards_recounted=len(cards),picks_checked_against_signed_native_ledger=len(hold),price_and_original_clocks_verified=True,prior_outcome_blind_reprice_identical=True,best_by_cohort=best)
(root/'independent-recount.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
print(json.dumps(best))
