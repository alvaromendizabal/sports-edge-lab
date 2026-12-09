"""Recover the exact study population from authenticated NFL V15 validation files."""
import argparse
import csv
import gzip
import hashlib
import io
import json
from datetime import datetime
from fractions import Fraction
from pathlib import Path
from zipfile import ZipFile

HORIZONS = ('T-5d', 'T-1d', 'T-1h')

def stamp(s):
    return datetime.fromisoformat(s.replace('Z', '+00:00')).timestamp()

def side_label(label):
    fields=label.rsplit(' ',1)
    return (fields[0], Fraction(fields[1])) if len(fields)==2 else (fields[0], None)

def table(stream):
    return list(csv.DictReader(io.TextIOWrapper(stream, encoding='utf-8-sig', newline='')))

def archive_rows(archive, name):
    with archive.open(name) as f:
        return table(f)

def read(path):
    with open(path, 'rb') as f:
        return table(f)

def prepare(source_zip, validation, manifest, destination):
    destination.mkdir(exist_ok=True, parents=True)
    with ZipFile(source_zip) as z:
        inputs = json.loads(gzip.decompress(z.read('assets.json.gz')))
        scores = inputs['history']
        assert len({r['game'] for r in scores}) == len(scores)
        prices = {}
        def record(h,r):
            q = r.get('quote_utc') or r['provider_snapshot_utc']
            key = h,r['game_id'],r['market'],r['ticker'],stamp(q)
            prices[key] = r
        for h in HORIZONS:
            for r in archive_rows(z, 'quotes/'+h+'.csv'):
                if r['season_type']=='REG' and r['fixture_status']=='COMPLETED' and r['ticker'] and r['settled_native_side'] in ('YES','NO'):
                    record(h,r)
        for r in read(validation/'winner-ticket-coverage.csv'):
            if r['rule']=='strict' and r['horizon'] in HORIZONS and r['status']=='Graded':
                record(r['horizon'],r)
        for r in archive_rows(z,'paired-review/paired-game-decisions.csv'):
            if r['settled_side'] in ('YES','NO'):
                r['source_sha256'] = r['provider_raw_sha256']
                r['settled_native_side'] = r['settled_side']
                record('T-15m',r)
        census = read(manifest)
        study = []
        for g in census:
            if g['grade'] != 'Graded':
                continue
            h = g['deadline'].split()[0]
            r=prices[h,g['game_id'],g['market'],g['ticker'],stamp(g['quote_utc'])]
            a,b=Fraction(r['yes_gross']),Fraction(r['no_gross'])
            side='YES' if a<b else 'NO'
            assert r['control_side']==side and r['settled_native_side']==g['settled_side']
            assert r['source_sha256']==g['quote_source_sha256']
            assert r['settlement_sha256'] and len(r['settlement_sha256'])==64
            assert stamp(g['quote_utc'])<=stamp(g['target_utc'])<stamp(g['official_kickoff_utc'])<stamp(r['settlement_utc'])
            assert r.get('bookmaker_update_utc','')=='' or stamp(r['bookmaker_update_utc'])<=stamp(g['quote_utc'])
            assert side_label(g['control_pick'])==side_label(r['yes_label' if side=='YES' else 'no_label']), (g['deadline'], g['game_id'],g['control_pick'],r['yes_label' if side=='YES' else 'no_label'])
            assert (g['control_correct']=='True')==(side==r['settled_native_side'])
            study.append({**{k:g[k] for k in ('deadline','game_id','week','market','away','home','official_kickoff_utc','ticker','quote_utc','target_utc','quote_source_sha256')},
                **{k:r[k] for k in ('yes_label','no_label','yes_gross','no_gross','settled_native_side','settlement_utc','settlement_sha256','control_side')}})
    for name,d in [('historical-scores.json',scores),('matched-contracts.json',study)]:
        (destination/name).write_text(json.dumps(d,separators=(',',':'),sort_keys=True)+'\n')
    provenance = {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [source_zip,manifest,validation/'winner-ticket-coverage.csv']}
    (destination/'input-provenance.json').write_text(json.dumps(provenance,indent=2)+'\n')

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for k in ('inputs','validation','manifest','out'):
        ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();prepare(a.inputs,a.validation,a.manifest,a.out)

def prepare_current(root, quotes, public, destination, decisions_path=None):
    """Rebuild this run's research cohort from the just-completed contract verification."""
    root, quotes, public, destination = map(Path, (root,quotes,public,destination))
    destination.mkdir(exist_ok=True,parents=True)
    decisions_path=Path(decisions_path) if decisions_path else public/'paired-review'/'paired-game-decisions.csv'
    verified=public/'forecast-cutoffs'
    sources=[root/'assets.json.gz',verified/'winner-ticket-coverage.csv',verified/'frontier-coverage.csv',decisions_path]+[quotes/(h+'.csv') for h in HORIZONS]
    scores=json.loads(gzip.decompress(sources[0].read_bytes()))['history']
    bank={r['game']:r for r in scores}
    coverage={(r['horizon'],r['game_id'],r['market']):r for r in read(verified/'frontier-coverage.csv') if r['design']=='native' and r['graded']=='True'}
    study=[];future=[]
    def append(h,r,q,target,kick,sha,side,game,market,deadline=None):
        assert len(sha)==len(r['settlement_sha256'])==64
        assert stamp(q)<=stamp(target)<stamp(kick)<stamp(r['settlement_utc'])
        assert not r.get('bookmaker_update_utc') or stamp(r['bookmaker_update_utc'])<=stamp(q)
        a,b=Fraction(r['yes_gross']),Fraction(r['no_gross'])
        if min(a,b)<=1 or r['control_side']!=('YES' if a<b else 'NO') or side not in ('YES','NO'):
            raise ValueError('Invalid native payout/settlement '+game)
        ar,hr=game.split('_')[-2:]
        item=dict(deadline=deadline or h,game_id=game,week=str(r['week']),market=market,away=ar,home=hr,official_kickoff_utc=kick,ticker=r['ticker'],quote_utc=q,target_utc=target,quote_source_sha256=sha,
                  yes_label=r['yes_label'],no_label=r['no_label'],yes_gross=r['yes_gross'],no_gross=r['no_gross'],settled_native_side=side,
                  settlement_utc=r['settlement_utc'],settlement_sha256=r['settlement_sha256'],control_side=r['control_side'])
        study.append(item)
    for h in HORIZONS:
        for r in read(quotes/(h+'.csv')):
            if r['season_type'].strip().upper() not in ('REG','POST') or not r['ticker'] or r['market']=='winner':continue
            status=r['fixture_status'].strip().upper()
            if status in ('CANCELED','CANCELLED','VOID','POSTPONED'):continue
            if status not in ('COMPLETED','FINAL','SETTLED'):
                if h=='T-5d' and r['market']=='total' and r['provider_snapshot_utc'] and r['yes_gross'] and r['no_gross']:
                    future.append(dict(r))
                continue
            k=h,r['game_id'],r['market']
            if k not in coverage:continue
            c=coverage[k]
            assert c['source_sha256']==r['source_sha256'] and c['ticker']==r['ticker']
            append(h,r,r['provider_snapshot_utc'],r['target_utc'],r['official_kickoff_utc'],r['source_sha256'],r['settled_native_side'],r['game_id'],r['market'])
    for r in read(verified/'winner-ticket-coverage.csv'):
        if r['rule']=='strict' and r['horizon'] in HORIZONS and r['status']=='Graded':
            append(r['horizon'],r,r['quote_utc'],r['target_utc'],r['kickoff_utc'],r['source_sha256'],r['settled_native_side'],r['game_id'],'winner')
    for r in read(decisions_path):
        g=r['game_id'];kick=r['kickoff_utc'];q=r['provider_snapshot_utc']
        if not g.startswith('2026_') or not r['settlement_sha256'] or not r['settlement_utc']:continue
        if r['away_points'] and r['home_points']:
            ar,hr=g.split('_')[-2:]
            points=list(map(lambda v:int(Fraction(v)),[r['away_points'],r['home_points']]))
            if g in bank:
                assert bank[g]['ys']==points and int(stamp(kick))==bank[g]['kick']
            else:
                bank[g]=dict(game=g,away=ar,home=hr,kick=int(stamp(kick)),score_clock=int(stamp(r['settlement_utc'])),season=2026,ys=points)
        if r['settled_side'] not in ('YES','NO') or not q:continue
        c=coverage['T-15m',g,r['market']]
        assert r['ticker']==c['ticker'] and c['source_sha256']==r['provider_raw_sha256']
        lanes=['T-15m at/before']
        if c['exact']=='True':
            lanes.append('T-15m exact')
            if c['certified']=='True':lanes.append('T-15m certified')
        for lane in lanes:
            append('T-15m',r,q,r['cutoff_utc'],kick,r['provider_raw_sha256'],r['settled_side'],g,r['market'],lane)
    keys=[(r['deadline'],r['market'],r['game_id']) for r in study]
    assert len(set(keys))==len(keys)
    for n,d in [('matched-contracts.json',study),('historical-scores.json',list(bank.values())),('future-five-day-contracts.json',future)]:
        (destination/n).write_text(json.dumps(d,sort_keys=True,separators=(',',':'))+'\n')
    (destination/'input-provenance.json').write_text(json.dumps({str(f.name):hashlib.sha256(f.read_bytes()).hexdigest() for f in sources},sort_keys=True,indent=2)+'\n')
    return dict(graded_rows=len(study),distinct_games=len({r['game_id'] for r in study}),market_horizon_cells=len({k[:2] for k in keys}))
