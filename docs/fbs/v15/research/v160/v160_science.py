"""FBS V15 held-week score-tail, adjusted scoring, and online-pool validation."""
import csv
import gzip
import hashlib
import io
import json
import math
import os
import zipfile
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
from tempfile import NamedTemporaryFile

import numpy as np

UTC = timezone.utc
RIDGE = 'ridge2020_local160'
MARKET = 'shorter_gross_ask_payout'
IDS = ('team8', 'team8_half_ask','points8','points8_opponent','past_expanding_pool','past42day_pool')
LANES = (('winner','established'),('spread','certified'),('spread','observed'),('total','certified'),('total','observed'))
PREFIX='v160_'
INPUTS=('targets.jsonl','settlements.jsonl','V15_SOURCE_SCHEDULE.json','VALIDATION_PICKS.csv.gz')
REGISTRY_SHA='fb110b493b7afd9ae759d888b779358be5bd43d999faa57a4cbc37c71b3d1873'


def enc(x):
    return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()

def sha(b):
    return hashlib.sha256(b).hexdigest()

def rows_csv(b):
    return csv.DictReader(io.TextIOWrapper(io.BytesIO(b),encoding='utf-8',newline=''))

def csv_bytes(rows,fields=None):
    f=io.StringIO(newline='');fields=fields or list(dict.fromkeys(k for r in rows for k in r))
    w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(rows)
    return f.getvalue().encode()

@lru_cache(maxsize=40000)
def ts(s):
    t=datetime.fromisoformat(s.replace('Z','+00:00'))
    if t.tzinfo is None:raise ValueError('Unbound date')
    return t.timestamp()

def iso(t):
    return datetime.fromtimestamp(t,UTC).isoformat()

def week(t):
    d=datetime.fromtimestamp(t,UTC)
    return (d-timedelta(days=d.weekday())).replace(hour=0,minute=0,second=0,microsecond=0).timestamp()

def registry(m):
    b=m.get('V160_SCIENCE_REGISTRATION.json')
    if b is None:
        path=Path(__file__).with_name('registration.json')
        if path.is_file():b=path.read_bytes()
        else:b=__loader__.get_data('V160_SCIENCE_REGISTRATION.json')
    if sha(b)!=REGISTRY_SHA:raise ValueError('Unregistered scientific recipe')
    return b

def code_identity():
    p=Path(__file__)
    data=p.read_bytes() if p.is_file() else __loader__.get_data(str(p))
    return sha(data)

def side_probability(t):
    if not t.get('yes_ask') or not t.get('no_ask'):return None
    y,n=Fraction(t['yes_ask']),Fraction(t['no_ask'])
    if not(0<y<=1 and 0<n<=1 and y+n>=1) or ('YES' if y>n else 'NO')!=t['control_side']:raise ValueError('Invalid higher paired ask')
    return float(y/(y+n))

def predicate(t):
    if t['kind']=='total':
        if not t.get('yes_label','').startswith(('Over ','At least ')) or t.get('predicate') not in ('gt','ge','gte','greater_or_equal'):raise ValueError('Unsupported native total')
        return float(Fraction(t['threshold'])),t['predicate']!='gt'
    if {t['yes_team'],t['no_team']}!={t['home'],t['away']}:raise ValueError('Unbound named team')
    if t['kind']=='winner':return 0.,False
    if Fraction(t['yes_handicap'])!=-Fraction(t['no_handicap']) or t.get('predicate') not in ('gt','ge','gte','greater_or_equal'):raise ValueError('Native margin mismatch')
    return -float(Fraction(t['yes_handicap'])),t['predicate']!='gt'

def truth_score(t,h,a):
    line,ge=predicate(t)
    score=h+a if t['kind']=='total' else h-a if t['yes_team']==t['home'] else a-h
    return 'YES' if (score>=line if ge else score>line) else 'NO'

def source_game(s):
    return (s['scheduled_start_utc'],s['game_id'],s['home'],s['away'],int(s['home_score']),int(s['away_score']),s.get('neutral_site'))

def extract(m):
    source=m['V15_SOURCE_SCHEDULE.json'];schedule={str(s['game_id']):s for s in json.loads(source)}
    tlist=[json.loads(l) for l in io.BytesIO(m['targets.jsonl'])]
    targets={t['target_sha256']:t for t in tlist if t['status']=='selected'}
    grades={s['target_sha256']:s for l in io.BytesIO(m['settlements.jsonl']) if (s:=json.loads(l))['settlement_status']=='verified'}
    for h,s in grades.items():
        if h not in targets:raise ValueError('Orphan settlement')
        t=targets[h]
        if any(t[k]!=s[k] for k in ('game_id','target_id','ticker','kind')):raise ValueError('Native settlement identity mismatch')
    clocks=defaultdict(list)
    for h,s in grades.items():
        t=targets[h];g=schedule[t['game_id']]
        if g['status']!='completed' or not g['scheduled_start_utc']:continue
        if not all(str(g.get(k,'')).isdigit() for k in ('home_score','away_score')):continue
        if (t['home'],t['away'])!=(g['home'],g['away']):raise ValueError('Official team binding mismatch')
        if ts(s['settlement_ts'])<=ts(g['scheduled_start_utc']):raise ValueError('Pregame settlement')
        if truth_score(t,int(g['home_score']),int(g['away_score']))!=s['result']:raise ValueError('Official final contradicts binary native outcome')
        clocks[t['game_id']].append(ts(s['settlement_ts']))
    games=[source_game(schedule[gid])+(max(max(stamps),ts(schedule[gid]['scheduled_start_utc'])+7*86400),) for gid,stamps in clocks.items()]
    games.sort(key=lambda g:(ts(g[0]),g[1]))
    base={}
    with gzip.GzipFile(fileobj=io.BytesIO(m['VALIDATION_PICKS.csv.gz'])) as f:
        for r in csv.DictReader(io.TextIOWrapper(f,encoding='utf-8',newline='')):
            if r['policy_id']!=RIDGE:continue
            t=targets.get(r['target_sha256'])
            if not t or t['ticker']!=r['ticker'] or t['target_id']!=r['target_id']:raise ValueError('Saved football projection bound to wrong target')
            if r.get('input_available_utc') and ts(r['input_available_utc'])>ts(t['cutoff_utc']):raise ValueError('Late scientific input')
            if r.get('method')=='direct' and r.get('probability_yes') and r.get('input_available_utc'):
                value=float(r['probability_yes'])
                if not math.isfinite(value) or not 0<=value<=1:raise ValueError('Invalid saved probability')
                base[r['target_sha256']]=(value,r['input_available_utc'])
    return tlist,targets,grades,games,base,schedule

def build_state(history,origin):
    league=history[-272:]
    prior=[g for g in history if ts(g[0])>=origin-365*86400]
    scored=defaultdict(list);teams=defaultdict(list)
    for g in history:
        _,_,h,a,hp,ap,neutral,_=g
        teams[h].append([hp,ap]);teams[a].append([ap,hp])
    for g in prior:
        _,_,h,a,hp,ap,neutral,_=g
        scored[h].append((a,hp,ap));scored[a].append((h,ap,hp))
    # Both arms use the same league location, venue effect, history and shrinkage.
    avg=sum(g[4]+g[5] for g in league)/(2*len(league)) if league else 0.
    venues=[g[4]-g[5] for g in league if g[6] is False]
    advantage=sum(venues)/len(venues) if venues else 0.
    effects={t:(0.,0.) for t in scored}
    states=[]
    for i in range(5):
        nxt={}
        for t,allrows in scored.items():
            arm=allrows[-8:];den=len(arm)+4
            off=sum(a-avg-effects[opp][1] for opp,a,b in arm)/den
            defense=sum(b-avg-effects[opp][0] for opp,a,b in arm)/den
            nxt[t]=(off,defense)
        if i in (0,4):states.append(nxt)
        effects=nxt
    return dict(teams={k:v[-8:] for k,v in teams.items()},counts={t:min(len(v),8) for t,v in scored.items()},
                total=sorted(g[4]+g[5] for g in league),margin=sorted(g[4]-g[5] for g in league),mean=avg,
                advantage=advantage,home_non_neutral_samples=len(venues),effects=states)

def persisted_state(history,origin,code_hash,cache_dir):
    fingerprint=sha(enc([REGISTRY_SHA,code_hash,origin,history]));path=None
    if cache_dir is not None:
        path=Path(cache_dir)/'team_score_folds'/fingerprint[:2]/(fingerprint+'.json')
        if path.is_file():
            doc=json.loads(path.read_bytes())
            if doc['fingerprint']!=fingerprint or sha(enc(doc['state']))!=doc['state_sha256']:raise ValueError('Corrupt cached scoring-state fit')
            return doc['state'],fingerprint,True
    state=build_state(history,origin)
    if path:
        path.parent.mkdir(parents=True,exist_ok=True)
        b=enc(dict(fingerprint=fingerprint,state=state,state_sha256=sha(enc(state))))
        with NamedTemporaryFile(dir=path.parent,delete=False) as out:out.write(b);out.flush();os.fsync(out.fileno());name=out.name
        os.replace(name,path)
    return state,fingerprint,False

def tail(values,line,ge,winner):
    if winner:values=[v for v in values if v!=0]
    return len(values)-(bisect_left if ge else bisect_right)(values,line),len(values)

def base_probabilities(t,state,neutral):
    k=t['kind'];h=t['home'];a=t['away'];yes_home=k=='total' or t['yes_team']==h
    line,ge=predicate(t);tot=k=='total';ls=state['total'] if tot else state['margin'] if yes_home else [-v for v in reversed(state['margin'])]
    sample=state['teams'];n=len(ls);p=[None]*3
    if n>=24 and h in sample and a in sample:
        unit=[]
        for team,sgn in ((h,1 if yes_home else -1),(a,-1 if yes_home else 1)):
            unit.extend((x+y if tot else sgn*(x-y)) for x,y in sample[team])
        hit,m=tail(sorted(unit),line,ge,k=='winner');lh,ln=tail(ls,line,ge,k=='winner')
        if m and ln:p[0]=(hit+5*lh/ln)/(m+5)
    if n>=48 and min(state['counts'].get(h,0),state['counts'].get(a,0))>=2:
        lm=sum(ls)/n
        for i,eff in enumerate(state['effects']):
            home=state['mean']+eff[h][0]+eff[a][1];away=state['mean']+eff[a][0]+eff[h][1]
            advantage=state['advantage'] if neutral is False else 0.
            loc=home+away if tot else (home-away+advantage)*(1 if yes_home else -1)
            hit,_=tail(ls,line-loc+lm,ge,False)
            p[i+1]=(hit+.5)/(n+1)
    return p

def fallback(t,market):
    if market is not None:return market,t['control_side'],'fallback'
    if t['kind']=='winner':return None,('YES' if t['yes_team']==t['home'] else 'NO'),'fallback'
    return None,None,'missing'

def choose(value,backup):
    return (value,'YES' if value>.5 else 'NO','direct') if value is not None else backup

def earlier_weights(past,fold,window):
    usable=[(g,y,ps,settle) for g,y,ps,settle in past if settle<fold and (window is None or settle>=fold-window*86400)]
    if len(usable)<32 or len({r[1] for r in usable})<2:return [.25]*4,len(usable),max((r[3] for r in usable),default=None)
    loss=np.mean([[(v-y)**2 for v in ps] for g,y,ps,settle in usable],axis=0);w=np.exp(-16*(loss-min(loss)));w/=w.sum()
    return w.tolist(),len(usable),max(r[3] for r in usable)

def pool(ps,weight):
    pairs=[(p,w) for p,w in zip(ps,weight) if p is not None]
    if len(pairs)<2:return None
    return sum(p*w for p,w in pairs)/sum(w for _,w in pairs)

def wilson(k,n):
    if not n:return None,None
    z=1.95996398454;s=z*z
    mid=(k+s/2)/(n+s);rad=z*math.sqrt(k*(n-k)/n+s/4)/(n+s)
    return max(0.,mid-rad),min(1.,mid+rad)

def summarize(rows,season,kind,level,pid,eligible):
    ss=[r for r in rows if r['correct'] is not None];n=len(ss);wins=sum(r['correct'] for r in ss)
    ms=[r for r in ss if r['control_correct'] is not None];m=len(ms)
    mc=sum(r['control_correct'] for r in ms);mm=sum(r['correct'] for r in ms)
    only=sum(r['correct'] and not r['control_correct'] for r in ms);co=sum(r['control_correct'] and not r['correct'] for r in ms)
    by=defaultdict(list)
    for r in ms:by[r['held_week_utc']].append(int(r['correct'])-int(r['control_correct']))
    low=high=None
    if len(by)>=5:
        blocks=np.array([(sum(v),len(v)) for _,v in sorted(by.items())]);rng=np.random.default_rng(160);pick=rng.integers(len(by),size=(1000,len(by)));s=blocks[pick].sum(axis=1);low,high=map(float,np.quantile(s[:,0]/s[:,1],[.025,.975]))
    lo,hi=wilson(wins,n);probs=[(r['probability_yes']-(r['result']=='YES'))**2 for r in ss if r['probability_yes'] is not None]
    return dict(competition='FBS',season=season,kind=kind,evidence_level=level,target_id=(rows[0]['target_id'] if rows else ('FBS_NATIVE_WINNER_SETTLEMENT_NO_PRICE_R1' if kind=='winner' else 'V15_T15_'+kind.upper()+'_MAXIMIN_'+level.upper()+'_R1')),policy_id=pid,eligible=eligible,graded=n,correct=wins,wrong=n-wins,accuracy=wins/n if n else None,wilson_low=lo,wilson_high=hi,
                direct=sum(r['method']=='direct' for r in ss),fallback=sum(r['method']=='fallback' for r in ss),missing=sum(r['method']=='missing' and r['result'] in ('YES','NO') for r in rows),
                unsettled_or_void=sum(r['result'] is None for r in rows),matched_n=m,matched_model_correct=mm,matched_market_correct=mc,
                both_correct=mm-only,model_only=only,market_only=co,both_wrong=m-mm-co,net_vs_market=mm-mc,week_blocks=len(by),
                paired_difference_low=low,paired_difference_high=high,probability_n=len(probs),brier=sum(probs)/len(probs) if probs else None,
                additional_correct_for_70=max(0,(7*n+9)//10-wins) if n else None,as_issued=0,replays=n,issue_class='retrospective_reprice')

def exact_mcnemar(a,b):
    n=a+b
    return min(1.,2*sum(math.comb(n,j) for j in range(min(a,b)+1))/2**n) if n else 1.

def gap_rows(tlist,grades):
    out=[]
    for s in ('2024','2025','2026'):
        for k,l in LANES:
            a=[t for t in tlist if str(t['season'])==s and t['kind']==k and t['evidence_level']==l]
            c=Counter(t['status'] for t in a);settled=sum(t['target_sha256'] in grades for t in a)
            out.append(dict(season=s,kind=k,evidence_level=l,fixtures=len(a),selected=c['selected'],settled=settled,by_status=dict(c),missing_reasons=dict(Counter(t['reason'] for t in a if t['status']!='selected'))))
    return out

def historical(cards):
    lookup={(r['season'],r['kind'],r['evidence_level'],r['policy_id']):r for r in cards};out=[]
    for kind,level in LANES:
        for wa in (50,40,30,20,10):
            series=[]
            for pid in (*[PREFIX+x for x in IDS],RIDGE,MARKET):
                a,b=[lookup[(s,kind,level,pid)] for s in ('2024','2025')]
                ok=bool(a['graded'] and b['graded']);w=wa/100
                ac=w*a['accuracy']+(1-w)*b['accuracy'] if ok else None;bp=w*a['common_probability_brier']+(1-w)*b['common_probability_brier'] if ok and a['common_probability_brier'] is not None and b['common_probability_brier'] is not None else None
                series.append(dict(kind=kind,evidence_level=level,weight_2024=wa,weight_2025=100-wa,policy_id=pid,n_2024=a['graded'],n_2025=b['graded'],weighted_accuracy=ac,weighted_brier=bp,rank=None,status='eligible' if ok else 'provisional_missing_season'))
            for n,r in enumerate(sorted([r for r in series if r['weighted_accuracy'] is not None],key=lambda r:(-r['weighted_accuracy'],r['weighted_brier'] if r['weighted_brier'] is not None else float('inf'),r['policy_id'])),1):r['rank']=n
            out.extend(series)
    return out

def products(members,cache_dir=None):
    reg=registry(members);code=code_identity();tlist,targets,grades,games,base,schedule=extract(members)
    weeks=defaultdict(list);past=defaultdict(list);folds=[];allrows=[];grouped=defaultdict(list)
    for t in targets.values():weeks[week(ts(t['cutoff_utc']))].append(t)
    for origin,items in sorted(weeks.items()):
        training=[g for g in games if g[-1]<origin];state,fp,_=persisted_state(training,origin,code,cache_dir)
        train_gids={g[1] for g in training};train_max=max((g[-1] for g in training),default=None);held=[];pool_inputs={};weight_proofs=[]
        assert not train_gids.intersection(t['game_id'] for t in items)
        weights={}
        for lane in LANES:
            for label,window in [('past_expanding_pool',None),('past42day_pool',42)]:
                weight,n,maxsettle=earlier_weights(past[lane],origin,window);weights[(lane,label)]=weight
                weight_proofs.append(dict(kind=lane[0],evidence_level=lane[1],arm=label,weights=weight,common_earlier_settlements=n,latest_eligible_settlement_utc=iso(maxsettle) if maxsettle else None))
        for t in sorted(items,key=lambda t:(ts(t['cutoff_utc']),t['game_id'],t['target_id'])):
            h=t['target_sha256'];lane=(t['kind'],t['evidence_level']);f=t['game_id'];g=schedule[f]
            if (t['home'],t['away'])!=(g['home'],g['away']):raise ValueError('Fixture identity for forecast')
            ask=side_probability(t);fb=fallback(t,ask);ridge,rclock=base.get(h,(None,None));team,p0,p1=base_probabilities(t,state,g.get('neutral_site'))
            ps=[ridge,team,p1,ask];pool_inputs[h]=ps;values=[team,(team+ask)/2 if None not in (team,ask) else None,p0,p1]+[pool(ps,weights[(lane,l)]) for l in IDS[-2:]]
            outcome_free={a:t[a] for a in ('competition','season','game_id','kind','evidence_level','target_id','target_sha256','ticker','home','away','cutoff_utc')};outcome_free['season']=str(t['season'])
            outcome_free.update(held_week_utc=iso(origin),training_state_sha256=fp,registration_sha256=REGISTRY_SHA,issue_class='retrospective_reprice',control_side=t['control_side'])
            arms=[(PREFIX+key,choose(v,fb)) for key,v in zip(IDS,values)]+[(RIDGE,choose(ridge,fb)),(MARKET,(ask,t['control_side'],'direct') if ask is not None else (None,None,'missing'))]
            for pid,(p,side,method) in arms:
                times=[]
                if pid==RIDGE or pid in [PREFIX+i for i in IDS[-2:]]:
                    if rclock:times.append(ts(rclock))
                if pid.startswith(PREFIX) and method=='direct' and train_max is not None:times.append(train_max)
                if ask is not None and (method=='fallback' or pid in [MARKET,PREFIX+IDS[1],PREFIX+IDS[-2],PREFIX+IDS[-1]]):times.append(ts(t['cutoff_utc']))
                if times and max(times)>ts(t['cutoff_utc']):raise ValueError('Future input reached held row')
                held.append(dict(**outcome_free,policy_id=pid,side=side,pick=t['yes_label'] if side=='YES' else t['no_label'] if side=='NO' else None,probability_yes=p,method=method,input_available_utc=iso(max(times)) if times else None))
        seal=sha(enc(held));folds.append(dict(held_week_utc=iso(origin),historical_scores=len(training),train_games_merkle_sha256=sha(enc(sorted(train_gids))),training_state_sha256=fp,latest_admitted_utc=iso(train_max) if train_max else None,held_target_count=len(items),held_decisions=len(held),outcome_free_forecasts_sha256=seal,pool=weight_proofs))
        for r in held:
            h=r['target_sha256'];s=grades.get(h,{});truth=s.get('result');side=r['side'];control=r['control_side']
            r.update(held_forecasts_sha256=seal,result=truth,settlement_utc=s.get('settlement_ts'),correct=side==truth if truth and side else None,control_correct=control==truth if truth and control else None)
            grouped[r['season'],r['kind'],r['evidence_level'],r['policy_id']].append(r);allrows.append(r)
        for t in items:
            h=t['target_sha256'];s=grades.get(h);ps=pool_inputs[h]
            if s and all(x is not None for x in ps):past[(t['kind'],t['evidence_level'])].append((h,s['result']=='YES',ps,ts(s['settlement_ts'])))
    cards=[];gaps=gap_rows(tlist,grades)
    for gap in gaps:
        season,k,l=(gap[i] for i in ['season','kind','evidence_level']);inc={r['target_sha256']:r for r in grouped[season,k,l,RIDGE]}
        for pid in [*[PREFIX+x for x in IDS],RIDGE,MARKET]:
            rows=grouped[season,k,l,pid];c=summarize(rows,season,k,l,pid,gap['selected']);matched=[(r['correct'],inc[r['target_sha256']]['correct']) for r in rows if r['correct'] is not None and inc[r['target_sha256']]['correct'] is not None];a=sum(x and not y for x,y in matched);b=sum(y and not x for x,y in matched)
            c.update(mcnemar_exact_p=exact_mcnemar(c['model_only'],c['market_only']) if c['matched_n'] else None,incumbent_matched=len(matched),incumbent_correct=sum(y for x,y in matched),model_correct_vs_incumbent=sum(x for x,y in matched),model_only_vs_incumbent=a,incumbent_only=b,net_vs_incumbent=a-b,mcnemar_vs_incumbent=exact_mcnemar(a,b) if matched else None);cards.append(c)
    common={}
    for g in gaps:
        lane=tuple(g[k] for k in ['season','kind','evidence_level'])
        maps={pid:{r['target_sha256']:(r['probability_yes'],r['result']=='YES') for r in grouped[(*lane,pid)] if r['correct'] is not None and r['probability_yes'] is not None} for pid in [*[PREFIX+i for i in IDS],RIDGE,MARKET]}
        matched=set.intersection(*(set(m) for m in maps.values()))
        for pid,m in maps.items():common[(*lane,pid)]=(len(matched),sum((m[h][0]-m[h][1])**2 for h in sorted(matched))/len(matched) if matched else None)
    for c in cards:c['common_probability_n'],c['common_probability_brier']=common[tuple(c[k] for k in ['season','kind','evidence_level','policy_id'])]
    transfers=[]
    for c in cards:
        if not c['policy_id'].startswith(PREFIX):continue
        qualified=bool(c['graded'] and c['matched_n'])
        transfers.append(dict(**{k:c[k] for k in ('season','kind','evidence_level','target_id','policy_id','graded','correct','wrong','accuracy','direct','fallback','missing','matched_n','net_vs_market','model_only','market_only','mcnemar_exact_p','paired_difference_low','paired_difference_high','net_vs_incumbent','model_only_vs_incumbent','incumbent_only','mcnemar_vs_incumbent','brier','probability_n','common_probability_n','common_probability_brier')},trial_family='FBS_V15_CHRONOLOGICAL_TEAM_SCORES_AND_POOLS_R1',receiving_sport='FBS',local_disposition=('unavailable' if not qualified else 'positive_vs_both' if min(c['net_vs_market'],c['net_vs_incumbent'])>0 else 'no_joint_gain'),promotion='unpromoted',scope='retrospective_validation',exposure='current_season_selection_exposed' if c['season']=='2026' else 'earlier_validation'))
    result={'V160_TRANSFER.json':enc(dict(registered_trials=6,donor=json.loads(reg)['donor'],registry_sha256=REGISTRY_SHA,statistical_unit='identical native target and football fixture within each market/evidence lane',training_accuracy_reported=False,results=transfers)),'V160_SCIENCE_REGISTRATION.json':reg,'V160_VALIDATION_SCORECARDS.csv':csv_bytes(cards),'V160_VALIDATION_PICKS.csv.gz':gzip.compress(csv_bytes(allrows),mtime=0),'V160_FOLD_RECEIPTS.json.gz':gzip.compress(enc(folds),mtime=0),'V160_HISTORICAL_RANKING.csv':csv_bytes(historical(cards)),'V160_TARGET_COVERAGE.json':enc(gaps)}
    receipt=dict(schema='fbs.v160.validation_receipt.1',source_sha256={k:sha(members[k]) for k in INPUTS},code_sha256=code,registration_sha256=REGISTRY_SHA,scored_fixtures_with_mature_clock=len(games),retained_saved_direct_probabilities=len(base),score_availability_evidence='Official final with agreeing timestamped native settlement and seven-day maturity. Official first-publication time of the exact final score is not archived for every fixture.',scientific_trials=6,comparison_policies=[RIDGE,MARKET],graded_training_rows_reported=0,held_weeks=len(folds),held_decisions=len(allrows),settled_source_targets=len(grades),outputs={k:sha(v) for k,v in result.items()},clock_rule='Strictly earlier than Monday 00:00 UTC; official final paired with native confirmation, then seven-day maturity floor. Higher ask control requires two proven quotes.',uncertainty='Wilson 95%; paired weekly block bootstrap, exact two-sided McNemar on discordances. Multiple descriptive comparisons are selection exposed.',historical_primary='provisional; annual ranking requires both target seasons',competitions=['FBS'],issue_class='retrospective validation replay',actual_as_issued=0)
    result['V160_SCIENCE_RECEIPT.json']=enc(receipt)
    return result

if __name__=='__main__':
    import argparse
    a=argparse.ArgumentParser();a.add_argument('archive');a.add_argument('output');a.add_argument('--cache-dir');x=a.parse_args();dest=Path(x.output);dest.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(x.archive) as z:members={n:z.read(n) for n in z.namelist() if n in INPUTS}
    result=products(members,x.cache_dir)
    for k,d in result.items():(dest/k).write_bytes(d)
    print(result['V160_SCIENCE_RECEIPT.json'].decode())
