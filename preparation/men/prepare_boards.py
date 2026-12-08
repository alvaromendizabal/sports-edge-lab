"""Bounded NCAA board preparation. Reuse verified owner returns; no model fitting or main-run dispatch."""
import argparse, collections, csv, datetime as dt, gzip, hashlib, io, json, math, pathlib, re, sys, zipfile, urllib.request, urllib.parse, unicodedata, concurrent.futures
from fractions import Fraction
from zoneinfo import ZoneInfo
import boto3
UTC=dt.timezone.utc
PT=ZoneInfo('America/Los_Angeles')
import os
account=boto3.client('sts').get_caller_identity()['Account']
bucket=os.getenv('SPORTS_EDGE_BUCKET') or f'sagemaker-sports-edge-lab-{account}-us-west-2'
prefix='projects/ncaa_basketball/v15/provider/20261208T0145Z/'
s3=boto3.client('s3',region_name='us-west-2')
path=pathlib.Path.home()/'ncaa_v15_oddsapi_20261208_0145'
out=pathlib.Path.home()/'ncaa_v15_provider_board_20261208'
out.mkdir(exist_ok=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def get(key):return s3.get_object(Bucket=bucket,Key=key)['Body'].read()
def put(key,data):
 h=sha(data)
 s3.put_object(Bucket=bucket,Key=key,Body=data,Metadata={'sha256':h})
 assert sha(get(key))==h
 return dict(key=key,sha256=h,bytes=len(data))
def j(data):return json.dumps(data,indent=2,ensure_ascii=False).encode()
def tick(t):
 if isinstance(t,dt.datetime):return t
 return dt.datetime.fromisoformat(str(t).replace('Z','+00:00')) if t else None
def z(t):return tick(t).astimezone(UTC).isoformat(timespec='seconds').replace('+00:00','Z') if t else ''
def dumpcsv(rows):
 out=io.StringIO(newline='');fields=list(dict.fromkeys(k for r in rows for k in r)) or ['game_id']
 w=csv.DictWriter(out,fields);w.writeheader();w.writerows(rows);return out.getvalue().encode()
def tables(b):return list(csv.DictReader(io.StringIO(b.decode())))
def norm(s):
 s=unicodedata.normalize('NFKD',str(s)).encode('ascii','ignore').decode().lower().replace('&','and')
 for k,v in [('st','state'),('univ','university'),('fla','florida'),('mich','michigan'),('ill','illinois'),('ala','alabama'),('conn','connecticut'),('ga','georgia'),('caro','carolina')]:s=re.sub(r'\b'+k+r'\b',v,s)
 return re.sub(r'[^a-z0-9]','',s)
alias_extra={'Southeastern La.':'SE Louisiana Lions',"St. John's (NY)":"St. John's Red Storm",'USC Upstate':'South Carolina Upstate Spartans','LMU (CA)':'Loyola Marymount Lions','Lamar University':'Lamar Cardinals','Queens (NC)':'Queens University Royals','Eastern Ky.':'Eastern Kentucky Colonels','A&M-Corpus Christi':'Texas A&M-CC Islanders','Southern Ind.':'Southern Indiana Screaming Eagles','Central Conn. St.':'Central Connecticut St Blue Devils','UTRGV':'UT Rio Grande Valley Vaqueros','LSU New Orleans':'New Orleans Privateers','Southern California':'USC Trojans','St. Thomas (MN)':'St. Thomas (MN) Tommies','Southeast Mo. St.':'SE Missouri St Redhawks','Alcorn':'Alcorn St Braves','Northern Ky.':'Northern Kentucky Norse','Miami (FL)':'Miami Hurricanes','Southern U.':'Southern Jaguars','Eastern Wash.':'Eastern Washington Eagles','Col. of Charleston':'Charleston Cougars',"Saint Mary's (CA)":"Saint Mary's Gaels",'Army West Point':'Army Knights','Northern Ariz.':'Northern Arizona Lumberjacks'}
def source(url):
 with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'SportsEdgeLab/15.0','Accept':'application/json'}),timeout=25) as r:
  body=r.read()
 h=sha(body);(out/'sources').mkdir(exist_ok=True);(out/'sources'/(h+'.json')).write_bytes(body)
 return json.loads(body),z(dt.datetime.now(UTC)),h
def refresh(l,day):
 p=lambda d:json.dumps(d,separators=(',',':'))
 params=dict(extensions=p({'persistedQuery':{'sha256Hash':'7287cda610a9326931931080cb3a604828febe6fe3c9016a7e4a36db99efdb7c','version':1}}),variables=p({'contestDate':day.strftime('%Y/%m/%d'),'division':1,'seasonYear':2026,'sportCode':'MBB' if l=='ncaam' else 'WBB'}))
 try:
  d,rec,h=source('https://sdataprod.ncaa.com/?'+urllib.parse.urlencode(params));return day,rec,h,d['data']['contests']
 except (OSError,KeyError,ValueError) as e:return day,'',None,[]
def fetch_owner(l):
 pointer=json.loads(get('projects/ncaa_basketball/v15/owners/'+l+'/LATEST_VERIFIED.json'));meta=pointer['receipt'];raw=get(meta['key']);assert sha(raw)==meta['sha256']
 receipt=json.loads(raw);parts=[]
 for ref in receipt['parts']:
  b=get(ref['key']);assert sha(b)==ref['sha256'];parts.append(b)
 archive=b''.join(parts);assert sha(archive)==receipt['archive_sha256']
 zipf=zipfile.ZipFile(io.BytesIO(archive))
 for n,v in receipt['members'].items():
  raw=zipf.read(n);assert len(raw)==v['bytes'] and sha(raw)==v['sha256']
 return zipf,receipt
def get_sources(l):
 historical=collections.defaultdict(list);upcoming=collections.defaultdict(list);labels=set();counts=collections.Counter()
 for f in sorted((path/(l+'-odds')).glob('*.json')):
  r=json.loads(f.read_bytes());route=r['route']
  if not route.endswith('/odds'):continue
  raw=(path/(l+'-odds')/'bodies'/(r['sha256']+'.json')).read_bytes()
  assert sha(raw)==r['sha256'] and json.loads(raw)==r['data'] and r['params']['bookmakers']=='kalshi'
  counts[f.name.split('_')[0],r['http_status']]+=1
  if r['http_status']!=200:continue
  hist=route.startswith('historical/');obj=r['data']['data'] if hist else r['data']
  for ev in obj if isinstance(obj,list) else [obj]:
   if not ev.get('commence_time') or not ev.get('home_team'):continue
   labels.update([ev['home_team'],ev['away_team']]);day=str(tick(ev['commence_time']).astimezone(ZoneInfo('America/New_York')).date())
   # Preserve original source digest although the parser receives a single event slice with its original clocks.
   rec=dict(r,data=(dict(r['data'],data=ev) if hist else ev))
   if hist:historical[(r['params']['date'],day)].append((ev,rec))
   else:upcoming[day].append((ev,rec))
 return historical,upcoming,labels,counts
def enrich(l,fs,labels):
 sport='mens-college-basketball' if l=='ncaam' else 'womens-college-basketball'
 obj,_,digest=source('https://site.api.espn.com/apis/site/v2/sports/basketball/'+sport+'/teams?limit=1000&groups=50')
 es={x['team']['id']:x['team'] for x in obj['sports'][0]['leagues'][0]['teams']}
 candidates=collections.defaultdict(set);byid={};official=collections.defaultdict(set)
 for eid,e in es.items():
  for k in ('displayName','location','abbreviation','shortDisplayName'):
   if e.get(k):candidates[norm(e[k])].add(eid)
 for f in fs.values():
  for side in ('home','away'):
   t=f.get(side+'_native_id') or f[side];official[t].update([f[side],*(f.get(side+'_aliases') or [])])
   if f.get(side+'_espn_team_id'):byid[t]=f[side+'_espn_team_id'].split(':')[-1]
 owners=collections.defaultdict(set)
 for tid,als in official.items():
  ids={byid[tid]} if tid in byid else set().union(*(candidates[norm(a)] for a in als if len(candidates[norm(a)])==1))
  if len(ids)==1:
   e=es.get(next(iter(ids)),{});mascot=e.get('name','');base={*als,*(e.get(k,'') for k in ('location','shortDisplayName','abbreviation'))};als.update(e.get(k,'') for k in ('location','displayName','shortDisplayName','abbreviation'));als.update(a+' '+mascot for a in base if a and mascot)
  vals=list(als)
  for a in vals:
   if a.strip() in alias_extra:als.add(alias_extra[a.strip()])
  for a in als:
   if a:owners[norm(a)].add(tid)
 for label in labels:
  ids=owners[norm(label)]
  if len(ids)==1:official[next(iter(ids))].add(label)
 for f in fs.values():
  for side in ('home','away'):f[side+'_aliases']=sorted(x for x in official[f.get(side+'_native_id') or f[side]] if x)
 return digest

def prep(l,adapter,model_zip,anchor):
 zi,receipt=fetch_owner(l);root=out/l;pub=root/'public';pub.mkdir(parents=True,exist_ok=True)
 (root/'owner.zip').write_bytes(zi.fp.getvalue());(root/'owner-receipt.json').write_bytes(j(receipt))
 def member(n):return json.loads(zi.read(n))
 fs={f['game_id']:f for f in member('state/fixtures.json')};old={r['game_id']:r for r in tables(gzip.decompress(zi.read('public/fixtures.csv.gz')))}
 try:archive=member('state/latest_pregame_board.json')
 except KeyError:archive={}
 originals={g:f['status'] for g,f in fs.items()};days=[anchor+dt.timedelta(days=i) for i in range(-2,15)]
 source_info={}
 with concurrent.futures.ThreadPoolExecutor(5) as ex:
  for day,rec,h,items in ex.map(lambda d:refresh(l,d),days):
   source_info[str(day)]=dict(observed=rec,sha256=h,contests=len(items))
   for c in items:
    teams={t['isHome']:t for t in c['teams']};gid=l+':ncaa:contest:'+str(c['contestId'])
    tip=z(dt.datetime.fromtimestamp(int(c['startTimeEpoch']),UTC)) if c.get('hasStartTime') and c.get('startTimeEpoch') else None
    if gid not in fs:
     fs[gid]=dict(game_id=gid,league=l,season='2026-27',home=teams[True]['nameShort'],away=teams[False]['nameShort'],source_date=str(day),neutral_site=None,schedule_published_at=rec,schedule_sha256=h)
     for side,flag in [('home',True),('away',False)]:fs[gid][side+'_native_id']=l+':ncaa:team:seoname:'+teams[flag]['seoname'] if teams[flag]['seoname'] else None
     old[gid]=dict(game_id=gid,home=teams[True]['nameShort'],away=teams[False]['nameShort'],league=l)
    f=fs[gid]
    if (f['home'].strip(),f['away'].strip())!=(teams[True]['nameShort'].strip(),teams[False]['nameShort'].strip()):continue
    if tick(tip)!=tick(f.get('scheduled_start')):f.update(schedule_published_at=rec,schedule_sha256=h)
    f.update(scheduled_start=tip,status={'P':'upcoming','F':'completed','I':'in progress'}.get(c['gameState'],c['statusCodeDisplay']),source_sha256=h,schedule_observed_at=rec)
    for side,flag in [('home',True),('away',False)]:f[side+'_points']=teams[flag]['score']
 from validation import score_history,probability
 with zipfile.ZipFile(model_zip) as zz:assets=json.loads(zz.read('seeds/'+l+'/validation_assets.json'))
 for k,v in member('state/asset_updates.json').items():assets.setdefault(k,{}).update(v)
 for g,f in fs.items():
  if f['status']=='completed' and isinstance(f.get('home_points'),int) and isinstance(f.get('away_points'),int) and f.get('schedule_observed_at') and f.get('source_sha256'):
   oc=assets['score_clocks'].get(g)
   if not oc or (oc['home_points'],oc['away_points'])!=(f['home_points'],f['away_points']):
    assets['score_clocks'][g]=dict(home=f['home'],away=f['away'],home_points=f['home_points'],away_points=f['away_points'],available_at=f['schedule_observed_at'],source_hashes=[f['source_sha256']])
 now=dt.datetime.now(UTC);scores=score_history(list(fs.values()),assets,now,latest_pregame=True)
 historical,upcoming,labels,requests=get_sources(l);directory_digest=enrich(l,fs,labels)
 counts=collections.Counter((x['source_date'],x['away'],x['home']) for x in fs.values())
 for f in fs.values():f['verified_unique_pair_date']=counts[(f['source_date'],f['away'],f['home'])]==1
 (root/'fixtures_refreshed.json').write_bytes(j(list(fs.values())))
 (root/'official-source-receipts.json').write_bytes(j(source_info))
 week=[];following=[];ledger=[];hist_ids=set();census=collections.Counter(f['status'] for f in fs.values());supp={}
 for g,f in fs.items():
  r=old[g];tip=tick(f.get('scheduled_start'));day=tip.astimezone(PT).date() if tip else dt.date.fromisoformat(f['source_date'])
  cut=tip-dt.timedelta(minutes=15) if tip else None;live=f['status']=='upcoming' and (tip>now if tip else day>now.astimezone(PT).date());final=f['status']=='completed'
  row=dict(game_id=g,league=l,away=f['away'],home=f['home'],date_pacific=str(day),scheduled_start=z(tip),cutoff_utc=z(cut),cutoff_pacific=cut.astimezone(PT).isoformat() if cut else '',status=f['status'],final_away=f.get('away_points') if final else '',final_home=f.get('home_points') if final else '',board_as_of=z(now),latest_schedule_receipt=f.get('schedule_observed_at'))
  if final and originals.get(g)!='completed':hist_ids.add(g)
  if not (anchor<=day<=anchor+dt.timedelta(days=13)):
   ledger.append(dict(r,current_status=f['status'],current_away_points=f.get('away_points') if final else '',current_home_points=f.get('home_points') if final else ''));continue
  sc=scores.get(g,{});xx=assets.get('forecasts',{}).get(g,{})
  good=(live and tip and tick(xx.get('scheduled_start'))==tip and xx.get('forecast_source_sha256') and (xx.get('home'),xx.get('away'))==(f['home'],f['away']) and xx.get('latest_feature_at') and xx.get('forecast_issued_at') and tick(xx['latest_feature_at'])<=tick(xx['forecast_issued_at'])<=now)
  v=xx if good else sc.get(5,{})
  margin=v.get('home_margin') if good else v.get('margin');total=v.get('predicted_total') if good else v.get('total');wp=v.get('winner_pick') if good else None
  if live and not good and r.get('point_forecast_recorded_at') and tick(r['point_forecast_recorded_at'])<=now and r.get('predicted_home_margin') and r.get('predicted_total'):
   margin=float(r['predicted_home_margin']);total=float(r['predicted_total']);wp=r.get('winner_pick')
  wp=wp or (f['home'] if margin>=0 else f['away']) if margin is not None else None
  wprob=v.get('winner_probability') if good else (float(r['winner_pick_probability']) if wp==r.get('winner_pick') and r.get('winner_pick_probability') else probability(margin,sc.get('scale',{}).get('margin')))
  forecast_time=xx.get('forecast_issued_at') if good else r.get('point_forecast_recorded_at') or z(now) if live else None
  row.update(home_margin=margin,projected_total=total,forecast_time=forecast_time,forecast_route='retained pregame points' if good else 'earlier-score projection')
  evs=upcoming.get(f['source_date'],[])
  candidates=[(e,rr) for e,rr in evs if adapter.matches(f,e)] if live else []
  candidates.sort(key=lambda x:(x[1]['received_at'],'/events/' in x[1]['route']),reverse=True)
  for m in ('winner','spread','total'):
   pre=m+'_';arc=archive.get(g,{}).get('markets',{}).get(m,{})
   def setm(**kw):row.update({pre+k:v for k,v in kw.items()})
   if not live:
    if arc.get('side_issued_at') and tip and tick(arc['side_issued_at'])<tip and arc.get('model_pick'):
     setm(pick=arc['model_pick'],probability=arc.get('side_probability'),issue_utc=arc['side_issued_at'],quote_utc=arc.get('quote_observed_at'),ticker=(arc.get('selection') or {}).get('ticker'),basis='original pregame issue',gap='')
    elif tip and r.get(m+'_side_issue_clock') and tick(r[m+'_side_issue_clock'])<tip and r.get(m+'_pick'):
     issue=r[m+'_side_issue_clock'];validation_quote=r.get(m+'_quote_as_of')
     # The native validation quote and the price attached to the original issue have separate provenance.
     if m=='winner':
      setm(pick=r[m+'_pick'],issue_utc=issue,quote_utc=None,validation_quote_utc=validation_quote,basis=r[m+'_issue_status'],gap='No price or quote time was recorded with this original winner forecast.')
     else:
      supported=validation_quote and tick(validation_quote)<=tick(issue)
      setm(pick=r[m+'_pick'],issue_utc=issue,quote_utc=validation_quote if supported else None,validation_quote_utc=validation_quote,basis=r[m+'_issue_status'],gap='' if supported else 'No quote linked to the original side issue.')
    else:setm(gap='No recovered pregame side issue for this fixture and market')
    continue
   results=[(adapter.select(f,rr,m),rr) for _,rr in candidates]
   ready=[(res,rr) for res,rr in results if res.get('selection') or m=='winner' and res.get('team_prices',{}).get(wp)]
   if ready:
    res,rr=ready[0];choice=res.get('selection');side=None;prob=None
    if m=='winner':
     offer=res.get('team_prices',{}).get(wp)
     if offer:
      setm(pick=wp,probability=wprob,gross=offer['gross'],ticker=offer.get('ticker'),quote_utc=offer['quote_time'],received_utc=rr['received_at'],issue_utc=z(now),source_sha256=rr['sha256'],basis='latest pregame provider quote',gap='')
      continue
    elif choice:
     threshold=float(Fraction(str(choice['threshold'])))
     dist=(margin if choice['yes_team']==f['home'] else -margin)-threshold if m=='spread' and margin is not None else total-threshold if m=='total' and total is not None else None
     if dist is not None:
      side='YES' if dist>0 else 'NO';prob=probability(dist,sc.get('scale',{}).get('margin' if m=='spread' else 'total'))
      setm(pick=choice[side.lower()+'_label'],probability=prob,gross=choice[side.lower()+'_gross'],ticker=choice.get('ticker'),quote_utc=choice['quote_time'],received_utc=rr['received_at'],issue_utc=z(now),source_sha256=rr['sha256'],basis='latest pregame provider quote',gap='',two_sided=True,observed_pairs=res['observed_pairs'],maximin_proof='provider menu only',shorter_side=choice.get('shorter_side'),identity_class=choice.get('identity_class'));continue
   why=(results[0][0].get('reason') if results else None) or ('Official tip time unavailable for provider join' if not tip else 'Provider returned no matched Kalshi '+m+' price for this fixture')
   if arc.get('side_issued_at') and arc.get('model_pick') and (tip is None or tick(arc['side_issued_at'])<tip) and (m!='winner' or wp==arc['model_pick']):
    ch=arc.get('selection') or {};setm(pick=arc['model_pick'],probability=arc.get('side_probability'),gross=ch.get((arc.get('model_side') or '').lower()+'_gross_exact'),ticker=ch.get('ticker'),quote_utc=arc.get('quote_observed_at'),issue_utc=arc['side_issued_at'],basis='last known pregame issue',gap=why)
   elif m=='winner' and wp:setm(pick=wp,probability=wprob,issue_utc=xx.get('forecast_issued_at') if good else z(now),basis='unpriced winner forecast',gap=why)
   else:setm(gap=why)
  if anchor<=day<=anchor+dt.timedelta(days=7):week.append(row)
  if anchor+dt.timedelta(days=7)<=day<=anchor+dt.timedelta(days=13):following.append(row)
  ledger.append(dict(r,current_status=f['status'],current_home_points=f.get('home_points') if final else '',current_away_points=f.get('away_points') if final else '',**{'provider_board_'+k:v for k,v in row.items() if k not in ('game_id','away','home','league')}))
 for p,rows in [('week.csv',week),('following-week.csv',following)]:rows.sort(key=lambda r:(r['date_pacific'],r['scheduled_start'] or '~',r['away']));(pub/p).write_bytes(dumpcsv(rows))
 (pub/'fixtures.csv.gz').write_bytes(gzip.compress(dumpcsv(ledger),mtime=0))
 for day in sorted({r['date_pacific'] for r in week}):
  rs=[r for r in week if r['date_pacific']==day]
  lines=[f'# NCAA Division I {l} · {day}','','Prices are gross decimal payouts reported for Kalshi by The Odds API. A prior issue retains its actual observation and issue time. See the CSV for every clock and source gap.','','| Fixture | Status | Tip (Pacific) | Winner | Spread | Total |','| --- | --- | --- | --- | --- | --- |']
  for r in rs:
   def show(m):
    p=r.get(m+'_pick')
    if not p:return r.get(m+'_gap') or 'No eligible forecast'
    prob=r.get(m+'_probability');gross=r.get(m+'_gross')
    return p+(f' ({float(prob):.1%})' if prob not in (None,'') else '')+(f' · {float(Fraction(str(gross))):.2f}×' if gross else '')+' · '+r.get(m+'_basis','')
   lines.append('| '+' | '.join([r['away'].strip()+' at '+r['home'].strip(),r['status'],tick(r['scheduled_start']).astimezone(PT).strftime('%-I:%M %p') if r['scheduled_start'] else 'TBD',*[show(m) for m in ('winner','spread','total')]])+' |')
  (pub/('board-'+day+'.md')).write_text('\n'.join(lines+['','[All prices, clocks and gaps](week.csv)'])+'\n')
 for n in ('coverage.json','matched.csv','validation.csv','validation_rows.csv.gz','target_examples.json'):
  try:(pub/n).write_bytes(zi.read('public/'+n))
  except KeyError:pass
 summary=dict(league=l,as_of=z(now),owner_run_id=receipt['run_id'],source_owner_finals=receipt['identity']['completed_fixtures'],announced=len(fs),census=dict(census),week=len(week),following=len(following),new_official_finals=sorted(hist_ids),status=dict(collections.Counter(r['status'] for r in week)),provider_requests={'|'.join(map(str,k)):v for k,v in requests.items()},espn_source_sha256=directory_digest,upcoming_counts={m:dict(collections.Counter(r.get(m+'_basis','missing') if r.get(m+'_pick') else 'missing' for r in week if r['status']=='upcoming' and (not r['scheduled_start'] or tick(r['scheduled_start'])>now))) for m in ('winner','spread','total')})
 (pub/'provider-board-summary.json').write_bytes(j(summary))
 (pub/'README.md').write_text('# NCAA Division I '+('men' if l=='ncaam' else 'women')+' · 2026–27\n\n'+f"The latest ledger contains {len(fs):,} announced fixtures and {census['completed']:,} finals. The accepted exact-T−15 return contains {receipt['identity']['completed_fixtures']:,} finals. New official finals without an independently evidenced native settlement remain in the ledger.\n\n"+'[Weekly picks and clocks](week.csv) · [Following Monday–Sunday](following-week.csv) · [Full season](fixtures.csv.gz) · [Matched native validation](matched.csv) · [Source gaps](coverage.json) · [Provider-only historical validation](provider-scorecard.json)\n\n'+' · '.join('['+d+'](board-'+d+'.md)' for d in sorted({r['date_pacific'] for r in week}))+'\n')
 return summary

def main():
 parser=argparse.ArgumentParser();parser.add_argument('--leagues',default='ncaam,ncaaw');parser.add_argument('--publish',action='store_true');args=parser.parse_args()
 anchor=dt.date(2026,12,7);release='cba6c189168d68c55f74ea7d07184524f9857db950d6e4b987ffe6fe3ebd2b41'
 if not args.publish:
  adapter_code=get('projects/ncaa_basketball/v15/bounded_research/20261208-oddsapi-recovery/shared_provider.py')
  assert sha(adapter_code)=='3312fc994904e28198373847cb7bbc63f12c3c60e7aaed87c7d90be3a6906b2d'
  (out/'shared_provider.py').write_bytes(adapter_code)
  p=out/'ncaa_v15_owner.pyz';raw=get('projects/ncaa_basketball/releases/v15_t15_maximin/'+release+'/ncaa_v15_owner.pyz');assert sha(raw)==release;p.write_bytes(raw)
  sys.path[:0]=[str(out),str(p)]
  import shared_provider
  for lg in args.leagues.split(','):
   res=prep(lg,shared_provider,p,anchor);print(json.dumps(res),flush=True)
 else:
  receipt={}
  for lg in args.leagues.split(','):
   files={};directory=out/lg/'public'
   for p in sorted(directory.glob('*')):
    if not p.is_file():continue
    data=p.read_bytes();files[p.name]=put(prefix+'publish/'+lg+'/'+p.name,data)
   receipt[lg]=files
  put(prefix+'published-manifest.json',j(receipt))
  print(json.dumps({k:len(v) for k,v in receipt.items()}))
if __name__=='__main__':main()
