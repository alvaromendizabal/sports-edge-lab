"""Collect NFL game identity and related event links from the exchange's sports schedule."""
import argparse
from pathlib import Path
import json,hashlib
from urllib.parse import urlencode
from fetch_listing_metadata import fetch_page,BASE,now
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',type=Path,required=True);a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
 params={'limit':500,'competition':'NFL','type':'football_game','category':'Sports','minimum_start_date':'2026-03-01T00:00:00Z'}
 seen=set();docs={};proof=[]
 while True:
  page,digest,clock=fetch_page(BASE+'/milestones?'+urlencode(params))
  for row in page['milestones']:
   proj={k:row.get(k) for k in ('id','title','start_date','category','type','primary_event_tickers','related_event_tickers','last_updated_ts')}
   details=row.get('details',{});proj['details']={k:details.get(k) for k in ('league','season','main_game_event_ticker','status','away_team_id','home_team_id')}
   docs[row['id']]=proj
  c=page.get('cursor','');proof.append(dict(response_sha256=digest,server_date=clock,rows=len(page['milestones']),has_next=bool(c)))
  if not c:break
  if c in seen:raise ValueError('Repeated milestone page')
  seen.add(c);params['cursor']=c
 (a.output/'milestones.json').write_text(json.dumps(list(docs.values()),separators=(',',':'))+'\n')
 (a.output/'milestone-receipt.json').write_text(json.dumps(dict(captured_utc=now(),filter='Sports/NFL/football_game; minimum start 2026-03-01 UTC',items=len(docs),pages=proof,cursor_exhausted=True),indent=2)+'\n')
 print(len(docs),'milestones',len(proof),'pages')
if __name__=='__main__':main()
