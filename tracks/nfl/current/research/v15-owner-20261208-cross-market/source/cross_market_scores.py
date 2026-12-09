"""Price signed NFL tickets using other current and earlier same-market offers over a joint football score distribution."""
import argparse,csv,gzip,hashlib,io,json
from collections import defaultdict
from datetime import datetime,timezone
from fractions import Fraction
from functools import lru_cache
from itertools import product
from pathlib import Path
import numpy as np
HOURS={'T-5d':120,'T-1d':24,'T-1h':1,'T-15m':.25}
MARKETS=('winner','spread','total')
ALIASES={'LAR':'LA','JAC':'JAX','WSH':'WAS','WFT':'WAS','OAK':'LV','SD':'LAC','STL':'LA'}
def team(t):return ALIASES.get(t,t)
@lru_cache(None)
def ts(stamp):return datetime.fromisoformat(stamp.replace('Z','+00:00')).timestamp()
def utc(t):return datetime.fromtimestamp(t,timezone.utc).isoformat().replace('+00:00','Z') if t else ''
def load(p):return json.loads(gzip.decompress(p.read_bytes()))
def write(path,rows):
    if not rows:return
    f=io.StringIO(newline='');wr=csv.DictWriter(f,list(rows[0]),lineterminator='\n');wr.writeheader();wr.writerows(rows)
    d=f.getvalue().encode();path.write_bytes(gzip.compress(d,mtime=0) if path.suffix=='.gz' else d)
def digest(value):return hashlib.sha256(value).hexdigest()
def price(r):
    a=1/Fraction(r['yes_gross']);b=1/Fraction(r['no_gross'])
    assert a>0 and b>0
    return float(a/(a+b))
def label(r):
    s=r['yes_label'].split();m=r['market']
    if m=='total':
        assert s[0]=='Over' and r['no_label'].split()[0]=='Under'
        return m,1.,float(Fraction(s[1]))
    name=team(s[0]);assert name in (team(r['away']),team(r['home']))
    return m,1. if name==team(r['home']) else -1., -float(Fraction(s[1])) if m=='spread' else 0.
def stat(r,margin,total):
    m,sign,threshold=label(r)
    if m=='total':return (total>threshold).astype(float)
    a=sign*margin
    if m=='winner':return (a>0).astype(float)+.5*(a==0)
    return (a>threshold).astype(float)
def spec():
    return dict(method='Leave-the-target-out Kalshi cross-market entropy updating of a joint historical NFL final score distribution, with separate earlier same-market anchor and fixed source ablations.',score_prior='All prior seasons since 2020 and earlier weeks whose outcomes are known before the weekly lock. Recenter archived paired integer scores on recent team offense/opponent defense, 8 earlier games with 4 league-mean pseudo-games, or use the empirical league score pairs. Keep ties in the prior and condition out ties when pricing a winner.',anchors='Latest verified quotes of other two market types no later than target actual quote and no older than 7 days; optionally add latest target-market quote at least 1 hour older. Each quote records full contract orientation and strike. At equal snapshot time prefer a single binary ticker and then lexical ticker. Inputs ignore settlement, cohort designation and correctness.',reweighting='Three deterministic alternating proportional-fitting sweeps for the contract event indicators, each multiplying weights by the square root of the target/prior event-mass ratio with per-side multiplier clipped to [1/3,3]. Winner ties contribute one half during reweighting. Score prior and reweighting include all historical two-team outcomes together.',configs={'base':['league','team'],'anchors':['none','other','path','other+path'],'direction':['direct','reverse'],'sport_weight':[.25,.65,1.],'threshold':[.45,.5,.55]},weekly='Elect separately for each horizon/market/selection using earlier-week identical-ticket outcomes strictly settled before the first nominal weekly decision or observed quote, whichever is earlier. Use the shorter-payout control before there are 32 eligible outcomes. Exact and certified inherit the at-or-before-15-minute election.',validation='Historical 2026 validation only. Full-season ranking is retrospective. Zero independently issued forward grades for this study.')
CONFIG=list(product(('league','team'),('none','other','path','other+path'),('direct','reverse'),(.25,.65,1.),(.45,.5,.55)))
def name(c):
    base,anchors,direction,weight,cut=c
    return f'Joint score / {base} / {anchors} / {direction} / weight {weight:g} / YES {cut:g}'
class League:
    def __init__(self,games):
        self.games=sorted(games,key=lambda g:(g['kick'],g['game']))
        self.by_id={g['game']:g for g in self.games}
        self.points=np.array([g['ys'] for g in self.games],dtype=float)
        self.seasons=np.array([g['season'] for g in self.games]);self.week=np.array([int(g['game'].split('_')[1]) for g in self.games])
        self.available=np.array([max(g['kick']+72*3600,g.get('score_clock') or 0) for g in self.games])
        self.hist=defaultdict(list)
        for i,g in enumerate(self.games):
            a,h=self.points[i]
            self.hist[team(g['away'])].append((self.available[i],a,h))
            self.hist[team(g['home'])].append((self.available[i],h,a))
    @lru_cache(maxsize=24)
    def prior(self,season,w,lock,away,home):
        cond=(self.available<lock)&((self.seasons<season)|((self.seasons==season)&(self.week<w)))
        pp=self.points[cond];assert len(pp)>500
        mean=pp.mean(axis=0);league=float(pp.mean());home_adv=float(mean[1]-mean[0])
        def pt(name):
            a=[r for r in self.hist[team(name)] if r[0]<lock][-8:]
            return [(4*league+sum(r[k] for r in a))/(4+len(a)) for k in (1,2)]
        aa,ad=pt(away);ha,hd=pt(home);adj=np.array([(aa+hd)/2-home_adv/2,(ha+ad)/2+home_adv/2])
        transformed=np.clip(np.rint(pp+adj-mean),0,99)
        return (pp[:,1]-pp[:,0],pp.sum(axis=1)),(transformed[:,1]-transformed[:,0],transformed.sum(axis=1)),float(self.available[cond].max())
class Study:
    def __init__(self,scores,anchors):
        self.league=League(scores);self.anchors=defaultdict(list);self.cache={}
        for i,a in enumerate(anchors):
            q=ts(a['quote_utc'])
            if not(a['ticker'] and len(a['source_sha256'])==64):raise ValueError('Missing anchor evidence')
            self.anchors[a['game_id'],a['market']].append((q,' & ' not in a['ticker'],a['ticker'],i,a))
    def choose(self,r):
        now=ts(r['quote_utc']);picked=[]
        for m in MARKETS:
            prior=m==r['market'];eligible=[x for x in self.anchors[r['game_id'],m] if now-7*86400<=x[0]<=now-(3600 if prior else 0)]
            if eligible:
                val=max(eligible,key=lambda x:(x[0],x[1],x[2],-x[3]))
                picked.append(('path' if prior else 'other',val[-1]))
        return picked
    def predict(self,r,lock):
        key=(r['game_id'],r['market'],r['ticker'],r['quote_utc'],r['yes_gross'],r['no_gross'],r['yes_label'],lock)
        if key in self.cache:return self.cache[key]
        wk=int(r['week']);g=r['game_id'];q=ts(r['quote_utc']);k=ts(r['official_kickoff_utc']);assert lock<=q<k
        paired=self.choose(r);base0,base1,last=self.league.prior(int(g[:4]),wk,lock,r['away'],r['home']);assert last<lock
        probs={}
        for base,(mar,tot) in zip(('league','team'),(base0,base1)):
            target=stat(r,mar,tot);use=np.ones(len(mar),dtype=bool) if r['market']!='winner' else mar!=0
            ips=[(kind,stat(a,mar,tot),price(a)) for kind,a in paired]
            for mode in ('none','other','path','other+path'):
                weights=np.full(len(mar),1/len(mar));selected=[(b,p) for kind,b,p in ips if kind in mode]
                for _ in range(3):
                    for event,p in selected:
                        z=float(weights@event)
                        if not 0<z<1:continue
                        left=np.clip((p/z)**.5,1/3,3.);right=np.clip(((1-p)/(1-z))**.5,1/3,3.)
                        weights*=right+(left-right)*event;weights/=weights.sum()
                probs[base,mode]=float(weights[use]@target[use]/weights[use].sum())
        market=price(r);ctl=market>.5
        raw=np.array([alpha*(probs[base,mode] if sign=='direct' else 1-probs[base,mode])+(1-alpha)*market for base,mode,sign,alpha,cut in CONFIG])
        cuts=np.array([c[-1] for c in CONFIG]);sides=np.where(np.abs(raw-cuts)<1.e-12,ctl,raw>cuts)
        anchors=[dict(kind=kind,market=a['market'],ticker=a['ticker'],yes_label=a['yes_label'],quote_utc=a['quote_utc'],source_sha256=a['source_sha256']) for kind,a in paired]
        val=sides,raw,anchors,last;self.cache[key]=val;return val
def run(data_dir,output,progress=None):
    data=Path(data_dir);out=Path(output);out.mkdir(parents=True,exist_ok=True)
    scores=load(data/'historical-scores.json.gz');payload=load(data/'signed-study.json.gz');rows=payload['rows'];model=Study(scores,payload['anchors'])
    (out/'registration.json').write_text(json.dumps(spec(),indent=2,sort_keys=True)+'\n')
    groups=defaultdict(list)
    for r in rows:
        market=price(r)
        assert (r['control_side']=='YES')==(market>.5) and len(r['quote_source_sha256'])==len(r['settlement_sha256'])==64
        assert r['prior_side'] in ('YES','NO') and ts(r['official_kickoff_utc'])<ts(r['settlement_utc'])
        m,sgn,threshold=label(r);a,h=model.league.by_id[r['game_id']]['ys'];obs=a+h if m=='total' else sgn*(h-a)
        assert (obs>threshold)==(r['settled_native_side']=='YES')
        groups[r['population'],r['deadline'],r['market']].append(r)
    repriced=[]
    for (p,d,m),members in groups.items():
        n=len(members);prior=sum(r['prior_side']==r['settled_native_side'] for r in members);control=sum(r['control_side']==r['settled_native_side'] for r in members)
        repriced.append(dict(population=p,deadline=d,market=m,prior_policy=members[0]['prior_policy'],correct=prior,graded=n,control_correct=control))
    write(out/'repriced.csv',repriced)
    if progress:progress(1,15,'Repriced saved decisions on original contracts')
    locks={}
    for (p,d,m),rr in groups.items():
        if d in ('T-15m exact','T-15m certified'):continue
        h=d.split()[0]
        for r in rr:
            wk=int(r['week']);idx=p,h,wk;first=min(g['kick']-HOURS[h]*3600 for g in scores if g['season']==2026 and int(g['game'].split('_')[1])==wk)
            locks[idx]=min(locks.get(idx,float('inf')),first,ts(r['quote_utc']))
    cards=[];leaders=[];folds=[];held=[];leader_rows=[];checks=[];all_top=[];step=1
    order=sorted(groups,key=lambda k:(k[0],list(HOURS).index(k[1].split()[0]),k[1],k[2]))
    for pop,d,m in order:
        rr=sorted(groups[pop,d,m],key=lambda r:r['game_id']);h=d.split()[0];canonical='T-15m at/before' if pop=='strict' and h=='T-15m' else d
        base=groups[pop,canonical,m]
        def prediction(r):return model.predict(r,locks[pop,h,int(r['week'])])
        v=np.stack([prediction(r)[0] for r in rr]);y=np.array([r['settled_native_side']=='YES' for r in rr]);ck=np.array([r['control_side']=='YES' for r in rr]);inc=np.array([r['prior_side']=='YES' for r in rr]);weekly=ck.copy();idx_by_week={}
        for wk in sorted({int(r['week']) for r in rr}):
            lk=locks[pop,h,wk];past=[r for r in base if int(r['week'])<wk and ts(r['settlement_utc'])<lk];ix=None
            if len(past)>=32:
                bv=np.stack([prediction(r)[0] for r in past]);by=np.array([r['settled_native_side']=='YES' for r in past]);ix=int(np.argmax((bv==by[:,None]).sum(axis=0)))
            idx_by_week[wk]=ix;members=[j for j,r in enumerate(rr) if int(r['week'])==wk]
            if ix is not None:weekly[members]=v[members,ix]
            if d==canonical:folds.append(dict(population=pop,deadline=d,market=m,week=wk,freeze_utc=utc(lk),prior_settled=len(past),last_used_settlement=max((r['settlement_utc'] for r in past),default=''),policy=name(CONFIG[ix]) if ix is not None else 'Fixed shorter payout',held=len(members)))
        mat=np.column_stack((v,weekly));acc=(mat==y[:,None]).sum(axis=0);head=int(np.argmax(acc));full=[name(c) for c in CONFIG]+['Earlier-settled joint-score election'];wins=int(sum(inc==y));n=len(y);nctl=int(sum(ck==y));q=mat[:,head]
        for j,policy in enumerate(full):
            a=mat[:,j];c=int(acc[j])
            cards.append(dict(population=pop,deadline=d,market=m,candidate=policy,correct=c,graded=n,accuracy=round(c/n,8),control_correct=nctl,model_only=int(sum((a==y)&(ck!=y))),control_only=int(sum((a!=y)&(ck==y))),prior_correct=wins,gains_vs_incumbent=int(sum((a==y)&(inc!=y))),losses_vs_incumbent=int(sum((a!=y)&(inc==y))),independent_graded=0))
        ords=sorted(range(len(full)),key=lambda i:(-acc[i],i));seen=set()
        for ix in ords:
            sig=mat[:,ix].tobytes()
            if sig in seen:continue
            seen.add(sig);all_top.append(dict(rank=len(seen),**cards[-len(full)+ix]))
            if len(seen)==5:break
        leaders.append(dict(population=pop,deadline=d,market=m,priced=193 if pop!='strict' else n,graded=n,control_correct=nctl,prior_correct=wins,prior_policy=rr[0]['prior_policy'],challenger_correct=int(acc[head]),challenger=full[head],new_correct=max(wins,int(acc[head])),gains_vs_incumbent=int(sum((q==y)&(inc!=y))),losses_vs_incumbent=int(sum((q!=y)&(inc==y))),weekly_correct=int(sum(weekly==y)),late_fallback=sum(ts(r['quote_utc'])>ts(r['target_utc']) for r in rr),independent_graded=0))
        for i,r in enumerate(rr):
            ballots,probs,anchors,last=prediction(r);weekly_idx=idx_by_week[int(r['week'])]
            ix=head if head<len(CONFIG) else weekly_idx;pyes=float(probs[ix]) if ix is not None else price(r)
            base_item={k:r[k] for k in ('game_id','market','week','ticker','quote_utc','target_utc','quote_source_sha256','settlement_utc','settlement_sha256','yes_label','no_label','control_side','settled_native_side','prior_side','prior_policy')}
            item=dict(**base_item,population=pop,deadline=d,weekly_lock_utc=utc(locks[pop,h,int(r['week'])]),latest_used_score_utc=utc(last),latest_anchor_utc=max((a['quote_utc'] for a in anchors),key=ts,default=''),anchors=json.dumps(anchors,separators=(',',':')),weekly_side='YES' if weekly[i] else 'NO',challenger=full[head],challenger_side='YES' if q[i] else 'NO',challenger_p_yes=round(pyes,10),ordered_votes=np.packbits(ballots,bitorder='big').tobytes().hex())
            held.append(item);side=(q[i] if int(acc[head])>wins else inc[i])
            leader_rows.append(dict(**base_item,population=pop,deadline=d,selected=full[head] if int(acc[head])>wins else r['prior_policy'],side='YES' if side else 'NO',pick=r['yes_label'] if side else r['no_label'],correct=bool(side==y[i]),control_correct=bool(ck[i]==y[i])))
        if m=='winner' and d==canonical:
            step+=1
            if progress:progress(step,15,f'{pop} {d} validated')
    if progress:progress(14,15,'Verifying held scores and future quote exclusion')
    for wk in (1,13):
        changed=[dict(g,ys=[71,2]) if g['season']==2026 and int(g['game'].split('_')[1])>=wk else g for g in scores]
        test=Study(changed,payload['anchors'])
        for pop,d,m in order:
            if pop!='strict' or d in ('T-15m exact','T-15m certified'):continue
            subset=sorted((r for r in groups[pop,d,m] if int(r['week'])==wk),key=lambda r:r['game_id'])
            for r in subset:
                h=d.split()[0];lk=locks[pop,h,wk];orig=model.predict(r,lk);replay=test.predict(r,lk)
                assert np.array_equal(orig[1],replay[1]) and orig[2]==replay[2]
                kind='total' if r['market']!='total' else 'spread';fake=dict(r,market=kind,quote_utc=utc(ts(r['quote_utc'])+30))
                target=test.anchors[r['game_id'],kind];target.append((ts(fake['quote_utc']),True,'future',-1,fake))
                assert test.choose(r)==model.choose(r)
                target.pop();checks.append(len(CONFIG))
    write(out/'scorecards.csv',cards);write(out/'challenger-top-five.csv',all_top);write(out/'leader-comparison.csv',leaders);write(out/'weekly-freezes.csv',folds);write(out/'candidate-fixture-votes.csv.gz',held);write(out/'selected-fixture-picks.csv.gz',leader_rows)
    info=dict(registration_sha256=digest((out/'registration.json').read_bytes()),input_sha256={p.name:digest(p.read_bytes()) for p in sorted(data.glob('*'))},repriced=len(rows),fixture_decisions=len(held),unique_actual_contract_decisions=len(model.cache),historical_score_donors=sum(g['season']<2026 for g in scores),finals_2026=sum(g['season']==2026 for g in scores),scorecards=len(cards),finite_strategies=len(CONFIG),weekly_freezes=len(folds),flipped_held_and_future_score_probability_checks=sum(checks),future_quote_exclusion_checks=len(checks),strict_chronology='All donor score clocks < weekly freeze <= target quote < kickoff. Other market quotes <= target quote; prior target-market quotes >=1 hour earlier.',output_sha256={p.name:digest(p.read_bytes()) for p in sorted(out.glob('*.csv*'))},independent_graded=0)
    (out/'verification.json').write_text(json.dumps(info,sort_keys=True,indent=2)+'\n')
    if progress:progress(15,15,'Held/future outcome mutation tests and return hashes verified')
    return info
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--data',type=Path,required=True);a.add_argument('--out',type=Path,required=True);v=a.parse_args()
    print(json.dumps(run(v.data,v.out,lambda n,t,stage:print(f'{n}/{t} {stage}',flush=True)),sort_keys=True))
