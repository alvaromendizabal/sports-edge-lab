"""Issue the current NFL leaders against receipt-verified paid Kalshi offers."""
import argparse
import csv
import hashlib
import json
import sys
import zipfile
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

def read_rows(path):
    with path.open(newline='') as stream:
        return list(csv.DictReader(stream))

def issue(args):
    sys.path.insert(0, str(args.owner))
    from champion_picks import run_ranked, table, csv_bytes, clock
    from current_team_winners import run as run_winners
    from promoted_forward import earlier_index, as_pair, unpack
    from reviewed_projections import capture
    from season_paid_pairs import NAMES

    class Assets:
        def read(self, name):
            return archive.read('data/' + name)

    with zipfile.ZipFile(args.owner) as archive:
        spec, state, earlier = unpack(Assets())
    observations = {}
    fixtures = []
    ids = {}
    for f in read_rows(args.previous/'season-fixture-census.csv'):
        if f['season_type'] in ('REG','POST') and f['scheduled_start_utc']:
            fixtures.append(dict(game_id=f['game_id'],week=f['week'],start=f['scheduled_start_utc'],away=f['away'],home=f['home']))
            ids[f['away'],f['home'],clock(f['scheduled_start_utc'])]=f['game_id']
    capture_rows = capture(args.quotes)
    for event, receipt in capture_rows.values():
        gid = ids.get((NAMES.get(event['away_team']),NAMES.get(event['home_team']),clock(event['commence_time'])))
        if gid:
            observations[gid] = dict(event=event,receipt=receipt)
    now=datetime.now(timezone.utc).isoformat()
    previous=read_rows(args.previous/'champion-picks.csv')
    previous_teams=read_rows(args.previous/'current-team-winner-picks.csv')
    earlier.extend(as_pair(r) for r in previous if r.get('pick'))
    args.output.mkdir(parents=True,exist_ok=True)
    if (args.output/'latest-available-picks.csv').exists():
        raise ValueError('This issue directory already contains a signed board')
    rank=run_ranked(spec,fixtures,observations,earlier_index(earlier),previous,state,now,args.output)
    canon=read_rows(args.output/'champion-picks.csv')
    team,_=run_winners(spec,state,fixtures,observations,previous_teams,canon,now,args.output)
    teams={r['game_id']:r for r in team}
    previous_board={(r['game_id'],r['market']):r for r in read_rows(args.previous/'latest-available-picks.csv')}
    rows=[]
    for r in canon:
        k=r['game_id'],r['market']
        t=teams.get(k[0],{}) if k[1]=='winner' else {}
        if t.get('pick') and (not r.get('pick') or clock(t['quote_utc'])>=clock(r['quote_utc'])):
            picked=t['pick']==t['away']
            p=float(t['away_model_probability'])
            values=[t['contract_design'],t['pick'],t['purchased_ticker'],'YES',t['pick_gross'],p if picked else 1-p,t['control'],t['control_purchased_ticker'],'YES',t['team_a_ticker'],'YES',t['away'],t['away_yes_gross'],t['team_b_ticker'],'YES',t['home'],t['home_yes_gross'],t['quote_utc'],t['quote_available_utc'],t['issue_utc'],t['quote_sha256'],now,t['status']]
        elif r.get('pick'):
            control_side='YES' if Fraction(r['yes_gross'])<Fraction(r['no_gross']) else 'NO'
            values=['Single native YES/NO ticker',r['pick'],r['ticker'],r['side'],r['pick_gross'],r['side_probability'],r['fixed_control'],r['ticker'],control_side,r['ticker'],'YES',r['yes_label'],r['yes_gross'],r['ticker'],'NO',r['no_label'],r['no_gross'],r['quote_utc'],r['quote_available_utc'],r['issue_utc'],r['quote_sha256'],now,r['status']]
        else:
            values=['']*21+[now,r['status']]
        row={s:r[s] for s in ('game_id','market','away','home','kickoff_utc','model_id','model_name')}
        tail='purchase_design pick purchased_ticker purchased_side gross model_decision_score fixed_control control_purchased_ticker control_purchased_side first_ticker first_side first_label first_gross second_ticker second_side second_label second_gross quote_utc receipt_utc issue_utc source_sha256 latest_check_utc source_status'.split()
        row.update(zip(tail,values,strict=True))
        old=previous_board.get(k,{})
        if row['pick']:
            if not clock(row['quote_utc'])<=clock(row['receipt_utc'])<=clock(row['issue_utc'])<clock(row['kickoff_utc']):
                raise ValueError(f'Invalid issue chronology: {k}')
            if clock(r['week_lock_utc'])>clock(row['issue_utc']):
                raise ValueError(f'Week freeze after issue: {k}')
            if old.get('quote_utc') and clock(row['quote_utc'])<clock(old['quote_utc']):
                raise ValueError(f'A newer issued quote already exists: {k}')
        rows.append(row)
    assert len(rows)==len({(r['game_id'],r['market']) for r in rows})==rank['fixtures']*3
    raw=csv_bytes(rows)
    (args.output/'latest-available-picks.csv').write_bytes(raw)
    result=dict(issued_utc=now,window_fixtures=rank['fixtures'],model_picks=sum(bool(r['pick']) for r in rows),captured_provider_events=len(capture_rows),mapped_events=len(observations),changes=sum(previous_board.get((r['game_id'],r['market']),{}).get('pick')!=r['pick'] for r in rows),newer_quotes=sum(not previous_board.get((r['game_id'],r['market']),{}).get('quote_utc') or clock(r['quote_utc'])>clock(previous_board[(r['game_id'],r['market'])]['quote_utc']) for r in rows if r['pick']),source_capture_sha256=hashlib.sha256(args.quotes.read_bytes()).hexdigest(),picks_sha256=hashlib.sha256(raw).hexdigest())
    (args.output/'issue-verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for name in ['owner','quotes','previous','output']:
        parser.add_argument('--'+name,type=Path,required=True)
    issue(parser.parse_args())

