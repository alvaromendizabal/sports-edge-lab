"""Bind pregame venue schedules and individual NWS forecasts to owner quote clocks."""
import argparse, csv, gzip, hashlib, io, json, re, zipfile
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo
from sources_collect import SOURCE, sha
UTC=timezone.utc
def clock(s):return datetime.fromisoformat(s.replace('Z','+00:00')).astimezone(UTC)
def iso(t):return t.isoformat().replace('+00:00','Z')
def dump(path,rows):
 s=io.StringIO();w=csv.DictWriter(s,rows[0]);w.writeheader();w.writerows(rows)
 path.write_bytes(gzip.compress(s.getvalue().encode(),mtime=0))
def schedule_time(r):
 if not r['gametime']:return None
 return datetime.fromisoformat(r['gameday']+'T'+r['gametime']).replace(tzinfo=ZoneInfo('America/New_York')).astimezone(UTC)
def day_time(anchor,dd,hh,minute=0):
 month=anchor.replace(day=1,hour=0,minute=0,second=0,microsecond=0)
 starts=(month-timedelta(days=1),month,month+timedelta(days=32))
 ans=[]
 for d in starts:
  try: ans.append(d.replace(day=int(dd),hour=0,minute=0)+timedelta(hours=int(hh),minutes=int(minute)))
  except ValueError:pass
 return min(ans,key=lambda d:abs(d-anchor))
def products(archive,station):
 result=[]
 with zipfile.ZipFile(archive) as z:
  for entry in z.infolist():
   match=re.search(r'_(\d{12})(?:[^/]*)\.txt$',entry.filename)
   if not match:continue
   archive_time=datetime.strptime(match[1],'%Y%m%d%H%M').replace(tzinfo=UTC)
   raw=z.read(entry);body=' '.join(raw.decode('ascii','replace').split())
   h=re.search(r'\bK'+re.escape(station)+r'\s+(\d\d)(\d\d)(\d\d)Z\s+(\d\d)(\d\d)/(\d\d)(\d\d)\b(.*)',body)
   if not h:continue
   issue=max(archive_time,day_time(archive_time,*h.groups()[:3]))
   begin=day_time(issue,*h.groups()[3:5]);end=day_time(begin+timedelta(hours=24),*h.groups()[5:7])
   result.append((issue,begin,end,entry.filename,sha(raw),h[8]))
 return sorted(result,reverse=True)
def features(bulletins,kick,freeze):
 for issue,begin,end,name,digest,body in bulletins:
  if issue>freeze or not begin<=kick<end:continue
  if re.search(r'\b(CNL|NIL|AMD NOT SKED|BECMG)\b',body):return {},'complex or cancelled forecast'
  blocks=re.split(r'\b(FM\d{6})\b',body)
  chosen=blocks[0];effective=begin
  for tag,segment in zip(blocks[1::2],blocks[2::2]):
   start=day_time(issue,tag[2:4],tag[4:6],tag[6:8])
   if effective<=start<=kick:chosen=segment;effective=start
  prevailing=re.split(r'\b(?:TEMPO|PROB\d\d|INTER|RMK)\b',chosen)[0]
  wind=re.search(r'\b(?:\d{3}|VRB)(\d{2,3})(?:G(\d{2,3}))?KT\b',prevailing)
  if not wind:return {},'prevailing wind unparsed'
  sk=int(wind[1]);gust=int(wind[2] or sk)
  rain=bool(re.search(r'(?:^|\s)[+-]?(?:VC)?(?:MI|PR|BC|DR|BL|SH|TS|FZ)?(?:(?:DZ|RA|SN|SG|IC|PL|GR|GS|UP))+(?=\s|=|$)',prevailing))
  return dict(product=name,product_sha256=digest,taf_issue_utc=iso(issue),coverage_start_utc=iso(begin),coverage_end_utc=iso(end),prevailing_start_utc=iso(effective),wind_kt=sk,gust_excess_kt=max(0,gust-sk),precipitation=int(rain)),'issued forecast'
 return {},'no valid issued forecast'
def build(public,assets):
 assets.mkdir(parents=True,exist_ok=True)
 idx=json.loads((SOURCE/'index.json').read_bytes());archive_meta={(r['season'],r['station']):r for r in idx['archives']};cache={}
 schedules={}
 for yr,file in [(2025,'2025-games.csv'),(2026,'test3')]:
  with (SOURCE/file).open() as f:schedules[yr]={r['game_id']:r for r in csv.DictReader(f) if r['season']==str(yr) and r['game_type']=='REG'}
 with (SOURCE/'test3').open() as f:
  settled={r['game_id']:r for r in csv.DictReader(f) if r['season']=='2025' and r['game_type']=='REG' and r['away_score'] and r['home_score']}
 ledger=list(csv.DictReader((public/'asof-t15-ledger.csv').open()))
 rows=[];scores=[]
 keys=set()
 for gid,r in settled.items():
  kick=schedule_time(r)
  if kick:keys.add((2025,gid,kick,kick-timedelta(minutes=15)))
  scores.append(dict(game_id=gid,home_score=r['home_score'],away_score=r['away_score']))
 for r in ledger:
  if r['season']=='2026' and r['official_kickoff_utc']:
   kick=clock(r['official_kickoff_utc']);q=clock(r['provider_snapshot_utc'] or r['cutoff_utc'])
   if q<=kick-timedelta(minutes=15):keys.add((2026,r['game_id'],kick,q))
 for yr,gid,kick,decision in sorted(keys):
  src=schedules[yr].get(gid,{});sid=src.get('stadium_id','');venue=src.get('stadium','');station=idx['venues'].get(sid,{})
  why='';f={}
  if not src or src['roof']!='outdoors' or src['location']=='Neutral':why='pregame venue outside supported US outdoor set'
  elif yr==2025 and settled[gid]['location']=='Neutral':why='neutral venue'
  elif sid not in idx['venues'] or 'Tottenham' in venue or (sid=='BUF00' and yr==2026):why='no verified current stadium coordinates'
  elif schedule_time(src)!=kick:why='pregame schedule clock differs from official kickoff'
  elif station['distance_km']>50:why='airport outside radius'
  else:
   k=yr,station['station'];report=archive_meta[k]
   if 'sha256' not in report:why='source archive unavailable'
   else:
    if k not in cache:
     p=SOURCE/f'{yr}-{k[1]}.zip';assert sha(p.read_bytes())==report['sha256'];cache[k]=products(p,k[1])
    f,why=features(cache[k],kick,decision)
  info=dict(season=yr,game_id=gid,kickoff_utc=iso(kick),decision_utc=iso(decision),stadium_id=sid,stadium=venue,station=station.get('station',''),distance_km=station.get('distance_km',''),source_result=why)
  for field in ['product','product_sha256','taf_issue_utc','coverage_start_utc','coverage_end_utc','prevailing_start_utc','wind_kt','gust_excess_kt','precipitation']:info[field]=f.get(field,'')
  rows.append(info)
 dump(assets/'airport-taf.csv.gz',rows);dump(assets/'airport-scores-2025.csv.gz',scores)
 (assets/'source-index.json').write_text(json.dumps(idx,indent=2)+'\n')
 names=['airport-taf.csv.gz','airport-scores-2025.csv.gz','source-index.json']
 (assets/'manifest.json').write_text(json.dumps({s:sha((assets/s).read_bytes()) for s in names},indent=2)+'\n')
 print('Forecasts',len(rows),'valid',sum(bool(r['product']) for r in rows),'2025 scores',len(scores))
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('public',type=Path);parser.add_argument('assets',type=Path);args=parser.parse_args();build(args.public,args.assets)
