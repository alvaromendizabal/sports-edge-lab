from pathlib import Path
import sys,json,gzip,io,zipfile,csv,datetime as dt,hashlib,collections,itertools,copy,statistics
from fractions import Fraction
from zoneinfo import ZoneInfo
from concurrent.futures import ThreadPoolExecutor
b=Path(__file__).resolve().parent;pack=Path('newturn/release/supplement/candidate.pyz');sys.path.insert(0,str(pack.resolve()));import shared_provider as sp,validation
Z=zipfile.ZipFile(pack);M=sp.moment;iso=sp.iso;sha=lambda x:hashlib.sha256(x).hexdigest();K=('winner','spread','total');east=ZoneInfo('America/New_York');doc=b/'surface';doc.mkdir(exist_ok=True)
def csvdump(p,rows):
 s=io.StringIO(newline='');w=csv.DictWriter(s,fieldnames=list(dict.fromkeys(k for r in rows for k in r)) or ['game_id','market']);w.writeheader();w.writerows(rows);c=s.getvalue().encode();p.write_bytes(gzip.compress(c,mtime=0) if p.suffix=='.gz' else c)
def freeze(f,body,sid,recv,c,m):return sp.select(f,{'params':{'bookmakers':'kalshi','oddsFormat':'decimal'},'route':'historical/verified-source','received_at':recv,'sha256':sid,'data':{'timestamp':body[0],'data':body[1]}},m,cutoff=c)
def independent(event,kind,cut,snap):
 books=event['bookmakers'];book=books[0];menus=collections.defaultdict(list)
 for mk in book['markets']:
  if mk.get('key') not in sp.KINDS[kind]:continue
  stamp=M(mk['last_update']);
  if stamp>cut or stamp>snap:continue
  legs=collections.defaultdict(lambda:collections.defaultdict(set))
  for o in mk.get('outcomes',[]):
   if o.get('point') is None:continue
   leg=o['name'];pt=Fraction(str(o['point']));pr=Fraction(str(o['price']));ord=o.get('sid','').upper()
   if pr<=1 or not ord:continue
   if kind=='spread' and leg==event['away_team']:pt=-pt
   legs[pt][leg].add((ord,pr))
  for pt,leg in legs.items():
   keys=('Over','Under') if kind=='total' else (event['home_team'],event['away_team'])
   if any(len(leg.get(v,()))!=1 for v in keys):continue
   (t0,a),(t1,bb)=(next(iter(leg[v])) for v in keys)
   if t0!=t1:continue
   menus[pt].append((stamp,a,bb,t0))
 chosen=[]
 for p,rs in menus.items():
  latest=max(t[0] for t in rs);s={(r[1],r[2],r[3])for r in rs if r[0]==latest}
  if len(s)==1:
   a,bb,t=next(iter(s));chosen.append((min(a,bb),max(a,bb),t,iso(latest)))
 return min(chosen,key=lambda x:(-x[0],-x[1],x[2])) if chosen else None

def run(l):
 p=b/l;out=doc/l;out.mkdir(exist_ok=True);archives=zipfile.ZipFile(p/'whole-source-pack.zip');state=zipfile.ZipFile(p/'owner.zip');fx={f['game_id']:f for f in json.loads(state.read('state/fixtures.json')) if f['status']=='completed'};hist=json.loads(state.read('state/provider_history.json'))
 if l=='ncaaw':
  late=json.load(open(b/'late-source.json'));f=late['fixture'];fx[f['game_id']]=f;hist[f['game_id']]=late['provider_row']
 aliases=json.loads(Z.read('provider/'+l+'_team_aliases.json'));aliases=aliases.get('teams',aliases.get('by_native_team',{}));replayed=set(json.loads(state.read('state/provider_identity_replay.json'))['game_ids']);ids=collections.defaultdict(set)
 for r in csv.DictReader(io.StringIO(Z.read('provider/'+l+'_verified_identities.csv').decode())):
  if r['game_id'] in replayed:ids[r['game_id'],r['side']].add(r['provider_label'])
 uniq=collections.Counter((f['source_date'],f.get('home_native_id'),f.get('away_native_id')) for f in fx.values());bycut=collections.defaultdict(list);mapping={}
 for g,f in fx.items():
  if not f.get('scheduled_start'):continue
  cut=iso(M(f['scheduled_start'])-dt.timedelta(minutes=15));bycut[cut].append(f);f['verified_unique_pair_date']=bool(f.get('home_native_id') and f.get('away_native_id') and uniq[f['source_date'],f.get('home_native_id'),f.get('away_native_id')]==1)
  for side in ('home','away'):f[side+'_aliases']=sorted(set(f.get(side+'_aliases') or [])|set(aliases.get(f.get(side+'_native_id'),{}).get('aliases',[]))|ids[g,side]);
  for r in hist.get(g,{}).values():
   if r.get('event_id') and r.get('selection'):
    key=(cut,r['event_id']);assert key not in mapping or mapping[key]==g;mapping[key]=g
    if r.get('schedule_witness') and (not f.get('schedule_published_at') or M(f['schedule_published_at'])>M(cut)):f['schedule_published_at']=r['schedule_witness']
    if f.get('school_bound_provider_event')!=r['event_id']:
     for side in ('home','away'):f[side+'_aliases']=sorted(set(f[side+'_aliases'])|{r[side+'_team']})
 receipts=[json.loads(archives.read(x)) for x in archives.namelist() if x.startswith('receipts/')];seen=set();evgroup=collections.defaultdict(list);counter=collections.Counter();invalid=[];hashes={};elig_receipts=[]
 for r in receipts:
  params=r.get('params',{});route=r.get('route','')
  if not route.startswith('historical/') or r.get('http_status')!=200 or params.get('bookmakers')!='kalshi' or params.get('oddsFormat')!='decimal':continue
  cut=iso(M(params['date']));source=r['sha256'];eventlevel='/events/' in route;key=(cut,source,route,params.get('markets'))
  if key in seen:continue
  seen.add(key);counter['full_event_receipts' if eventlevel else 'primary_bulk_receipts']+=1;body=archives.read('objects/'+source+'.json');assert sha(body)==source
  o=json.loads(body);snap=o.get('timestamp');events=o.get('data',[]);evs=events if isinstance(events,list) else [events];assert M(snap)<=M(cut);elig_receipts.append((cut,source,eventlevel,snap))
  for e in evs:
   if not e or e.get('sport_key')!=sp.SPORT[l] or not e.get('id') or not e.get('commence_time'):continue
   if eventlevel and '/events/'+e['id']+'/' not in route:continue
   ek=(cut,e['id']);g=mapping.get(ek)
   if g:
    f=fx[g];assert sp.matches(f,e),(g,e['id'],e['home_team'],e['away_team'],f.get('school_bound_provider_event'))
   else:
    ff=[f for f in bycut.get(cut,[]) if sp.matches(f,e)];
    if len(ff)!=1:continue
    f=ff[0];g=f['game_id']
   if not f.get('schedule_published_at') or M(f['schedule_published_at'])>M(cut):
    if M(e['commence_time'])==M(f['scheduled_start']) and M(snap)<=M(cut):f['schedule_published_at']=snap
    else:continue
   evgroup[g].append((iso(M(snap)),e,eventlevel,source,r['received_at'],set(params['markets'].split(','))))
 summary=collections.Counter();upper=[];pairs=[];changes=[];allgaps=[];alltiers={};debug=[];unionhist={};raws=[]
 for g,f in fx.items():
  rawrows=evgroup.get(g,[]);old=hist.get(g,{});cut=iso(M(f['scheduled_start'])-dt.timedelta(minutes=15)) if f.get('scheduled_start') else None;unionhist[g]={}
  for m in K:
   oldr=old.get(m,{});os=oldr.get('selection') or {};known=oldr.get('event_id');data=[rr for rr in rawrows if (known is None or rr[1]['id']==known) and sp.KINDS[m][0] in rr[5]]
   val={};valid_inputs=[];what='no uniquely identified event at eligible cutoff';rawsel={};sr=[];proofdocs=[];bucket='';raw_count=0;hashmix='';newclock=None;chosen=None;block=None;resultrow=None;comparison={};ones=set();earlier_sources=0;sameclock_latequotes=0
   if data:
    snap=max(x[0] for x in data);earlier_sources=sum(x[0]!=snap for x in data);sr=[x for x in data if x[0]==snap];idset={(x[1]['id'],x[1].get('home_team'),x[1].get('away_team'),x[1]['commence_time']) for x in sr}
    if len(idset)==1:
     exemplar=sr[0][1];qbooks=[];ons=set();proofdocs=sorted({x[3] for x in sr});raw_count=len(proofdocs);hashmix=sha(('|'.join(proofdocs)).encode());rk=0;fsrc=[]
     for sn,e,full,src,re,pa in sr:
      q=[k for k in e.get('bookmakers',[]) if k.get('key')=='kalshi'];
      if len(q)!=1:continue
      q=q[0];single=dict(e,bookmakers=[q]);sg=freeze(f,(sn,single),src,re,cut,m);sel=sg.get('selection');rawsel[src]=sg
      if sel:
       tag='full' if full else 'bulk';ons.add(tag);comparison.setdefault(tag,set()).add((sel.get('ticker') or sel['provider_contract_id'],str(sel['yes_gross']),str(sel['no_gross']),sel['quote_time']))
      for v in q.get('markets',[]):
       if v.get('key') not in sp.KINDS[m]:continue
       vv=dict(v);vv['last_update']=vv.get('last_update') or q.get('last_update');
       if vv['last_update'] and M(vv['last_update'])<=M(snap):qbooks.append(vv)
      if full and (m=='winner' or sp.KINDS[m][1] in pa):fsrc.append(src)
     e=dict(exemplar,bookmakers=[{'key':'kalshi','markets':qbooks}]);recv=max(x[4] for x in sr);val=freeze(f,(snap,e),hashmix,recv,cut,m);chosen=val.get('selection') or {};what=val.get('reason') or 'matched';bucket='full event and bulk' if fsrc and len(fsrc)<len(sr) else 'full event only' if fsrc else 'primary bulk only';newclock=val.get('quote_time');
     if chosen and m=='winner':
      grouped=collections.defaultdict(list)
      for mk in qbooks:
       if mk['key']!='h2h':continue
       for leg in mk.get('outcomes',[]):
        pr=Fraction(str(leg['price']));role=leg['name'];
        if pr>1:grouped[role].append((M(mk['last_update']),pr,leg.get('sid','')))
      vals=[]
      for ro in (e['home_team'],e['away_team']):
       uv=grouped[ro];qts=max(q[0] for q in uv);setv={(q[1],q[2]) for q in uv if q[0]==qts};assert len(setv)==1;vals.append(next(iter(setv))[0])
      assert sorted(vals)==sorted(map(Fraction,(chosen['yes_gross'],chosen['no_gross'])))
     if chosen and m!='winner':
      expected=independent(e,m,M(cut),M(snap));assert expected and expected[:3]==(*sorted([Fraction(chosen['yes_gross']),Fraction(chosen['no_gross'])]),chosen['ticker']),(g,m,expected,chosen)
     if chosen:
      sources=[d for d,v in rawsel.items() if v.get('selection') and all(v['selection'].get(k)==chosen.get(k) for k in ['yes_gross','no_gross','ticker','provider_contract_id','quote_time'])];src=min(sources) if sources else hashmix
      val.update(source_sha256=src,union_sources=proofdocs,full_request=bool(fsrc),cutoff=cut,schedule=f['scheduled_start'],schedule_witness=f['schedule_published_at']);unionhist[g][m]=val
     summary['both_observation_types_'+m]+=bool('full' in ons and 'bulk'in ons);ones=ons;summary['standalone_bulk_full_differ_'+m]+=int(len(comparison)==2 and comparison['full']!=comparison['bulk']);summary['earlier_snapshot_records_excluded_'+m]+=earlier_sources
    else:what='conflicting event identities or roles'
   selected=(val.get('selection') or {});cols=['ticker','provider_contract_id','yes_gross','no_gross','shorter_side','quote_time'];delta=any(os.get(k)!=selected.get(k) for k in cols);direction='newly observed' if not os and selected else 'earlier selection loses corroboration' if os and not selected else 'changed selection or clock' if delta else 'retained';tiers=(bucket if selected else 'no selected pair');alltiers[g,m]=tiers;row=dict(game_id=g,market=m,away=f['away'],home=f['home'],cutoff=cut,source_snapshot=sr[0][0] if sr else '',source_scope=tiers,events_examined=len(sr),raw_sources=' '.join(proofdocs),union_sha256=hashmix,old_ticker=os.get('ticker'),new_ticker=selected.get('ticker'),old_yes_gross=os.get('yes_gross'),new_yes_gross=selected.get('yes_gross'),old_no_gross=os.get('no_gross'),new_no_gross=selected.get('no_gross'),old_quote=os.get('quote_time'),new_quote=selected.get('quote_time'),old_contract=os.get('provider_contract_id'),new_contract=selected.get('provider_contract_id'),old_control=os.get('shorter_side'),new_control=selected.get('shorter_side'),decision=direction,reason=what,observed_pairs=val.get('observed_pairs',0),raw_bulk_offered='bulk' in ones,raw_event_offered='full' in ones,standalone_bulk_tickers_prices_quote=repr(sorted(comparison.get('bulk',[]))),standalone_event_tickers_prices_quote=repr(sorted(comparison.get('full',[]))),older_snapshot_records_excluded=earlier_sources);pairs.append(row);summary['selected_'+m]+=bool(selected);summary['primary_bulk_only_'+m]+=bool(selected and bucket=='primary bulk only');summary['changed_'+m]+=int(delta);summary['new_'+m]+=int(bool(selected) and not os);summary['removed_'+m]+=int(bool(os) and not selected)
   if delta:changes.append(row)
  
 csvdump(out/'all-fixture-surfaces.csv.gz',pairs);csvdump(out/'changes.csv',changes);(out/'union-history.json').write_text(json.dumps(unionhist));recd=dict(league=l,finals=len(fx),audited_market_rows=len(pairs),cached_receipts=dict(counter),source_pack_sha256=sha((p/'whole-source-pack.zip').read_bytes()),summary=dict(summary));(out/'summary.json').write_text(json.dumps(recd,indent=2));print(l,recd,[(x['game_id'],x['market'],x['decision'],x['reason'],x['source_scope']) for x in changes[:6]],flush=True)
with ThreadPoolExecutor(2) as e:list(e.map(run,['ncaam','ncaaw']))
