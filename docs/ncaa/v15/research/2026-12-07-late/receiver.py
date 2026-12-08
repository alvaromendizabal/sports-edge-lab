from pathlib import Path
from collections import defaultdict,Counter
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from zoneinfo import ZoneInfo
import math,statistics,csv,gzip,io,itertools,json,zipfile,datetime as dt,hashlib,sys
import numpy as np
base=Path(__file__).resolve().parent;pyz=Path('newturn/release/supplement/candidate.pyz').resolve();sys.path.insert(0,str(pyz));import validation
M=lambda s:dt.datetime.fromisoformat(s.replace('Z','+00:00'));pt=ZoneInfo('America/Los_Angeles');sha=lambda b:hashlib.sha256(b).hexdigest();reg=sha((base/'registration.json').read_bytes());lglist=['ncaam','ncaaw']
def freeze(t):
 d=t.astimezone(pt).date();return dt.datetime.combine(d-dt.timedelta(days=d.weekday()),dt.time(),pt)
def rd(p):
 with (gzip.open(p,'rt') if str(p).endswith('.gz') else open(p)) as f:return list(csv.DictReader(f))
def save(p,rs):
 s=io.StringIO(newline='');w=csv.DictWriter(s,fieldnames=list(dict.fromkeys(k for r in rs for k in r)));w.writeheader();w.writerows(rs);b=s.getvalue().encode();p.write_bytes(gzip.compress(b,mtime=0) if p.suffix=='.gz' else b)
def slug(f,role):return (f.get(role+'_native_id') or '').split(':')[-1]
def tournament(l,fx):
 z=zipfile.ZipFile(base/'prior-tournament-inputs.zip');old={(r['game_id'],r['day']):r for r in rd('newturn/women/prior-season-public/tournament-fixtures.csv') if r['league']==l};teamids=defaultdict(set)
 for f in fx.values():
  for side in ('home','away'):
   eid=f.get(side+'_espn_team_id');sl=slug(f,side)
   if eid and sl:teamids[eid.rsplit(':',1)[-1]].add(sl)
 result=defaultdict(list);src=[]
 for n in z.namelist():
  if not n.startswith('official/'+l+'/'):continue
  for g in json.loads(z.read(n)):
   public=old[g['game_id'],g['day']];eid=public.get('espn_id');sport=('mens' if l=='ncaam' else 'womens')+'-college-basketball';key=f'recaps/{sport}/{eid}.json'
   if key not in z.namelist():continue
   rec=json.loads(z.read(key));scoreclock=rec.get('score_available_at');es=next((e for e in g['espn'] if e['id']==eid),None)
   if not es or not scoreclock or rec.get('kind')!='Recap' or not rec.get('numeric_score_in_source') or not rec.get('sha256'):continue
   options={t['schoolid']:teamids[t['schoolid']]&set(g['school']) for t in es['teams']};labels={t['team_id']:int(t['score']) for t in rec['teams']}
   if not all(len(s)==1 for s in options.values()) or len(options)!=2 or set(labels)!=set(options):continue
   mapping={i:next(iter(v)) for i,v in options.items()}
   if len(set(mapping.values()))!=2 or not all(g['school'][s]['pts']==labels[i] for i,s in mapping.items()):continue
   for i,s in mapping.items():
    other=next((oid,sl) for oid,sl in mapping.items() if sl!=s);result[s].append((M(scoreclock),labels[i],labels[other[0]],eid,rec['sha256']));src.append(dict(league=l,game_id=g['game_id'],team=s,opponent=other[1],points=labels[i],against=labels[other[0]],published_at=scoreclock,espn_id=eid,source=rec['sha256'],official=g['official_sha']))
 for team in result:result[team].sort(reverse=True)
 return result,src

def go(l):
 d=base/l;out=base/'receivers'/l;out.mkdir(parents=True,exist_ok=True);fx={f['game_id']:f for f in json.load(open(d/'state/fixtures.json'))};led={f['game_id']:f for f in rd(d/'public/fixtures.csv.gz')};winners=json.loads(zipfile.ZipFile(pyz).read(f'seeds/{l}/validation_assets.json'))['winners'];prior,src=tournament(l,fx);save(out/'prior-source-scores.csv',src);clocks=json.load(open(d/'state/official_score_clocks.json'));sett={};games_ok=set()
 for r in rd('newturn/men/transfer/'+l+'-choices.csv.gz'):
  if not r['settled_at'] or r['method']!='weekly_four_choice':continue
  g=r['game_id'];s=M(r['settled_at']);sett[g]=min(sett.get(g,s),s)
 loans=[];mv={};cuts={};keys={}
 for g,f in fx.items():
  if f['status']!='completed' or not f.get('scheduled_start') or not slug(f,'home') or not slug(f,'away'):continue
  ti=M(f['scheduled_start']);cuts[g]=ti-dt.timedelta(minutes=15);keys[g]=freeze(cuts[g]);a=f['away_points'];h=f['home_points'];c=clocks.get(g,{});
  if g in sett and c.get('source_hashes') and c.get('available_at') and c.get('away_points')==a and c.get('home_points')==h:
   mature=max(M(c['available_at']),sett[g],ti+dt.timedelta(hours=48));loans.append((mature,ti,g,slug(f,'home'),slug(f,'away'),h,a));mv[g]=mature
 loans.sort();projections={};bands={};weeks=[]
 for wk in sorted(set(keys.values())):
  past=[r for r in loans if r[0]<wk];by=defaultdict(list);per=statistics.mean([v for r in past for v in r[-2:]]) if past else None
  for tm,ti,g,h,a,hp,ap in past:by[h].append((ti,g,hp,ap));by[a].append((ti,g,ap,hp))
  av={}
  for t,ev in by.items():
   v=sorted(ev,reverse=True)[:10];av[t]=tuple((sum(x[j] for x in v)+4*per)/(len(v)+4) for j in [2,3])
  res=[(g,projections[g][0],projections[g][1],hp-ap-projections[g][0],hp+ap-projections[g][1]) for tm,ti,g,h,a,hp,ap in past if g in projections];res.sort();vals=np.array([r[1:] for r in res],dtype=float);bands[wk]=(vals,np.where(vals[:,:2].std(axis=0)>0,vals[:,:2].std(axis=0),1.0)) if len(res)>=40 else None
  weeks.append(dict(league=l,freeze=wk.isoformat(),mature_scores=len(past),paired_residuals=len(res),latest_mature_input=max((r[0].isoformat() for r in past),default='')))
  for g,fr in keys.items():
   if fr!=wk:continue
   f=fx[g];h=av.get(slug(f,'home'));a=av.get(slug(f,'away'))
   if h and a:
    hp=(h[0]+a[1])/2;ap=(a[0]+h[1])/2;projections[g]=(hp-ap,hp+ap)
 save(out/'freezes.csv',weeks);ob=json.load(open(d/'state/provider_history.json'));targets=[]
 for r in rd(d/'public/validation_rows.csv.gz'):
  if r['policy']!='T15_shorter_native' or not r['control'] or not r['actual']:continue
  g=r['game_id'];f=fx[g];le=led[g];m=r['market'];pos=f['home'] if m=='winner' else 'YES';q=None;sign=1;threshold=0.
  if m=='winner':
   t=winners.get(g,{}).get('t15') or {};yes=t.get('yes_ask');no=t.get('no_ask');team=t.get('yes_team');
   if yes and no and team in [f['home'],f['away']]:q=float(Fraction(yes)/(Fraction(no)+Fraction(yes)));q=q if team==f['home'] else 1-q
  else:
   t=le[m+'_threshold'];threshold=float(Fraction(str(t)));sign=1 if m=='total' or le[m+'_yes_team']==f['home'] else -1;yes=le[m+'_yes_payout'];no=le[m+'_no_payout'];q=float(Fraction(no)/(Fraction(yes)+Fraction(no))) if yes and no else None
  targets.append((g,m,r['coverage'],r['ticker'],r['cutoff'],r['actual'],r['control'],pos,q,sign,threshold))
 for (r) in rd(base/'outputs'/l/'provider-targets.csv'):
  if not r['provider_control'] or not r['official_score_side']:continue
  g=r['game_id'];m=r['market'];f=fx[g];s=ob[g][m]['selection'];p=Fraction(s['no_gross'])/(Fraction(s['yes_gross'])+Fraction(s['no_gross']));pos=f['home'] if m=='winner' else 'YES';
  if m=='winner' and s['yes_team']!=f['home']:p=1-p
  targets.append((g,m,'provider_observed',s.get('ticker') or s['provider_contract_id'],r['cutoff_utc'],r['official_score_side'],r['provider_control'],pos,float(p),1 if m!='spread' or s['yes_team']==f['home'] else -1,float(Fraction(str(s.get('threshold') or 0)))))
 results=[];card=defaultdict(list);cache={};laws={}
 methods=['prior_four_means','prior_four_paired','prior_four_attack','prior_four_defense','prior_two_paired','score_residuals_all','score_residuals_nearest160','score_residuals_half_market']
 for g,m,scope,ticker,cut,act,ctrl,pos,price,sgn,threshold in targets:
  f=fx[g];wk=freeze(M(cut));side='NO' if m!='winner' else f['away'];h=slug(f,'home');a=slug(f,'away');pred={};why={};src_clock={}
  for i,rule in enumerate(methods[:5]):
   k=2 if rule=='prior_two_paired' else 4;hh=prior[h][:k];aa=prior[a][:k];
   if len(hh)<k or len(aa)<k:why[rule]='earlier published tournament team score history insufficient';continue
   assert hh[0][0]<wk and aa[0][0]<wk;src_clock[rule]=max(aa[0][0],hh[0][0]).isoformat();key=(g,rule)
   if key not in laws:
    choices=[]
    for x,y in itertools.product(hh,aa):
     if rule=='prior_four_attack':hp,ap=x[1],y[1]
     elif rule=='prior_four_defense':hp,ap=y[2],x[2]
     else:hp,ap=(x[1]+y[2])/2,(y[1]+x[2])/2
     choices.append((hp-ap,hp+ap))
    ar=np.asarray(choices);laws[key]=ar.mean(axis=0,keepdims=True) if rule=='prior_four_means' else ar
   ar=laws[key];v=ar[:,1] if m=='total' else ar[:,0]*sgn
   if m=='winner':v=v[v!=0]
   if len(v):pred[rule]=float((v>threshold).mean())
   else:why[rule]='earlier score scenarios all tied'
  if g in projections and bands.get(wk) is not None:
   piv=projections[g]; vals,sc=bands[wk];key=g
   if key not in cache:
    dist=(((vals[:,:2]-piv)/sc)**2).sum(axis=1);cache[g]=np.argsort(dist,kind='stable')[:160]
   for z,n in enumerate(methods[5:]):
    tab=vals if z==0 else vals[cache[g]];v=tab[:,3]+piv[1] if m=='total' else (tab[:,2]+piv[0])*sgn
    if m=='winner':v=v[v!=0]
    if len(v):
     prob=(int(np.sum(v>threshold))+.5)/(len(v)+1)
     if z<2 or price is not None:pred[n]=prob if z<2 else (prob+price)/2;src_clock[n]=next(x['latest_mature_input'] for x in weeks if x['freeze']==wk.isoformat())
     else:why[n]='verified opposing asks unavailable'
  for n in methods:
   p=pred.get(n);pick=ctrl if p is None or (m=='winner' and p==.5) else pos if p>.5 else side;direct=p is not None and not(m=='winner' and p==.5);rr=dict(league=l,market=m,evidence=scope,game_id=g,contract=ticker,cutoff=cut,week_freeze=wk.isoformat(),method=n,p_positive=p,pick=pick,actual=act,control=ctrl,correct=pick==act,route='direct' if direct else 'fallback',direct_latest_input=src_clock.get(n,''),missing_input='' if direct else why.get(n,'tied winner probability' if p is not None else 'earlier causal team projection or 40 settled residuals unavailable'));results.append(rr);card[m,scope,n].append(rr)
 scores=[]
 for (m,scope,n),v in card.items():
  stats=validation.statistics([{**r,'pick':r['pick']} for r in v]);scores.append(dict(league=l,market=m,evidence=scope,policy=n,**stats))
 save(out/'validation-rows.csv.gz',results);save(out/'scorecards.csv',scores);print(l,len(targets),len(results),len(scores),len(src)//2,sum(r['route']=='direct' for r in results),flush=True)
with ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(go,lglist))
