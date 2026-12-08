"""Build the private, hash-bound inputs from existing NFL owner projections and dated official Game Center finals."""
import argparse
import csv
import gzip
import hashlib
import io
import json
import re
import zipfile
from collections import defaultdict
from datetime import datetime
from fractions import Fraction as Q
from pathlib import Path
from zoneinfo import ZoneInfo

def sha(b):return hashlib.sha256(b).hexdigest()
def rows(data):return list(csv.DictReader(io.StringIO(data.decode())))
def dt(text):return datetime.fromisoformat(text.replace('Z','+00:00'))
def canonical(obj):return json.dumps(obj,sort_keys=True,separators=(',',':')).encode()

TEAM_NAMES=dict(ARI='Arizona Cardinals',ATL='Atlanta Falcons',BAL='Baltimore Ravens',BUF='Buffalo Bills',CAR='Carolina Panthers',CHI='Chicago Bears',CIN='Cincinnati Bengals',CLE='Cleveland Browns',DAL='Dallas Cowboys',DEN='Denver Broncos',DET='Detroit Lions',GB='Green Bay Packers',HOU='Houston Texans',IND='Indianapolis Colts',JAX='Jacksonville Jaguars',KC='Kansas City Chiefs',LA='Los Angeles Rams',LAC='Los Angeles Chargers',LV='Las Vegas Raiders',MIA='Miami Dolphins',MIN='Minnesota Vikings',NE='New England Patriots',NO='New Orleans Saints',NYG='New York Giants',NYJ='New York Jets',PHI='Philadelphia Eagles',PIT='Pittsburgh Steelers',SEA='Seattle Seahawks',SF='San Francisco 49ers',TB='Tampa Bay Buccaneers',TEN='Tennessee Titans',WAS='Washington Commanders')
def prepare(bundle, inputs, targets, gamebooks, official, out):
    with zipfile.ZipFile(bundle) as f:owner=f.read('NFL_V15_T15_THREE_MARKET_d1b2d62f902f.pyz')
    assert sha(owner)=='d1b2d62f902f3160792f1b634c63067511ef3695ba2fcb0e244e9f01296e024f'
    ledger=rows(gzip.decompress((inputs/'ledger.csv.gz').read_bytes()))
    target_rows=rows(gzip.decompress(targets.read_bytes()))
    terms={(r['game_id'],r['market'],r['ticker']):r for r in target_rows if r['ticker'] and r['yes_label'] and r['no_label']}
    forward={(r['game_id'],r['market'],r['target_ticker']):r for r in rows((inputs/'settled-forward.csv').read_bytes()) if r['policy']=='saved score distribution' and r['primary_observation_match']=='True'}
    editions=json.loads(gzip.decompress(gamebooks.read_bytes()))['editions']
    projected=json.loads(official.read_text())
    fs={}
    for r in projected:
        g=r['game_id'];a,h=g.split('_')[-2:]
        assert r['away_id_match'] and r['home_id_match'] and r['source_game_id']==r['summary_game_id']
        assert (r['away_team'],r['home_team'])==(TEAM_NAMES[a],TEAM_NAMES[h])
        assert any(e['commit']==r['commit'] and e['source_game_blobs'].get(g)==r['sha'] and dt(r['published_utc'])==dt(e['published_utc']) for e in editions.values())
        assert g not in fs
        fs[g]=r
    z=zipfile.ZipFile(io.BytesIO(owner))
    priors=json.loads(gzip.decompress(z.read('data/prior-nfl-scores.json.gz')))
    playoff=[r for r in priors['games'] if int(r['game'].split('_')[1])>(17 if r['season']==2020 else 18)]
    menus=json.loads(z.read('data/markets.json'))
    catalog={(m['fixture']['game_id'],m['market']):m for m in menus}
    native=defaultdict(dict)
    for source_key,pack in json.loads(gzip.decompress(z.read('data/odds-terms.json.gz'))).items():
        if ':' not in source_key:continue
        event,h=source_key.rsplit(':',1)
        for m in pack['markets']:
            if m.get('result') in ('yes','no') and m.get('status') in ('settled','finalized'):
                native[m['ticker']][h]=m
    for b in json.loads(gzip.decompress(z.read('data/settled-contract-projection.json.gz')))['batches']:
        assert b['receipt']['http_status']==200
        for m in b['markets']:
            if m.get('result') in ('yes','no'):native[m['ticker']][b['receipt']['response_sha256']]=m
    for n in z.namelist():
        if re.fullmatch(r'data/latest-final-sources/[0-9a-f]{64}\.json',n):
            raw=z.read(n);h=sha(raw);assert n.endswith(h+'.json')
            m=json.loads(raw)['market'];native[m['ticker']][h]=m
    panel=[]
    for r in ledger:
        g,m,t=r['game_id'],r['market'],r['ticker']
        if r['season']!='2026' or m not in ('spread','total'):continue
        a,h=g.split('_')[-2:]
        term=terms.get((g,m,t),r)
        yes,no=term['yes_label'].split(),term['no_label'].split()
        assert len(yes)==len(no)==2
        if m=='spread':
            team=yes[0];line=-Q(yes[1]);assert {team,no[0]}=={a,h} and Q(no[1])==line
        else:
            team='Over';line=Q(yes[1]);assert (yes[0],no[0])==('Over','Under') and Q(no[1])==line
        assert line.denominator==2
        y=1/Q(r['yes_gross']);n=1/Q(r['no_gross'])
        assert ('YES' if y>n else 'NO')==r['control_side']
        mp=y/(y+n)
        menu=catalog.get((g,m))
        bracket=None
        if menu:
            assert menu['expected']['incumbent']['ticker']==t and dt(menu['fixture']['scheduled_start_utc'])==dt(r['official_kickoff_utc'])
            assert Q(menu['pairs'][t]['yes'])==y and Q(menu['pairs'][t]['no'])==n
            oriented=defaultdict(list)
            for tick,q in menu['pairs'].items():
                co=menu['terms'][tick];yp,np=Q(q['yes']),Q(q['no']);assert 0<min(yp,np) and max(yp,np)<1 and yp+np>=1
                pos=yp/(yp+np)
                if m=='total':strike=int(Q(co['total_threshold'])//1)+1
                else:
                    k=int(Q(co['yes_margin_threshold'])//1)+1;assert {co['yes_team'],co['no_team']}=={h,a}
                    assert Q(co['yes_handicap'])==-Q(co['no_handicap'])
                    strike=k if co['yes_team']==h else 1-k
                    if co['yes_team']!=h:pos=1-pos
                oriented[strike].append(pos)
            k=int(line//1)+1;x=k if m=='total' or team==h else 1-k
            left=max((s for s in oriented if s<x),default=None);right=min((s for s in oriented if s>x),default=None)
            if left is not None and right is not None:
                bracket=dict(left=left,x=x,right=right,p_left=str(sum(oriented[left])/len(oriented[left])),p_right=str(sum(oriented[right])/len(oriented[right])),home_yes=m=='total' or team==h)
        receipts=[]
        for dig,j in native.get(t,{}).items():
            if not re.fullmatch('[0-9a-f]{64}',dig) or not j.get('settlement_ts'):continue
            if j.get('market_type')!='binary' or j.get('result','').upper()!=r['settled_native_side'] or j.get('strike_type')!='greater' or Q(str(j['floor_strike']))!=line:continue
            if dt(j['settlement_ts'])!=dt(r['settlement_utc']):continue
            receipts.append(dig)
        receipts.sort(key=lambda s:(s!=r['settlement_sha256'],s))
        f=forward.get((g,m,t));archive=''
        if f and f['original_policy_utc'] and f['original_side_issue_utc'] and f['prior_contract']==t and dt(f['original_policy_utc'])<=dt(f['original_side_issue_utc'])<=dt(r['cutoff_utc']):
            archive=f['side']
        panel.append(dict(game=g,away=a,home=h,market=m,ticker=t,yes_team=team,line=str(line),market_probability=str(mp),kalshi=r['control_side'],
                          settled=r['settled_native_side'],settlement_utc=r['settlement_utc'],native_receipts=receipts,cutoff_utc=r['cutoff_utc'],kickoff_utc=r['official_kickoff_utc'],
                          quote_utc=r['provider_snapshot_utc'],native_exact=r['native_exact_eligible']=='True',certified=r['native_marketwide_certified']=='True',
                          bracket=bracket,archive_vote=archive,archive_side_issue_utc=f['original_side_issue_utc'] if archive else '',archive_model_issue_utc=f['original_policy_utc'] if archive else ''))
    assert len(panel)==386 and len({(r['game'],r['market']) for r in panel})==386 and len(fs)==193
    locks={}
    for r in ledger:
        if r["season"]!="2026":continue
        cutoff=dt(r["cutoff_utc"]);iso=cutoff.astimezone(ZoneInfo("America/Los_Angeles")).isocalendar();key=f"{iso.year}-{iso.week:02d}"
        first=min(cutoff,dt(r["provider_snapshot_utc"])) if r["provider_snapshot_utc"] else cutoff
        locks[key]=min(locks.get(key,first),first)
    output=dict(rows=panel,official=list(fs.values()),prior_playoffs=playoff,prior_origin=priors['origin'],week_locks={k:v.isoformat() for k,v in locks.items()},
                input_sha256=dict(owner=sha(owner),ledger=sha((inputs/'ledger.csv.gz').read_bytes()),season_targets=sha(targets.read_bytes()),weekly_gamebook_editions=sha(gamebooks.read_bytes()),verified_official_gamebooks=sha(official.read_bytes())))
    out.write_bytes(gzip.compress(canonical(output),mtime=0))
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('bundle',type=Path);p.add_argument('inputs',type=Path);p.add_argument('targets',type=Path);p.add_argument('gamebooks',type=Path);p.add_argument('official',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();prepare(a.bundle,a.inputs,a.targets,a.gamebooks,a.official,a.out)
