"""Collect dated NFL venue schedules and issued NWS airport forecast bulletins."""
import csv, hashlib, json, math, time, zipfile
from urllib.parse import urlencode
from urllib.request import urlopen
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
SOURCE=Path(__file__).resolve().parent/'sources'
COORD={'BAL00':'M&T Bank Stadium','BOS00':'Gillette Stadium','BUF00':'Ralph Wilson Stadium','CAR00':'Bank of America Stadium','CHI98':'Soldier Field','CIN00':'Paul Brown Stadium','CLE00':'FirstEnergy Stadium','DEN00':'Sports Authority Field at Mile High','GNB00':'Lambeau Field','JAX00':'EverBank Field','KAN00':'Arrowhead Stadium','MIA00':'Sun Life Stadium','NAS00':'LP Field','NYC01':'MetLife Stadium','PHI00':'Lincoln Financial Field','PIT00':'Heinz Field','SEA00':'CenturyLink Field','SFO01':"Levi's Stadium",'TAM00':'Raymond James Stadium','WAS00':'FedExField'}
def sha(b):return hashlib.sha256(b).hexdigest()
def get(url,p):
 if not p.exists():
  for i in range(3):
   try:
    b=urlopen(url,timeout=35).read()
    if p.suffix=='.zip' and not b.startswith(b'PK'): raise ValueError('archive unavailable')
    p.write_bytes(b);break
   except Exception:
    if i==2:raise
 return p.read_bytes()
def routes():
 grounds=json.loads((SOURCE/'stadiums.json').read_bytes())
 stations=json.loads((SOURCE/'stations.geojson').read_bytes())['features']
 def distance(g,feature):
  a,b=map(math.radians,[g['lat'],g['long']]);x,y=map(math.radians,feature['geometry']['coordinates'])
  return 6371.009*2*math.asin(math.sqrt(math.sin((a-y)/2)**2+math.cos(a)*math.cos(y)*math.sin((b-x)/2)**2))
 result={}
 for id,name in COORD.items():
  valid=[(distance(grounds[name],s),s['id']) for s in stations if s['properties']['country']=='US' and s['properties']['archive_begin'] and s['properties']['archive_begin']<'2025-01-01' and not s['properties']['archive_end']]
  km,sid=min(valid);result[id]={'name':name,'station':sid,'distance_km':round(km,3)}
 return result
def acquire(job):
 yr,sid=job;start,end=('2025-09-01','2026-01-06') if yr==2025 else ('2026-09-07','2026-12-08')
 url='https://mesonet.agron.iastate.edu/cgi-bin/afos/retrieve.py?'+urlencode({'limit':9999,'pil':'TAF'+sid,'fmt':'zip','sdate':start,'edate':end})
 p=SOURCE/f'{yr}-{sid}.zip'
 try:
  b=get(url,p);z=zipfile.ZipFile(p);names=z.namelist();assert names and len(names)<9999
  return dict(season=yr,station=sid,url=url,sha256=sha(b),products=len(names))
 except Exception as e: return dict(season=yr,station=sid,url=url,error=str(e))
if __name__=='__main__':
 sources={'test3':'https://raw.githubusercontent.com/nflverse/nfldata/83b7ae0d40f99de91d02cf706614736b9d2516ab/data/games.csv','2025-games.csv':'https://raw.githubusercontent.com/nflverse/nfldata/0e56ef93a3fb80111b9cc5f79c5d945437e671f6/data/games.csv','stadiums.json':'https://raw.githubusercontent.com/NFLScoreBot/stadiums/66c6370d1899f2547705c363b8f7a09e2536e79c/stadiums.json','stations.geojson':'https://mesonet.agron.iastate.edu/geojson/network.py?network=TAF'}
 SOURCE.mkdir(exist_ok=True)
 index={k:dict(url=v,sha256=sha(get(v,SOURCE/k))) for k,v in sources.items()}
 r=routes();jobs=sorted({(yr,v['station']) for v in r.values() for yr in [2025,2026] if v['distance_km']<=50})
 with ThreadPoolExecutor(max_workers=7) as ex:
  futures={ex.submit(acquire,j):j for j in jobs};products=[]
  for i,f in enumerate(as_completed(futures),1):
   data=f.result();products.append(data);print(f'{i}/{len(jobs)} {data["station"]} {data.get("products",data.get("error"))}',flush=True)
 (SOURCE/'index.json').write_text(json.dumps(dict(static=index,venues=r,archives=sorted(products,key=lambda x:(x['season'],x['station']))),indent=2)+'\n')
