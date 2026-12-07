"""Validation of two frozen research recipes on independently clock-verified source captures."""
import gzip,io,json,csv,math,sys,zipfile
from pathlib import Path
from collections import defaultdict
from fractions import Fraction
from v160_science import sha,enc,ts,predicate,side_probability,fallback,exact_mcnemar,rows_csv,csv_bytes,wilson
APIN='f4a0288a1f2af32e91c8b30a27f3760f9cf951dd593284227a64a7d15ee1e40f'
PPIN='2ba57eb2b5ece57db91a0dab8579f4f7420f3b9bbb203d0598ea27210bb39183'
def scored(rows):
    valid=[r for r in rows if r['truth'] and r['pred']];n=len(valid);c=sum(r['pred']==r['truth'] for r in valid)
    result=dict(eligible=len(rows),graded=n,correct=c,wrong=n-c,accuracy=c/n if n else None,wilson_95=wilson(c,n),method_direct=sum(r['method']=='direct' for r in valid),fallback=sum(r['method']!='direct' for r in valid),ungraded=len(rows)-n,additional_correct_for_70=max(0,(7*n+9)//10-c) if n else None)
    for k in ['market','comparator','incumbent']:
        v=[r for r in valid if r[k]];sw=sum(r['pred']==r['truth'] for r in v);cw=sum(r[k]==r['truth'] for r in v);both=sum(r[k]==r['truth']==r['pred'] for r in v);left,right=sw-both,cw-both
        result[k]=dict(matched=len(v),model_correct=sw,control_correct=cw,model_only=left,control_only=right,net=left-right,mcnemar=exact_mcnemar(left,right) if v else None)
    ps=[(r['probability']-float(r['truth']=='YES'))**2 for r in valid if r['probability'] is not None];result['brier']=sum(ps)/len(ps) if ps else None;result['brier_n']=len(ps)
    return result

def study(archive,old,src,d):
    with zipfile.ZipFile(archive) as z:
        m={k:z.read(k) for k in ('targets.jsonl','settlements.jsonl','V15_SOURCE_SCHEDULE.json','VALIDATION_PICKS.csv.gz','SCIENCE_RECEIPT.json')}
    with zipfile.ZipFile(src) as inherited,zipfile.ZipFile(old) as zz:
        ar=json.loads(zz.read('BOUNDED_ABLATION_REGISTRY.json'));b=inherited.read('evidence/ablation_predictions.jsonl.gz');assert sha(b)==ar['combined_tape_sha256'] and json.loads(inherited.read('evidence/ablation_registry.json'))==ar
    assert sha(Path(src).read_bytes())==json.loads(m['SCIENCE_RECEIPT.json'])['inherited_pyz_sha256']
    av=json.loads((d/'remote/availability-panel.json').read_bytes());pp=json.loads((d/'remote/ppa-panel.json').read_bytes());pclock=ts(pp['input_clock'])
    orig={r['season']:r for r in ar['training_receipts'] if r['policy_id']=='v153_qual_ridge_margin_2020_controls_graph'}
    graph={r['game_id']:r for l in gzip.decompress(b).splitlines() if (r:=json.loads(l))['policy_id']=='v153_qual_ridge_margin_2020_controls_graph'}
    for g in graph.values():
        f=orig[g['season']];assert f['fitted_pipeline_sha256']==g['model_sha'] and f['fingerprint']==g['recipe'] and ts(f['training_info_cutoff_utc'])==ts(g['train_cut'])
    inc={r['target_sha256']:r['side'] for r in rows_csv(gzip.decompress(m['VALIDATION_PICKS.csv.gz'])) if r['policy_id']=='ridge2020_local160'}
    source={str(s['game_id']):s for s in json.loads(m['V15_SOURCE_SCHEDULE.json'])};held=[]
    for l in m['targets.jsonl'].splitlines():
        t=json.loads(l);gid=t['game_id'];k=t['kind'];yr=str(t['season'])
        if t['status']!='selected' or yr!='2026':continue
        c=ts(t['cutoff_utc']);h,a=t['home'],t['away'];market=side_probability(t);fb=fallback(t,market);th,ge=predicate(t);sign=1 if k=='total' or t['yes_team']==h else -1
        common=dict(season=yr,kind=k,evidence_level=t['evidence_level'],target_sha256=t['target_sha256'],game_id=gid,ticker=t['ticker'],cutoff_utc=t['cutoff_utc'],market=t['control_side'],incumbent=inc.get(t['target_sha256']),probability=None)
        def yn(v):return 'YES' if (v>=th if ge else v>th) else 'NO'
        if k!='total':
            g=graph.get(gid);x=av['panel'].get(gid);covered=bool(g and x and (g['home'],g['away'])==(h,a) and max(ts(g['input_available_utc']),ts(g['train_cut']))<=c and {h,a}==set(x['teams']) and ts(x['snapshot_utc'])<=c and ts(x['kickoff'])==ts(t['scheduled_start_utc']))
            baseline=yn(g['margin']*sign) if g and (g['home'],g['away'])==(h,a) and max(ts(g['input_available_utc']),ts(g['train_cut']))<=c else fb[1]
            pred=yn((g['margin']+0.5*(x['teams'][a]-x['teams'][h]))*sign) if covered else baseline
            held.append(dict(common,arm='dated_out_count',pred=pred,comparator=baseline,method='direct' if covered else 'original_graph_or_registered_fallback',input_utc=x['snapshot_utc'] if covered else None))
        hval=pp['teams'].get(h);aval=pp['teams'].get(a);usable=bool(c>=pclock and hval and aval and min(hval[1],hval[3],aval[1],aval[3])>=100);prob=fb[0];pred=fb[1]
        if usable:
            u=pp['league_mean'];venue=1.25 if source[gid].get('neutral_site') is False else 0.;hp=22+32*(hval[0]/hval[1]+aval[2]/aval[3]-2*u)+venue;ap=22+32*(aval[0]/aval[1]+hval[2]/hval[3]-2*u)-venue
            estimate=hp+ap if k=='total' else sign*(hp-ap);prob=.5*(1+math.erf((estimate-th)/(14*math.sqrt(2))));pred=yn(estimate)
        held.append(dict(common,arm='prior_play_efficiency',pred=pred,comparator=inc.get(t['target_sha256']),method='direct' if usable else 'registered_fallback',input_utc=pp['input_clock'] if usable else None,probability=prob))
    seal=sha(enc(held));settle={r['target_sha256']:r['result'] for l in m['settlements.jsonl'].splitlines() if (r:=json.loads(l))['settlement_status']=='verified'}
    bins=defaultdict(list)
    for r in held:
        r['truth']=settle.get(r['target_sha256']);key=tuple(r[k] for k in ('arm','kind','evidence_level'));bins[key].append(r)
    metrics=[]
    for (arm,k,e),rows in bins.items():
        for sub,v in [('season_to_date',rows),('verified_feature', [r for r in rows if r['method']=='direct'])]:metrics.append(dict(arm=arm,season='2026',kind=k,evidence_level=e,cohort=sub,**scored(v)))
    records=dict(earlier_validation_2024='unavailable; no native grades',earlier_validation_2025='the October 2026 PPA snapshot and availability rows postdate 2025; no validation on these features',registrations={'dated_out_count':APIN,'prior_play_efficiency':PPIN},decision_seal=seal,target_sha256=sha(m['targets.jsonl']),settlement_sha256=sha(m['settlements.jsonl']),availability_source=av['coverage'],unique_validated_report_games=len(av['panel']),ppa_source=dict(plays=pp['plays'],games=pp['games'],distinct_teams=len(pp['teams']),source_utc=pp['input_clock'],input_weeks=pp['input_weeks']),scores=metrics,issue_class='retrospective selection-exposed held-out validation')
    return records
if __name__=='__main__':
    d=Path(__file__).parent
    for name,pin in [('availability',APIN),('ppa',PPIN)]:assert sha((d/(name+'_registration.json')).read_bytes())==pin
    result=study(*sys.argv[1:],d);(d/'features/V160_ARCHIVED_FEAT_VALIDATION.json').write_bytes(enc(result));print([(r['arm'],r['kind'],r['evidence_level'],r['correct'],r['graded'],r['market']['control_correct']) for r in result['scores'] if r['cohort']=='verified_feature'])
