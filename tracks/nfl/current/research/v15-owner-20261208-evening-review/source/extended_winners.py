"""Issue dated model winners for listed fixtures beyond the primary publishing window."""
import argparse
import csv
import json
import sys
import zipfile
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

def run(owner,quotes,census,out):
    sys.path.insert(0,str(owner))
    from champion_picks import csv_bytes,clock
    from promoted_forward import unpack
    from current_team_winners import run as serve
    from season_paid_pairs import NAMES,opened_book
    from reviewed_projections import capture
    pt=ZoneInfo('America/Los_Angeles')
    now=datetime.now(timezone.utc)
    boundary=now.astimezone(pt).date()+timedelta(days=7)
    class Assets:
        def read(self,n):
            return z.read('data/'+n)
    with zipfile.ZipFile(owner) as z:
        selection,state,_=unpack(Assets())
    all_events=capture(quotes)
    official=list(csv.DictReader(census.open()))
    fx=[dict(game_id=r['game_id'],week=r['week'],away=r['away'],home=r['home'],start=r['scheduled_start_utc']) for r in official if r['season_type'] in ('REG','POST') and r['scheduled_start_utc'] and clock(r['scheduled_start_utc']).astimezone(pt).date()>boundary]
    catalog={(NAMES[e['away_team']],NAMES[e['home_team']],clock(e['commence_time'])):(e,r) for e,r in all_events.values()}
    rows=[];obs={};reasons={}
    for f in fx:
        k=(f['away'],f['home'],clock(f['start']))
        if k not in catalog:continue
        e,r=catalog[k]
        obs[f['game_id']]=dict(event=e,receipt=r)
        rows.append(dict(game_id=f['game_id'],market='winner',week_lock_utc=now.isoformat()))
        reasons[f['game_id']]=[opened_book(f,m,e,r)['reason'] or 'Pair available' for m in ('spread','total')]
    dest=out/'extended'
    if (dest/'further-out-winners.csv').exists():raise ValueError('This issuance already exists')
    calls,summary=serve(selection,state,fx,obs,[],rows,now.isoformat(),dest)
    for r in calls:
        r['spread_status'],r['total_status']=reasons[r['game_id']]
        if r.get('pick'):
            assert clock(r['quote_utc'])<=clock(r['quote_available_utc'])<=clock(r['issue_utc'])<clock(r['kickoff_utc'])
            assert clock(r['last_training_settlement_utc'])<clock(r['week_lock_utc'])
    (dest/'further-out-winners.csv').write_bytes(csv_bytes(calls))
    return summary

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for name in ('owner','quotes','census','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    print(run(**vars(parser.parse_args())))

