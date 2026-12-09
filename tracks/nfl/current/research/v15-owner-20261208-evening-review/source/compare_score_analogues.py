"""Recount published policies and new NFL analogues from the native fixture decisions."""
import csv
import gzip
import hashlib
import io
import json
from collections import defaultdict
from pathlib import Path

from score_analogues import History,calculate,configurations,dt,load,name,utc,write_csv

def rows(path):
    reader=gzip.open if path.suffix=='.gz' else open
    with reader(path,'rt',newline='') as f: return list(csv.DictReader(f))

def cohort(row):
    h=row['horizon'];m=row['market'];d=row['design'];lane=row['lane']
    if h=='T-15m' and d=='strict':
        return {'observed':'T-15m at/before','exact':'T-15m exact','certified':'T-15m certified'}.get(lane)
    if h!='T-15m' and (d,lane)==(('winner ticket strict','actual') if m=='winner' else ('strict','observed')):
        return h
    return None

def compare(public_cutoffs,research_dir):
    p=Path(public_cutoffs);out=Path(research_dir)
    graded=rows(out/'held-decisions.csv.gz')
    current={};enc=defaultdict(dict)
    for r in graded:
        key=r['deadline'],r['market'];gid=r['game_id'];current[key,gid]=r
        for i,vote in enumerate(r['ordered_votes']):
            enc[key,i][gid]=vote=='1'
    all_candidates=defaultdict(list)
    for r in rows(out/'scorecards.csv'):
        key=r['deadline'],r['market'];roster=[name(c) for c in configurations(r['market'])]+['Earlier-settled weekly election']
        i=roster.index(r['policy']);tags=r['policy'].split(' | ')
        profile='Earlier-settled election of the discrete score analogues' if len(tags)<2 else 'Prior football scores, '+tags[0]+', '+', '.join(tags[1:])
        all_candidates[key].append((1,i,r['policy'],r,enc[key,i],profile,'Historical NFL discrete score analogues'))
    archived=defaultdict(dict)
    for r in rows(p/'error-game-picks.csv.gz'):
        d=cohort(r)
        if not d:continue
        key=d,r['market'];index=key,r['candidate'];gid=r['game_id']
        ref=current[key,gid]
        assert r['ticker']==ref['ticker'] and dt(r['quote_utc'])==dt(ref['quote_utc']) and r['settled_native_side']==ref['settled_native_side'] and r['control_side']==ref['control_side']
        assert gid not in archived[index]
        archived[index][gid]=r['side']=='YES'
    for r in rows(p/'error-top-five.csv'):
        d=cohort(r)
        if not d or r['roster']!='combined':continue
        key=d,r['market'];v=archived[key,r['candidate']]
        all_candidates[key].append((0,int(r['rank']),r['candidate'],r,v,r['feature_set'],r['family']))
    tops=[];leaders={};leader_picks=[];weekly=[];vs_archive=[]
    for key,configs in all_candidates.items():
        order=sorted(configs,key=lambda t:(-int(t[3]['correct']),t[0],t[1]))
        old=next(x for x in order if x[0]==0)
        seen=set();selected=[]
        for is_new,_,policy,r,ballot,feature,family in order:
            seq=tuple(sorted(ballot.items()));n=len(seq)
            count=sum(side==(current[key,g]['settled_native_side']=='YES') for g,side in seq)
            ctrl=sum(current[key,g]['control_side']==current[key,g]['settled_native_side'] for g,side in seq)
            assert n==int(r['graded']) and count==int(r['correct']) and ctrl==int(r['control_correct'])
            if seq in seen:continue
            seen.add(seq);rank=len(selected)+1
            top=dict(deadline=key[0],market=key[1],rank=rank,policy=policy,correct=count,graded=n,accuracy=round(count/n,8),control_correct=ctrl,model_only=r['model_only'],control_only=r['control_only'],wilson_low=r.get('wilson_low',r.get('wilson_lower')),wilson_high=r.get('wilson_high',r.get('wilson_upper')),family=family,features=feature,origin='New score analogues' if is_new else r['origin'],direct=n if is_new else r['direct'],fallback=0 if is_new else r['fallback'],independent_grades=0,exact_vote_sha256=hashlib.sha256(json.dumps(sorted((g,current[key,g]['ticker'],current[key,g]['quote_utc'],side) for g,side in seq)).encode()).hexdigest())
            selected.append(top);tops.append(top)
            if rank==1:
                leaders[key]=top
                old_votes=old[4]
                vs_archive.append(dict(deadline=key[0],market=key[1],previous_policy=old[2],previous_correct=old[3]['correct'],new_correct=count,graded=n,model_only=sum(side==(current[key,g]['settled_native_side']=='YES') and side!=old_votes[g] for g,side in seq),previous_only=sum(side!=(current[key,g]['settled_native_side']=='YES') and side!=old_votes[g] for g,side in seq)))
                by_week=defaultdict(list)
                for g,side in seq:
                    ref=current[key,g];pick='YES' if side else 'NO';c=pick==ref['settled_native_side'];fixed=ref['control_side']==ref['settled_native_side']
                    by_week[int(ref['week'])].append((c,fixed))
                    leader_picks.append(dict(deadline=key[0],market=key[1],policy=policy,game_id=g,week=ref['week'],ticker=ref['ticker'],quote_utc=ref['quote_utc'],target_utc=ref['target_utc'],quote_source_sha256=ref['quote_source_sha256'],side=pick,pick=ref['yes_label' if side else 'no_label'],correct=c,control_correct=fixed,settled_side=ref['settled_native_side'],settlement_utc=ref['settlement_utc'],original_policy_issue_utc='',role='Season-reviewed historical selection'))
                for w,values in sorted(by_week.items()):
                    weekly.append(dict(deadline=key[0],market=key[1],week=w,policy=policy,correct=sum(x[0] for x in values),graded=len(values),control_correct=sum(x[1] for x in values)))
            if rank==5:break
        assert len(selected)==5
    write_csv(out/'combined-top-five.csv',tops);write_csv(out/'combined-leaders.csv',list(leaders.values()));write_csv(out/'combined-leader-picks.csv',leader_picks);write_csv(out/'combined-weekly-reviewed.csv',weekly);write_csv(out/'paired-against-prior-leaders.csv',vs_archive)
    return leaders

def issue_five_day(data,results,issued,previous=None):
    data,out=Path(data),Path(results)
    top=next(r for r in rows(out/'combined-leaders.csv') if r['deadline']=='T-5d' and r['market']=='total')
    configs=[name(c) for c in configurations('total')]
    if top['policy'] not in configs:return []
    j=configs.index(top['policy'])
    future=[]
    for r in load(data/'future-five-day-contracts.json'):
        if dt(r['provider_snapshot_utc'])>dt(issued) or dt(issued)>=dt(r['official_kickoff_utc']) or dt(r['source_received_utc'])>dt(issued):
            continue
        if not dt(r['bookmaker_update_utc'])<=dt(r['provider_snapshot_utc'])<=dt(r['target_utc']):raise ValueError('Late quote')
        future.append(dict(r,quote_utc=r['provider_snapshot_utc']))
    if not future:return []
    history=History(load(data/'historical-scores.json'))
    voting=calculate(history,future,'T-5d')
    older={} if previous is None or not Path(previous).is_file() else {r.get('forecast_identity_sha256'):r for r in rows(Path(previous)) if r.get('forecast_identity_sha256')}
    algorithm_hash=hashlib.sha256((Path(__file__).with_name('score_analogues.py')).read_bytes()).hexdigest() if Path(__file__).with_name('score_analogues.py').is_file() else None
    if algorithm_hash is None:
        import inspect, score_analogues
        algorithm_hash=hashlib.sha256(inspect.getsource(score_analogues).encode()).hexdigest()
    issues=[]
    for (gid,market),row in voting.items():
        r=row['row'];side='YES' if row['votes'][j] else 'NO'
        identity=hashlib.sha256(json.dumps([algorithm_hash,top['policy'],gid,r['ticker'],r['source_sha256'],r['terms_sha256'],r['bookmaker_update_utc'],r['quote_utc'],r['target_utc'],r['yes_gross'],r['no_gross'],side,format(row['probabilities'][j],'.17g'),int(row['last']),int(row['max_seen']),float(row['freeze'])],separators=(',',':')).encode()).hexdigest()
        stamp=older.get(identity,{}).get('issue_utc',issued)
        issues.append(dict(forecast_identity_sha256=identity,algorithm_sha256=algorithm_hash,game_id=gid,week=r['week'],market=market,horizon='T-5d',policy=top['policy'],ticker=r['ticker'],side=side,pick=r['yes_label' if side=='YES' else 'no_label'],p_yes=round(row['probabilities'][j],10),purchase_gross=r['yes_gross' if side=='YES' else 'no_gross'],fixed_side=r['control_side'],kickoff_utc=r['official_kickoff_utc'],quote_utc=r['quote_utc'],bookmaker_update_utc=r['bookmaker_update_utc'],quote_received_utc=r['source_received_utc'],quote_source_sha256=r['source_sha256'],target_utc=r['target_utc'],feature_max_utc=utc(max(row['last'],row['max_seen'])),freeze_utc=utc(row['freeze']),issue_utc=stamp,issued_by_target=dt(stamp)<=dt(r['target_utc']),eligible_for_independent_five_day_validation=dt(stamp)<=dt(r['target_utc']),status='Issued on the dated five-day ticket before kickoff'))
    write_csv(out/'upcoming-five-day-totals.csv',issues)
    return issues
