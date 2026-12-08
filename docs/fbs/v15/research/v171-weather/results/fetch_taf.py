from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen, Request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timedelta
from zipfile import ZipFile
from collections import defaultdict
from io import BytesIO
import json, hashlib
P=Path(__file__).resolve().parent
def ranges():
    spans=defaultdict(list)
    for r in json.loads((P/'locations.json').read_bytes()):
        if not r['status']:spans[r['airport'],r['season']].append(datetime.fromisoformat(r['kickoff_utc']))
    return [(st,y,min(ds).date()-timedelta(days=3),max(ds).date()+timedelta(days=2)) for (st,y),ds in sorted(spans.items())]
def retrieve(item):
    st,y,s,e=item
    p=P/'raw'/f'taf-{st}-{y}.zip'
    url='https://mesonet.agron.iastate.edu/cgi-bin/afos/retrieve.py?'+urlencode(dict(limit=9999,pil='TAF'+st[-3:],fmt='zip',sdate=s,edate=e))
    for attempt in range(3):
        try:
            data=p.read_bytes() if p.exists() else urlopen(Request(url,headers={'User-Agent':'FBS project seasonal archive inquiry'}),timeout=70).read()
            with ZipFile(BytesIO(data)) as z:
                n=len(z.namelist())
                assert n<9999 and z.testzip() is None
            if not p.exists(): p.write_bytes(data)
            return dict(station=st,season=y,url=url,sha256=hashlib.sha256(data).hexdigest(),bulletins=n)
        except Exception as ex:
            err=type(ex).__name__+': '+str(ex)
    return dict(station=st,season=y,url=url,error=err)
if __name__=='__main__':
    items=ranges();print('station-seasons',len(items),flush=True);out=[]
    with ThreadPoolExecutor(max_workers=8) as pool:
        for f in as_completed([pool.submit(retrieve,i) for i in items]):
            out.append(f.result())
            if len(out)%15==0:print(len(out),len(items),sum('error' in r for r in out),flush=True)
    (P/'taf-sources.json').write_text(json.dumps(sorted(out,key=lambda r:(r['season'],r['station'])),sort_keys=True))
