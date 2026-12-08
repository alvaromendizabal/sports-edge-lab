"""Recover immutable, pre-freeze college football schedule score rows redistributed by cfbfastR."""
import base64,csv,hashlib,io,json,urllib.request,time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone,timedelta
from pathlib import Path
REPO='sportsdataverse/cfbfastR-data'
PATH='schedules/csv/cfb_schedules_2026.csv'
API='https://api.github.com/repos/'+REPO+'/'
def read(url):
    for i in range(3):
        try:
            rq=urllib.request.Request(url,headers={'User-Agent':'Sports-Edge-FBS-registered-validation'})
            with urllib.request.urlopen(rq,timeout=10) as r:return json.load(r)
        except Exception:
            if i==2:raise
def pull(arg):
    freeze,edition=arg
    commit=edition['sha'];when=edition['commit']['committer']['date']
    data=read(API+'contents/'+PATH+'?ref='+commit);raw=base64.b64decode(data['content'])
    assert hashlib.sha1(('blob '+str(len(raw))+'\0').encode()+raw).hexdigest()==data['sha']
    assert when<freeze
    return freeze,dict(commit=commit,published_utc=when,blob=data['sha'],sha256=hashlib.sha256(raw).hexdigest(),rows=list(csv.DictReader(io.StringIO(raw.decode('utf-8-sig')))))
def main():
    commits=read(API+'commits?per_page=100&until=2026-12-07T23:59:59Z&path='+PATH)
    d=datetime(2026,8,24,tzinfo=timezone.utc);starts=[]
    for i in range(16):
        f=(d+timedelta(days=7*i)).strftime('%Y-%m-%dT%H:%M:%SZ');avail=[r for r in commits if r['commit']['committer']['date']<f]
        if avail:starts.append((f,avail[0]))
    with ThreadPoolExecutor(max_workers=8) as pool:ret=dict(pool.map(pull,starts))
    open('vintages.json','w').write(json.dumps(ret,separators=(',',':')));print('vintages',len(ret),str(next(iter(ret.values()))['rows'][0])[:950],flush=True)
if __name__=='__main__':main()
