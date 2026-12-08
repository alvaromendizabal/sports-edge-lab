#!/usr/bin/env python3
"""Audit retained paid historical source clocks and opposing observations for unresolved native competitors."""
import argparse,csv,gzip,hashlib,io,json,zipfile
from collections import defaultdict,Counter
from datetime import datetime,timezone
from pathlib import Path
from fractions import Fraction
def stamp(s):return datetime.fromisoformat(s.replace('Z','+00:00'))
def sha(b):return hashlib.sha256(b).hexdigest()
def table(b):return list(csv.DictReader(io.StringIO(b.decode())))
def write(p,rows):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def run(path,owner,out):
 zr=zipfile.ZipFile(path);zo=zipfile.ZipFile(owner)
 if sha(path.read_bytes())!='6c530c9bdcbf5123d87f53ee302466c5914e7816c92a384941994cbbf41324e3' or sha(owner.read_bytes())!='7178b26c80e7513a392934e4bc98b0b1730d8681b2f70a1a4a73dd0655c55699':raise ValueError('Unverified native sources')
 cens=table(zr.read('public/all-missing.csv'));cases=[r for r in cens if r['fixture_status']=='COMPLETED' and r['view']=='certified' and r['blockers']]
 ledger={(r['game_id'],r['market']):r for r in table(zr.read('public/odds-api-historical-ledger.csv'))}
 ids={ledger[r['game_id'],r['market']]['provider_event_id'] for r in cases}
 seen=set();store=defaultdict(dict);request_at_cut=defaultdict(set);receipts={}
 def read(data):
  h=sha(data)
  if h in seen:return
  seen.add(h);v=json.loads(gzip.decompress(data))
  if 'body' not in v or 'receipt' not in v:return
  rc=v['receipt'];parts=rc.get('route','').split('/')
  if parts[:3]!=['historical','sports','americanfootball_nfl'] or len(parts)!=6 or parts[3]!='events' or parts[5]!='odds' or parts[4] not in ids:return
  raw=v['body'].encode();doc=json.loads(raw);eid=parts[4];evt=doc.get('data') or {}
  if not isinstance(evt,dict) or evt.get('id')!=eid or 'timestamp' not in doc:return
  if not (rc['status']==200 and rc['method']=='GET' and rc['provider']=='The Odds API' and rc['bookmaker']=='kalshi' and rc['params'].get('bookmakers')=='kalshi' and sha(raw)==rc['raw_sha256']):raise ValueError('Invalid provider source')
  key=rc['request_id'];store[eid][key]=(doc,rc);receipts[key]=h
 for n in zr.namelist():
  if n.startswith('checkpoints/odds-api-v1/') and n.endswith('.json.gz'):
   data=zr.read(n);assert n.split('/')[-1].startswith(sha(data));read(data)
 for nn in zo.namelist():
  if not nn.startswith('data/') or not nn.endswith('.zip') or not ('odds-historical' in nn or 'asof-forward' in nn):continue
  with zipfile.ZipFile(io.BytesIO(zo.read(nn))) as z:
   for n in z.namelist():
    if n.endswith('.json.gz'):
     b=z.read(n)
     try:read(b)
     except KeyError:raise ValueError(n)
 items=[];five={'spreads','totals','alternate_spreads','alternate_totals','h2h'};keys=set();fig=set()
 for r in cases:
  g,m=r['game_id'],r['market'];l=ledger[g,m];eid=l['provider_event_id'];cut=stamp(l['cutoff_utc']);fig.add(g);target=','.join(r['blockers'].split('|'))
  allb=[(d,c) for d,c in store[eid].values() if five<=set(c['params']['markets'].split(',')) and stamp(d['timestamp'])<=cut]
  atcut=[(d,c) for d,c in allb if stamp(c['params']['date'])==cut];keys.update(c['request_id'] for d,c in atcut)
  if allb:latest=max(allb,key=lambda v:stamp(v[0]['timestamp']))
  for ticker in r['blockers'].split('|'):
   frames={};eligible=[]
   for d,c in allb:
    books=[b for b in d['data'].get('bookmakers',[]) if b['key']=='kalshi']
    count=0;pair=False;clock='';market_blocks=0
    for bk in books:
     for mk in bk.get('markets',[]):
      if mk['key'] not in ({'spreads','alternate_spreads'} if m=='spread' else {'totals','alternate_totals'}):continue
      market_blocks+=1;stamp_m=mk.get('last_update') or bk.get('last_update')
      if not stamp_m or stamp(stamp_m)>stamp(d['timestamp']):continue
      oo=[o for o in mk.get('outcomes',[]) if o.get('sid')==ticker]
      good={o['name']:Fraction(str(o['price'])) for o in oo if o.get('price') and Fraction(str(o['price']))>=1}
      count=max(count,len(good))
      if len(good)==2 and sum(1/x for x in good.values())>=1:pair=True;clock=max(clock,stamp_m)
    val=(bool(books),market_blocks,count,pair,clock,c['raw_sha256'],c['received_utc'],c['request_id'],d.get('next_timestamp'))
    frames[d['timestamp']]=val
   if not allb:raise ValueError('Missing previously verified archive event')
   stamp_last=latest[0]['timestamp'];b,mk,cnt,pair,updated,bhash,received,rid,nxt=frames[stamp_last]
   offered=sorted([s for s,v in frames.items() if v[3]],key=stamp)
   row=dict(game_id=g,market=m,rival_ticker=ticker,provider_event_id=eid,reference_utc=l['cutoff_utc'],verified_five_market_event_frames=len(frames),
    exact_cutoff_query_reused=len(atcut)>0,latest_provider_snapshot_utc=stamp_last,next_provider_snapshot_utc=nxt,seconds_before_reference=int((cut-stamp(stamp_last)).total_seconds()),
    kalshi_book_in_latest=b,applicable_blocks_in_latest=mk,rival_opposing_names_in_latest=cnt,two_displayed_prices_in_latest=pair,
    last_attributable_update_utc=updated,any_prior_two_displayed_prices=bool(offered),latest_prior_paired_frame_utc=offered[-1] if offered else '',
    latest_receipt_received_utc=received,latest_response_sha256=bhash,earlier_source_only=True,new_native_exact_proofs=0,new_marketwide_certifications=0)
   items.append(row)
 assert len(items)==45 and len(cases)==31 and len(fig)==26
 out.mkdir(exist_ok=True,parents=True);write(out/'rival-source-audit.csv',items)
 outj=dict(games=len(fig),fixture_markets=len(cases),individually_checked_rivals=len(items),source_return='20261208T165233Z-64f3ef1970',native_owner='7178b26c80e7',distinct_cutoff_requests=len(keys),reused_five_market_frames=sum(len({d['timestamp'] for d,c in store[ei].values() if five<=set(c['params']['markets'].split(',')) and stamp(d['timestamp'])<=stamp(next(v['reference_utc'] for v in items if v['provider_event_id']==ei))}) for ei in ids),
             fresh_paid_requests=0,fresh_credits=0,latest_rivals_with_raw_pairs=sum(v['two_displayed_prices_in_latest'] for v in items),earlier_rivals_with_any_raw_pair=sum(v['any_prior_two_displayed_prices'] for v in items),native_exact_proofs=0,new_certified=0,
             distinct_game_at_exact_provider_timestamp=len({v['game_id'] for v in items if v['seconds_before_reference']==0}),latest_reference_lag_seconds=sorted({v['seconds_before_reference'] for v in items}))
 (out/'rival-source-summary.json').write_text(json.dumps(outj,indent=2)+'\n');print(outj)
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 for k in ['return_zip','owner_pyz','output']:p.add_argument(k,type=Path)
 a=p.parse_args();run(a.return_zip,a.owner_pyz,a.output)
