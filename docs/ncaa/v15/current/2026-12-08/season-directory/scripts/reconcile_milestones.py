"""Resolve unmatched listing identities against milestone teams and the official tip."""
import argparse
import csv
import datetime as dt
import json
import gzip
import hashlib
import pathlib
import urllib.parse
import urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from zoneinfo import ZoneInfo

from build_directory import key

def read_csv(path):
    open_file = gzip.open if path.suffix == '.gz' else open
    with open_file(path,'rt',newline='') as source:
        return list(csv.DictReader(source))

def run(args):
    aliases = defaultdict(set)
    normalized = json.loads((args.evidence/'normalized-name-aliases.json').read_bytes())
    def norm(name):
        simplified = key(name)
        return normalized.get(simplified,simplified)
    for row in read_csv(args.evidence/'team-aliases.csv.gz'):
        aliases[row['league'],row['official']].add(norm(row['alias']))
    fixtures = read_csv(args.fixtures)
    by_time = defaultdict(list)
    for f in fixtures:
        for side in ('away','home'):
            aliases[f['league'],f[side]].add(norm(f[side]))
        if f['scheduled_start']:
            by_time[f['league'],dt.datetime.fromisoformat(f['scheduled_start'].replace('Z','+00:00'))].append(f)
    # A single prior market must be bound to one official fixture to supply an alias.
    fixture_by_id = {r['game_id']:r for r in fixtures}
    prior = defaultdict(set)
    inference = defaultdict(set)
    for r in read_csv(args.evidence/'prior-bindings.csv.gz'):
        if r['game_id'] in fixture_by_id:
            prior[r['event_ticker']].add(r['game_id'])
    from build_directory import sides
    for e in read_csv(args.events):
        linked = prior[e['event_ticker']]
        pair = sides(e['title'])
        if len(linked)!=1 or len(pair)!=2:continue
        r=fixture_by_id[next(iter(linked))]
        for token, other in ((pair[0],pair[1]),(pair[1],pair[0])):
            for own,opp in (('away','home'),('home','away')):
                if norm(token) in aliases[r['league'],r[own]] and norm(token) not in aliases[r['league'],r[opp]]:
                    inference[r['league'],norm(other)].add(r[opp])
    for (league, alias), teams in inference.items():
        if len(teams)==1:aliases[league,next(iter(teams))].add(alias)
    args.cache.mkdir(parents=True,exist_ok=True)
    def obtain(r):
        ticker = r['event_ticker']
        url = 'https://api.elections.kalshi.com/trade-api/v2/milestones?'+urllib.parse.urlencode({'related_event_ticker':ticker,'limit':25})
        cache = args.cache/(ticker+'.json')
        if cache.exists():
            receipt=json.loads(cache.read_bytes())
        else:
            request=urllib.request.Request(url,headers={'User-Agent':'Sports Edge Lab NCAA fixture identity verification'})
            with urllib.request.urlopen(request,timeout=20) as reply:body=reply.read()
            payload=json.loads(body)
            receipt={'url':url,'observed_utc':dt.datetime.now(dt.timezone.utc).isoformat(),'body_sha256':hashlib.sha256(body).hexdigest(),'milestones':payload['milestones'],'cursor':payload.get('cursor')}
            cache.write_text(json.dumps(receipt,sort_keys=True))
        assert receipt['url']==url and not receipt['cursor']
        league=r['league']
        found=[]
        for m in receipt['milestones']:
            if ticker not in m.get('related_event_tickers',[])+m.get('primary_event_tickers',[]):continue
            if m['details'].get('league')!={'ncaam':'NCAAMB','ncaaw':'NCAAWB'}[league]:continue
            tokens=m['title'].rsplit(' at ',1)
            if len(tokens)!=2:continue
            a,h=map(norm,tokens)
            start=dt.datetime.fromisoformat(m['start_date'].replace('Z','+00:00'))
            for f in by_time[league,start]:
                fa,fh=aliases[league,f['away']],aliases[league,f['home']]
                if a!=h and ((a in fa and h in fh) or (a in fh and h in fa)):
                    found.append((f,m))
        ids={f['game_id'] for f,m in found}
        f=found[0][0] if len(ids)==1 else {}
        ms=[m for _,m in found] or receipt['milestones']
        m=ms[0] if len(ms)==1 else {}
        note='unique official game with identical tip, both team identities, and same division' if f else ('native milestone unavailable' if not ms else 'official game with matching pair and exact start unavailable')
        return dict(league=league,event_ticker=ticker,market=r['market'],event_title=r['title'],milestone_id=m.get('id',''),milestone_title=m.get('title',''),milestone_start_utc=m.get('start_date',''),native_game_status=m.get('details',{}).get('status',''),official_game_id=f.get('game_id',''),official_away=f.get('away',''),official_home=f.get('home',''),official_tip_utc=f.get('scheduled_start',''),basis=note,source_url=url,observed_utc=receipt['observed_utc'],source_sha256=receipt['body_sha256'])
    with ThreadPoolExecutor(4) as pool:
        results=list(pool.map(obtain,read_csv(args.unmatched)))
    with args.out.open('w',newline='') as fp:
        writer=csv.DictWriter(fp,fieldnames=list(results[0]));writer.writeheader();writer.writerows(results)
    print(len(results),'checked,',sum(bool(r['official_game_id']) for r in results),'verified listing identities')
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for arg in ('fixtures','events','evidence','unmatched','cache','out'):
        parser.add_argument('--'+arg,type=pathlib.Path,required=True)
    run(parser.parse_args())
