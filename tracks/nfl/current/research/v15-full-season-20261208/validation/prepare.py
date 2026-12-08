"""Seal a minimal source projection from the immutable NFL return and signed owner term archive."""
import argparse,csv,gzip,hashlib,io,json,zipfile
from pathlib import Path
from datetime import datetime
SHA=lambda b:hashlib.sha256(b).hexdigest()
def rows(z,n):
 return list(csv.DictReader(io.StringIO(z.read(n).decode())))
def key(r):return (r['game_id'],r['market'],r['ticker'])
def main():
 ap=argparse.ArgumentParser();ap.add_argument('checkpoint',type=Path);ap.add_argument('owner',type=Path);ap.add_argument('output',type=Path);a=ap.parse_args()
 raw=a.checkpoint.read_bytes()
 if SHA(raw)!='6c530c9bdcbf5123d87f53ee302466c5914e7816c92a384941994cbbf41324e3':raise ValueError('Unknown owner checkpoint')
 owner=a.owner.read_bytes()
 if SHA(owner) not in ('d1b2d62f902f3160792f1b634c63067511ef3695ba2fcb0e244e9f01296e024f','7178b26c80e7513a392934e4bc98b0b1730d8681b2f70a1a4a73dd0655c55699'):raise ValueError('Unknown NFL terms package')
 z=zipfile.ZipFile(io.BytesIO(raw));eng=zipfile.ZipFile(io.BytesIO(owner))
 terms={};evidence={};exceptions=[];input_hash={}
 def register(r,yes,no,src):
  if not yes or not no or not r['ticker']:return
  ab=(yes.split()[0].upper(),no.split()[0].upper());g,m,t=key(r);teams=g.split('_')[-2:]
  if m=='total' and ab!=('OVER','UNDER') or m!='total' and set(ab)!=set(teams):raise ValueError('Invalid native team labels')
  if terms.setdefault(key(r),ab)!=ab:raise ValueError('Conflicting original pair orientation')
  evidence[key(r)]=src
 for name in ['public/historical-2025-full-census.csv','public/season-targets.csv','public/asof-t15-ledger.csv']:
  input_hash[name]=SHA(z.read(name))
  for r in rows(z,name):
   if r.get('terms'):
    t=json.loads(r['terms']);assert t['ticker']==r['ticker']
    register(r,t.get('yes_team',t.get('yes_side')),t.get('no_team',t.get('no_side')),t['terms_sha256'])
   else:register(r,r.get('yes_label'),r.get('no_label'),input_hash[name])
 n='data/cross-terms.csv.gz';input_hash[n]=SHA(eng.read(n))
 for r in csv.DictReader(io.StringIO(gzip.decompress(eng.read(n)).decode())):register(r,r['yes_label'],r['no_label'],input_hash[n])
 n='data/historical-native-recovered.json.gz';input_hash[n]=SHA(eng.read(n))
 for r in json.loads(gzip.decompress(eng.read(n)))['rows']:
  if not r.get('terms'):continue
  t=json.loads(r['terms']);assert t['ticker']==r['ticker']
  register(r,t.get('yes_team',t.get('yes_side')),t.get('no_team',t.get('no_side')),t['terms_sha256'])
 R=[];sched={}
 for r in rows(z,'public/asof-t15-ledger.csv'):
  g,m,t=key(r)
  assert tuple(g.split('_')[:2])==(r['season'],str(r['week']).zfill(2))
  sched.setdefault(g,r['official_kickoff_utc'])
  if r['settled_native_side'] not in ('YES','NO') or r['status'] not in ('provider-observed matched grade','verified native earlier grade','verified native exact grade'):
   exceptions.append([g,m,r['status'],r['reason']]);continue
  k=key(r)
  if r['decision_source']=='direct' and r['season']=='2026':
   assert r['original_model_issue_utc'] and datetime.fromisoformat(r['original_model_issue_utc'])<=datetime.fromisoformat(r['provider_snapshot_utc'])
  R.append({k:r[k] for k in ['game_id','season','week','market','ticker','official_kickoff_utc','cutoff_utc','provider_snapshot_utc','settlement_utc','settlement_sha256','original_model_issue_utc','original_side_issue_utc','settled_native_side','model_side','control_side','decision_source','yes_gross','no_gross','native_exact_eligible','native_marketwide_certified','model_correct','control_correct','status','provider_raw_sha256']} | {'labels':terms.get(k),'label_source':evidence.get(k)})
 assert len(R)==993 and len(sched)==763
 data=dict(rows=R,fixtures=sched,exceptions=exceptions,source_members=input_hash,checkpoint=SHA(raw),owner_reference=SHA(owner))
 a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_bytes(gzip.compress(json.dumps(data,separators=(',',':')).encode(),mtime=0));print(len(R),len(exceptions),'oriented',sum(bool(r['labels']) for r in R),flush=True)
if __name__=='__main__':main()
