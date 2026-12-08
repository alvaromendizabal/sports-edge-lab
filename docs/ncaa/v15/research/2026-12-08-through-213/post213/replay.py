"""Use frozen NCAA mixtures and frozen season representatives; no fits or network."""
import argparse, csv, gzip, hashlib, io, json, math, statistics
from collections import Counter, defaultdict
from datetime import datetime
from fractions import Fraction
from pathlib import Path

MARKETS=('winner','spread','total')
POLICIES=('same-law mean','same-law median','same-law probability','recorded two-recipe median T-120','recorded three-recipe median T-120')
def epoch(s):
    return datetime.fromisoformat(s.replace('Z','+00:00')).timestamp() if s else 0.
def read(p):
    op=gzip.open if p.suffix=='.gz' else open
    with op(p,'rt',newline='') as f:return list(csv.DictReader(f))
def write(p,rows):
    s=io.StringIO(); w=csv.DictWriter(s,list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
    raw=s.getvalue().encode();p.write_bytes(gzip.compress(raw,mtime=0) if p.suffix=='.gz' else raw)
def side(dist,pos,neg,ctl):
    return ctl if abs(dist)<1e-12 else pos if dist>0 else neg
def law(league,target,book):
    g=book['fixtures'].get(target['game_id'],{})
    metadata=dict(point_original='',frozen_features=book['frozen_features_at'],component_receipt=book['durable_component_receipt'],
                  law_source_sha256=book['source_sha256'],roster='',positive_mass='',same_law_mean='',same_law_median='',strict_roster_distance='',missing_reason='')
    if not g or (g['home'],g['away'],epoch(g['scheduled_start']))!=(target['home'],target['away'],epoch(target['scheduled_start'])):
        return metadata|{'missing_reason':'fixture-specific frozen distribution and exact saved scheduled start unavailable'}, {}
    cut=epoch(target['cutoff_utc']);stamp=g['original_point_issue_at'];metadata['point_original']=stamp
    latest=max(epoch(stamp),epoch(book['frozen_features_at']),epoch(book['durable_component_receipt']))
    if not all([epoch(stamp),epoch(book['frozen_features_at']),epoch(book['durable_component_receipt'])]) or latest>cut:
        return metadata|{'missing_reason':'original point, frozen features or component capture unavailable by cutoff'},{}
    m=target['market']; k='total' if m=='total' else 'margin'; comps=book['components'][k];piv=g['frozen_component_pivots'][k]
    assert league==book['league'] and len(comps)==len(piv) and len(piv)>0
    assert all(0<epoch(c['training_label_max'])<=epoch(book['frozen_features_at']) for c in comps)
    positive=target['home'] if m=='winner' else 'YES';negative=target['away'] if m=='winner' else 'NO';ctl=target['kalshi']
    strike=0 if m=='winner' else float(Fraction(target['threshold']))
    sign=-1 if m=='winner' else 1
    if m=='spread':
        label=target['yes_label'];role=next((team for team in [target['home'],target['away']] if label==team or label.rsplit(' ',1)[0]==team),None)
        if not role:raise ValueError('ambiguous spread positive orientation')
        sign=-1 if role==target['home'] else 1
    elif m=='total' and target['yes_label'].lower().split()[0]!='over':
        raise ValueError('unbound positive direction for total')
    mass=defaultdict(list);rids=[c['recipe'] for c in comps]
    for c,v in zip(comps,piv):
        resid=c['integer_residual'];probs=resid['probabilities'];support=resid['support']
        assert len(probs)==len(support) and abs(math.fsum(probs)-1)<1e-7 and min(probs)>=0
        for e,p in zip(support,probs):mass[sign*(v+e)].append(c['weight']*p)
    mass={x:math.fsum(y) for x,y in mass.items()};assert abs(math.fsum(mass.values())-1)<1e-7
    mean=math.fsum(x*p for x,p in mass.items());cumulative=0.
    for median,p in sorted(mass.items()):
        cumulative+=p
        if cumulative>=.5:break
    prob=math.fsum(p*(1 if x>strike else .5 if m=='winner' and x==0 else 0) for x,p in mass.items())
    pred={n:side(d,positive,negative,ctl) for n,d in zip(POLICIES,(mean-strike,median-strike,prob-.5))}
    d=statistics.median(sign*v-strike for v in piv)
    for j,p in enumerate(POLICIES[3:],2):
        if latest<=cut-6300 and len(set(rids))>=j:pred[p]=side(d,positive,negative,ctl)
    metadata.update(roster='|'.join(rids),positive_mass=round(prob,9),same_law_mean=round(mean,8),same_law_median=median,strict_roster_distance=d if latest<=cut-6300 and len(set(rids))>=2 else '',missing_reason='' if len(pred)==len(POLICIES) else 'frozen roster too small or original component clocks exceed strict T-120')
    return metadata,pred

def replay(league, assets, validation, output):
    book=json.loads(assets.read_bytes())['frozen_distributions']
    rows=read(validation); groups=defaultdict(dict);votes=[];members=[];cards=[];intersections=[]
    for r in rows:
        assert r['market'] not in groups[r['game_id']];groups[r['game_id']][r['market']]=r
    for g,group in groups.items():
        assert len(group)==3
        first=group['winner'];member={k:first[k] for k in ('league','game_id','date_pacific','away','home','scheduled_start','cutoff_utc')}
        for m,r in group.items():
            obs=r['status']=='graded';exact=obs and r['native_exact']=='True';cert=exact and (r['verified_native_winner']=='True' if m=='winner' else r['proven_optimal_menu']=='True')
            member.update({m+'_paired':int(obs),m+'_exact':int(exact),m+'_strict':int(cert),m+'_missing':r['missing_input'] if not obs else '',m+'_proof_gap':'' if cert else r['missing_input'] if not obs else 'native exact winner instrument missing' if m=='winner' else 'market-wide exact maximin certificate missing'})
        for typ in ('paired','exact','strict'):member['all_three_'+typ]=int(all(member[m+'_'+typ] for m in MARKETS))
        members.append(member)
        for m,r in group.items():
            if not member[m+'_paired']:continue
            metadata,choices=law(league,r,book)
            ctl=r['kalshi'];truth=r['actual']
            v={k:r[k] for k in ('league','game_id','market','home','away','cutoff_utc','contract','quote_utc','snapshot_utc','source_sha256','actual','kalshi','leader_policy','leader_pick','original_same_contract_native_issued_at')}
            v.update(native_ticker=r['native_pair_ticker'] or r['native_ticker'],exact=member[m+'_exact'],strict=member[m+'_strict'],
                     all_three_paired=member['all_three_paired'],all_three_exact=member['all_three_exact'],all_three_strict=member['all_three_strict'],original_new_policy_issue='',**metadata)
            pos=r['home'] if m=='winner' else 'YES'
            v['votes']=''.join('1' if choices.get(p,ctl)==pos else '0' for p in POLICIES)
            v['direct']=''.join('1' if p in choices else '0' for p in POLICIES)
            votes.append(v)
    for m in MARKETS:
        v=[q for q in votes if q['market']==m]
        for typ in ('paired','exact','strict','all_three_paired','all_three_exact','all_three_strict'):
            sub=v if typ=='paired' else [r for r in v if r[typ]]
            n=len(sub);ctl=sum(r['actual']==r['kalshi'] for r in sub)
            mr=sum(r['leader_pick']==r['actual'] for r in sub);mo=sum(r['leader_pick']==r['actual']!=r['kalshi'] for r in sub)
            intersections.append(dict(league=league,market=m,subset=typ,representative=sub[0]['leader_policy'] if n else '',model_correct=mr,kalshi_correct=ctl,graded=n,model_only=mo,kalshi_only=mo+ctl-mr))
            for j,p in enumerate(POLICIES):
                correct=direct=dc=dk=only=0
                for r in sub:
                    truth=r['actual']==(r['home'] if m=='winner' else 'YES')
                    hit=(r['votes'][j]=='1')==truth;kh=r['kalshi']==r['actual'];d=r['direct'][j]=='1'
                    correct+=hit;direct+=d;dc+=hit*d;dk+=kh*d;only+=hit and not kh
                cards.append(dict(league=league,market=m,policy=p,subset=typ,correct=correct,graded=n,kalshi_correct=ctl,direct=direct,direct_correct=dc,direct_kalshi=dk,model_only=only,kalshi_only=only+ctl-correct))
    output.mkdir(parents=True,exist_ok=True)
    for name,data in [('scorecards.csv',cards),('fixed-representatives.csv',intersections),('every-fixture.csv.gz',members),('contract-decisions.csv.gz',votes)]:write(output/name,data)
    receipt=dict(league=league,inputs={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (assets,validation)},distribution_sha256=book['source_sha256'],frozen_components_sha256={k:[c['calibrator_sha256'] for c in comps] for k,comps in book['components'].items()},policies=POLICIES,all_finals=len(members),matched=len(votes),decisions=len(votes)*len(POLICIES),all_three={k:sum(q['all_three_'+k] for q in members) for k in ('paired','exact','strict')},fits=0,new_independent_issues=0,paid_price_requests=0)
    (output/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
    return receipt

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('league');p.add_argument('assets',type=Path);p.add_argument('validation',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args();print(replay(a.league,a.assets,a.validation,a.output))
