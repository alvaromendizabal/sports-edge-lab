"""Recover per-fixture provider team labels from both signed native winner-side instruments."""
import argparse, collections, csv, datetime as dt, hashlib, json, zipfile
from pathlib import Path
from zoneinfo import ZoneInfo

def moment(text):
    return dt.datetime.fromisoformat(text.replace('Z', '+00:00')).astimezone(dt.timezone.utc)

def bind(args):
    league = args.league
    fixtures = json.loads(Path(args.fixtures).read_bytes())
    fixture_by_game = {f['game_id']: f for f in fixtures}
    with zipfile.ZipFile(args.pyz) as z:
        winners = json.loads(z.read('seeds/' + league + '/validation_assets.json'))['winners']
    with zipfile.ZipFile(args.owner) as z:
        winners.update(json.loads(z.read('state/asset_updates.json')).get('winners', {}))
    scopes = collections.defaultdict(list)
    for game, row in winners.items():
        if row.get('event_ticker') and row.get('home_ticker') and row.get('away_ticker') and row.get('source_sha256'):
            scopes[row['event_ticker']].append((game,row))
    evidence = {}
    sources = Path(args.odds)
    for path in sorted(sources.glob('*.json')):
        r = json.loads(path.read_bytes())
        params = r.get('params', {})
        if params.get('bookmakers') != 'kalshi' or not r.get('route','').startswith('historical/') or r.get('http_status') != 200:
            continue
        raw = (sources / 'bodies' / (r['sha256'] + '.json')).read_bytes()
        if hashlib.sha256(raw).hexdigest() != r['sha256']:
            raise ValueError('response hash mismatch ' + path.name)
        body = json.loads(raw)
        if not isinstance(body,dict) or not body.get('timestamp'): continue
        events = body.get('data', [])
        if isinstance(events,dict): events = [events]
        for event in events:
            if event.get('sport_key') != {'ncaaw':'basketball_wncaab','ncaam':'basketball_ncaab'}[league]: continue
            for book in event.get('bookmakers', []):
                if book.get('key') != 'kalshi': continue
                for market in book.get('markets',[]):
                    if market.get('key') != 'h2h': continue
                    native = scopes.get(market.get('sid'), [])
                    if len(native) != 1: continue
                    game, witness = native[0]
                    f = fixture_by_game.get(game)
                    if not f or not f.get('scheduled_start') or not f.get('schedule_published_at'): continue
                    tip = moment(f['scheduled_start'])
                    cut = tip - dt.timedelta(minutes=15)
                    if moment(params['date']) != cut or moment(body['timestamp']) > cut or moment(f['schedule_published_at']) > cut: continue
                    booked = market.get('last_update') or book.get('last_update')
                    if not booked or moment(booked) > moment(body['timestamp']): continue
                    if moment(event['commence_time']).astimezone(ZoneInfo('America/New_York')).date() != tip.astimezone(ZoneInfo('America/New_York')).date(): continue
                    legs = [(y.get('name'), y.get('sid')) for y in market.get('outcomes', [])]
                    if len(legs) != 2 or set(legs) != {(event['home_team'], witness['home_ticker']), (event['away_team'], witness['away_ticker'])}: continue
                    for side in ('away','home'):
                        label = event[side+'_team']
                        if label in f.get(side+'_aliases', []) or label==f[side]: continue
                        key = game,side,label
                        v = dict(game_id=game, side=side, team_id=f.get(side+'_native_id'), official_team=f[side], provider_label=label, provider_event=event['id'], native_event=witness['event_ticker'], named_team_ticker=witness[side+'_ticker'], opposing_team_ticker=witness[('home' if side=='away' else 'away')+'_ticker'], cutoff_utc=cut.isoformat(), provider_quote=booked, provider_snapshot=body['timestamp'], provider_sha256=r['sha256'], native_identity_sha256=witness['source_sha256'])
                        if key not in evidence or v['provider_snapshot'] > evidence[key]['provider_snapshot']: evidence[key]=v
    for (game,side,label),v in evidence.items():
        f=fixture_by_game[game];f[side+'_aliases']=sorted(set(f.get(side+'_aliases',[]))|{label})
    Path(args.out).write_text(json.dumps(fixtures,separators=(',',':'))+'\n')
    records = [v for _,v in sorted(evidence.items())]
    cols = ['game_id','side','team_id','official_team','provider_label','provider_event','native_event','named_team_ticker','opposing_team_ticker','cutoff_utc','provider_quote','provider_snapshot','provider_sha256','native_identity_sha256']
    with Path(args.receipt).open('w',newline='') as st:
        w=csv.DictWriter(st,fieldnames=cols);w.writeheader();w.writerows(records)
    print(league, 'additional fixture-specific labels', len(evidence), 'fixtures',len({k[0] for k in evidence}),'distinct labels',sorted({k[2] for k in evidence}),flush=True)

if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    for key in ('league','fixtures','owner','pyz','odds','out','receipt'): parser.add_argument('--'+key, required=True)
    bind(parser.parse_args())
