"""Issue the promoted residual winner on two independently purchasable Kalshi team YES offers."""
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

from champion_picks import clock, csv_bytes, digest, encode
from reviewed_projections import winner_state, winner_prob
from season_paid_pairs import NAMES, opened_book
from t15_support import atomic


def current_offers(fixture, observation, issued_at):
    event = observation.get('event') or {}
    event = event.get('data', event)
    receipt = observation.get('receipt') or {}
    received = receipt.get('received_utc')
    if not event or not received or clock(received) > clock(issued_at):
        return None
    if (event.get('sport_key') != 'americanfootball_nfl' or
            [NAMES.get(event.get(k)) for k in ('away_team','home_team')] != [fixture['away'], fixture['home']] or
            clock(event['commence_time']) != clock(fixture['start'])):
        raise ValueError('Paid two-team winner event does not match the official fixture')
    proof = next((receipt.get(k) for k in ('body_sha256','raw_sha256','source_body_sha256','sha256') if receipt.get(k)), '')
    if len(proof) != 64:
        return None
    blocks = [market for book in event.get('bookmakers',[]) if book.get('key')=='kalshi'
              for market in book.get('markets',[]) if market.get('key')=='h2h']
    if len(blocks) != 1:
        return None
    parsed = opened_book(fixture,'winner',event,receipt)
    if parsed['rejected']:
        return None
    legs=defaultdict(list)
    for (ticker,side),(team,gross,stamp) in parsed['single'].items():
        if side=='yes' and gross>1:
            legs[team].append((ticker,gross,stamp))
    if any(len(legs[team])!=1 for team in (fixture['away'],fixture['home'])):
        return None
    away,home=(legs[team][0] for team in (fixture['away'],fixture['home']))
    if away[0]==home[0] or clock(away[2])!=clock(home[2]) or clock(away[2])>clock(received):
        return None
    return away,home,received,proof


def run(settings, source, fixtures, observations, prior_rows, champions, issued_at, output):
    """Accept the same fixture, observation, source and issue types as champion_picks.run_ranked."""
    selected=settings['models']['winner']
    if selected['recipe']!='team_residual':
        raise ValueError('No two-team inference is registered for this promoted winner recipe')
    if clock(issued_at)<clock(settings['selection_utc']):
        raise ValueError('Winner forecast precedes policy selection')
    games={r['game_id']:r for r in fixtures}
    latest={}
    for r in prior_rows:
        if r.get('issue_utc') and (r['game_id'] not in latest or clock(r['issue_utc'])>clock(latest[r['game_id']]['issue_utc'])):
            latest[r['game_id']]=r
    hist=source['settled']
    orientations={(r['game_id'],'winner',r['ticker']):(r['yes_team'],r['no_team']) for r in hist if r.get('yes_team')}
    states={}
    out=[]
    for ref in champions:
        if ref['market']!='winner':
            continue
        gid=ref['game_id'];f=games[gid];freeze=ref['week_lock_utc']
        if clock(issued_at)>=clock(f['start']) or clock(freeze)>clock(issued_at):
            raise ValueError('Invalid issue, kickoff or weekly lock')
        row=dict(game_id=gid,week=f['week'],away=f['away'],home=f['home'],kickoff_utc=f['start'],
                 market='winner',contract_design='Two independently purchasable team YES offers',
                 model_id=selected['id'],model_name=selected['name'],selection_utc=settings['selection_utc'],
                 week_lock_utc=freeze,last_training_settlement_utc='',team_a_ticker='',team_b_ticker='',
                 away_yes_gross='',home_yes_gross='',normalized_away_market_probability='',
                 away_model_probability='',pick='',picked_side='',purchased_ticker='',pick_gross='',
                 control='',control_purchased_ticker='',quote_utc='',quote_available_utc='',issue_utc='',
                 quote_sha256='',input_identity='',last_checked_utc=issued_at,status='No current two-team YES book',
                 native_pick=ref.get('pick',''),native_ticker=ref.get('ticker',''),
                 native_quote_utc=ref.get('quote_utc',''),native_issue_utc=ref.get('issue_utc',''))
        prior=latest.get(gid,{})
        offers=current_offers(f,observations.get(gid,{}),issued_at)
        if offers:
            a,b,available,proof=offers
            market=(1/a[1])/(1/a[1]+1/b[1])
            key=(int(f['week']),freeze)
            if key not in states:
                state,training=winner_state(hist,orientations,key[0],clock(freeze))
                states[key]=(state,max((r['settlement_utc'] for r in training),key=clock,default=''))
            state,last=states[key]
            p=winner_prob(state,f['away'],f['home'],market)
            smaller=a[1]<b[1]
            choose=(p>.5) if abs(p-.5)>1e-12 else smaller
            ident=digest(encode([selected['id'],settings['selection_utc'],gid,freeze,a[0],b[0],str(a[1]),str(b[1]),a[2],round(p,12),choose]))
            retained=prior.get('input_identity')==ident and bool(prior.get('issue_utc'))
            if retained and clock(prior['issue_utc'])>clock(issued_at):raise ValueError('Later issue in prior history')
            row.update(last_training_settlement_utc=last,team_a_ticker=a[0],team_b_ticker=b[0],away_yes_gross=str(a[1]),home_yes_gross=str(b[1]),
                       normalized_away_market_probability=round(float(market),12),away_model_probability=round(p,12),pick=f['away'] if choose else f['home'],
                       picked_side='YES',purchased_ticker=a[0] if choose else b[0],pick_gross=str(a[1] if choose else b[1]),
                       control=f['away'] if smaller else f['home'],control_purchased_ticker=a[0] if smaller else b[0],
                       quote_utc=a[2],quote_available_utc=prior['quote_available_utc'] if retained else available,
                       issue_utc=prior['issue_utc'] if retained else issued_at,quote_sha256=prior['quote_sha256'] if retained else proof,
                       input_identity=ident,status='Retained identical current two-team YES issue' if retained else 'Issued on current team YES offers')
        elif prior.get('pick') and clock(prior['issue_utc'])<=clock(issued_at):
            native={k:v for k,v in row.items() if k.startswith('native_')}
            row.update({k:v for k,v in prior.items() if k in row})
            row.update(native,last_checked_utc=issued_at,status='Earlier two-team YES issue retained; no current simultaneous offers')
        out.append(row)
    output=Path(output);output.mkdir(parents=True,exist_ok=True)
    body=csv_bytes(out) if out else b'game_id,market,pick,issue_utc,status\n'
    atomic(output/'current-team-winner-picks.csv',body)
    info=dict(as_of_utc=issued_at,fixtures=len(out),current=sum('current' in r['status'] and r['status'].startswith(('Issued','Retained identical')) for r in out),issued=sum(bool(r['pick']) for r in out),sha256=digest(body))
    atomic(output/'current-team-winner-receipt.json',encode(info))
    return out,info
