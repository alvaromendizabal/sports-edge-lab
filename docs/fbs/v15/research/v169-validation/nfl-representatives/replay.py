"""Run the registered NFL representative-selection comparison on frozen FBS forecasts."""
import argparse
from collections import Counter,defaultdict
import csv
from datetime import datetime,timezone,timedelta
from fractions import Fraction
import gzip,hashlib,io,json,math
from pathlib import Path
import zipfile

STUDY='FBS_V169_NFL_ARCHIVE_REPRESENTATIVES_R1'
VARIANTS=('expanding_brier','trailing_42_day_brier','expanding_accuracy_vote','expanding_agreement')
FIXED='ridge2020_local160'
DUALS=('YES','NO')
B_PRIOR=2
A_PRIOR=4

def sha(b):return hashlib.sha256(b).hexdigest()
def enc(v):return json.dumps(v,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
def utc(t):return datetime.fromisoformat(t.replace('Z','+00:00')).astimezone(timezone.utc)
def iso(t):return t.isoformat().replace('+00:00','Z')
def week(t):return (t-timedelta(days=t.weekday())).replace(hour=0,minute=0,second=0,microsecond=0)
def csv_bytes(rr):
    out=io.StringIO(newline='');w=csv.DictWriter(out,fieldnames=list(rr[0]),lineterminator='\n')
    w.writeheader();w.writerows(rr)
    return out.getvalue().encode()
def family(p):
    if p.startswith(('ridge2016_','ridge2020_','v153_qual_mask_joint148_football_ridge_')):return 'football ridge score'
    if p.startswith(('trees2020_','v153_qual_mask_joint148_football_extra_trees_')):return 'football extra trees score'
    if p.startswith('v153_qual_ridge_margin_'):return 'V153 ridge signed margin'
    if p.startswith('joint_margin_'):return 'V148 signed margin archive'
    if p in ('dk_bias_saved_cdf','dk_graph_saved_cdf'):return 'DraftKings-adjusted CDF'
    if p in ('earlier_season_ridge_market_classifier','earlier_season_ridge_side_classifier'):return 'earlier-season ridge classifier'
    if p.startswith('score_native_blend_'):return 'football score and native price blend'
    if p in ('fbs_nfl_tree_total_original_q45','fbs_nfl_tree_total_calibrated_q45'):return 'football tree total q45'
    return None
def market_free_probability(p):
    return p in {model+'_'+method for model in ('ridge2016','ridge2020','trees2020') for method in ('global','local160')} or p=='earlier_season_ridge_side_classifier'
def wilson(correct,n):
    z=1.959963984540054;prop=correct/n;den=1+z*z/n
    center=(prop+z*z/(2*n))/den
    delta=z*math.sqrt(prop*(1-prop)/n+(z/(2*n))**2)/den
    return [center-delta,center+delta]
def load(b):
    targets={}
    for l in b['targets.jsonl'].splitlines():
        t=json.loads(l);key=t['target_sha256'];k=t['kind']
        if t['fixture_status']!='completed' or t['status']!='selected' or t['control_side'] not in DUALS:continue
        if k=='winner' and t['evidence_level']!='established':continue
        if k in ('spread','total') and t['evidence_level'] not in ('certified','observed'):continue
        if k not in ('spread','total','winner'):continue
        y,n=Fraction(t['yes_ask']),Fraction(t['no_ask'])
        assert t['control_side']==('YES' if y>n else 'NO') and y>0 and n>0 and y+n>=1
        assert sha(enc({f:v for f,v in t.items() if f!='target_sha256'}))==key
        assert utc(t['quote_utc'])==utc(t['cutoff_utc']) and (utc(t['scheduled_start_utc'])-utc(t['cutoff_utc'])).total_seconds()==900
        assert utc(t['schedule_known_at_utc'])<=utc(t['cutoff_utc'])
        t['stamp']=utc(t['cutoff_utc']);t['week']=week(t['stamp']);t['experts']={};targets[key]=t
    settles={s['target_sha256']:s for s in map(json.loads,b['settlements.jsonl'].splitlines())}
    for r in csv.DictReader(io.StringIO(gzip.decompress(b['VALIDATION_PICKS.csv.gz']).decode())):
        key=r['target_sha256'];t=targets.get(key);p=r['policy_id']
        if t is None:continue
        assert t['game_id']==r['game_id'] and t['ticker']==r['ticker'] and t['target_id']==r['target_id'] and t['control_side']==r['control_side']
        if p==FIXED:t['fixed']=r['side']
        if not family(p) or r['method']!='direct':continue
        assert r['side'] in DUALS and r['input_available_utc'] and utc(r['input_available_utc'])<=t['stamp']
        side=r['side'];value=float(r['probability_yes']) if r['probability_yes'] else None
        if value is not None:assert 0<=value<=1
        assert p not in t['experts'];t['experts'][p]=(side,value)
    return targets,settles
def train(records,settles,freeze,trailing=False):
    stat=defaultdict(lambda:[0,0,0,0.0]);times=[]
    for t in records:
        s=settles[t['target_sha256']];settled=utc(s['settlement_ts'])
        if t['week']>=freeze or settled>=freeze or (trailing and settled<freeze-timedelta(days=42)):continue
        times.append(settled);ans=s['result']
        for p,(side,v) in t['experts'].items():
            ent=stat[p];ent[0]+=1;ent[1]+=side==ans
            if v is not None and market_free_probability(p):
                ent[2]+=1;ent[3]+=(v-(ans=='YES'))**2
    accuracy={};brier={}
    for p,(n,w,b,ss) in sorted(stat.items()):
        fam=family(p)
        if n>=25:
            x=(-(w+A_PRIOR)/(n+8),p)
            if fam not in accuracy or x<accuracy[fam]:accuracy[fam]=x
        if b>=25:
            x=((ss+B_PRIOR)/(b+8),p)
            if fam not in brier or x<brier[fam]:brier[fam]=x
    return brier,accuracy,len(times),iso(max(times)) if times else ''
def group_side(pool,experts,control,voting):
    selected=[(p,metric) for fam,(metric,p) in sorted(pool.items()) if p in experts and (voting or experts[p][1] is not None)]
    if not selected:return control,False
    if voting:yes=2*sum(experts[p][0]=='YES' for p,w in selected)>len(selected)
    else:yes=sum((experts[p][1]-.5)/weight for p,weight in selected)>0
    return ('YES' if yes else 'NO'),True
def evaluate(b):
    targets,settles=load(b);panels=defaultdict(list)
    for key,t in targets.items():
        s=settles[key]
        if s['settlement_status']!='verified' or not s.get('settlement_ts') or s['result'] not in DUALS:continue
        assert s['ticker']==t['ticker'] and s['target_id']==t['target_id'] and s['game_id']==t['game_id'] and utc(s['settlement_ts'])>t['stamp']
        assert t['fixed'] in DUALS
        panels[t['kind'],t['evidence_level']].append(t)
    sealed=[];folds=[];elected=Counter();pool_counts={}
    for (kind,level),records in sorted(panels.items()):
        evaluated=[t for t in records if t['season']=='2026']
        folds_by_week=defaultdict(list)
        for t in evaluated:folds_by_week[t['week']].append(t)
        all_experts={p for t in records for p in t['experts']}
        pool_counts[kind+'/'+level]=dict(accuracy_candidates=len(all_experts),brier_candidates=sum(market_free_probability(p) for p in all_experts),accuracy_families=sorted({family(p) for p in all_experts}),direct_brier_families=sorted({family(p) for p in all_experts if market_free_probability(p)}))
        for cutoff,rows in sorted(folds_by_week.items()):
            br,ar,n,last=train(records,settles,cutoff)
            short,_,n42,last42=train(records,settles,cutoff,True)
            folds.append(dict(kind=kind,evidence_level=level,freeze_utc=iso(cutoff),first_held_cutoff=iso(min(t['stamp'] for t in rows)),earlier_matched_games=n,last_earlier_settlement=last,trailing_42_days_games=n42,trailing_last_settlement=last42,expanding_brier=br,trailing_brier=short,expanding_accuracy=ar,held_games=len(rows)))
            for t in sorted(rows,key=lambda t:(t['stamp'],t['game_id'])):
                ctl=t['control_side'];e=t['experts']
                s1,d1=group_side(br,e,ctl,False);s2,d2=group_side(short,e,ctl,False);s3,d3=group_side(ar,e,ctl,True)
                d4=(d1 and d3 and s1==s3);s4=s1 if d4 else ctl
                for p,(side,direct) in zip(VARIANTS,[(s1,d1),(s2,d2),(s3,d3),(s4,d4)]):
                    sealed.append(dict(game_id=t['game_id'],kind=kind,evidence_level=level,target_id=t['target_id'],target_sha256=t['target_sha256'],ticker=t['ticker'],cutoff_utc=t['cutoff_utc'],week_utc=iso(cutoff),policy=p,side=side,direct=int(direct),fixed=t['fixed'],kalshi=ctl))
    # No held outcome is read in the current fold until its representatives and all decisions are sealed.
    seal=sha(enc(sealed));cards=[];tapes=defaultdict(dict);counts=defaultdict(Counter)
    for r in sealed:
        ans=settles[r['target_sha256']]['result'];r['result']=ans
        k=(r['kind'],r['evidence_level'],r['policy']);c=counts[k];s,f,m=r['side'],r['fixed'],r['kalshi']
        c['graded']+=1;c['correct']+=s==ans;c['fixed_correct']+=f==ans;c['kalshi_correct']+=m==ans;c['direct']+=r['direct'];c['fallback']+=1-r['direct'];c['model_only_vs_kalshi']+=s==ans and m!=ans;c['kalshi_only_vs_model']+=m==ans and s!=ans;c['model_only_vs_fixed']+=s==ans and f!=ans;c['fixed_only_vs_model']+=f==ans and s!=ans
        tapes[r['kind'],r['evidence_level']].setdefault(r['policy'],[]).append((r['target_sha256'],s))
    for (kind,level,p),c in sorted(counts.items()):
        n=c['graded'];w=c['correct'];cards.append(dict(kind=kind,evidence_level=level,policy=p,**dict(c),wrong=n-w,accuracy=w/n,wilson95=wilson(w,n),additional_correct_for_70=max(0,math.ceil(.7*n)-w)))
    duplicates=[]
    for (kind,lvl),panel in sorted(tapes.items()):
        for ip,p in enumerate(VARIANTS):
            tape=sorted(panel[p]);tar={k for k,s in tape}
            references={q:sorted(panel[q]) for q in VARIANTS[:ip]}
            allids={q for k,s in tape for q in targets[k]['experts']}
            for q in sorted(allids):
                references['archive/'+q]=[(k,targets[k]['experts'].get(q,(targets[k]['control_side'],None))[0]) for k,s in tape]
            references['fixed']=[(k,targets[k]['fixed']) for k,s in tape];references['Kalshi']=[(k,targets[k]['control_side']) for k,s in tape]
            duplicates.append(dict(kind=kind,evidence_level=lvl,policy=p,decisions_sha256=sha(enc(tape)),matched_targets=len(tar),identical_decision_sequences=[q for q,v in references.items() if tape==v]))
    return dict(id=STUDY,base_refits=0,new_policy_procedures=4,new_independent_test=False,validation_season=2026,pregrade_decisions_sha256=seal,input_sha256={k:sha(v) for k,v in b.items()},pool_counts=pool_counts,held_decisions=len(sealed),weekly_market_folds=len(folds),cards=cards,duplicate_decisions=duplicates),folds,sealed
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('owner_return',type=Path);a.add_argument('output',type=Path);args=a.parse_args()
    with zipfile.ZipFile(args.owner_return) as z:b={n:z.read(n) for n in ('targets.jsonl','settlements.jsonl','VALIDATION_PICKS.csv.gz')}
    result,folds,rows=evaluate(b);out=args.output;out.mkdir(exist_ok=True,parents=True)
    (out/'scorecards.json').write_bytes(enc(result)+b'\n');(out/'weekly-representatives.json').write_bytes(enc(folds)+b'\n');(out/'decisions.csv.gz').write_bytes(gzip.compress(csv_bytes(rows),mtime=0));(out/'scorecards.csv').write_bytes(csv_bytes(result['cards']))
    print(result['held_decisions'],result['weekly_market_folds'],[(r['kind'],r['evidence_level'],r['policy'],r['correct'],r['graded']) for r in result['cards']])
