"""Select existing NFL market curves on prior regular season, playoffs or equally weighted phases."""
import argparse,csv,gzip,hashlib,io,json,math
from collections import defaultdict
from datetime import datetime
from fractions import Fraction as Q
from pathlib import Path
from statistics import NormalDist
P=['shorter payout','Preseason scale / Curve','Event scale / Curve','Preseason scale / Half market','Event scale / Half market']
def dt(s):return datetime.fromisoformat(s.replace('Z','+00:00'))
def rd(p):return list(csv.DictReader(gzip.open(p,'rt')))
def save(p,rs):
    with p.open('w',newline='') as h:
        w=csv.DictWriter(h,rs[0],lineterminator='\n');w.writeheader();w.writerows(rs)
def run(file,ledger,out):
    out.mkdir(parents=True,exist_ok=True)
    refs={(r['game_id'],r['market'],r['ticker']):r for r in rd(ledger)}
    allrows={}
    for r in rd(file):
        if r['policy'] not in P:continue
        key=(r['game_id'],r['market'],r['ticker'])
        ref=refs[key]; assert r['control']==ref['control_side'] and r['settlement']==ref['settled_native_side'] and dt(r['quote_utc'])==dt(ref['provider_snapshot_utc'])<=dt(r['cutoff_utc'])<dt(r['settlement_utc'])
        row=allrows.setdefault(key,dict(game=r['game_id'],market=r['market'],ticker=r['ticker'],season=int(r['season']),week=int(r['week']),kalshi=r['control'],truth=r['settlement'],quote=r['quote_utc'],settle=r['settlement_utc'],exact=r['native_exact']=='True',cert=r['certified']=='True',source_lock=r['weekly_lock_utc'],sides={P[0]:r['control']},direct={P[0]:False}))
        assert r['policy'] not in row['sides']; assert dt(r['weekly_lock_utc'])<=dt(r['quote_utc'])
        row['sides'][r['policy']]=r['pick'];row['direct'][r['policy']]=r['direct']=='True'
    assert all(len(r['sides'])==5 for r in allrows.values()) and len(allrows)==993
    grades=[];locks=[];held=[]
    def count(rr,pol,pop,scope,choose_name):
        n=len(rr);a=sum(r['sides'][pol]==r['truth'] for r in rr);c=sum(r['kalshi']==r['truth'] for r in rr)
        if not n:return
        z=NormalDist().inv_cdf(.975);p=a/n;f=1+z*z/n;mid=(p+z*z/(2*n))/f;half=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/f
        w=sum(r['sides'][pol]==r['truth']!=r['kalshi'] for r in rr);l=sum(r['kalshi']==r['truth']!=r['sides'][pol] for r in rr)
        grades.append(dict(season=rr[0]['season'],market=rr[0]['market'],test_scope=scope,prior_selection=choose_name,population=pop,selected=pol,correct=a,graded=n,kalshi_correct=c,model_only=w,kalshi_only=l,accuracy=round(p,6),wilson_low=round(mid-half,6),wilson_high=round(mid+half,6),additional_to_70=max(0,math.ceil(Q(7,10)*n)-a),direct=sum(r['direct'][pol] for r in rr)))
    for m in ['winner','spread','total']:
        hist=[r for r in allrows.values() if r['season']==2025 and r['market']==m];now=[r for r in allrows.values() if r['season']==2026 and r['market']==m]
        reg=[r for r in hist if r['week']<=18];post=[r for r in hist if r['week']>18]
        if reg and post:assert max(dt(r['settle']) for r in reg)<min(dt(r['quote']) for r in post)
        assert max(dt(r['settle']) for r in hist)<min(dt(r['quote']) for r in now)
        for arm in ['regular season','playoffs','equal phases']:
            phases=[reg] if arm=='regular season' else [post] if arm=='playoffs' else [reg,post]
            def criterion(p):return sum(Q(sum(r['sides'][p]==r['truth'] for r in phase),len(phase)) for phase in phases)/len(phases)
            chosen=max(P,key=criterion) if all(phases) else P[0]
            for p in P:
                locks.append(dict(market=m,selector=arm,candidate=p,regular_correct=sum(r['sides'][p]==r['truth'] for r in reg),regular_graded=len(reg),playoff_correct=sum(r['sides'][p]==r['truth'] for r in post),playoff_graded=len(post),criterion=str(criterion(p)) if all(phases) else '',chosen=p==chosen,latest_prior_settlement=max(dt(r['settle']) for a in phases for r in a).isoformat()))
            if arm=='regular season':count(post,chosen,'observed','later 2025 playoffs',arm)
            for pop,sub in [('observed',now),('exact native',[r for r in now if r['exact']]),('marketwide certified',[r for r in now if r['cert']])]:count(sub,chosen,pop,'2026 full held',arm)
            for r in now:held.append(dict(game=r['game'],market=m,ticker=r['ticker'],policy=arm,selected=chosen,side=r['sides'][chosen],control=r['kalshi'],result=r['truth'],quote_utc=r['quote'],origin_component_lock_utc=r['source_lock'],settlement_utc=r['settle'],receiver_original_issue_utc=''))
    save(out/'scorecards.csv',grades);save(out/'choices.csv',locks);save(out/'held.csv',held)
    (out/'verification.json').write_text(json.dumps(dict(joined_contracts=len(allrows),held_calls=len(held),scorecards=len(grades),earlier_phase_register_rows=len(locks),additional_fits=0,independent_issues=0,proven_best=None,input_sha256=hashlib.sha256(file.read_bytes()).hexdigest(),ledger_sha256=hashlib.sha256(ledger.read_bytes()).hexdigest()),indent=2)+'\n')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('curves',type=Path);p.add_argument('ledger',type=Path);p.add_argument('out',type=Path);a=p.parse_args();run(a.curves,a.ledger,a.out)
