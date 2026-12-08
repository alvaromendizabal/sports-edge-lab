"""Identify the closest authenticated pregame native book at each milestone on every settled NFL game."""
import argparse
import csv
import gzip
import hashlib
import json
from collections import Counter, defaultdict
from datetime import timedelta
from fractions import Fraction
from pathlib import Path
from zipfile import ZipFile

from cutoff_book import book, load_catalog
from cutoff_report import save_csv
from cutoff_sources import identity
from nfl_odds_source import dt, stamp
from season_paid_pairs import selected_pair

WINDOWS = {'T-5d':7200, 'T-1d':1440, 'T-1h':60, 'T-15m':15}
MARKETS = ('winner','spread','total')

def csv_rows(path):
    with Path(path).open(newline='') as handle:
        return list(csv.DictReader(handle))

def frames(path):
    if path.is_dir():
        for f in sorted(path.glob('*/*.json.gz')):
            yield json.loads(gzip.decompress(f.read_bytes()))
    else:
        with ZipFile(path) as z:
            for name in sorted(z.namelist()):
                if name.endswith('.json.gz'):
                    yield json.loads(gzip.decompress(z.read(name)))

def nonempty_hash(value):
    return len(value or '')==64 and all(c in '0123456789abcdef' for c in value)

def settlement_from_score(fixture,score,market,label):
    pts=score['score'];away=fixture['away'];home=fixture['home']
    scores={away:pts['away'],home:pts['home']}
    if market=='winner':
        if label not in scores:raise ValueError('Unknown winner side '+label)
        gap=scores[label]-scores[home if label==away else away]
    elif market=='spread':
        team,spread=label.rsplit(' ',1)
        if team not in scores:raise ValueError('Unknown spread side '+label)
        gap=scores[team]+Fraction(spread)-scores[home if team==away else away]
    else:
        direction,line=label.rsplit(' ',1)
        if direction not in ('Over','Under'):raise ValueError('Invalid total side')
        gap=(sum(scores.values())-Fraction(line))*(1 if direction=='Over' else -1)
    return 'YES' if gap>0 else 'NO' if gap<0 else 'TIE'

def collect(seed, ledger, decisions, output, extra_frames=(), extra_quotes=()):
    schedules=json.loads((seed/'fixtures.json').read_bytes())
    scores=json.loads(gzip.decompress((seed/'scores.json.gz').read_bytes()))
    native=json.loads(gzip.decompress((seed/'settlements.json.gz').read_bytes()))
    terms=load_catalog(seed/'native-contracts.csv.gz')
    by_game={f['game_id']:f for f in schedules if f.get('season_type')=='REG' and (scores.get(f['game_id']) or {}).get('score')}
    raw={f['game_id']:f for f in schedules if f.get('season_type')=='REG'}
    for directory in extra_quotes:
        file=Path(directory)/'T-1h.csv'
        if not file.is_file():continue
        for row in csv_rows(file):
            gid=row['game_id']
            if gid in by_game or row.get('season_type')!='REG' or row.get('fixture_status') not in ('COMPLETED','FINAL'):continue
            if row.get('away_score','')=='' or row.get('home_score','')=='' or not nonempty_hash(row.get('official_score_sha256')):continue
            scores[gid]=dict(score={'away':int(row['away_score']),'home':int(row['home_score'])},source_sha256=row['official_score_sha256'])
            by_game[gid]=dict(raw.get(gid,{}),game_id=gid,away=row['away'],home=row['home'],week=row['week'],scheduled_start_utc=row['official_kickoff_utc'],season_type='REG')
    votes={(r['game_id'],r['market'],r['ticker']):r for r in csv_rows(decisions)}
    stamped=defaultdict(dict)
    stats=Counter()
    def add(gid,m,time,body,price_source,rank,proof,update,complete,pairs,source_received='',original_model='',original_side='',certified=False,known_settlement=None,official_only=False):
        if gid not in by_game or not nonempty_hash(proof) or not time or not update:return
        q=dt(time);k=dt(by_game[gid]['scheduled_start_utc'])
        if q>=k or dt(update)>q:return
        t=body['ticker'];a=Fraction(body['yes_gross']);b=Fraction(body['no_gross'])
        if min(a,b)<1 or 1/a+1/b<1:return
        if not nonempty_hash(body.get('terms_sha256')):return
        settle=known_settlement or native.get(t,{})
        official=scores[gid];grade=settlement_from_score(by_game[gid],official,m,body['yes_label'])
        evidence=settle.get('sha256','');end=settle.get('settlement_ts','');y=str(settle.get('result','')).upper()
        if y=='VOID' and grade=='TIE':y='TIE'
        if y and y!=grade:raise ValueError('Native settlement and NFL score disagree '+t)
        if end and dt(end)<=q:raise ValueError('Settlement predates purchase opportunity '+t)
        if not nonempty_hash(evidence) or not end:
            # A new strike can have an authenticated final score without its native settlement record.
            # Keep it in evidence, while grading only verifiable native or explicit official-score pairs.
            if not official_only or not nonempty_hash(official.get('source_sha256')):return
            end=stamp(k+timedelta(hours=72));evidence=official['source_sha256']
            y=grade;grade_source='Resolved from authenticated terms and official final score; 72-hour embargo'
        else:grade_source='Verified signed native settlement'
        sig=(rank,-len(pairs),t,proof)
        stampkey=stamp(q);old=stamped[gid,m].get(stampkey)
        if old and old[0]<=sig:return
        rec=dict(game_id=gid,week=by_game[gid]['week'],market=m,kickoff_utc=stamp(k),away=by_game[gid]['away'],home=by_game[gid]['home'],
            ticker=t,yes_label=body['yes_label'],no_label=body['no_label'],yes_gross=str(a),no_gross=str(b),lower_payout=str(min(a,b)),
            control_side='YES' if a<b else 'NO',quote_utc=stampkey,bookmaker_update_utc=stamp(dt(update)),effective_decision_utc=stampkey,
            recorded_utc=source_received,source_sha256=proof,terms_sha256=body['terms_sha256'],source=price_source,menu_evidence=complete,
            available_alternates=max(len(pairs)-1,0),certified=certified,settled_native_side=y,settlement_utc=end,settlement_sha256=evidence,
            grade_evidence=grade_source,official_score_sha256=official['source_sha256'],away_points=official['score']['away'],home_points=official['score']['home'],
            original_source_model_issue_utc=original_model,original_source_side_issue_utc=original_side)
        stamped[gid,m][stampkey]=(sig,rec,pairs)
    for r in csv_rows(ledger):
        if r.get('season')!='2026' or not r.get('ticker'):continue
        gid,m,t=r['game_id'],r['market'],r['ticker']
        source=votes.get((gid,m,t))
        if not source:continue
        if gid not in by_game and gid in raw and source.get('away_points','')!='' and source.get('home_points','')!='':
            f=raw[gid];scorehash=r.get('official_score_sha256')
            if nonempty_hash(scorehash):
                scores[gid]=dict(score={'away':int(source['away_points']),'home':int(source['home_points'])},source_sha256=scorehash);by_game[gid]=f
        if any(source[n]!=r[n] for n in ('ticker','provider_raw_sha256','settlement_sha256','yes_gross','no_gross','control_side')):raise ValueError('Original terms/custody changed '+t)
        native[t]=dict(result=r['settled_native_side'],settlement_ts=r['settlement_utc'],sha256=r['settlement_sha256'])
        body=dict(r,yes_label=source['yes_label'],no_label=source['no_label'],terms_sha256=r['native_terms_sha256'] or r['terms_sha256'])
        certified=r['native_marketwide_certified'].lower()=='true'
        add(gid,m,r['provider_snapshot_utc'],body,r['source_lane'],0 if certified else 2,r['provider_raw_sha256'],
            r['market_update_utc'] or r['provider_snapshot_utc'],'Archived selected native contract',{},r['receipt_received_utc'],
            r['original_model_issue_utc'],r['original_side_issue_utc'],certified, native[t])
    seen=set()
    for src in (seed/'frames.zip',*extra_frames):
        for frame in frames(Path(src)):
            gid=frame.get('game_id');ts=frame.get('snapshot_utc');rc=frame.get('receipt') or {};proof=rc.get('raw_sha256')
            if gid not in by_game or not ts or not nonempty_hash(proof):continue
            f=by_game[gid];k=dt(f['scheduled_start_utc']);q=dt(ts);event=frame.get('event') or {}
            key=gid,ts,proof,frame.get('native_market')
            if key in seen or q>=k:continue
            seen.add(key)
            if frame.get('native_pair'):
                if not frame.get('available_utc') or dt(frame['available_utc'])>q:continue
                p=frame['native_pair'];m=frame['native_market']
                menu={v['ticker']:dict(v,yes_gross=Fraction(v['yes_gross']),no_gross=Fraction(v['no_gross']))
                      for v in frame.get('native_rivals',[]) if v.get('available_utc') and dt(v['available_utc'])<=q}
                if frame.get('native_endpoint'):
                    p=selected_pair(menu,m)
                    if not p:continue
                    proof=p['raw_sha256']
                add(gid,m,ts,p,frame.get('source_lane_override') or rc.get('provider','Earlier signed paired observation'),3,proof,p['clock'],
                    'Retained endpoint market menu' if menu else 'Original paired projection',menu,rc.get('received_utc',''),official_only=True)
                continue
            if not identity(f,event) or q>=dt(event['commence_time']):continue
            for m in MARKETS:
                pairs,_=book(f,m,frame,terms);p=selected_pair(pairs,m)
                if p:
                    stats['pairedbools']+=1
                    add(gid,m,ts,p,'The Odds API / Kalshi',1,proof,p['clock'],'Observed offered native menu',pairs,rc.get('received_utc',''),official_only=True)
    for directory in extra_quotes:
        for path in sorted(Path(directory).glob('*.csv')):
            if path.name not in ('T-5d.csv','T-1d.csv','T-1h.csv','T-15m.csv','nearest-candidates.csv'):continue
            for r in csv_rows(path):
                if r.get('game_id') not in by_game or not r.get('ticker') or not r.get('yes_label'):continue
                e=dict(result=r.get('settled_native_side',''),sha256=r.get('settlement_sha256',''),settlement_ts=r.get('settlement_utc',''))
                add(r['game_id'],r['market'],r['provider_snapshot_utc'],r,r.get('source_lane','Verified normalized book'),3,
                    r['source_sha256'],r['bookmaker_update_utc'],r.get('selection_certification','Observed'),{},r.get('source_received_utc',''),known_settlement=e,official_only=True)
    for strategy in ('nearest','ontime-first'):
        out=[];menus=[];census=[]
        for h,minute in WINDOWS.items():
            for gid,f in sorted(by_game.items()):
                target=dt(f['scheduled_start_utc'])-timedelta(minutes=minute)
                for m in MARKETS:
                    samples=stamped[gid,m]
                    if not samples:
                        out.append(dict(horizon=h,game_id=gid,week=f['week'],market=m,kickoff_utc=f['scheduled_start_utc'],target_utc=stamp(target),status='No verified pregame native book'));continue
                    eligible=[v for v in samples if dt(v)<=target] if strategy=='ontime-first' else []
                    tq=min(eligible or samples,key=lambda v:(abs((dt(v)-target).total_seconds()),dt(v)>target,samples[v][0]))
                    _,r,menu=samples[tq];offset=(dt(tq)-target).total_seconds()
                    result=dict(r,horizon=h,selection_rule=strategy,target_utc=stamp(target),signed_seconds_from_target=int(offset),absolute_seconds_from_target=int(abs(offset)),
                                within_nominal_deadline=offset<=0,snapshot_count=len(samples),status='Official tie' if r['settled_native_side']=='TIE' else 'Graded')
                    out.append(result)
                    for t,p in sorted(menu.items()):
                        a,b=Fraction(p['yes_gross']),Fraction(p['no_gross'])
                        menus.append(dict(horizon=h,game_id=gid,market=m,ticker=t,quote_utc=tq,yes_label=p['yes_label'],yes_gross=str(a),no_gross=str(b)))
            for m in MARKETS:
                g=[r for r in out if r['horizon']==h and r['market']==m];priced=[r for r in g if r.get('ticker')]
                census.append(dict(horizon=h,market=m,fixtures=len(g),paired=len(priced),graded=sum(r['settled_native_side'] in ('YES','NO') for r in priced),
                    before_or_at=sum(r['within_nominal_deadline'] for r in priced),later_pregame=sum(not r['within_nominal_deadline'] for r in priced),
                    exact=sum(r['signed_seconds_from_target']==0 for r in priced),within_5_minutes=sum(r['absolute_seconds_from_target']<=300 for r in priced),
                    ties=sum(r['settled_native_side']=='TIE' for r in priced)))
        output.mkdir(parents=True,exist_ok=True)
        save_csv(output/(strategy+'-coverage.csv'),out);save_csv(output/(strategy+'-menus.csv.gz'),menus);save_csv(output/(strategy+'-census.csv'),census)
        print(json.dumps(dict(selection=strategy,official=len(by_game),unique_frames=len(seen),cells=len(out),paired=sum(r['paired'] for r in census))),flush=True)
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for arg in ('seed','ledger','decisions','output'):parser.add_argument('--'+arg,type=Path,required=True)
    parser.add_argument('--extra-frames',type=Path,action='append',default=[]);parser.add_argument('--extra-quotes',type=Path,action='append',default=[])
    a=parser.parse_args();collect(a.seed,a.ledger,a.decisions,a.output,a.extra_frames,a.extra_quotes)
