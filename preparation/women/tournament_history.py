import collections, concurrent.futures as cf, csv, datetime as dt, gzip, hashlib, io, json, re, sys, time, urllib.parse as up, urllib.request as ur
from pathlib import Path
from zoneinfo import ZoneInfo
import boto3
BASE=Path.home()/'ncaa_v15_provider_board_20261208';D=BASE/'historical-provider'/'tournament';D.mkdir(parents=True,exist_ok=True)
sys.path[:0]=[str(BASE),str(BASE/'ncaa_v15_owner.pyz')]
import shared_provider as provider, odds_provider, validation
from fractions import Fraction
sha=lambda x:hashlib.sha256(x).hexdigest()
iso=lambda t:t.astimezone(dt.timezone.utc).isoformat(timespec='seconds').replace('+00:00','Z')
utc=lambda s:dt.datetime.fromisoformat(s.replace('Z','+00:00')).astimezone(dt.timezone.utc)
ET=ZoneInfo('America/New_York');norm=provider.name
def emit(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,sort_keys=True,ensure_ascii=False)+'\n')
def read(p):return json.loads(p.read_bytes())
def flatcsv(p,rows):
 rows=list(rows);fields=list(dict.fromkeys(k for r in rows for k in r))
 with p.open('w',newline='') as s:
  w=csv.DictWriter(s,fields);w.writeheader();w.writerows(rows)
def get(url):
 for i in range(3):
  try:
   raw=ur.urlopen(ur.Request(url,headers={'User-Agent':'SportsEdgeLab-V15/1.0','Accept':'application/json'}),timeout=13).read();return json.loads(raw),sha(raw)
  except Exception:
   if i==2:raise
   time.sleep(.35)
def daily(task):
 l,day=task;p=D/'official'/l/(str(day)+'.json')
 if p.exists() and (not (l=='ncaam' and day.year==2025) or not read(p) or read(p)[0].get('espn')):return read(p)
 h='7287cda610a9326931931080cb3a604828febe6fe3c9016a7e4a36db99efdb7c';enc=lambda x:json.dumps(x,separators=(',',':'))
 url='https://sdataprod.ncaa.com/?'+up.urlencode({'extensions':enc({'persistedQuery':{'sha256Hash':h,'version':1}}),'variables':enc({'contestDate':day.strftime('%Y/%m/%d'),'division':1,'seasonYear':day.year-1,'sportCode':('MBB' if l=='ncaam' else 'WBB')})})
 nc,h1=get(url);out=[]
 for g in nc['data']['contests']:
  if not(g.get('isChampionship') and g.get('bracketId') and g.get('gameState')=='F' and len(g['teams'])==2):continue
  f=dict(league=l,season=str(day.year-1)+'-'+str(day.year)[2:],day=str(day),game_id=str(g['contestId']),stage=g.get('roundDescription'),official_sha=h1,official_tip=iso(dt.datetime.fromtimestamp(g['startTimeEpoch'],dt.timezone.utc)),school={v['seoname']:dict(name=v['nameShort'],pts=v.get('score'),home=v.get('isHome')) for v in g['teams']});out.append(f)
 if out:
  sport='mens-college-basketball' if l=='ncaam' else 'womens-college-basketball'
  uri='https://site.api.espn.com/apis/site/v2/sports/basketball/'+sport+'/scoreboard?'+up.urlencode({'dates':day.strftime('%Y%m%d'),'groups':50,'limit':100})
  es,h2=get(uri);ek=[]
  for e in es.get('events',[]):
   c=e['competitions'][0]
   if not any('Basketball Championship' in n.get('headline','') for n in c.get('notes',[])):continue
   ek.append(dict(id=e['id'],sport=sport,date=e['date'],teams=[dict(name=t['team']['displayName'],site=t['team'].get('location'),short=t['team'].get('shortDisplayName'),schoolid=str(t['team']['id'])) for t in c['competitors']]))
  for f in out:f.update(espn=ek,espn_sha=h2)
 emit(p,out);return out
def recap(e):
 p=D/'recaps'/e['sport']/(e['id']+'.json')
 if p.exists() and 'score_available_at' in read(p):return read(p)
 url='https://site.api.espn.com/apis/site/v2/sports/basketball/'+e['sport']+'/summary?event='+e['id']
 x,h=get(url);art=x.get('article') or {};c=x.get('header',{}).get('competitions',[{}])[0];v=dict(espn_id=e['id'],url=url,sha256=h,published=art.get('published'),kind=art.get('type'),headline=art.get('headline'),teams=[dict(team_id=str(t['team']['id']),score=t.get('score')) for t in c.get('competitors',[])]);scores=[str(t['score']) for t in v['teams']];body=' '.join(str(art.get(k) or '') for k in ('headline','description','story'))
 import html
 body=' '.join(re.sub('<[^>]+>',' ',html.unescape(body)).split());numeric=len(scores)==2 and any(re.search(r'(?<![0-9])'+a+r'\s*[-–—]\s*'+b+r'(?![0-9])',body) for a,b in (scores,scores[::-1]))
 v['updated_at']=art.get('lastModified');v['numeric_score_in_source']=bool(numeric);v['score_available_at']=max(t for t in (v['published'],v['updated_at']) if t) if numeric and v['published'] else None
 emit(p,v);return v
key=boto3.client('ssm',region_name='us-west-2').get_parameter(Name='/sports-edge-lab/shared/the-odds-api/key',WithDecryption=True)['Parameter']['Value']
def ask(l,route,p):
 return odds_provider.query(D/'provider-cache',key,'historical/sports/'+odds_provider.SPORT[l]+'/'+route,p)[:2]
def listgames(t):
 l,day=t;clock=str(day)+'T08:00:00Z';cache=D/'slates'/l/(str(day)+'.json')
 if cache.exists():return read(cache)
 data,pin=ask(l,'events',dict(date=clock,commenceTimeFrom=clock,commenceTimeTo=iso(utc(clock)+dt.timedelta(hours=24))));r=dict(snapshot=data['timestamp'],sha256=pin['sha256'],events=data.get('data',[]));emit(cache,r);return r
def union_labels(l):
 fx=read(BASE/l/'fixtures_refreshed.json');sets=collections.defaultdict(set);ids=collections.defaultdict(set)
 for f in fx:
  for s in ('home','away'):
   native=f.get(s+'_native_id')
   if native:
    slug=native.rsplit(':',1)[-1];sets[slug].update(norm(q) for q in [f[s],slug.replace('-',' '),*f.get(s+'_aliases',[])] if q)
    if f.get(s+'_espn_team_id'):ids[slug].add(str(f[s+'_espn_team_id']).split(':')[-1])
 with (BASE/l/'public/provider-identity-receipts.csv').open() as st:
  for r in csv.DictReader(st):
   if r['team_id']:sets[r['team_id'].split(':')[-1]].add(norm(r['provider_label']))
 return sets,ids
def pair(teams,fields,options,ids=None):
 assignments={}
 for t in teams:
  candidates=[s for s,al in options.items() if (ids is not None and str(t.get('schoolid')) in ids.get(s,set())) or any(t.get(k) and norm(t[k]) in al for k in fields)]
  if len(candidates)!=1:return None
  assignments[t['name']]=candidates[0]
 return assignments if len(set(assignments.values()))==2 else None
def prior_native_codes(l):
 import zipfile
 with zipfile.ZipFile(BASE/'ncaa_v15_owner.pyz') as z:
  rows=json.loads(z.read('seeds/'+l+'/validation_assets.json'))['winners']
 with zipfile.ZipFile(BASE/l/'owner.zip') as z:
  rows.update(json.loads(z.read('state/asset_updates.json')).get('winners',{}))
 current={f['game_id']:f for f in read(BASE/l/'fixtures_refreshed.json')};result=collections.defaultdict(set)
 for gid,row in rows.items():
  fx=current.get(gid,{})
  for side in ('home','away'):
   nat=fx.get(side+'_native_id');tik=row.get(side+'_ticker')
   if nat and tik and row.get('source_sha256'):result[nat.rsplit(':',1)[-1]].add(tik.split('-')[-1])
 return result
def find_provisional(events, opts):
 # Candidate discovery only. A scored candidate must bind both native side codes in its event response.
 result=[]
 for e in events:
  sides=[e['away_team'],e['home_team']]
  fixed={t:next((sl for sl,al in opts.items() if norm(t) in al),None) for t in sides}
  if sum(bool(v) for v in fixed.values())!=1:continue
  free=next(k for k,v in fixed.items() if not v);slugs=set(opts)-{v for v in fixed.values() if v};slug=next(iter(slugs))
  # Exact school stem plus a distinct named opponent. Include official abbreviation variants for discovery.
  stems={n for n in opts[slug] if len(n)>3}
  if slug=='california-baptist':stems.add('calbaptist')
  if not any(norm(free).startswith(s) for s in stems):continue
  fixed[free]=slug;result.append((e,fixed))
 return result
def audit(f):
 l=f['league'];res={k:v for k,v in f.items() if k not in ('espn','school')};res['teams']=', '.join(f['school']);season=f['season'];lo=labels[l];ids=team_ids[l];opts={s:lo.get(s,set())|{norm(s.replace('-',' ')),norm(t['name'])} for s,t in f['school'].items()}
 esp=[(e,a) for e in f.get('espn',[]) if (a:=pair(e['teams'],('name','site','short'),opts,ids))]
 if len(esp)!=1:res['reason']='independent official fixture and ESPN team identity unresolved';return res,[]
 e,am=esp[0];res['espn_id']=e['id']
 for t in e['teams']:opts[am[t['name']]].update(norm(t[k]) for k in ('name','site','short') if t.get(k))
 # Team affiliations and a two-sided snapshot bracket the official event without using the scores.
 sch=slates[l,f['day']];z=[(v,a) for v in sch['events'] if (a:=pair([{'name':v['away_team']},{'name':v['home_team']}],('name',),opts))]
 provisional=False
 if len(z)!=1:
  tip=utc(f['official_tip']);cut=tip-dt.timedelta(minutes=15);observed,pin=ask(l,'events',dict(date=iso(cut),commenceTimeFrom=iso(tip-dt.timedelta(hours=4)),commenceTimeTo=iso(tip+dt.timedelta(hours=4))))
  later=dict(events=observed.get('data',[]),snapshot=observed['timestamp'],sha256=pin['sha256'])
  zl=[(v,a) for v in later['events'] if (a:=pair([{'name':v['away_team']},{'name':v['home_team']}],('name',),opts))]
  if not zl:zl=find_provisional(later['events'],opts);provisional=True
  if len(zl)==1:sch,z=later,zl
 if len(z)!=1:res.update(reason='unique pregame provider schedule and named opponents unavailable',schedule_source_sha256=sch['sha256']);return res,[]
 ev,m=z[0];res.update(provider_event_id=ev['id'],early_schedule_snapshot=sch['snapshot'],early_provider_start=ev['commence_time'],schedule_source_sha256=sch['sha256']);tip=utc(f['official_tip']);cut=tip-dt.timedelta(minutes=15);res['cutoff_utc']=iso(cut)
 pars=dict(date=iso(cut),markets='h2h' if season=='2024-25' else 'h2h,spreads,alternate_spreads,totals,alternate_totals',bookmakers='kalshi',oddsFormat='decimal',includeSids='true',includeLinks='true')
 data,pin=ask(l,'events/'+ev['id']+'/odds',pars);ef=data.get('data') or {};res.update(quote_source_sha256=pin['sha256'],provider_snapshot=data['timestamp'],provider_reported_start=ef.get('commence_time'),processed=True,kalshi_bookmaker_returned=any(b.get('key')=='kalshi' for b in ef.get('bookmakers',[])),quote_receipt_utc=pin['observed_at'],credits=pin.get('credits_used_this_call'))
 if not ef.get('commence_time') or utc(data['timestamp'])>cut or (utc(ev['commence_time'])!=tip and utc(ef['commence_time'])!=tip):res['reason']='official completed schedule version lacks matching provider schedule by its cutoff';return res,[]
 bind=pair([{'name':ef['away_team']},{'name':ef['home_team']}],('name',),opts)
 if provisional and not bind:
  books=[b for b in ef.get('bookmakers',[]) if b.get('key')=='kalshi']
  if not books:res['reason']='provider event candidate found by named schools; no Kalshi bookmaker in cutoff response';return res,[]
  h2h=[x for b in books for x in b.get('markets',[]) if x['key']=='h2h'];gmarket='KX'+l.upper()+'BGAME-'
  if any(x.get('sid','').startswith(gmarket) and len(x.get('outcomes',[]))==2 and set(y.get('name') for y in x['outcomes'])==set(m) and all(y.get('sid','').startswith(x['sid']+'-') and y['sid'].split('-')[-1] in nativecodes[l].get(m[y['name']],set()) and y['sid'].split('-')[-1] not in nativecodes[l].get(next(sl for sl in set(m.values()) if sl!=m[y['name']]),set()) for y in x['outcomes']) for x in h2h):
   bind=m;res['identity_recovery']='same competition and both unique native winner team codes'
 if bind!=m:res['reason']='provider labels changed or lack both independently verified native team identities';return res,[]
 fs=dict(league=l,scheduled_start=iso(tip),schedule_published_at=sch['snapshot'] if utc(ev['commence_time'])==tip else data['timestamp'],away=f['school'][m[ef['away_team']]]['name'],home=f['school'][m[ef['home_team']]]['name'],away_aliases=[ef['away_team']],home_aliases=[ef['home_team']],provider_event_ids=[ev['id']])
 rec=dict(route='historical/sports/'+odds_provider.SPORT[l]+'/events/'+ev['id']+'/odds',params=pars,received_at=pin['observed_at'],sha256=pin['sha256'],data=data)
 result=[];reasons={};heads={}
 for mk in ('winner','spread','total') if season=='2025-26' else ('winner',):
  d=provider.select(fs,rec,mk,cutoff=cut);s=d.get('selection')
  if not s:reasons[mk]=d.get('reason') or 'no paired selected price';continue
  if mk!='winner' and (not s.get('ticker') or Fraction(s['threshold']).denominator!=2):reasons[mk]='shared instrument or signed paired half-point unresolved';continue
  y=s['yes_team'];n=s['no_team'];home=fs['home'];away=fs['away'];hs=f['school'][m[ef['home_team']]]['pts'];aw=f['school'][m[ef['away_team']]]['pts']
  truth=validation.forecast_side(mk,hs-aw,hs+aw,fs,s)[0];sm=s['shorter_side'];ctl=(y if sm=='YES' else n if sm=='NO' else None) if mk=='winner' else sm
  row=dict(**res,market=mk,terms_yes=s['yes_label'],terms_no=s['no_label'],native_ticker=s.get('ticker'),yes_gross=s['yes_gross'],no_gross=s['no_gross'],yes_team=y,no_team=n,line=s['threshold'],native_order_for_yes_label=s.get('native_order_for_yes_label'),native_order_for_no_label=s.get('native_order_for_no_label'),quote_time=d['quote_time'],candidate_pairs=d['observed_pairs'],control=ctl,actual=truth,control_correct=ctl==truth if ctl else None,home=home,away=away,home_points=hs,away_points=aw,home_slug=m[ef['home_team']],away_slug=m[ef['away_team']],exact_native_proven=False)
  result.append(row)
 res['reason']=json.dumps(reasons) if reasons else 'all requested markets observed';return res,result
if __name__=='__main__':
 reg=D/'registration.json'
 if not reg.exists():emit(reg,dict(registered_at=iso(dt.datetime.now(dt.timezone.utc)),universe='All 67 assigned NCAA Division I national tournament fixtures per league in each prior season, including First Four. 2024–25 winner-only because both line contracts were unlisted that season.',methods='Frozen four earlier tournament games, league-local offense/defense means from the previously published policy. Additional separate fixed benchmark uses up to four earlier tournament games, minimum one each, fixed market fallback otherwise. A source-published numerical score must be available before the cutoff. Native exact prior season cohort remains independently frozen. All provider decisions are retrospective and independently reported by division and season. Cutoff clock must equal official scheduled tip minus 15 minutes with a pre-cut provider schedule receipt for that exact tip. Maximum weaker binary price then other side then ticker.'))
 keys=[(l,dt.date(yr,3,16)+dt.timedelta(days=i)) for l in ('ncaam','ncaaw') for yr in (2025,2026) for i in range(24)]
 with cf.ThreadPoolExecutor(8) as ex:all_days=list(ex.map(daily,keys))
 F=[v for dd in all_days for v in dd];print('OFFICIAL',collections.Counter((f['league'],f['season']) for f in F),flush=True)
 labels={};team_ids={};nativecodes={l:prior_native_codes(l) for l in ('ncaam','ncaaw')}
 for l in ('ncaam','ncaaw'):labels[l],team_ids[l]=union_labels(l)
 sk=sorted({(r['league'],r['day']) for r in F})
 with cf.ThreadPoolExecutor(4) as ex:slates=dict(zip(sk,ex.map(listgames,sk)))
 er={ (e['sport'],e['id']):e for f in F for e in f.get('espn',[])}
 with cf.ThreadPoolExecutor(7) as ex:arts={q['espn_id']:q for q in ex.map(recap,er.values())}
 with cf.ThreadPoolExecutor(4) as ex:rows=list(ex.map(audit,F))
 result=[r for a,rs in rows for r in rs];reports=[a for a,rs in rows];flatcsv(D/'all-fixtures.csv',reports)
 history=collections.defaultdict(list)
 for f,rep in zip(F,reports):
  article=arts.get(rep.get('espn_id'),{})
  if not article.get('score_available_at') or article.get('kind')!='Recap' or not article.get('sha256'):continue
  e=er.get((('mens' if f['league']=='ncaam' else 'womens')+'-college-basketball',rep['espn_id']))
  if not e:continue
  opts={s:labels[f['league']].get(s,set())|{norm(t['name']),norm(s)} for s,t in f['school'].items()}; amap=pair(e['teams'],('name','site','short'),opts,team_ids[f['league']]);idmap={t['schoolid']:amap[t['name']] for t in e['teams']} if amap else {}
  if len(idmap)!=2 or any(idmap.get(t['team_id']) not in f['school'] or f['school'][idmap[t['team_id']]]['pts']!=int(t['score']) for t in article['teams']):continue
  for s,v in f['school'].items():
   op=next(t['pts'] for k,t in f['school'].items() if k!=s);history[f['league'],f['season'],s].append((article['score_available_at'],v['pts'],op,article['sha256'],rep['espn_id']))
 for r in result:
  m=r['market'];fs=dict(home=r['home'],away=r['away']);s=dict(yes_team=r['yes_team'],threshold=r['line']);cut=utc(r['cutoff_utc']);hs,aw=[sorted((v for v in history[r['league'],r['season'],r[k]] if utc(v[0])<=cut),reverse=True)[:4] for k in ('home_slug','away_slug')]
  r['home_prior']=len(hs);r['away_prior']=len(aw);r['latest_forecast_input']=max([a[0] for a in hs+aw],default=None);r['input_receipts']=' '.join(a[3] for a in hs+aw);r['clock_class']='retrospectively priced on last available provider observation by T−15'
  for policy,mincnt in [('four',4),('available',1)]:
   pick=None
   if min(len(hs),len(aw))>=mincnt:
    av=lambda x,i:sum(Fraction(t[i]) for t in x)/len(x)
    hp=(av(hs,1)+av(aw,2))/2;ap=(av(aw,1)+av(hs,2))/2
    pick,dist=validation.forecast_side(m,hp-ap,hp+ap,fs,s);r[policy+'_predicted_home']=str(hp);r[policy+'_predicted_away']=str(ap)
    if dist==0:pick='YES' if m!='winner' and r['native_order_for_yes_label']=='no' else 'NO' if m!='winner' and r['native_order_for_no_label']=='no' else None
    r[policy+'_tie_at_threshold']=bool(dist==0)
   r[policy+'_direct']=pick;r[policy+'_else_market']=pick or r['control']
 flatcsv(D/'decisions.csv',result)
 for l in ('ncaam','ncaaw'):
  for sy in ('2024-25','2025-26'):
   print(l,sy,[(m,sum(r['market']==m and r['league']==l and r['season']==sy for r in result)) for m in ('winner','spread','total')],flush=True)
