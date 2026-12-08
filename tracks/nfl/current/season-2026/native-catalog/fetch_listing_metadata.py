"""Capture the event and contract identity pages for NFL full-game markets, without using a quote or a trade field."""
import argparse
import csv
import gzip
import hashlib
import io
import json
import math
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

SERIES = ("KXNFLGAME","KXNFLSPREAD","KXNFLTOTAL")
ROUTES = (("events","events",200),("markets","markets",1000),("historical/markets","markets",1000))
BASE = "https://external-api.kalshi.com/trade-api/v2"
EVENT_FIELDS = ("event_ticker","series_ticker","title","sub_title")
MARKET_FIELDS = ("ticker","event_ticker","title","yes_sub_title","no_sub_title","status","open_time","close_time","settlement_ts","occurrence_datetime")
def now():
    return datetime.now(timezone.utc).isoformat()
def fetch_page(url):
    for attempt in range(5):
        try:
            with urlopen(Request(url,headers={"Accept":"application/json","User-Agent":"Sports-Edge-Lab-NFL/15"}),timeout=40) as r:
                raw=r.read()
                return json.loads(raw),hashlib.sha256(raw).hexdigest(),r.headers.get("Date","")
        except (HTTPError,URLError,TimeoutError) as exc:
            if isinstance(exc,HTTPError) and exc.code not in (408,429,500,502,503,504):raise
            if attempt==4:raise
            delay=max(1,2**attempt)
            if isinstance(exc,HTTPError) and str(exc.headers.get('Retry-After','')).isdigit():
                delay=min(30,max(delay,int(exc.headers['Retry-After'])))
            time.sleep(delay)
def capture(root,series,route,key,limit):
    stem=series+'-'+route.replace('/','-')
    seen=set(); cursor=''; receipts=[]; rows={}
    while True:
        params={'series_ticker':series,'limit':limit}
        if cursor:params['cursor']=cursor
        page,digest,server=fetch_page(BASE+'/'+route+'?'+urlencode(params))
        if not isinstance(page.get(key),list) or not isinstance(page.get('cursor'),str):
            raise ValueError(f'Pagination schema changed for {stem}')
        fields=EVENT_FIELDS if key=='events' else MARKET_FIELDS
        for row in page[key]:
            event=row['event_ticker']
            if (event.split('-',1)[0]!=series or (key=='events' and row.get('series_ticker')!=series)):
                raise ValueError('Event outside requested series: '+event)
            projected={f:row.get(f,'') or '' for f in fields}
            primary=row['event_ticker'] if key=='events' else row['ticker']
            if primary in rows and rows[primary]!=projected:raise ValueError('Metadata changed during scan: '+primary)
            rows[primary]=projected
        next_cursor=page['cursor']
        receipts.append(dict(page=len(receipts)+1,body_sha256=digest,server_date=server,retrieved_utc=now(),returned=len(page[key]),has_next=bool(next_cursor)))
        if not next_cursor:break
        if next_cursor in seen:raise ValueError('Repeated cursor: '+stem)
        seen.add(next_cursor);cursor=next_cursor
    out=root/(stem+'.csv.gz')
    buf=io.StringIO();w=csv.DictWriter(buf,fieldnames=fields,lineterminator='\n');w.writeheader()
    for item in sorted(rows):w.writerow(rows[item])
    out.write_bytes(gzip.compress(buf.getvalue().encode(),mtime=0))
    receipt={'series':series,'endpoint':route,'pages':receipts,'records':len(rows),'cursor_exhausted':True,'output_sha256':hashlib.sha256(out.read_bytes()).hexdigest()}
    (root/(stem+'.json')).write_text(json.dumps(receipt,indent=2)+'\n')
    print(f'{stem}: {len(receipts)} pages, {len(rows)} metadata rows',flush=True)
    return receipt
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',required=True,type=Path);args=p.parse_args()
    args.output.mkdir(exist_ok=True,parents=True)
    cutoff,h,date=fetch_page(BASE+'/historical/cutoff')
    jobs=[(args.output,series,*route) for series in SERIES for route in ROUTES]
    with ThreadPoolExecutor(max_workers=4) as pool:
        counts=list(pool.map(lambda x:capture(*x),jobs))
    (args.output/'fetch-receipt.json').write_text(json.dumps(dict(completed_utc=now(),api=BASE,market_archive_cutoff=cutoff.get('market_settled_ts'),cutoff_body_sha256=h,requests=1+sum(len(r['pages']) for r in counts),routes=counts,used_price_fields=[]),indent=2)+'\n')
if __name__=='__main__':main()
