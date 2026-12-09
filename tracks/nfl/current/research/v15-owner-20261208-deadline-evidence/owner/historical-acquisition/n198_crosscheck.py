from pathlib import Path
import zipfile,gzip,json,csv,collections,hashlib
from datetime import datetime,timezone,timedelta
from fractions import Fraction
p=Path('/mnt/data/nfl-round7/quotes');root=p/'seed'
fac={f['game_id']:f for f in json.loads((root/'fixtures.json').read_bytes())};cat={r['native_ticker']:r for r in csv.DictReader(gzip.open(root/'native-contracts.csv.gz','rt')) if r['official_2026_game_id']};oldraw={r['raw_sha256'] for r in json.loads(gzip.decompress((root/'native-input-receipts.json.gz').read_bytes())).values()}
online={};key=lambda s:int(datetime.fromisoformat(s.replace('Z','+00:00')).timestamp())
with zipfile.ZipFile(root/'frames.zip') as z:
 for n in z.namelist():
  if n.startswith(('native-endpoints/','native/','earlier/','production/','source-proof/')):
   v=json.loads(gzip.decompress(z.read(n)))
   if v.get('native_pair'):
    for a in v.get('native_rivals') or [v['native_pair']]:
     online[a['ticker'],key(a['clock'])]=(Fraction(a['yes_gross']),Fraction(a['no_gross']))
existing={(h,r['game_id'],r['market']):r['bookmaker_update_utc'] for h in ('T-5d','T-1d','T-1h') for r in csv.DictReader((root/(h+'.csv')).open()) if r['fixture_status']=='COMPLETED' and r['season_type']=='REG'}
cnt=collections.Counter();new=set();conflict=[];by_gid=collections.Counter();support=collections.Counter();unseen_hash=set()
with zipfile.ZipFile(p/'n198-candles.zip') as z:
 for r in json.loads(z.read('receipts.json')):
  t=r['ticker'];c=cat.get(t)
  if not c:continue
  m,g=c['market'],c['official_2026_game_id'];f=fac[g];kick=key(f['scheduled_start_utc']);rec=r['receipt'];raw=z.read('bodies/'+rec['sha256']+'.json');assert hashlib.sha256(raw).hexdigest()==rec['sha256']
  if rec['sha256'] not in oldraw:unseen_hash.add(rec['sha256'])
  obj=json.loads(raw);assert obj['ticker']==t
  for b in obj['candlesticks']:
   bars=[b.get('yes_ask') or {},b.get('yes_bid') or {}]
   schema=tuple('close_dollars' if 'close_dollars' in leg else 'close' if 'close' in leg else 'none' for leg in bars);cnt[schema]+=1;u=b['end_period_ts']
   try:
    ask,bid=[Fraction(leg[ky]) for leg,ky in zip(bars,schema)]
    if not 0<bid<=ask<1 or u>=kick or u<key(c['opened_utc']):continue
   except (ValueError,KeyError,TypeError):continue
   v=1/ask,1/(1-bid);orig=online.get((t,u))
   if orig and orig!=v:conflict.append((t,u,orig,v))
   if orig==v:support['matching_endpoint_values']+=1
   if orig is None:support['previously_absent_endpoint']+=1
   for h,mins in [('T-5d',7200),('T-1d',1440),('T-1h',60)]:
    if u<=kick-mins*60 and (h,g,m) in existing and not existing[h,g,m]:
     new.add((h,g,m));by_gid[g]+=1
print('legacy_shapes',cnt,'overlap',support,'conflicts',len(conflict),'conflicts_example',str(conflict[:2]),'new_raw_bodies',len(unseen_hash),'new_coverage',sorted(new))
(p/'n198-audit.json').write_text(json.dumps(dict(unseen_raw_body_count=len(unseen_hash),overlap=dict(support),conflicting_endpoints=len(conflict),new_coverage=sorted(new),schema={str(k):v for k,v in cnt.items()}),indent=2))
