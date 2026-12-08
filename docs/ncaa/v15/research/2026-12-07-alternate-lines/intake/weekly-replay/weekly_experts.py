"""Replay the preregistered family-weighted experts on the public NCAA contract ledgers."""
import argparse
import csv
import gzip
import hashlib
import io
import json
import math
from fractions import Fraction
from collections import Counter,defaultdict
from datetime import datetime,timedelta
from pathlib import Path
from zoneinfo import ZoneInfo
def moment(s):
    return datetime.fromisoformat(s.replace('Z','+00:00'))
def read(path):
    with gzip.open(path,'rt') as f:
        return list(csv.DictReader(f))
def write(path,rows):
    f=io.StringIO(newline='')
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    data=f.getvalue().encode()
    path.write_bytes(gzip.compress(data,mtime=0) if path.suffix=='.gz' else data)
def week(ts):
    pt=ts.astimezone(ZoneInfo('America/Los_Angeles'))
    return (pt-timedelta(days=pt.weekday())).replace(hour=0,minute=0,second=0,microsecond=0)
def interval(c,n):
    z=1.95996398454;p=c/n;d=1+z*z/n
    mid=(p+z*z/(2*n))/d;term=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return [round(mid-term,6),round(mid+term,6)]
RATES=(0,.125,.25,.5)
RULES=[(w,e)for w in ('expanding','discount4')for e in RATES]
NAMES=[w+'_'+str(e) for w,e in RULES]+['prior_settled_selector']
PRIMARY=2
def study(l,decision_file,prior_file,choice_file,reg,out,native_file,provider_file):
    family=dict(reg['families'])
    if l=='ncaaw':family.pop('component_2')
    experts=[(name,1/len(es)) for es in family.values() for name in es]
    prior={}
    for r in read(prior_file):
        if r['method'] not in family['paired_score_errors']+family['prior_tournament'] or r['route']!='direct':
            continue
        if not r['direct_latest_input'] or moment(r['direct_latest_input'])>moment(r['cutoff']):
            continue
        prior[r['game_id'],r['market'],r['evidence'],r['contract'],moment(r['cutoff']),r['method']]=r['pick']
    settled=defaultdict(set)
    for r in read(choice_file):
        if r['method']=='weekly_four_choice' and r['settled_at'] and moment(r['settled_at'])>moment(r['cutoff']):
            settled[r['game_id'],r['market'],r['ticker'],moment(r['cutoff']),r['actual']].add(moment(r['settled_at']))
    native={v['game_id']:v for v in read(native_file)}
    with provider_file.open() as h:provider={(v['game_id'],v['market']):v for v in csv.DictReader(h)}
    def same_terms(g,m,t):
        n=native.get(g,{});p=provider.get((g,m),{})
        if not t or m=='winner' or t!=n.get(m+'_ticker') or t!=p.get('ticker') or p.get('native_identity_class')!='same native ticker on both provider legs':
            return False
        for direction in ('yes','no'):
            term,strike=p[direction+'_label'].rsplit(' ',1)
            if m=='spread':
                if term!=n['spread_'+direction+'_team'] or Fraction(strike)!=Fraction(n['spread_'+direction+'_handicap']):return False
            elif term!=('Over' if direction=='yes' else 'Under') or Fraction(strike)!=Fraction(n['total_threshold']):return False
        return True
    rows=read(decision_file);groups=defaultdict(list)
    for z in rows:
        g,m,e,t=z['game_id'],z['market'],z['evidence'],z['ticker']
        cut=moment(z['cutoff']);ctl=z['control']==z['positive'];act=z['actual']==z['positive']
        stamp=settled.get((g,m,t,cut,z['actual']),set()) if e!='provider_observed' or same_terms(g,m,t) else set()
        archive=json.loads(z['archive_vote_and_last_input'])
        votes=[];availability=[]
        for name,_ in experts:
            pick=None
            if name in archive:
                val,ts=archive[name]
                assert moment(ts)<=cut
                pick=val
            else:pick=prior.get((g,m,e,t,cut,name))
            if pick is not None:assert pick in (z['positive'],z['negative'])
            votes.append(ctl if pick is None else pick==z['positive']);availability.append(pick is not None)
        groups[m,e].append(dict(g=g,t=t,cut=cut,freeze=week(cut),settled=next(iter(stamp)) if len(stamp)==1 else None,
            ctl=ctl,act=act,positive=z['positive'],negative=z['negative'],votes=votes,available=availability))
    cards=[];locks=[];decisions=[]
    for (m,e),events in sorted(groups.items()):
        weekly=defaultdict(list);graded=[];counter=defaultdict(Counter)
        for r in events:weekly[r['freeze']].append(r)
        for freeze,batch in sorted(weekly.items()):
            past=[r for r in graded if r['settled'] and r['settled']<freeze and r['freeze']<freeze]
            assert all(r['cut']<freeze for r in past)
            recent=max((r['settled'].isoformat() for r in past),default='')
            pre=Counter()
            for r in past:
                for k,pick in enumerate(r['fixed']):pre[k]+=int(pick==r['act'])
            order=[PRIMARY]+[i for i in range(8)if i!=PRIMARY]
            idx=max(order,key=lambda i:pre[i]) if len(past)>=25 else PRIMARY
            weights=[]
            for w,eta in RULES:
                delta=[0. for _ in experts]
                for r in past:
                    weeks=(freeze.date()-r['freeze'].date()).days/7
                    mult=1. if w=='expanding' else 2**(-weeks/4)
                    for j,v in enumerate(r['votes']):delta[j]+=mult*(int(v==r['act'])-int(r['ctl']==r['act']))
                logs=[math.log(b)+eta*x for (_,b),x in zip(experts,delta)]
                shift=max(logs);raw=[math.exp(v-shift) for v in logs];den=math.fsum(raw)
                weights.append([v/den for v in raw])
            for k,ww in enumerate(weights):
                locks.append(dict(league=l,market=m,evidence=e,freeze=freeze.isoformat(),candidate=NAMES[k],held=len(batch),prior_known=len(past),
                    maximum_prior_settlement=recent,selector_choice=NAMES[idx],expert_order=json.dumps([a for a,b in experts],separators=(',',':')),
                    weights=json.dumps([round(v,14) for v in ww],separators=(',',':'))))
            for r in batch:
                fixed=[]
                for ww in weights:
                    share=math.fsum(w for w,v in zip(ww,r['votes']) if v)
                    fixed.append(r['ctl'] if abs(share-.5)<1e-12 else share>.5)
                r['fixed']=fixed
                outs=fixed+[fixed[idx]]
                for k,pick in enumerate(outs):
                    c=counter[k];c['n']+=1;c['c']+=pick==r['act'];c['k']+=r['ctl']==r['act']
                    c['m']+=pick==r['act'] and pick!=r['ctl'];c['b']+=pick!=r['act'] and pick!=r['ctl']
                    c['a']+=any(r['available']);c['f']+=bool(past);c['d']+=pick!=r['ctl']
                decisions.append(dict(league=l,game_id=r['g'],market=m,evidence=e,ticker=r['t'],cutoff=r['cut'].isoformat(),
                    positive=r['positive'],negative=r['negative'],control=r['positive'] if r['ctl'] else r['negative'],
                    actual=r['positive'] if r['act'] else r['negative'],settled_at=r['settled'].isoformat() if r['settled'] else '',
                    held_freeze=freeze.isoformat(),prior_known=len(past),maximum_prior_settlement=recent,
                    available_experts=sum(r['available']),selector=NAMES[idx],positive_bitmaps=''.join(str(int(x))for x in outs)))
            graded.extend(batch)
        for i,n in enumerate(NAMES):
            c=counter[i];assert c['c']-c['k']==c['m']-c['b'] and c['m']+c['b']==c['d']
            cards.append(dict(league=l,market=m,evidence=e,rule=n,correct=c['c'],graded=c['n'],control_correct=c['k'],model_only=c['m'],kalshi_only=c['b'],
                different_from_control=c['d'],any_direct_expert=c['a'],no_direct_expert=c['n']-c['a'],earlier_settlement_in_training=c['f'],
                eligible_native_settlement=sum(bool(r['settled']) for r in events),wilson95=interval(c['c'],c['n']),needed_for_70=max(0,math.ceil(7*c['n']/10)-c['c'])))
    write(out/(l+'-weekly-scorecards.csv'),cards);write(out/(l+'-weekly-decisions.csv.gz'),decisions);write(out/(l+'-weekly-weights.csv.gz'),locks)
    return len(cards),len(decisions)*len(NAMES),len(locks)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('registration','decisions','prior','choices','out','native','provider'):p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--division',choices=('ncaam','ncaaw'),required=True)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True);print(study(a.division,a.decisions,a.prior,a.choices,json.loads(a.registration.read_text()),a.out,a.native,a.provider))
