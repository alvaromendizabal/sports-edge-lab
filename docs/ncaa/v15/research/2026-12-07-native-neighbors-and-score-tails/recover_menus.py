"""Recover already-receipted neighboring books. No network acquisition."""
import csv, gzip, hashlib, json, math, re, sys
from collections import Counter,defaultdict
from fractions import Fraction as Q
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from receiver import cache_sources, curve_menu, utc
from datetime import timedelta
import argparse
config=argparse.ArgumentParser()
config.add_argument('--league',required=True,choices=['ncaam','ncaaw'])
config.add_argument('--owner-app',type=Path,required=True)
config.add_argument('--owner-state',type=Path,required=True)
config.add_argument('--requests',type=Path,required=True)
config.add_argument('--provider-cache',type=Path,nargs='+',required=True)
config.add_argument('--out',type=Path,required=True)
args=config.parse_args()
sys.path.insert(0,str(args.owner_app))
import markets
league=args.league
owner=args.owner_state
req=json.loads(gzip.open(args.requests,'rt').read())
fixtures=req['fixtures']
counts=Counter()
def load(folder,h,seal=False):
 assert re.fullmatch('[0-9a-f]{64}',h)
 b=(folder/(h+'.json')).read_bytes()
 if hashlib.sha256(b).hexdigest()!=h and hashlib.sha256(b.rstrip(b'\n')).hexdigest()!=h:raise ValueError('content digest mismatch')
 return json.loads(b)
def native(f,m,seal):
 if not seal:return None
 src=load(owner/'selection_objects',seal,True)
 cut=utc(src['cutoff']);selected=src['observed']
 if not selected:return None
 assert src['game_id']==f['game_id'] and league==src['league'] and src['market']==m
 assert src['home']==f['home'] and src['away']==f['away'] and (utc(src['scheduled_start'])-cut).total_seconds()==900 and utc(src['schedule_published_at'])<=cut
 assert utc(selected['as_of'])==cut
 source=src['menu_sha256'][0]; detail=load(owner/'native/objects',source)
 event=detail['event'];raw={k['ticker']:k for k in (event.get('markets') or detail.get('markets') or [])}
 if selected['ticker'] not in raw:return None
 f=f.copy()
 if m=='spread':
  yes=selected['yes_team'];no=selected['no_team']
  assert {yes,no}=={f['home'],f['away']}
  selected_rule=raw[selected['ticker']]['rules_primary'];a,b=markets.api.event_names(event)
  key=selected_rule.split(' wins by more than ')[0].removeprefix('If ')
  if key not in (a,b):return None
  other=b if key==a else a
  f['home_aliases']=[key if yes==f['home'] else other]
  f['away_aliases']=[other if yes==f['home'] else key]
 checked={};quotes=[];ts=int(cut.timestamp())
 for obs in src['observations']:
  if obs[1]!='pair':continue
  ticker,_,ys,ns,sha=obs
  if ticker not in raw:continue
  k=raw[ticker]
  if k['event_ticker']!=event['event_ticker'] or ticker not in src['menu']:continue
  if not max(utc(k['open_time']),utc(k['created_time']))<=cut<utc(k['close_time']):continue
  try:t=markets.terms(f,m,event,k,cut,source)
  except (KeyError,ValueError,TypeError):continue
  if sha not in checked:
   qr=load(owner/'native/objects',sha)
   groups=qr['markets'] if 'markets' in qr else [dict(market_ticker=qr.get('ticker'),candlesticks=qr.get('candlesticks',[]))]
   checked[sha]={g['market_ticker']:[b for b in g['candlesticks'] if b['end_period_ts']==ts and not b.get('synthetic') and not b.get('is_synthetic')] for g in groups}
  matches=checked[sha].get(ticker,[])
  if len(matches)!=1:continue
  y,n=Q(ys),Q(ns);bar=matches[0]
  assert y==markets.value(bar['yes_ask'],'close') and n==1-markets.value(bar['yes_bid'],'close') and 0<min(y,n)<=max(y,n)<1 and y+n>=1
  positive=m=='total' or t['yes_team']==f['home'];threshold=math.floor(Q(t['threshold']))+1
  strike=threshold if positive else 1-threshold
  prob=(y if positive else n)/(y+n)
  quotes.append([ticker,strike,str(prob),sha])
 if selected['ticker'] not in {x[0] for x in quotes}:return None
 return [src['cutoff'],seal,source,selected['ticker'],quotes]
# Alternative recovered receipts are matched without referencing outcomes.
alt=defaultdict(list)
for path in sorted((owner/'selection_objects').glob('*.json')):
 try:
  rec=load(owner/'selection_objects',path.stem,True);sel=rec.get('observed') or {}
  if sel:alt[(rec['game_id'],rec['market'],sel['ticker'],rec['cutoff'])].append((utc(sel['observed_at']),path.stem,rec['schedule_sha256'],sel['yes_team'],sel['no_team'],sel['yes_payout'],sel['no_payout']))
 except (OSError,ValueError,KeyError):continue
def one(f):
 d={}
 for m,h in f['sealed_targets'].items():
  d[m]=None
  if not h:continue
  target=f['held'][m];tk=target['ticker']
  if not tk or not target['quote_as_of']:continue
  backups=sorted(alt.get((f['game_id'],m,tk,target['quote_as_of']),[]))
  proposals=[h]+[t[1] for t in backups if t[1]!=h and t[2]==f.get('schedule_sha256') and t[3:5]==(target['yes_team'],target['no_team']) and Q(t[5])==Q(target['yes_payout']) and Q(t[6])==Q(target['no_payout'])]
  for proposal in proposals:
   try:
    res=native(f,m,proposal)
    if res:
     d[m]=res;counts['original' if proposal==h else 'authenticated_duplicate']+=1;break
   except (OSError,ValueError,KeyError,TypeError,AssertionError) as e:counts[type(e).__name__]+=1
  if not d[m]:counts['unrecovered']+=1
 return f['game_id'],d
with ThreadPoolExecutor(10) as pool:
 out=dict(pool.map(one,fixtures))
print(league,'native rows checked',len(out),counts,flush=True)
packs=args.provider_cache
ids={(utc(t),eid):g for g,eid,t in req['ids']}
srcs,r=cache_sources(league,packs,ids)
provider={}
for g,src in srcs.items():
 d={}
 for m in ('spread','total'):
  snap,lad,hs,recv,eid,msg=curve_menu(src,m)
  d[m]=[snap.isoformat() if snap else '',hs,recv,eid,[[str(k),q.isoformat(),tick,str(y),str(n)] for k,(q,tick,y,n) in lad.items()]]
 provider[g]=d
args.out.write_bytes(gzip.compress(json.dumps({'native':out,'provider':provider,'checks':dict(counts),'provider_receipts':r}).encode()))
print(league,'provider rows checked',len(provider),r,'complete',flush=True)
