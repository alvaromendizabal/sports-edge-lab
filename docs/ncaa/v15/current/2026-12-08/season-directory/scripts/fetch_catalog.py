import argparse,csv,concurrent.futures, datetime, email.utils, gzip, hashlib, json, pathlib, threading, time, urllib.error, urllib.parse, urllib.request
base='https://external-api.kalshi.com/trade-api/v2/events'
root=None
def fetch(series,kind):
 cursor=''
 seen=set()
 pages=[]
 collected={}
 n=0
 while True:
  pr={'series_ticker':series,'limit':200,'with_nested_markets':'false'}
  if kind=='open':pr['status']='open'
  if cursor:pr['cursor']=cursor
  url=base+'?'+urllib.parse.urlencode(pr)
  n+=1
  for attempt in range(5):
   try:
    with urllib.request.urlopen(url,timeout=45) as response:
     assert response.status==200
     ts=email.utils.parsedate_to_datetime(response.headers['Date']).isoformat()
     buf=response.read(); payload=json.loads(buf)
     page=payload['events']; nxt=payload['cursor']; assert isinstance(nxt,str) and isinstance(page,list)
     path=root/(series+'-'+kind+'-'+str(n)+'.json.gz')
     path.write_bytes(gzip.compress(buf,mtime=0))
     pages.append(dict(page=n,request=url,source_date_utc=ts,response_sha256=hashlib.sha256(buf).hexdigest(),events=len(page),more=bool(nxt)))
     for ev in page:
      assert ev['series_ticker']==series and 'markets' not in ev
      collected[ev['event_ticker']]={**ev,'catalog_response_date':ts,'source_page':n}
    break
   except (urllib.error.URLError,TimeoutError) as exc:
    if attempt==4:raise
    time.sleep(1+2**attempt)
  if not nxt:break
  if nxt==cursor or nxt in seen:raise ValueError('non-advancing cursor')
  seen.add(nxt);cursor=nxt
  if n%15==0:print(series,kind,'pages',n,'events',len(collected),flush=True)
 (root/(series+'-'+kind+'.json.gz')).write_bytes(gzip.compress(json.dumps(collected,sort_keys=True).encode(),mtime=0))
 (root/(series+'-'+kind+'-pages.json')).write_text(json.dumps(pages,indent=2))
 print('completed',series,kind,n,len(collected),flush=True)
def combine():
 fields=['league','market','series','event_ticker','title','subtitle','event_updated_utc','all_observed_utc','all_page','open_in_scan','open_observed_utc','open_page']
 receipts=[]
 with gzip.open(root/'catalog-events.csv.gz','wt',encoding='utf8',newline='') as out:
  w=csv.DictWriter(out,fieldnames=fields);w.writeheader()
  for league in ('ncaam','ncaaw'):
   for market,kind in [('winner','GAME'),('spread','SPREAD'),('total','TOTAL')]:
    series='KX'+league.upper()+'B'+kind
    snapshots={}
    for scope in ('all','open'):
     pages=json.loads((root/(series+'-'+scope+'-pages.json')).read_text())
     assert pages and not pages[-1]['more']
     receipts.extend(dict(series=series,scope=scope,**p) for p in pages)
     snapshots[scope]=json.loads(gzip.open(root/(series+'-'+scope+'.json.gz'),'rt').read())
    for t in sorted(snapshots['all'].keys() | snapshots['open'].keys()):
     allrow=snapshots['all'].get(t,{});opened=snapshots['open'].get(t,{})
     event=allrow or opened
     w.writerow(dict(league=league,market=market,series=series,event_ticker=t,title=event['title'],subtitle=event.get('sub_title'),event_updated_utc=event.get('last_updated_ts'),
                       all_observed_utc=allrow.get('catalog_response_date'),all_page=allrow.get('source_page'),open_in_scan=int(bool(opened)),open_observed_utc=opened.get('catalog_response_date'),open_page=opened.get('source_page')))
 with (root/'catalog-pages.csv').open('w',newline='') as out:
  w=csv.DictWriter(out,fieldnames=list(receipts[0]));w.writeheader();w.writerows(receipts)

if __name__=='__main__':
 parser=argparse.ArgumentParser(description='Fetch all-status and open event metadata for six NCAA Kalshi series, without nested markets or prices.')
 parser.add_argument('--output',required=True,type=pathlib.Path)
 parser.add_argument('--reuse-pages',action='store_true',help='Rebuild the directory from a completed local acquisition')
 args=parser.parse_args();root=args.output;root.mkdir(parents=True,exist_ok=True)
 if not args.reuse_pages:
  jobs=[('KX'+l+'B'+m,k) for k in ('all','open') for l in ('NCAAM','NCAAW') for m in ('GAME','SPREAD','TOTAL')]
  with concurrent.futures.ThreadPoolExecutor(8) as pool:
   futures={pool.submit(fetch,*x):x for x in jobs}
   for f in concurrent.futures.as_completed(futures): f.result()
 combine()
