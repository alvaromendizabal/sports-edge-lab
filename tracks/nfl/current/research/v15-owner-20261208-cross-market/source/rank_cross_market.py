"""Reconcile unique native vote vectors against the prior rankings on identical contracts."""
import argparse,csv,gzip,hashlib,json,sys
from collections import defaultdict
from pathlib import Path
from cross_market_scores import CONFIG,name,write,load,ts
def read(p):
    with (gzip.open(p,'rt',newline='') if p.suffix=='.gz' else p.open(newline='')) as f:return list(csv.DictReader(f))
def sig(d):
    return hashlib.sha256(json.dumps(sorted(d.items()),separators=(',',':')).encode()).hexdigest()
def run(source,p,old,study,data,out):
    sys.path.insert(0,str(source))
    from compare_score_analogues import cohort
    from score_analogues import History,calculate,configurations,name as analogue_name
    original={};v_old=defaultdict(dict)
    for r in read(old/'combined-top-five.csv'):
        k='strict',r['deadline'],r['market'],r['policy'];original[k]=dict(rank=int(r['rank']),correct=int(r['correct']),graded=int(r['graded']),control_correct=int(r['control_correct']),features=r['features'],family=r['family'],origin=r['origin'])
    for r in read(old/'practical-top-five.csv'):
        k=r['selection'],r['deadline'],r['market'],r['candidate'];original[k]=dict(rank=int(r['rank']),correct=int(r['correct']),graded=int(r['graded']),control_correct=int(r['kalshi_correct']),features='',family=r['origin'],origin=r['origin'])
    for r in read(p/'error-top-five.csv'):
        des=r['design'].removeprefix('winner ticket ')
        if des in ('nearest','ontime-first') and r['lane']=='actual' and r['roster']=='combined':
            k=des,r['horizon'],r['market'],r['candidate']
            if k in original:original[k].update(features=r['feature_set'],family=r['family'])
    with gzip.open(p/'error-game-picks.csv.gz','rt',newline='') as f:
        for r in csv.DictReader(f):
            deadline=cohort(r)
            if deadline:k='strict',deadline,r['market'],r['candidate']
            else:
                tp=r['design'].removeprefix('winner ticket ')
                if tp not in ('ontime-first','nearest') or r['lane']!='actual' or (r['market']=='winner' and 'winner ticket' not in r['design']):continue
                k=tp,r['horizon'],r['market'],r['candidate']
            if k in original:v_old[k][r['game_id']]=(r['ticker'],ts(r['quote_utc']),r['side']=='YES')
    rosters={m:[analogue_name(c) for c in configurations(m)]+['Earlier-settled weekly election'] for m in ('winner','spread','total')}
    for r in read(old/'held-decisions.csv.gz'):
        for ix,n in enumerate(rosters[r['market']]):
            k='strict',r['deadline'],r['market'],n
            if k in original:v_old[k][r['game_id']]=(r['ticker'],ts(r['quote_utc']),r['ordered_votes'][ix]=='1')
    studydata=load(data/'signed-study.json.gz')
    to_calc={key[:3] for key in original if not v_old.get(key)}
    if to_calc:
        hist=History(load(data/'historical-scores.json.gz'))
        for pop,d,m in sorted(to_calc):
            assert pop!='strict'
            values=[dict(r,target_utc=r['quote_utc']) for r in studydata['rows'] if (r['population'],r['deadline'])==(pop,d)]
            pred=calculate(hist,values,d)
            for k in [k for k in original if k[:3]==(pop,d,m) and not v_old.get(k)]:
                assert original[k]['origin']=='Historical NFL discrete score analogues',k
                i=rosters[m].index(k[3]);original[k]['features']=k[3];original[k]['family']='Historical NFL discrete score analogues'
                v_old[k]={g:(r['row']['ticker'],ts(r['row']['quote_utc']),bool(r['votes'][i])) for (g,mm),r in pred.items() if mm==m}
    groups=defaultdict(list);held=read(study/'candidate-fixture-votes.csv.gz');truths={(r['population'],r['deadline'],r['market'],r['game_id']):(r['settled_native_side']=='YES',r['control_side']=='YES',r['ticker'],ts(r['quote_utc'])) for r in held}
    for k,r in original.items():
        votes=v_old[k];n=len(votes)
        assert n==r['graded'],(k,n,r['graded'])
        passed=sum(y==truths[(*k[:3],g)][0] for g,(_,_,y) in votes.items());assert passed==r['correct'],(k,passed,r['correct'])
        assert all((t,q)==truths[(*k[:3],g)][2:] for g,(t,q,y) in votes.items())
        groups[k[:3]].append(dict(candidate=k[3],correct=passed,graded=n,control_correct=r['control_correct'],family=r['family'],features=r['features'],origin=r['origin'],sig=sig(votes),priority=0,rank=r['rank']))
    held_grp=defaultdict(list)
    for r in held:held_grp[r['population'],r['deadline'],r['market']].append(r)
    names=[name(c) for c in CONFIG]+['Earlier-settled joint-score election']
    for r in read(study/'challenger-top-five.csv'):
        k=r['population'],r['deadline'],r['market'];n=r['candidate'];ix=names.index(n);votes={}
        for row in held_grp[k]:
            if ix==len(CONFIG):y=row['weekly_side']=='YES'
            else:y=bool(bytes.fromhex(row['ordered_votes'])[ix//8]&(128>>(ix%8)))
            votes[row['game_id']]=(row['ticker'],ts(row['quote_utc']),y)
        assert sum(y==truths[(*k,g)][0] for g,(_,_,y) in votes.items())==int(r['correct'])
        base,mode,direction,weight,threshold=CONFIG[ix] if ix<len(CONFIG) else ('elected','elected','elected',0,0)
        features={'team':'Past eight team scores, opponent points allowed, home advantage','league':'Historical league score pairs'}.get(base,'Earlier settled joint score choices')
        if mode in ('other','other+path'):features+=', other current Kalshi markets'
        if mode in ('path','other+path'):features+=', earlier target-market prices'
        if ix<len(CONFIG):features+=f', {direction} probability at {weight:.0%} weight and YES threshold {threshold:g}'
        groups[k].append(dict(candidate=n,correct=int(r['correct']),graded=int(r['graded']),control_correct=int(r['control_correct']),family='Joint NFL score distribution',features=features,origin='Cross-market score study',sig=sig(votes),priority=1,rank=int(r['rank'])))
    combined=[];placements=[]
    for key,rs in groups.items():
        seen=set()
        for r in sorted(rs,key=lambda c:(-c['correct'],c['priority'],c['rank'])):
            if r['sig'] in seen:continue
            seen.add(r['sig'])
            rec=dict(population=key[0],deadline=key[1],market=key[2],rank=len(seen),candidate=r['candidate'],correct=r['correct'],graded=r['graded'],accuracy=round(r['correct']/r['graded'],8),control_correct=r['control_correct'],features=r['features'],family=r['family'],origin=r['origin'],distinct_native_vote_sha256=r['sig'],independent_graded=0)
            combined.append(rec)
            if r['priority']:placements.append(rec)
            if len(seen)==5:break
    assert len(combined)==210
    write(out/'combined-top-five.csv',combined);write(out/'new-rank-placements.csv',placements)
    print('Distinct top five rows',len(combined),'new ranks',len(placements))
if __name__=='__main__':
    a=argparse.ArgumentParser()
    for k in ['source','coverage','old','study','data','out']:a.add_argument('--'+k,type=Path,required=True)
    x=a.parse_args();run(x.source,x.coverage,x.old,x.study,x.data,x.out)
