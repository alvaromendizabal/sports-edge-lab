from pathlib import Path
from datetime import datetime,timezone,timedelta
from collections import Counter,defaultdict
import json,zipfile,csv,gzip,io,math
P=Path(__file__).resolve().parent
def dt(s):return datetime.fromisoformat(s.replace('Z','+00:00')).astimezone(timezone.utc)
def km(a,b):
 p1,l1,p2,l2=map(math.radians,(a[0],a[1],b[0],b[1]))
 return 6371.0088*2*math.asin(min(1,(math.sin((p1-p2)/2)**2+math.cos(p1)*math.cos(p2)*math.sin((l1-l2)/2)**2)**.5))
def build(ret,vintages):
 with zipfile.ZipFile(ret) as z:
  games={str(g['game_id']):g for g in json.loads(z.read('V15_SOURCE_SCHEDULE.json')) if str(g['season']) in ('2025','2026') and g['status']=='completed'}
  games.update({g['game_id']:g for g in json.loads(z.read('V15_SCHEDULE.json'))['rows'] if g['status']=='completed'})
 editions=[(dt(e['published_utc']),e['commit'],{r['game_id']:r for r in e['rows']}) for e in json.load(gzip.open(vintages)).values()]
 editions.sort(key=lambda t:t[0])
 venues={}
 for r in csv.DictReader((P/'venues.csv').open()):
  if not r['home_venue_id'] or not r['location'] or ',' not in r['location']:continue
  coords=tuple(map(float,r['location'].strip('() ').split(',')))
  venues[str(int(float(r['home_venue_id'])))]=(coords,r['home_venue'])
 roofs=defaultdict(set)
 for f in sorted((P/'raw').glob('roof*.json.gz')):
  for event in json.loads(gzip.decompress(f.read_bytes()))['events']:
   if not event['date'].startswith(('2024','2025-01')):continue
   for c in event['competitions']:
    v=c.get('venue',{})
    if v.get('id') and type(v.get('indoor')) is bool: roofs[v['id']].add(v['indoor'])
 stations=json.loads((P/'taf-meta').read_bytes())['features'];result=[]
 for gid,g in games.items():
  if not g.get('scheduled_start_utc'):continue
  start=dt(g['scheduled_start_utc']);cut=dt(g['cutoff_utc']) if g.get('cutoff_utc') else start-timedelta(minutes=15)
  if (start-cut).total_seconds()!=900:continue
  opts=[(e,ref,rs[gid]) for e,ref,rs in editions if e<=cut and gid in rs and str(rs[gid]['season'])==str(g['season'])]
  row=dict(game_id=gid,season=str(g['season']),home=g['home'],away=g['away'],cutoff_utc=cut.isoformat(),kickoff_utc=start.isoformat(),status='')
  if not opts:row['status']='No prior dated venue edition'
  else:
   source,ref,ed=opts[-1];vid=ed.get('venue_id','');row.update(venue_id=vid,venue=ed.get('venue',''),venue_published_utc=source.isoformat(),venue_commit=ref)
   if ed.get('completed','').lower()=='true' or dt(ed['start_date'])!=start:row['status']='Earlier schedule disagrees with kickoff or game state'
   elif vid not in venues:row['status']='No pre-2025 venue coordinates'
   elif roofs.get(vid)!={False} or any(t in (ed['venue'] or '').lower() for t in ('dome','retractable','ford field','allegiant','at&t stadium','nrg stadium','mercedes-benz','lucas oil','state farm stadium','sofi stadium','u.s. bank','comerica center','globe life','caesars superdome','american family field','chase field','kibbie','enmarket arena')):row['status']='Indoor, retractable or unverified outdoor classification'
   else:
    xy,name=venues[vid];candidates=[]
    for s in stations:
     pr=s['properties'];loc=s.get('geometry')
     if pr.get('country')!='US' or not loc or not pr.get('archive_begin') or pr['archive_begin']>=g['scheduled_start_utc'][:10] or (pr.get('archive_end') and pr['archive_end']<g['scheduled_start_utc'][:10]):continue
     dist=km(xy,tuple(reversed(loc['coordinates'][:2])));candidates.append((dist,s['id']))
    if candidates:
     dist,station=min(candidates);row.update(airport=station,km=round(dist,3),latitude=xy[0],longitude=xy[1])
     if dist>50:row['status']='Nearest archived TAF station over 50 km'
    else:row['status']='No US TAF station reference'
  result.append(row)
 return result
if __name__=='__main__':
 import sys
 rows=build(*sys.argv[1:]);(P/'locations.json').write_text(json.dumps(rows,sort_keys=True))
 print(Counter((r['season'],r['status'] or 'eligible') for r in rows));print(len({r.get('airport') for r in rows if not r['status']}))
