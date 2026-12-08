"""Evaluate registered football context and earlier-settled disagreement policies on signed FBS targets."""
import csv
import gzip
import io
import json
import math
import hashlib
import re
import unicodedata
from collections import defaultdict, Counter
from datetime import datetime, timezone, timedelta
import numpy as np

GROUPS = ('pace', 'explosive', 'retention', 'quarterbacks', 'incoming')
MARKETS = ('winner', 'spread', 'total')
R = 'NBA full earlier-season single choice'
def blob(j):
    return (json.dumps(j, sort_keys=True, separators=(',', ':'), allow_nan=False)+'\n').encode()
def readrows(b):
    return csv.DictReader(io.StringIO(gzip.decompress(b).decode()))
def csvbytes(rows):
    if not rows: return b''
    out=io.StringIO(newline='')
    writer=csv.DictWriter(out, fieldnames=list(rows[0]),lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue().encode()
def clock(s):
    if not s: return None
    return datetime.fromisoformat(s.replace('Z','+00:00')).timestamp()
def week(t):
    d=datetime.fromtimestamp(t, timezone.utc)
    return (d-timedelta(days=d.weekday())).replace(hour=0,minute=0,second=0,microsecond=0).timestamp()
def yn(p):return 'YES' if p>=0.5 else 'NO'
def name(s):
    s=unicodedata.normalize('NFKD',s or '').encode('ascii','ignore').decode().lower()
    return re.sub('[^a-z0-9]','',s)
def probability(p):
    try: v=float(p)
    except (ValueError,TypeError):return None
    return v if math.isfinite(v) and 0<=v<=1 else None

def prepare(m):
    accepted={s['target_sha256']:s for s in map(json.loads,m['settlements.jsonl'].splitlines()) if s['settlement_status']=='verified' and s['result'] in ('YES','NO')}
    picks={r['target_sha256']:r for r in readrows(m['VALIDATION_PICKS.csv.gz']) if r['policy_id']=='ridge2020_local160'}
    prior=[]; exact=[]; native={}; winner={}; settlements={}
    def ident(r):return (str(r['game_id']),r['kind'],r['ticker'],clock(r['cutoff_utc']))
    for r in map(json.loads,m['targets.jsonl'].splitlines()):
        h=r['target_sha256'];s=accepted.get(h);p=picks.get(h)
        if not s or not p or r['status']!='selected':continue
        c=clock(r['cutoff_utc'])
        if clock(r['scheduled_start_utc'])-c!=900:raise ValueError('Unverified kickoff offset')
        if any(str(r[k])!=str(s[k]) for k in ['game_id','kind','ticker','target_id']):raise ValueError('Settlement binding')
        pp=probability(p['probability_yes']) if p.get('input_available_utc') and clock(p['input_available_utc'])<=c else None
        settled=clock(s['settlement_ts'])
        if settled<=c:raise ValueError('Settlement clock precedes cutoff')
        row=dict(r,game_id=str(r['game_id']),prob=pp,result=s['result'],fixed=p['side'],market=r['kind'],cut=c,week=week(c),settled=settled,control=r.get('control_side') or '',transfer=p['side'],transfer_direct=False)
        key=ident(r);native[key]=row;settlements[key]=settled
        if r['kind']=='winner':winner[(str(r['game_id']),c)]=row
        year=int(r['season'])
        if year==2025 and (r['kind']=='winner' or r['evidence_level']=='observed'):prior.append(row)
        if year==2026 and (r['kind']=='winner' or r['evidence_level']=='certified'):exact.append(dict(row,population='exact native / established winner'))
    provider={(r['game_id'],r['kind'],r['ticker']):r for r in readrows(m['V168_PROVIDER_TARGETS.csv.gz']) if r['status']=='selected'}
    transfers={}
    for r in readrows(m['archive-reprice-leader-decisions.csv.gz']):
        if r['family']==R and r['track']=='chosen on 2025 registered source results':
            k=(r['population'],r['game_id'],r['market'],r['ticker'])
            if k in transfers:raise ValueError('Duplicate transfer vote')
            transfers[k]=r
    held=[]
    combined='latest available including cached native'
    for t in readrows(m['archive-reprice-targets.csv.gz']):
        k=ident(t); c=k[-1]; pop=t['population'];n=native.get(k);p=provider.get(k[:3])
        if t.get('quote_utc') and clock(t['quote_utc'])>c:raise ValueError('Quote after cutoff')
        if p and clock(p['cutoff_utc'])!=c:p=None
        original=winner.get((k[0],c)) if t['kind']=='winner' else None
        if (pop=='provider observed' or t['source']=='The Odds API Kalshi observed') and p:
            pp=probability(p['fixed_probability_yes']) if p.get('fixed_forecast_utc') and clock(p['fixed_forecast_utc'])<=c else None
        elif n:pp=n['prob']
        elif original and original['prob'] is not None and original.get('yes_team')!=t.get('yes_team'):
            pp=1-original['prob']
        else:pp=None
        vote=transfers[(pop,k[0],k[1],k[2])]
        if vote['result']!=t['result']:raise ValueError('Changed payoff')
        held.append(dict(t,market=t['kind'],season=2026,cut=c,week=week(c),settled=settlements.get(k),prob=pp,fixed=t['fixed_side'],control=t['control_side'],transfer=vote['side'],transfer_direct=vote['direct']=='1'))
    for r in exact:
        vote=transfers.get((combined,r['game_id'],r['kind'],r['ticker']))
        if vote and vote['result']==r['result']:
            r.update(transfer=vote['side'],transfer_direct=vote['direct']=='1')
        # The combined winner can be bound to the complementary team; translate its signed vote explicitly.
        elif r['kind']=='winner':
            t=next((x for x in held if x['population']==combined and x['game_id']==r['game_id'] and x['kind']=='winner' and x['cut']==r['cut']),None)
            if t and t.get('yes_team') in (r['home'],r['away']) and r.get('yes_team') in (r['home'],r['away']):
                flip=t['yes_team']!=r['yes_team']; side=t['transfer']
                if (r['result']==t['result'])==flip:raise ValueError('Outright contract orientation')
                r.update(transfer=('NO' if side=='YES' else 'YES') if flip else side,transfer_direct=t['transfer_direct'])
    return sorted(prior,key=lambda r:(r['cut'],r['game_id'])),held+exact

def covariates(context, rows):
    roster=context['roster']['editions']; play=context.get('plays',{}).get('editions',{})
    for year,e in roster.items():e['_teams']={name(k):v for k,v in e['teams'].items()}
    for year,e in play.items():
        for k in ('offense','defense'):e['_'+k]={name(n):v for n,v in e[k].items()}
    for r in rows:
        year=str(r['season']);h=name(r['home']);a=name(r['away'])
        ro=roster.get(year,{});pl=play.get(year,{});vals={}
        if pl and clock(pl['source_utc'])<=r['cut']:
            def pieces(t):
                o=pl['_offense'].get(t);d=pl['_defense'].get(t)
                if not o or not d or min(o['games'],d['games'],o['plays'],d['plays'])<=0:return None
                return (o['plays']/o['games'],d['plays']/d['games'],o['explosive']/o['plays'],d['explosive']/d['plays'])
            hh=pieces(h);aa=pieces(a)
            if hh and aa:
                vals['pace']=[(hh[0]+aa[1])/2,(aa[0]+hh[1])/2]
                vals['explosive']=[(hh[2]+aa[3])/2,(aa[2]+hh[3])/2]
        if ro and clock(ro['source_utc'])<=r['cut']:
            hh=ro['_teams'].get(h);aa=ro['_teams'].get(a)
            if hh and aa:
                for g,n,d in [('retention','retained','athletes'),('quarterbacks','returning_quarterbacks','quarterbacks'),('incoming','elsewhere','athletes')]:
                    if min(hh[d],aa[d])>0:vals[g]=[hh[n]/hh[d],aa[n]/aa[d]]
        orient=1 if r['kind']=='total' or r.get('yes_team')==r['home'] else -1
        r['x']={k:[(v[0]+v[1])/2,orient*(v[0]-v[1])] for k,v in vals.items()}
def plans(active):
    full=tuple(g for g in GROUPS if g in active)
    out={'calibration':(), 'all available':full}
    for title,gs in [('roster only',GROUPS[2:]),('play only',GROUPS[:2])]:
        if all(g in full for g in gs):out[title]=tuple(gs)
    for g in full:out[g+' only']=(g,);out['remove '+g]=tuple(x for x in full if x!=g)
    return out
def design(r,gs):
    if r['prob'] is None or any(g not in r['x'] for g in gs):return None
    p=min(1-1e-6,max(1e-6,r['prob']))
    return np.asarray([x for g in gs for x in r['x'][g]],float),math.log(p/(1-p))
def fit(train,gs):
    xy=[(a,r['result']=='YES') for r in train if (a:=design(r,gs)) is not None]
    if len(xy)<40:return None
    x=np.array([a[0] for a,y in xy]);offset=np.array([a[1] for a,y in xy]);truth=np.asarray([y for a,y in xy],float)
    mu=x.mean(axis=0);sd=x.std(axis=0);sd=np.where(sd>1e-9,sd,1.)
    X=np.column_stack((np.ones(len(x)),(x-mu)/sd));w=np.zeros(X.shape[1]);ridge=np.eye(len(w))*8.
    for i in range(50):
        p=1/(1+np.exp(-np.clip(offset+X@w,-40,40)));grad=X.T@(p-truth)+ridge@w;h=(X.T*(p*(1-p)))@X+ridge
        dx=np.linalg.solve(h,grad);w-=dx
        if np.max(np.abs(dx))<1e-8:break
    else:raise ArithmeticError('Unconverged regularized calibration')
    return mu,sd,w
def calibrated(r,gs,model):
    dat=design(r,gs)
    if model is None or dat is None:return None
    x,o=dat;mu,sd,w=model
    logit=float(o+w[0]+((x-mu)/sd)@w[1:])
    return 1/(1+math.exp(-min(40,max(-40,logit))))
def decision(r,gs,model):
    p=calibrated(r,gs,model)
    return (yn(p),True) if p is not None else (r['fixed'],False)
def interval(k,n):
    if not n:return [None,None]
    z=1.959964;mid=(k+z*z/2)/(n+z*z);d=z*math.sqrt(k*(n-k)/n+z*z/4)/(n+z*z)
    return [round(mid-d,6),round(mid+d,6)]
def add_card(rows,preds,cohort,kind,method,meta,cardlist,decisionlist):
    good=paired=mg=kg=both=model_only=market_only=wrong=direct=changed=0;weeks=defaultdict(lambda:[0,0]);change=[]
    for r,(p,applied) in zip(rows,preds,strict=True):
        if p not in ('YES','NO'):raise ValueError('Unknown side')
        hit=p==r['result'];good+=int(hit);direct+=int(applied);changed+=int(p!=r['fixed']);c=r['control']
        if c in ('YES','NO'):
            paired+=1;control_hit=c==r['result']; mg+=int(hit);kg+=int(control_hit);both+=int(hit and control_hit);model_only+=int(hit and not control_hit);market_only+=int(control_hit and not hit);wrong+=int(not(hit or control_hit))
            weeks[r['week']][0]+=int(hit)-int(control_hit);weeks[r['week']][1]+=1
        decisionlist.append([cohort,kind,method,r['game_id'],r['ticker'],p,int(applied),r['fixed'],c,r['result']])
    n=len(rows);lo,hi=interval(good,n);bounds=[None,None]
    if len(weeks)>1:
        blocks=np.array(list(weeks.values()));rng=np.random.default_rng(169);b=blocks[rng.integers(0,len(blocks),size=(1999,len(blocks)))].sum(axis=1);bounds=[round(float(z),6) for z in np.percentile(b[:,0]/b[:,1],[2.5,97.5])]
    row=dict(population=cohort,market=kind,policy=method,study=meta,correct=good,graded=n,direct=direct,fallback=n-direct,changed_fixed=changed,matched_n=paired,matched_model=mg,matched_kalshi=kg,both_correct=both,model_only=model_only,kalshi_only=market_only,both_wrong=wrong,wilson_low=lo,wilson_high=hi,paired_weeks=len(weeks),paired_low=bounds[0],paired_high=bounds[1],extra_for_70=max(0,(7*n+9)//10-good))
    cardlist.append(row);return row

def votes(r,default,mode):
    b=r['fixed'];t=r['transfer'] if mode!='omit' else b;c=r['control'] if r['control'] in ('YES','NO') else b
    origin=b if default=='fixed' else c
    alt='NO' if origin=='YES' else 'YES'
    pattern=(t==b,c==b) if mode=='full' else (c==b,) if mode=='omit' else ()
    return origin,alt,pattern,len(set((b,t,c)))>1
def sequential(rows,head,mode,strength):
    h=defaultdict(lambda:[0,0]);out={};nominal=sorted(rows,key=lambda r:r['cut'])
    trusted=sorted((r for r in rows if r['settled'] is not None),key=lambda r:r['settled']);idx=0
    for wk in sorted({r['week'] for r in rows}):
        while idx<len(trusted) and trusted[idx]['settled']<wk:
            r=trusted[idx];idx+=1
            if r['cut']>=wk: raise ValueError('Settlement clock precedes decision')
            origin,alt,p,conflict=votes(r,head,mode)
            if conflict:
                h[p][0]+=int(r['result']==alt);h[p][1]+=int(r['result']==origin)
        for r in nominal:
            if r['week']!=wk:continue
            origin,alt,p,conflict=votes(r,head,mode);w,l=h[p]
            flip=conflict and (3*w+strength>3*l+2*strength)
            out[r['game_id']]=(alt if flip else origin, bool(conflict and w+l>0))
    return [out[r['game_id']] for r in rows]
def evaluate(members, forecast_zip, context_bytes, on_progress=None):
    ctx=json.loads(context_bytes);pre,allheld=prepare(members);covariates(ctx,pre+allheld)
    cards=[];ledger=[];models={};chosen={};cv=[];ablation=[];briers=[];featurefolds=[];datasets=[]
    degree=sorted({(r['population'],r['kind']) for r in allheld})
    for label,kind in degree:
        rows=sorted((r for r in allheld if r['population']==label and r['kind']==kind),key=lambda r:(r['cut'],r['game_id']))
        if len({r['game_id'] for r in rows})!=len(rows):raise ValueError('Duplicate fixture')
        datasets.append((label,kind,rows))
    first=min(r['cut'] for r in allheld);available={g for g in GROUPS if any(g in r['x'] for r in pre) and any(g in r['x'] for r in allheld)}
    recipes=plans(available)
    # Recipe count includes the two input reference policies and registered sensitivities.
    total=len(MARKETS)*len(recipes)+len(datasets)*(len(recipes)+1+3+10);done=0
    def progress(description):
        nonlocal done
        done+=1
        if on_progress:on_progress(done,total,description)
    for kind in MARKETS:
        prev=[r for r in pre if r['kind']==kind and r['settled']<first]
        if not prev:raise ValueError('Missing season for '+kind)
        weeks=sorted({r['week'] for r in prev})
        for policy,gs in recipes.items():
            frozen=fit(prev,gs);models[kind,policy]=frozen
            correct=direct=0
            for wk in weeks:
                train=[r for r in prev if r['settled']<wk];held=[r for r in prev if r['week']==wk];trained=fit(train,gs)
                if any(r['cut']>=wk for r in train):raise ValueError('Clock leakage')
                for r in held:
                    side,used=decision(r,gs,trained);correct+=int(side==r['result']);direct+=int(used)
            cv.append(dict(market=kind,policy=policy,prior=2025,correct=correct,graded=len(prev),direct=direct,features=list(gs)))
            progress('2025 earlier-week selection / '+kind+' / '+policy)
        candidates=[r for r in cv if r['market']==kind]
        chosen[kind]=min(candidates,key=lambda r:(-r['correct'],-r['direct'],len(r['features']),r['policy']))['policy']
        featurefolds.append(dict(market=kind,weeks=len(weeks),earliest_2026_cutoff=datetime.fromtimestamp(first,timezone.utc).isoformat(),latest_2025_settlement=datetime.fromtimestamp(max(r['settled'] for r in prev),timezone.utc).isoformat(),previous_rows=len(prev)))
    for label,kind,rows in datasets:
        reference_preds={}
        for policy in [*recipes,'2025-selected context']:
            use=chosen[kind] if policy=='2025-selected context' else policy
            probs=[calibrated(r,recipes[use],models[kind,use]) for r in rows]
            pr=[(yn(p),True) if p is not None else (r['fixed'],False) for r,p in zip(rows,probs)]
            reference_preds[policy]=pr
            direct=[(r,p) for r,p in zip(rows,probs) if p is not None]
            n=len(direct)
            briers.append(dict(population=label,market=kind,policy=policy,direct_probabilities=n,model_brier=round(sum((p-float(r['result']=='YES'))**2 for r,p in direct)/n,8) if n else None,fixed_brier_same_rows=round(sum((r['prob']-float(r['result']=='YES'))**2 for r,p in direct)/n,8) if n else None))
            add_card(rows,pr,label,kind,policy,'football context',cards,ledger);progress(label+' / '+kind+' / '+policy)
        full=reference_preds['all available']
        for other,pr in reference_preds.items():
            if not (other.startswith('remove ') or other=='calibration'):continue
            pairs=[(r,f[0],q[0]) for r,f,q in zip(rows,full,pr) if f[1] and q[1]]
            ablation.append(dict(population=label,market=kind,comparison=other,direct_intersection=len(pairs),full_correct=sum(r['result']==a for r,a,b in pairs),comparison_correct=sum(r['result']==b for r,a,b in pairs),full_only=sum(r['result']==a and a!=b for r,a,b in pairs),comparison_only=sum(r['result']==b and a!=b for r,a,b in pairs)))
        for method,pr in [('Fixed football',[(r['fixed'],True) for r in rows]),('2025-selected NBA transfer',[(r['transfer'],r['transfer_direct']) for r in rows]),('Kalshi with unpaired fixed fallback',[(r['control'] if r['control'] in ('YES','NO') else r['fixed'],r['control'] in ('YES','NO')) for r in rows])]:
            add_card(rows,pr,label,kind,method,'input reference',cards,ledger);progress(label+' / '+kind+' / '+method)
        for default in ['fixed','market']:
            for strength,mode in [(2,'full'),(8,'full'),(24,'full'),(8,'pooled'),(8,'omit')]:
                method=f'{default} default / {mode} / prior {strength}'
                add_card(rows,sequential(rows,default,mode,strength),label,kind,method,'earlier-settled disagreements',cards,ledger);progress(label+' / '+kind+' / '+method)
    assert done==total
    fields=['population','market','policy','game_id','ticker','side','direct','fixed','kalshi','result']
    csvbuf=io.StringIO(newline='');w=csv.writer(csvbuf,lineterminator='\n');w.writerow(fields);w.writerows(ledger)
    choices={f'{a} / {b}':max((r for r in cards if r['population']==a and r['market']==b and r['study']!='input reference'),key=lambda r:(r['correct'],r['direct'],r['policy'])) for a,b,_ in datasets}
    stats={'selected_on_2025':chosen,'best_observed_in_new_tests':choices,'active_groups':sorted(available),'base_refits':0,'scorecards':len(cards),'held_decisions':len(ledger),'folds':featurefolds,'eligible_sources':[{k:v for k,v in e.items() if k not in ['teams','_teams','offense','defense','_offense','_defense']} for c in ('roster','plays') for e in ctx.get(c,{}).get('editions',{}).values()],'source_errors':ctx.get('plays',{}).get('errors',{}),'population_coverage':[{ 'population':label,'market':k,'graded':len(rr),'authenticated_prior_learning_clocks':sum(r['settled'] is not None for r in rr),'fixed_probabilities':sum(r['prob'] is not None for r in rr),'group_available':{g:sum(g in r['x'] for r in rr) for g in GROUPS}} for label,k,rr in datasets]}
    return {'football-context-summary.json':blob(stats),'football-context-scorecards.csv':csvbytes(cards),'football-context-ablations.csv':csvbytes(ablation),'football-context-brier.csv':csvbytes(briers),'football-prior-selection.json':blob(cv),'football-context-decisions.csv.gz':gzip.compress(csvbuf.getvalue().encode(),mtime=0,compresslevel=6)}
