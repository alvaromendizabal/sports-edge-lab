"""Independently reconstruct every registered issued decision using frozen weekly selections."""
import argparse,csv,gzip,io,json,zipfile,hashlib,datetime
from collections import defaultdict,Counter
from pathlib import Path
from fractions import Fraction as F
parser=argparse.ArgumentParser()
parser.add_argument('owner_return',type=Path)
parser.add_argument('output_directory',type=Path)
args=parser.parse_args()
root=args.output_directory
def stamp(s):return datetime.datetime.fromisoformat(s.replace('Z','+00:00'))
def raw_csv(b):return csv.DictReader(io.TextIOWrapper(gzip.open(io.BytesIO(b))))
def sha(b):return hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(args.owner_return) as z:
 tape={}
 for r in raw_csv(z.read('VALIDATION_PICKS.csv.gz')):
  if r['season']=='2026' and r['method']=='direct':
   tape[r['target_sha256'],r['policy_id']]=r
folds={(r['kind'],r['evidence_level'],r['freeze_utc']):r for r in json.load(open(root/'weekly-representatives.json'))}
def apply(base,inputs,vote=False):
 available=[(inputs[p],F(str(score))) for score,p in base.values() if p in inputs]
 if vote:
  return ('YES' if sum(r['side']=='YES' for r,w in available)>len(available)/2 else 'NO') if available else None
 norm=sum((F(1)/w for r,w in available),F(0))
 return ('YES' if sum((F(r['probability_yes'])/w for r,w in available),F(0))/norm>F(1,2) else 'NO') if norm else None
counts=Counter();dup=set();wins=Counter()
for r in raw_csv((root/'decisions.csv.gz').read_bytes()):
 t=r['target_sha256'];f=folds[(r['kind'],r['evidence_level'],r['week_utc'])];wk=stamp(f['freeze_utc'])
 assert (not f['last_earlier_settlement'] or stamp(f['last_earlier_settlement'])<wk) and wk<=stamp(r['cutoff_utc'])
 assert (not f['trailing_last_settlement'] or wk-datetime.timedelta(days=42)<=stamp(f['trailing_last_settlement'])<wk)
 ids={p for expert in [f['expanding_brier'],f['trailing_brier'],f['expanding_accuracy']] for score,p in expert.values()}
 preds={p:tape[t,p] for p in ids if (t,p) in tape}
 s=apply(f['expanding_brier'],preds);u=apply(f['trailing_brier'],preds);v=apply(f['expanding_accuracy'],preds,True)
 side={'expanding_brier':s,'trailing_42_day_brier':u,'expanding_accuracy_vote':v,'expanding_agreement':s if s is not None and s==v else None}[r['policy']]
 assert (side if side else r['kalshi'])==r['side'] and int(side is not None)==int(r['direct'])
 assert (t,r['policy']) not in dup;dup.add((t,r['policy']))
 k=(r['kind'],r['evidence_level'],r['policy'])
 counts[k]+=1;wins[k]+=r['side']==r['result']
summary=json.load(open(root/'scorecards.json'))
for r in summary['cards']:
 k=(r['kind'],r['evidence_level'],r['policy'])
 assert counts[k]==r['graded'] and wins[k]==r['correct']
checks=dict(frozen_selections_replayed=len(folds),held_policy_sides_reproduced=sum(counts.values()),scorecards_reproduced=len(counts),rational_arithmetic_replay=True,temporal_violations=0,base_refits=0,scorecards_sha256=sha((root/'scorecards.json').read_bytes()),decisions_sha256=sha((root/'decisions.csv.gz').read_bytes()))
(root/'verification.json').write_text(json.dumps(checks,indent=2)+'\n')
print(checks)
