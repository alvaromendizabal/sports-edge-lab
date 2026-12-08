from pathlib import Path
import csv, gzip, json
from collections import Counter
from datetime import datetime
import argparse
p=argparse.ArgumentParser()
for flag in ('archive','public','baseline','out'):p.add_argument('--'+flag,type=Path,required=True)
args=p.parse_args()
root=args.archive
out=args.out
for l in ('ncaam','ncaaw'):
 fixtures={x['game_id']:x for x in json.loads((root/l/'state/fixtures.json').read_bytes())}
 prior={x['game_id']:x for x in csv.DictReader(gzip.open(args.public/l/'exact-regrade/fixtures.csv.gz','rt'))}
 ts=list(csv.DictReader(gzip.open(args.baseline/(l+'-decisions.csv.gz'),'rt')))
 prov={(x['game_id'],x['market']):x for x in csv.DictReader(open(root/'outputs'/l/'provider-targets.csv'))}
 ids=set()
 for r in ts:
  g=r['game_id']; f=fixtures[g]; m=r['market']
  if r['evidence']=='provider_observed':
   p=prov[g,m]; assert p['ticker']==r['ticker'] or p['provider_contract_id']==r['ticker'];ids.add((g,p['event_id'],r['cutoff']))
  if m in ('winner','spread'): m='spread'
  d=f.setdefault('sealed_targets',{});d[m]=prior[g].get(m+'_target_seal');f.setdefault('held',{})[m]={k:prior[g].get(m+'_'+k) for k in ('ticker','yes_payout','no_payout','yes_team','no_team','threshold','quote_as_of')}
 payload={'fixtures':[v for v in fixtures.values() if v.get('sealed_targets')],'ids':list(ids)}
 (out/(l+'-request.json.gz')).write_bytes(gzip.compress(json.dumps(payload).encode()))
 print(l,len(ts),len(ids),len(payload['fixtures']))
