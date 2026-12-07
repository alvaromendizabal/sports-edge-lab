"""Reopen the native cutoff menu from source bytes and query only potentially decisive unresolved tickers."""
from fractions import Fraction
import json
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs,urlsplit,urlencode
from capture_board import API,SERIES,Source,atomic,encode,envelope,exact,hash_bytes,now,record,terms,utc
from settle_forward import immutable
from selector import optimistic_rank

def require(ok, message):
    if not ok:raise ValueError(message)

def read_route(url):
    base=urlsplit(API);u=urlsplit(url)
    if u.scheme!=base.scheme or u.netloc!=base.netloc or not u.path.startswith(base.path+'/'):return '',{}
    return u.path[len(base.path):],parse_qs(u.query)

def groups(doc):
    if 'market_tickers' in doc:
        keys,lists=doc['market_tickers'],doc['market_candlesticks']
        require(len(keys)==len(set(keys))==len(lists),'Conflicting candle groups')
        return zip(keys,lists)
    if 'markets' in doc:
        items=[(x['market_ticker'],x['candlesticks']) for x in doc['markets']]
        require(len({k for k,_ in items})==len(items),'Duplicate batch candle')
        return items
    return [(doc.get('ticker') or doc.get('market_ticker'),doc['candlesticks'])]

def native_roster(src,tape,kind,event,receipts,cut):
    """Replay both mutually exclusive archive/live pagination lanes and independently derive terms."""
    event_ref=[];pages={};all_refs=[]
    for receipt in receipts:
        route,pars=read_route(receipt['url'])
        if route=='/events/'+event:
            body=immutable(src,receipt['sha256'],True);ev=body['event']
            require(ev['event_ticker']==event and ev['series_ticker']==SERIES[kind] and ev['product_metadata']['competition_scope']=={'spread':'Spread','winner':'Game','total':'Point Total'}[kind],'Native event identity mismatch')
            if kind=='winner':require(ev['mutually_exclusive'] is True,'Winner contracts not mutually exclusive')
            event_ref.append(receipt['sha256'])
        elif route in ('/markets','/historical/markets') and pars.get('event_ticker')==[event]:
            cursor=pars.get('cursor',[''])[0];pages.setdefault((route,cursor),[]).append(receipt)
    require(event_ref,'Missing native event receipt')
    markets={};listing_refs={}
    for lane in ('/markets','/historical/markets'):
        cursor='';seen=set()
        while True:
            rs=pages.get((lane,cursor),[]);require(rs,'Missing native listing page')
            require(cursor not in seen,'Native listing cursor loop');seen.add(cursor)
            r=max(rs,key=lambda x:x['observed_utc']);data=immutable(src,r['sha256'],True);all_refs.append(r['sha256'])
            require(utc(r['observed_utc'])>=cut,'Market history not validated through cutoff')
            for m in data['markets']:
                k=m['ticker'];require(k.startswith(event+'-') and m['event_ticker']==event,'Foreign native contract')
                if not max(utc(m['open_time']),utc(m['created_time']))<=cut<utc(m['close_time']):continue
                candidate=terms(tape,kind,m)
                require(k not in markets or markets[k]==candidate,'Conflicting native terms')
                markets[k]=candidate;listing_refs[k]=r['sha256']
            cursor=data['cursor']
            if not cursor:break
    if kind=='winner':
        require(len(markets)==2 and {m['yes_team'] for m in markets.values()}=={tape['home'],tape['away']},'Winner team markets not open at cutoff')
    return markets,listing_refs,sorted(set(event_ref+all_refs))

def quote_paths(kind,event,k=None):
    return ('/series/'+SERIES[kind]+'/events/'+event+'/candlesticks','/markets/candlesticks',
            '/series/'+SERIES[kind]+'/markets/'+str(k)+'/candlesticks','/historical/markets/'+str(k)+'/candlesticks')

def allowed(route,params,kind,event,k):
    a,b,c,d=quote_paths(kind,event,k)
    return route in (a,c,d) or route==b and k in params.get('market_tickers',[''])[0].split(',')

def exact_evidence(row,pair,ref):
    for i,side in enumerate(('yes_ask','no_ask')):
        if pair[i] is None:continue
        val=str(pair[i]);prior=row[side]
        if prior is not None and Fraction(prior)!=Fraction(val):
            row['source_conflict']=True
        if prior is None or ref<row['side_receipts'].get(side,ref):
            row[side]=val;row['side_receipts'][side]=ref

def active_rank(row):
    if row.get('source_conflict'):return None,(Fraction(1,2),Fraction(1,2),row['ticker'])
    spans=[list(map(Fraction,iv)) for iv in row.get('ask_ranges',[['0','1'],['0','1']])]
    for i,k in enumerate(('yes_ask','no_ask')):
        if row[k] is None:continue
        v=Fraction(row[k]);lo,hi=spans[i]
        if not lo<=v<=hi:return None,(Fraction(1,2),Fraction(1,2),row['ticker'])
        spans[i]=[v,v]
    y,n=row['yes_ask'],row['no_ask']
    if y is not None and n is not None:
        y,n=Fraction(y),Fraction(n)
        if y+n<1:return None,(Fraction(1,2),Fraction(1,2),row['ticker'])
        return (max(y,n),min(y,n),row['ticker']),None
    if sum(hi for _,hi in spans)<1:return None,(Fraction(1,2),Fraction(1,2),row['ticker'])
    return None,optimistic_rank(row['ticker'],(*spans[0],*spans[1]))

def repair_cutoff(src,out,doc,tape,kind,cut,source_factory=Source):
    """Return rows, event, exhaustive roster receipts and one immutable V15 supplement receipt."""
    original=doc.get('targets',{}).get(kind,{})
    refs=doc['quote_receipts'];event=original.get('event_ticker')
    if not event:
        observed={route.split('/')[-1] for r in refs for route,_ in [read_route(r['url'])] if route.startswith('/events/'+SERIES[kind]+'-') and route.count('/')==2}
        if len(observed)!=1:return [],None,[],[]
        event=observed.pop()
    require(event.startswith(SERIES[kind]+'-') and utc(original.get('cutoff_utc') or doc['cutoff_utc'])==cut,'Wrong capture identity')
    markets,listing_refs,roster=native_roster(src,tape,kind,event,refs,cut)
    rows={k:dict(m,catalog_sha256=listing_refs[k],yes_ask=None,no_ask=None,source_sha256=None,quote_utc=cut.isoformat(),side_receipts={}) for k,m in markets.items()}
    t=int(cut.timestamp());require(t==cut.timestamp(),'Unsupported subsecond cutoff')
    scope={'schema':'fbs.v15.native_forward_repair.r1','game_id':str(tape['game_id']),'kind':kind,'event':event,'cutoff_utc':cut.isoformat()}
    state_path=out/'repairs'/(hash_bytes(encode(scope))+'.json')
    state=json.loads(state_path.read_bytes()) if state_path.exists() else dict(scope=scope,entries={})
    require(state['scope']==scope,'Supplement cache identity mismatch')
    entries=state['entries'];direct_seen={};used=[]
    def observe(root,r):
        route,params=read_route(r['url']);period=params.get('period_interval',[''])[0]
        if not route.endswith('/candlesticks') or period not in ('1','60') or utc(r['observed_utc'])<cut:return
        a,b=quote_paths(kind,event)[:2]
        if route not in (a,b) and not any(route in quote_paths(kind,event,k)[2:] for k in rows):return
        if params.get('include_latest_before_start',['false'])!=['false']:return
        start=int(params['start_ts'][0]);end=int(params['end_ts'][0]);outer=(t//3600+1)*3600
        is_exact=start<=t<=end and (period=='1' or t%3600==0)
        is_range=period=='60' and t<outer and outer-3600<t and start<=outer<=end and utc(r['observed_utc']).timestamp()>outer
        if not is_exact and not is_range:return
        data=immutable(root,r['sha256'],True)
        for k,bars in groups(data):
            if k not in rows:continue
            require(allowed(route,params,kind,event,k),'Native reply bound to a different ticker')
            row=rows[k]
            if is_exact:exact_evidence(row,exact(bars,t),r['sha256'])
            if is_range:
                rr=[x for x in bars if x.get('end_period_ts')==outer and not (x.get('synthetic') or x.get('is_synthetic'))]
                require(len(rr)<=1,'Ambiguous interval')
                if rr:
                    known=envelope(rr[0]); corrected=[['0','1'] if p in (['0','0'],['1','1']) else p for p in known]
                    if row.get('ask_ranges') and corrected!=row['ask_ranges']:row['source_conflict']=True
                    else:row.update(ask_ranges=corrected,envelope_source_sha256=r['sha256'])
        if route not in (a,b) and is_exact:
            direct_seen[r['url']]=r['observed_utc']
        used.append(r['sha256'])
    for r in refs:observe(src,r)
    for entry in entries.values():
        if entry.get('receipt'):observe(out,entry['receipt'])
    source=source_factory(out)
    for ticker in sorted(rows,key=lambda k:active_rank(rows[k])[1] or (2,2,k)):
        row=rows[ticker];point,bound=active_rank(row)
        if row.get('source_conflict') or point:continue
        if kind=='winner' and row['yes_team']!=tape['home']:continue
        best=min((p for r in rows.values() for p,_ in [active_rank(r)] if p),default=None)
        if kind!='winner' and best is not None and bound>=best:continue
        params=dict(start_ts=t-60,end_ts=t,period_interval=1)
        for path in quote_paths(kind,event,ticker)[2:]:
            base=API+path;url=base+'?'+urlencode(sorted(params.items()))
            old=entries.get(url,{})
            previous=old.get('attempt_utc') or direct_seen.get(url)
            # Startup reads the previous bounded scan. Negative receipts may mature shortly after T.
            if previous and (now()-utc(previous)).total_seconds()<(45 if now().timestamp()-t<600 else 21600):continue
            try:
                reply,r=source.get(base,**params)
                require(r['url']==url and (reply.get('ticker') or reply.get('market_ticker'))==ticker,'Direct native receipt identity mismatch')
                observe(out,r);entries[url]={'attempt_utc':r['observed_utc'],'receipt':r}
            except (HTTPError,URLError,OSError) as e:
                entries[url]={'attempt_utc':now().isoformat(),'error':type(e).__name__,'status':getattr(e,'code',None)}
            atomic(state_path,encode(state))
            if active_rank(row)[0] or row.get('source_conflict'):break
    for row in rows.values():
        point,bound=active_rank(row)
        if row.get('source_conflict') or (point is None and all(row[k] is not None for k in ('yes_ask','no_ask'))):
            row.update(yes_ask=None,no_ask=None,source_conflict=True)
            row.pop('ask_ranges',None);row.pop('envelope_source_sha256',None)
            continue
        legs=row['side_receipts'];unique=set(legs.values())
        if unique:
            row['source_sha256']=next(iter(unique)) if len(unique)==1 else record(out,dict(scope=scope,ticker=row['ticker'],source_by_side=legs,clock=cut.isoformat()))
    audit=dict(scope=scope,roster_receipts=roster,source_hashes=sorted(set(used)),native_requests={u:{k:v for k,v in r.items() if k!='attempt_utc'} for u,r in sorted(entries.items())},
               repaired_terms_and_price_digest=hash_bytes(encode(list(rows.values()))))
    return list(rows.values()),event,roster,[record(out,audit)]
