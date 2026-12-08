"""Evidence-preserving quota-scoped transport for The Odds API Kalshi markets."""
import datetime as dt
import fcntl
import json
import os
import re
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from storage import atomic,save,sha,enc
from native_adapter import iso,stamp
from wait_metrics import measured

SPORT={'ncaam':'basketball_ncaab','ncaaw':'basketball_wncaab'}
CORE=('h2h','spreads','totals')
FULL=CORE+('alternate_spreads','alternate_totals')
UTC=dt.timezone.utc
class Gap(Exception):
    pass

def settings():
    import sys,zipfile
    with zipfile.ZipFile(sys.argv[0]) as z:return json.loads(z.read('provider/settings.json'))

def credential():
    key=os.getenv('THE_ODDS_API_KEY') or os.getenv('ODDS_API_KEY')
    if key:return key
    try:
        import boto3
        return boto3.client('ssm',region_name='us-west-2').get_parameter(Name=settings()['credential_parameter'],WithDecryption=True)['Parameter']['Value']
    except Exception:return None

class Allowance:
    def __init__(self,limit=None):
        self.limit=limit;self.lock=threading.Lock();self.initial=None;self.remaining=None
        self.held={k:0 for k in SPORT};self.used={k:0 for k in SPORT};self.calls={k:0 for k in SPORT}
        self.pause=0;self.disabled=None
    def reserve(self,league,cost):
        with self.lock:
            if self.disabled:raise Gap(self.disabled)
            if time.monotonic()<self.pause:raise Gap('reported provider rate limit')
            if self.limit is not None and sum(self.held.values())+sum(self.used.values())+cost>self.limit:
                raise Gap('operator shared provider-credit budget exhausted')
            if self.remaining is None and cost>3:raise Gap('provider balance not verified')
            if self.remaining is not None:
                if sum(self.held.values())+cost>self.remaining:raise Gap('verified provider balance exhausted')
            self.held[league]+=cost;self.calls[league]+=1
    def release(self,league,ceiling,headers):
        def number(k):
            try:return int(headers[k])
            except (TypeError,ValueError,KeyError):return None
        charge=number('x-requests-last');left=number('x-requests-remaining')
        with self.lock:
            self.held[league]-=ceiling;self.used[league]+=ceiling if charge is None else charge
            if left is not None:
                if self.initial is None:self.initial=left+(charge or 0)
                self.remaining=left if self.remaining is None else min(left,self.remaining)
    def summary(self):
        with self.lock:return dict(requests=dict(self.calls),used_or_reserved=dict(self.used),in_flight=dict(self.held),initial_remaining=self.initial,latest_remaining=self.remaining,operator_limit=self.limit)

def options(keys):
    return dict(markets=','.join(keys),bookmakers='kalshi',oddsFormat='decimal',includeSids='true',includeLinks='true')

class Provider:
    def __init__(self,owner,budget,key):
        self.root=owner.state/'provider_quotes';self.lg=owner.league;self.budget=budget;self.key=key
    def get(self,route,par,ttl=45):
        prefix='sports/'+SPORT[self.lg]
        meta=(route==prefix+'/events' and not par)
        if not meta:
            if not re.fullmatch('(?:historical/)?'+prefix+'/(?:odds|events/[a-f0-9]{32}/odds)',route):raise ValueError('Unapproved quote route')
            if set(par)-{'date','bookmakers','markets','oddsFormat','includeLinks','includeSids'} or par.get('bookmakers')!='kalshi' or par.get('oddsFormat')!='decimal' or not set(par.get('markets','').split(','))<=set(FULL):raise ValueError('Unapproved quote parameters')
            if route.startswith('historical/')!=('date' in par):raise ValueError('Missing historical cutoff')
        cost=0 if meta else len(par['markets'].split(','))*(10 if route.startswith('historical/') else 1)
        key=sha(enc([route,sorted(par.items())]));index=self.root/'index'/(key+'.json')
        lock=self.root/'locks'/(key+'.lock');lock.parent.mkdir(parents=True,exist_ok=True)
        with lock.open('ab') as fd:
            try:fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
            except BlockingIOError:raise Gap('duplicate request already underway') from None
            if index.exists():
                receipt=json.loads(index.read_bytes());age=(dt.datetime.now(UTC)-stamp(receipt['received_at'])).total_seconds()
                if route.startswith('historical/') or 0<=age<=ttl:
                    raw=(self.root/'objects'/(receipt['sha256']+'.json')).read_bytes()
                    if sha(raw)!=receipt['sha256']:raise ValueError('provider cache SHA mismatch')
                    if self.budget.remaining is None and age<=120 and receipt.get('remaining') is not None:
                        with self.budget.lock:self.budget.initial=self.budget.remaining=int(receipt['remaining'])
                    return dict(receipt,data=json.loads(raw)),True
            if not self.key:raise Gap('Odds API credentials unavailable')
            self.budget.reserve(self.lg,cost)
            headers={};requested=iso(dt.datetime.now(UTC))
            try:
                url='https://api.the-odds-api.com/v4/'+route+'?'+urllib.parse.urlencode(dict(par,apiKey=self.key))
                with measured('provider_quotes'),urllib.request.urlopen(urllib.request.Request(url,headers={'Accept':'application/json'}),timeout=14) as resp:
                    headers={k.lower():v for k,v in resp.headers.items()};raw=resp.read(32*1024*1024+1)
                if len(raw)>32*1024*1024 or self.key.encode() in raw:raise Gap('unusable provider response')
                payload=json.loads(raw)
            except urllib.error.HTTPError as e:
                headers={k.lower():v for k,v in e.headers.items()}
                with self.budget.lock:
                    if e.code in (401,403):self.budget.disabled='Odds API authorization HTTP '+str(e.code)
                    if e.code==429:self.budget.pause=time.monotonic()+min(120,max(3,int(headers['retry-after']) if headers.get('retry-after','').isdigit() else 5))
                raise Gap('Odds API HTTP '+str(e.code)) from None
            except (OSError,ValueError):raise Gap('provider transport or JSON failure') from None
            finally:self.budget.release(self.lg,cost,headers)
            receipt=dict(route=route,params=par,requested_at=requested,received_at=iso(dt.datetime.now(UTC)),sha256=sha(raw),http_date=headers.get('date'),http_status=200,remaining=headers.get('x-requests-remaining'),cost=headers.get('x-requests-last'),bytes=len(raw))
            obj=self.root/'objects'/(receipt['sha256']+'.json')
            if not obj.exists():atomic(obj,raw)
            save(self.root/'receipts'/(sha(enc(receipt))+'.json'),receipt);save(index,receipt)
            return dict(receipt,data=payload),False

def import_prior(o):
    import hashlib,io,zipfile
    conf=settings();spec=conf.get('receipt_archive')
    if not spec:return 0
    marker=o.state/'provider_quotes'/'index'/'seeded.json'
    if marker.is_file() and json.loads(marker.read_bytes()).get('sha256')==spec['sha256']:return 0
    raw=o.provider_client.get_object(Bucket=spec['bucket'],Key=spec['key'])['Body'].read()
    if sha(raw)!=spec['sha256']:raise ValueError('provider archive digest mismatch')
    root=o.state/'provider_quotes';count=0
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        names=set(z.namelist())
        for name in sorted(names):
            if not name.startswith(o.league+'-odds/') or '/bodies/' in name or not name.endswith('.json'):continue
            rec=json.loads(z.read(name))
            if rec.get('http_status')!=200 or not rec.get('received_at') or not rec.get('params') or rec['params'].get('bookmakers')!='kalshi':continue
            digest=rec.get('sha256','');body=next((v for v in ('bodies/'+digest+'.json',o.league+'-odds/bodies/'+digest+'.json') if v in names),None)
            if not body:continue
            b=z.read(body)
            if sha(b)!=digest:raise ValueError('invalid prior source bytes')
            meta={k:v for k,v in rec.items() if k!='data'}
            route=meta['route'].lstrip('/').removeprefix('v4/')
            if '://' in route:route=urllib.parse.urlsplit(route).path.lstrip('/').removeprefix('v4/')
            if not route.startswith(('sports/'+SPORT[o.league]+'/','historical/sports/'+SPORT[o.league]+'/')):continue
            meta['route']=route
            obj=root/'objects'/(digest+'.json')
            if not obj.exists():atomic(obj,b)
            save(root/'receipts'/(sha(enc(meta))+'.json'),meta)
            index=root/'index'/(sha(enc([route,sorted(meta['params'].items())]))+'.json')
            if not index.is_file() or stamp(json.loads(index.read_bytes())['received_at'])<stamp(meta['received_at']):save(index,meta)
            count+=1
    save(marker,dict(sha256=spec['sha256'],receipts=count));return count
