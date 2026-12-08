"""Content-addressed NFL provider GETs. Only Kalshi markets, anonymized receipts, and bounded retries."""
import gzip,hashlib,json,os,re,time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone,timedelta
from threading import Lock
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request,urlopen
from urllib.error import HTTPError,URLError
from t15_support import atomic
from t15_source import _team_code
UTC=timezone.utc
SPORT='americanfootball_nfl';ROOT='https://api.the-odds-api.com/v4/'
COMMON=dict(bookmakers='kalshi',oddsFormat='decimal',dateFormat='iso',includeLinks='true',includeSids='true')
MARKETS='h2h,spreads,totals,alternate_spreads,alternate_totals'
PARAM='/sports-edge-lab/shared/the-odds-api/key'
def enc(v):return json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def sha(b):return hashlib.sha256(b).hexdigest()
def now():return datetime.now(UTC).isoformat()
def dt(s):
    value=datetime.fromisoformat(s.replace('Z','+00:00'))
    if value.tzinfo is None:raise ValueError('Missing source time zone')
    return value.astimezone(UTC)
def stamp(t):return t.astimezone(UTC).strftime('%Y-%m-%dT%H:%M:%SZ')
def read_key():
    v=os.environ.get('THE_ODDS_API_KEY') or os.environ.get('ODDS_API_KEY')
    if not v:
        import boto3
        v=boto3.client('ssm',region_name='us-west-2').get_parameter(Name=PARAM,WithDecryption=True)['Parameter']['Value']
    v=v.strip()
    if v.startswith('{'):
        payload=json.loads(v);v=next((payload[k] for k in ('api_key','apiKey','key') if isinstance(payload.get(k),str)),'').strip()
    if not re.fullmatch('[A-Za-z0-9_-]{12,160}',v):raise ValueError('Invalid provider credential format')
    return v
def transport(url):
    with urlopen(Request(url,headers={'Accept':'application/json','User-Agent':'SportsEdgeLab NFL research'}),timeout=10) as r:
        return r.status,r.headers,r.read(12_000_001)
class Unavailable(Exception):pass

def unpack(data):
    obj=json.loads(gzip.decompress(data));r=obj['receipt'];b=obj['body'].encode()
    if r['status']!=200 or r['method']!='GET' or r['provider']!='The Odds API' or r['bookmaker']!='kalshi' or sha(b)!=r['raw_sha256'] or dt(r['received_utc'])<dt(r['request_started_utc']):
        raise ValueError('Provider receipt or body digest mismatch')
    return json.loads(b),r

class Client:
    def __init__(self,cache,out,guard,*,offline=False,workers=8,loader=read_key,fetch=transport,seeds=None):
        self.cache=Path(cache)/'odds-api-v1';self.out=Path(out)/'checkpoints/odds-api-v1'
        self.allowance=lambda:True;self.guard=guard;self.offline=offline;self.workers=min(max(workers,1),12);self.loader=loader;self.fetch=fetch
        self.key=None;self.terminal=None;self.throttle_until=0;self.lock=Lock();self.locks={};self.receipts={}
        self.wire=0;self.reused=0;self.credits=0;self.remaining=None;self.reserved=0;self.failures={};self.seeds=dict(seeds or {})
        raw_cap=os.environ.get('NFL_OWNER_INVOCATION_ODDS_CAP')
        legacy_cap=int(os.environ.get('NFL_ODDS_MAX_CREDITS','0'))
        self.cap=int(raw_cap) if raw_cap is not None else legacy_cap or None
        if self.cap is not None and self.cap<0:raise ValueError('Invalid source credit ceiling')
        for p in (Path(cache)/'odds-api-bodies').glob('*.json.gz'):
            data=p.read_bytes()
            if sha(data)!=p.name.split('.')[0]:raise ValueError('Restored provider archive checksum mismatch')
            _,r=unpack(data)
            key=r['request_id']
            prior=self.seeds.get(key)
            if prior is None or dt(r['received_utc'])>=dt(unpack(prior)[1]['received_utc']):
                self.seeds[key]=data
    def _secret(self):
        with self.lock:
            if self.terminal:raise Unavailable(self.terminal)
            if self.key is None:
                try:self.key=self.loader()
                except Exception:
                    self.terminal='Provider credential unavailable';raise Unavailable(self.terminal) from None
            return self.key
    def remember(self,key,data,r):
        h=sha(data);p=self.out/(h+'.json.gz')
        if not p.exists():atomic(p,data,immutable=True)
        with self.lock:self.receipts[key]=dict(r,archive_sha256=h)
    def get(self,route,params,*,historical,current_id=None):
        if not re.fullmatch(r'(?:historical/)?sports/americanfootball_nfl/(?:odds|events(?:/[a-zA-Z0-9_-]+/odds)?)',route) or historical!=route.startswith('historical/') or 'apiKey' in params:
            raise ValueError('Invalid NFL provider endpoint')
        if route.endswith('/odds') and any(params.get(k)!=v for k,v in COMMON.items()):raise ValueError('Kalshi-only decimal source required')
        q={k:str(v) for k,v in sorted(params.items())};key=sha(enc([route,q,None if historical else current_id]))
        with self.lock:lock=self.locks.setdefault(key,Lock())
        with lock:
            p=self.cache/(key+'.json.gz')
            if p.exists() or key in self.seeds:
                data=p.read_bytes() if p.exists() else self.seeds[key];body,r=unpack(data)
                if r['route']!=route or r['params']!=q or r['request_id']!=key:raise ValueError('Archived provider request mismatch')
                if not p.exists():atomic(p,data,immutable=True)
                self.remember(key,data,r)
                with self.lock:self.reused+=1
                return body,r
            if self.offline:raise Unavailable('Verified provider response unavailable in offline cache')
            if not self.allowance():raise Unavailable('Owner resource allowance reserved for return closure')
            secret=self._secret();url=ROOT+route+'?'+urlencode(dict(q,apiKey=secret))
            estimate=(10 if historical else 1)*len(q.get('markets','').split(',')) if route.endswith('/odds') else int(historical)
            for attempt in range(2):
                self.guard()
                with self.lock:
                    if self.terminal:raise Unavailable(self.terminal)
                    if self.throttle_until>time.time():raise Unavailable('Provider throttled until '+stamp(datetime.fromtimestamp(self.throttle_until,UTC)))
                    if (self.remaining is not None and self.remaining-self.reserved<estimate) or (self.cap is not None and self.credits+self.reserved+estimate>self.cap):raise Unavailable('Provider credit allowance exhausted')
                    self.reserved+=estimate;self.wire+=1
                try:
                    begin=now()
                    try:code,h,b=self.fetch(url)
                    except HTTPError as ex:code,h,b=ex.code,ex.headers,b''
                    except (URLError,TimeoutError,OSError):code,h,b=0,{},b''
                    end=now()
                    hdr={str(k).lower():str(v) for k,v in (h or {}).items() if str(k).lower() in ('date','x-requests-remaining','x-requests-used','x-requests-last','retry-after')}
                    with self.lock:
                        self.credits+=int(hdr.get('x-requests-last','0'))
                        if hdr.get('x-requests-remaining','').isdigit():
                            n=int(hdr['x-requests-remaining']);self.remaining=n if self.remaining is None else min(self.remaining,n)
                        if code in (401,403):self.terminal='Provider HTTP '+str(code)+': access or quota unavailable'
                        if code==429:
                            retry=hdr.get('retry-after','60');wait=int(retry) if retry.isdigit() else 60
                            self.throttle_until=max(self.throttle_until,time.time()+max(1,wait))
                    if code==200:
                        if len(b)>12_000_000 or secret.encode() in b:raise ValueError('Unsafe or oversized provider body')
                        body=json.loads(b);r=dict(provider='The Odds API',bookmaker='kalshi',method='GET',route=route,params=q,request_id=key,status=code,request_started_utc=begin,received_utc=end,raw_sha256=sha(b),headers=hdr)
                        data=gzip.compress(enc(dict(receipt=r,body=b.decode())),mtime=0);atomic(p,data,immutable=True);self.remember(key,data,r)
                        return body,r
                finally:
                    with self.lock:self.reserved-=estimate
                if code not in (0,408,500,502,503,504) or attempt:break
            reason='Provider '+('network unavailable' if not code else 'HTTP '+str(code))
            with self.lock:self.failures[key]=dict(route=route,params=q,status=code,reason=reason)
            raise Unavailable(reason)
    def telemetry(self):
        with self.lock:
            return dict(requests=self.wire, cache_hits=self.reused, credits_used=self.credits, credits_remaining=self.remaining)

    def summary(self):
        with self.lock:return dict(provider='The Odds API',bookmaker='kalshi',wire_requests=self.wire,cache_hits=self.reused,provider_reported_credits=self.credits,remaining=self.remaining,terminal=self.terminal,receipts=self.receipts.copy(),failures=self.failures.copy())

def same_game(f,event,*,historical=False):
    try:return (event.get('sport_key')==SPORT and [_team_code(event[k]) for k in ('away_team','home_team')]==[_team_code(v) for v in f['teams']]
                and (dt(event['commence_time'])==dt(f['scheduled_start_utc']) or historical and 0<=(dt(event['commence_time'])-dt(f['scheduled_start_utc'])).total_seconds()<=300))
    except (KeyError,TypeError,ValueError):return False

def capture(fixtures,client,*,historical,current_id=None,progress=None):
    group=defaultdict(list);result={};prefix=('historical/' if historical else '')+'sports/'+SPORT
    for f in fixtures:
        c=stamp(dt(f['scheduled_start_utc'])-timedelta(minutes=15)) if historical else None
        group[c].append(f);result[f['game_id']]=dict(event=None,receipt=None,metadata={},error=None,cutoff_utc=c)
    def request(route,params,c):
        if historical:params=dict(params,date=c)
        doc,r=client.get(route,params,historical=historical,current_id=current_id)
        if historical:
            if dt(doc['timestamp'])>dt(c):raise ValueError('Source snapshot follows requested cutoff')
            return doc['data'],dict(r,snapshot_utc=doc['timestamp'],previous_timestamp=doc.get('previous_timestamp'),next_timestamp=doc.get('next_timestamp'))
        return doc,dict(r,snapshot_utc=None)
    def inventory(c):
        try:
            events,r=request(prefix+'/events',{'dateFormat':'iso'},c)
            if not isinstance(events,list):raise ValueError('Invalid provider inventory')
            tasks=[]
            for f in group[c]:
                gd=f['game_id'];found=[e for e in events if same_game(f,e,historical=historical)]
                result[gd]['inventory_receipt']=r
                if len(found)==1 and re.fullmatch('[A-Za-z0-9_-]{1,100}',str(found[0].get('id',''))):tasks.append((c,f,found[0]['id']))
                else:result[gd]['error']='No unique matching provider event at official kickoff'
            return tasks
        except Unavailable as ex:
            for f in group[c]:result[f['game_id']]['error']=str(ex)
            return []
    def event(arg):
        c,f,eid=arg;gd=f['game_id']
        try:
            e,r=request(prefix+'/events/'+eid+'/odds',dict(COMMON,markets=MARKETS),c)
            if e.get('id')!=eid or not same_game(f,e,historical=historical):raise ValueError('Provider event identity changed')
            result[gd].update(event=e,receipt=r,event_menu_complete_request=True,error=None)
        except Unavailable as ex:result[gd]['error']=str(ex)
        return gd
    with ThreadPoolExecutor(max_workers=client.workers,thread_name_prefix='nfl-odds') as pool:
        groups=list(pool.map(inventory,sorted(group,key=lambda x:x or '')));tasks=[v for g in groups for v in g]
        if progress:progress('Provider event menus',0,len(tasks))
        for i,_ in enumerate(pool.map(event,tasks),1):
            if progress:progress('Provider event menus',i,len(tasks))
    return result

def historic_event(client,event_id,requested,kickoff):
    if not re.fullmatch('[A-Za-z0-9_-]{1,100}',event_id):raise ValueError('Invalid provider event identifier')
    if dt(requested)>=dt(kickoff):raise ValueError('Historical request crossed kickoff')
    route='historical/sports/'+SPORT+'/events/'+event_id+'/odds'
    doc,r=client.get(route,dict(COMMON,markets=MARKETS,date=requested),historical=True)
    if dt(doc['timestamp'])>dt(requested) or dt(doc['timestamp'])>=dt(kickoff) or doc['data'].get('id')!=event_id:raise ValueError('Invalid adjacent historical snapshot')
    return dict(event=doc['data'],metadata={},error=None,receipt=dict(r,snapshot_utc=doc['timestamp'],previous_timestamp=doc.get('previous_timestamp'),next_timestamp=doc.get('next_timestamp')))

