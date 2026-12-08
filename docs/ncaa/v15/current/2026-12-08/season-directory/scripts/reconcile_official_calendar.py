from pathlib import Path
from collections import Counter,defaultdict
import json,gzip,csv,hashlib,io,datetime
from zoneinfo import ZoneInfo
import argparse
parser=argparse.ArgumentParser(description='Reconcile the captured dated official NCAA pages against two original signed fixture ledgers.')
parser.add_argument('--pages',required=True,type=Path)
parser.add_argument('--men-fixtures',required=True,type=Path)
parser.add_argument('--women-fixtures',required=True,type=Path)
parser.add_argument('--out',required=True,type=Path)
args=parser.parse_args()
p=args.out;p.mkdir(parents=True,exist_ok=True);root=args.pages
def put(name,rs):
 h=io.StringIO(newline='');w=csv.DictWriter(h,fieldnames=list(rs[0]),lineterminator='\n');w.writeheader();w.writerows(rs);bs=h.getvalue().encode()
 (p/name).write_bytes(gzip.compress(bs,mtime=0) if name.endswith('.gz') else bs)
def rows(path):
 with gzip.open(path,'rt',newline='') as f:return list(csv.DictReader(f))
by={r['game_id']:r for path in (args.men_fixtures,args.women_fixtures) for r in rows(path)}
pages=[];entries=defaultdict(list);excluded=[]
for path in sorted(root.glob('*-rows.json')):
 d=json.loads(path.read_bytes());raw=gzip.decompress((root/(d['league']+'-'+d['day']+'.json.gz')).read_bytes());assert hashlib.sha256(raw).hexdigest()==d['sha256']
 jd=json.loads(raw)
 assert 'data' in jd and ('contests' in jd['data'] or 'contests' in str(jd['data'].keys()).lower()) and 'errors' not in jd,(path,jd.keys())
 page={k:d[k] for k in ('league','day','url','source_http_date','observed_at','sha256')}|{'source_rows':len(d['rows'])};pages.append(page)
 for r in d['rows']:
  t=r['teams'];g=r['id']
  if not g or not all(t[s]['label'] for s in ('home','away')) or not any(t[s]['id'] for s in ('home','away')):
   excluded.append(dict(league=d['league'],day=d['day'],game_id=g,reason='Incomplete matchup or team identity'));continue
  entries[g].append(dict(league=d['league'],game_id=g,date_eastern=d['day'],scheduled_start=r['tip'] or '',status=r['status'],away=t['away']['label'],home=t['home']['label'],away_final=t['away']['score'] if r['status']=='completed' else '',home_final=t['home']['score'] if r['status']=='completed' else '',official_observed_utc=d['observed_at'],source_sha256=d['sha256'],official_presence='returned on dated NCAA scoreboard'))
assert len(pages)==392 and len(set((r['league'],r['day']) for r in pages))==392
pageindex={(r['league'],r['day']):r for r in pages}
conflicts=[];normalized={}
for g,ls in entries.items():
 if len(ls)>1:conflicts.append((g,ls))
 ls.sort(key=lambda r:(bool(r['scheduled_start']),r['status']=='completed',r['official_observed_utc']))
 normalized[g]=ls[-1]
changes=[];counts=Counter()
for g in sorted(set(by)|set(normalized)):
 old=by.get(g,{});obs=normalized.get(g,{})
 if not obs:
  l=old['league'];day=old['date_pacific']
  if old['scheduled_start']:day=datetime.datetime.fromisoformat(old['scheduled_start'].replace('Z','+00:00')).astimezone(ZoneInfo('America/New_York')).date().isoformat()
  pg=pageindex[l,day]
  obs=dict(league=l,game_id=g,date_eastern=day,scheduled_start=old['scheduled_start'],status='removed_from_current_schedule' if old['status']=='upcoming' else old['status'],away=old['away'],home=old['home'],away_final=old['away_final'],home_final=old['home_final'],official_observed_utc=pg['observed_at'],source_sha256=pg['sha256'],official_presence='absent in all '+str(196)+' NCAA date pages for division; retained in archive')
  normalized[g]=obs
 keys=['away','home','scheduled_start','status','away_final','home_final']
 diff=[k for k in keys if str(old.get(k) or '')!=str(obs.get(k) if obs.get(k) is not None else '')]
 kind='added' if not old else 'absent from current schedule' if g not in entries else 'revised' if diff else 'same'
 counts[obs['league'],kind]+=1
 if kind!='same':changes.append(dict(league=obs['league'],game_id=g,change=kind,fields='|'.join(diff),**{'prior_'+k:old.get(k,'') for k in keys},**{'current_'+k:obs.get(k,'') for k in keys},source_utc=obs['official_observed_utc'],source_sha256=obs['source_sha256']))
put('full-season-pages.csv',pages);put('full-season-official.csv.gz',[normalized[k] for k in sorted(normalized)]);put('full-season-reconciliation.csv',changes)
stats={'date_start':'2026-10-07','owner_core_date_start':'2026-11-01','date_end':'2027-04-20','pages':len(pages),'nonempty_pages':sum(r['source_rows']>0 for r in pages),'page_clock_range_utc':[min(r['observed_at'] for r in pages),max(r['observed_at'] for r in pages)],'source_game_objects':sum(r['source_rows'] for r in pages),'excluded':excluded,'duplicate_id_groups':conflicts,'divisions':{l:{'announced_archive':sum(r['league']==l for r in normalized.values()),'official_current':sum(ls[0]['league']==l for ls in entries.values()),'source_date_pages':sum(r['league']==l for r in pages),'empty_dates':sum(r['league']==l and not r['source_rows'] for r in pages),'changes':{k:v for (lg,k),v in counts.items() if lg==l},'status':dict(Counter(r['status'] for r in normalized.values() if r['league']==l))} for l in ('ncaam','ncaaw')}}
(p/'full-season-summary.json').write_text(json.dumps(stats,indent=2)+'\n')
print(json.dumps({k:v for k,v in stats.items() if k not in ('excluded','duplicate_id_groups')},indent=2));print('excluded',len(excluded),'duplicates',len(conflicts))
