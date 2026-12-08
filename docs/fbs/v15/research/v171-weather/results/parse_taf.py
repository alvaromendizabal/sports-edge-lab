"""Join the latest prevailing airport forecast known at cutoff to the scheduled kickoff."""
from pathlib import Path
import re, json, hashlib, gzip
from zipfile import ZipFile
from datetime import datetime,timezone,timedelta
from collections import defaultdict,Counter
from build_venues import dt
P=Path(__file__).resolve().parent
def month_time(anchor,day,hour,minute=0):
    dates=[]
    for offset in (-1,0,1):
        m=anchor.year*12+anchor.month-1+offset
        try: dates.append(datetime(m//12,m%12+1,int(day),tzinfo=timezone.utc)+timedelta(hours=int(hour),minutes=int(minute)))
        except ValueError: pass
    return min(dates,key=lambda d:abs(d-anchor))
def parse(name,raw,station):
    m=re.search(r'_(\d{12})(?:[^/]*)\.txt$',name)
    if not m:return
    archive=datetime.strptime(m[1],'%Y%m%d%H%M').replace(tzinfo=timezone.utc)
    txt=' '.join(raw.decode('ascii','replace').upper().split()).split('=')[0]
    head=re.search(r'\bFT\w{4} [A-Z]{4} (\d{2})(\d{2})(\d{2})\b(?: ([AC][AC][A-Z]))?',txt)
    code=('P' if station in ('HNL','OGG','KOA','ITO') else 'K')+station
    if station=='HNL':code='PHNL'
    pr=re.search(r'\b'+code+r' (\d{2})(\d{2})(\d{2})Z(?: (\d{2})(\d{2})/(\d{2})(\d{2}))?\s+(.+)',txt)
    if not head or not pr:return
    published=max(archive,month_time(archive,*head.groups()[:3]),month_time(archive,*pr.groups()[:3]))
    fst=month_time(archive,*pr.groups()[3:5]) if pr[4] else None
    last=month_time(fst,*pr.groups()[5:7]) if fst else None
    if last and not timedelta(0)<last-fst<=timedelta(hours=48):return
    return dict(cl=published,lo=fst,hi=last,body=pr[8],name=name,sha=hashlib.sha256(raw).hexdigest(),cor=head[4] or '')
def observed(candidates,cut,kick):
    docs=[d for d in candidates if d['cl']<=cut and (d['lo']<=kick<d['hi'] if d['lo'] is not None else kick-d['cl']<timedelta(hours=24))]
    if not docs:return {},'No pre-cutoff bulletin valid at kickoff'
    docs.sort(key=lambda d:(d['cl'], d['cor']),reverse=True);d=docs[0]
    if len({x['sha'] for x in docs if (x['cl'],x['cor'])==(d['cl'],d['cor'])})>1:return {},'Conflicting forecasts at the latest issue'
    if not d['lo'] or re.search(r'\b(CNL|NIL)\b',d['body']):return {},'Latest issuance cancels or lacks a usable forecast'
    parts=re.split(r'\bFM(\d{2})(\d{2})(\d{2})\s+',d['body'])
    prevailing=parts[0];at=d['lo']
    for i in range(1,len(parts),4):
        fx=month_time(d['lo'],*parts[i:i+3])
        if fx<=kick and fx>=at:at=fx;prevailing=parts[i+3]
    if 'BECMG ' in prevailing:return {},'Ambiguous transitional forecast'
    prevailing=re.split(r'\b(?:TEMPO|PROB\d{2})\b',prevailing)[0].strip()
    w=re.search(r'\b(?:[0-9]{3}|VRB)(\d{2,3})(?:G(\d{2,3}))?KT\b',prevailing)
    if not w:return {},'No wind in prevailing forecast group'
    precip=any(re.fullmatch(r'[+-]?(?:VC)?(?:MI|PR|BC|DR|BL|SH|TS|FZ)?(?:DZ|RA|SN|SG|IC|PL|GR|GS|UP){1,3}',token) for token in prevailing.split())
    wind=int(w[1]);gust=max(0,int(w[2] or wind)-wind)
    return dict(bulletin=d['name'],bulletin_sha256=d['sha'],forecast_issue_utc=d['cl'].isoformat(),forecast_end_utc=d['hi'].isoformat(),group_valid_from_utc=at.isoformat(),wind_knots=wind,gust_increment_knots=gust,precipitation=int(precip)), ''
def main():
    rows=json.loads((P/'locations.json').read_bytes());by=defaultdict(list)
    for r in rows:
        if not r['status']:by[r['airport'],r['season']].append(r)
    keep={}
    for (st,y),rs in by.items():
        path=P/'raw'/f'taf-{st}-{y}.zip'
        if not path.exists():
            for r in rs:r['status']='No archived TAF station file'
            continue
        with ZipFile(path) as z:
            docs=[];raws={}
            for item in z.infolist():
                raw=z.read(item);d=parse(item.filename,raw,st)
                if d:docs.append(d);raws[d['sha']]=raw
            for r in rs:
                details,r['status']=observed(docs,dt(r['cutoff_utc']),dt(r['kickoff_utc']));r.update(details)
                if details:keep[details['bulletin_sha256']]=raws[details['bulletin_sha256']].decode('ascii','replace')
    (P/'out').mkdir(exist_ok=True);(P/'out/weather-bulletins.json.gz').write_bytes(gzip.compress(json.dumps(keep,sort_keys=True).encode(),mtime=0))
    (P/'out/weather-fixtures.json.gz').write_bytes(gzip.compress(json.dumps(rows,sort_keys=True).encode(),mtime=0))
    print(Counter((r['season'],r['status'] or 'qualified') for r in rows))
if __name__=='__main__':main()
