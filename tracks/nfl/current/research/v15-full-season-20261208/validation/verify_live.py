"""Compare the sealed study's coverage and price, settlement and forecast fields with a live NFL as-of ledger."""
import csv,gzip,hashlib,json
from pathlib import Path
from fractions import Fraction
from datetime import datetime

BINARY={'provider-observed matched grade','verified native earlier grade','verified native exact grade'}
CLOCKS=('official_kickoff_utc','cutoff_utc','provider_snapshot_utc','settlement_utc','original_model_issue_utc','original_side_issue_utc')
FIELDS=('season','week','ticker','settlement_sha256','settled_native_side','model_side','control_side','decision_source','native_exact_eligible','native_marketwide_certified','model_correct','control_correct','status','provider_raw_sha256')

def fields(r):
 return tuple(r[k] for k in FIELDS)+tuple(datetime.fromisoformat(r[k].replace('Z','+00:00')).timestamp() if r[k] else None for k in CLOCKS)+tuple(Fraction(r[k]) for k in ('yes_gross','no_gross'))

def compare(capsule, ledger):
 from replay import EVIDENCE_SHA
 blob=Path(capsule).read_bytes()
 if hashlib.sha256(blob).hexdigest()!=EVIDENCE_SHA:raise ValueError('Unknown source capsule')
 sealed=json.loads(gzip.decompress(blob))
 prior={(r['game_id'],r['market']):fields(r) for r in sealed['rows']}
 observed={};known=set()
 with Path(ledger).open(newline='') as f:
  for r in csv.DictReader(f):
   k=(r['game_id'],r['market'])
   if k in known:raise ValueError('Duplicate live game/market')
   known.add(k)
   if r['status'] in BINARY and r['settled_native_side'] in ('YES','NO'):observed[k]=fields(r)
 old={k for k in prior if k not in observed or observed[k]!=prior[k]};new=set(observed)-set(prior)
 universe=set(prior)|{(g,m) for g,m,_,_ in sealed['exceptions']}
 return {'sealed_graded':len(prior),'newest_graded':len(observed),'matching_graded':len(set(prior)-old),'delta_prior':sorted(old),
         'additional_graded':sorted(new),'additional_fixture_markets':sorted(known-universe),'absent_fixture_markets':sorted(universe-known),
         'same_study_inputs':not old and not new and known==universe}
if __name__=='__main__':
 import argparse
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('capsule',type=Path);parser.add_argument('live_ledger',type=Path)
 args=parser.parse_args();print(json.dumps(compare(args.capsule,args.live_ledger),indent=2))
