"""Standalone NBA receiving regrade of FBS disagreement routing. No model fitting or owner launch."""
import argparse,csv,gzip,hashlib,io,json,pathlib,zipfile,sys,tempfile
from collections import Counter,defaultdict
from fractions import Fraction
def sha(raw):return hashlib.sha256(raw).hexdigest()
def wire(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def gz(x):return gzip.compress(wire(x),mtime=0)
def write_table(path,rows):
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader()
        for r in rows:w.writerow({k:(json.dumps(v,separators=(',',':')) if isinstance(v,(dict,list,tuple)) else v) for k,v in r.items()})
def go(run,package,registration,out):
    assert sha(package.read_bytes())=='80cfada589d0cdd7720362ecfe81e67e9a42a8a698835c7074a5d9d07f087722'
    assert sha(registration.read_bytes())=='c7cd036d34356034e3c54d1641bc217ce01d5b89a9010ad5cbbf0ea16f1a5308'
    sys.path.insert(0,str(package));from nba_fbs_archive_pool import inputs
    from v15_stats import metrics,paired_interval
    out.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='nba-research-routing-') as temp:
        with zipfile.ZipFile(package) as z:
            for n in ('assets/validation/targets.jsonl.gz','assets/transfer_registrations/fbs_points.json'):z.extract(n,temp)
        settlement={r['target_fingerprint']:r for r in map(json.loads,gzip.open(run/'settlement_ledger.jsonl.gz'))}
        current=[t|settlement[t['target_fingerprint']] for t in map(json.loads,gzip.open(run/'target_manifest.jsonl.gz'))]
        if len({t['game_id'] for t in current})!=336:raise ValueError('Need the complete 336-game return')
        targets,panels,pins,cal=inputs(current,pathlib.Path(temp)/'assets',run)
    families=sorted(set(cal.values())|{'native_control'});cards=[];freezes=[];proofs={};evidence={}
    n_votes=0;sums=defaultdict(lambda:[0]*8);seasons=['2024-25','2025-26','2026-27'];ps=['earlier_week','earlier_season'];rules=['best_opponent','pooled_opponents']
    allrecipes=[(h,k,omit) for h in ps for k in rules for omit in ['none']+families]
    for step,(tid,panel) in enumerate(sorted(panels.items()),1):
        print('Research population',step,'/',len(panels),tid,len(panel),flush=True)
        rows=[];leases=defaultdict(list)
        for r in sorted(panel,key=lambda r:(r['week'],r['h'])):
            raw=r['experts'];action=raw.get('ridge2020_local160');anchor=action[0] if action else r['t']['control_side']=='YES'
            ballot=defaultdict(list)
            for model,(side,prob) in raw.items():ballot[cal[model]].append(side)
            ctrl=r['t']['control_side']=='YES';ballot['native_control']=[ctrl]
            votes={k:sum(vals)*2>len(vals) for k,vals in ballot.items() if sum(vals)*2!=len(vals)}
            obj=dict(hash=r['h'],gid=r['t']['game_id'],market=ctrl,anchor=anchor,eligible=action is not None,families=votes,year=r['t']['season'],clock=r['week'].timestamp(),settled=r['settled'],y=r['result']=='YES',ticker=r['t']['ticker'])
            rows.append(obj);leases[r['week'].timestamp()].append(obj)
        for r in rows:
            for n,side,direct in [('fixed_anchor',r['anchor'],r['eligible']),('native_market',r['market'],False)]:
                a=sums[tid,r['year'],n];ok=side==r['y'];mc=r['market']==r['y'];a[0]+=ok;a[1]+=1;a[2]+=direct;a[3]+=mc;a[4]+=ok and not mc;a[5]+=mc and not ok
        masks={};audit_rows=[]
        for when,held in sorted(leases.items()):
            years={r['year'] for r in held}
            if len(years)!=1:raise ValueError('Overlapping NBA seasons in a single native week')
            year=next(iter(years));audit_rows.extend([dict(seal=r['hash'],game_id=r['gid'],ticker=r['ticker'],anchor=r['anchor'],anchor_direct=r['eligible'],market=r['market'],result=r['y'],year=r['year'],earlier_week=when,qualifying_family_ballots=r['families']) for r in held])
            for horizon in ps:
                earlier=[r for r in rows if r['clock']<when and r['settled']<when and (horizon=='earlier_week' or r['year']<year)]
                evidence_rows=[(r['hash'],r['settled']) for r in earlier]
                rates={}
                for family in families:
                    disagreements=[r for r in earlier if r['eligible'] and family in r['families'] and r['families'][family]!=r['anchor']]
                    wins=sum(r['families'][family]==r['y'] for r in disagreements)
                    if len(disagreements)>=12:rates[family]=Fraction(wins+4,len(disagreements)+8)
                    freezes.append(dict(target_id=tid,horizon=horizon,held_season=year,week_epoch=when,family=family,disagreements=len(disagreements),family_correct=wins,shrunk_rate=str(rates[family]) if family in rates else None,settled_history_sha256=sha(wire(evidence_rows))))
                for r in held:
                    opp={f:rates[f] for f,side in r['families'].items() if f in rates and side!=r['anchor']}
                    for rule in rules:
                        for omit in ['none']+families:
                            vals=[p for f,p in opp.items() if f!=omit]
                            flip=bool(r['eligible'] and vals and (max(vals)>Fraction(1,2) if rule=='best_opponent' else sum(vals)>Fraction(len(vals),2)))
                            selected=r['anchor']^flip;method='/'.join([horizon,rule,omit]);key=tid,year,method
                            ok=selected==r['y'];mc=r['market']==r['y']
                            a=sums[key];a[0]+=ok;a[1]+=1;a[2]+=r['eligible'];a[3]+=mc;a[4]+=ok and not mc;a[5]+=mc and not ok;a[6]+=flip;a[7]+=flip and ok
                            mask=masks.setdefault(method,[]);mask.append(selected);n_votes+=1
        proofs[tid]=dict(order=audit_rows,policy_yes={k:hex(sum(1<<i for i,v in enumerate(m) if v)) for k,m in sorted(masks.items())})
        evidence[tid]=dict(targets=len(rows),source_ballots=sum(len(r['experts']) for r in panel),family_ballots=sum(len(r['families']) for r in rows))
    for (tid,y,k),(c,n,d,market,only,other,changes,flips_correct) in sorted(sums.items()):
        cards.append(dict(target_id=tid,season=y,method=k,**metrics(c,n-c),matched_control_correct=market,matched=n,direct=d,fallback=n-d,model_only_correct=only,control_only_correct=other,changed_from_anchor=changes,changes_correct=flips_correct,paired_difference_ci95=paired_interval(only,other,n)))
    hist=[]
    for tid in sorted(panels):
        for old,new in zip(seasons,seasons[1:]):
            group=[v for v in cards if v['target_id']==tid and v['season']==old and '/' in v['method'] and v['direct']]
            if not group:hist.append(dict(target_id=tid,held_season=new,training_season=old,status='no earlier target population with direct anchors'));continue
            lead=min(group,key=lambda v:(-v['correct'],v['method']));val=next((v for v in cards if v['method']==lead['method'] and v['target_id']==tid and v['season']==new),None)
            if val:hist.append(dict(target_id=tid,training_season=old,held_season=new,status='evaluated',preselected=lead['method'],prior_correct=lead['correct'],prior_graded=lead['graded'],held_correct=val['correct'],held_graded=val['graded'],matched_market=val['matched_control_correct'],direct=val['direct'],fallback=val['fallback'],model_only=val['model_only_correct'],market_only=val['control_only_correct']))
    # Re-read each packed rule to verify the scorecards with the saved per-fixture native outcome, control and anchor.
    for r in cards:
        if '/' not in r['method']:continue
        proof=proofs[r['target_id']];mask=int(proof['policy_yes'][r['method']],16);indices=[i for i,a in enumerate(proof['order']) if a['year']==r['season']];by=lambda i:bool(mask>>i&1)
        assert sum(by(i)==proof['order'][i]['result'] for i in indices)==r['correct']
        assert sum(by(i)!=proof['order'][i]['anchor'] for i in indices)==r['changed_from_anchor']
    write_table(out/'v166-routing-validation.csv',cards);write_table(out/'v166-routing-historical.csv',hist);write_table(out/'v166-routing-freezes.csv',freezes)
    (out/'v166-routing-ballots.json.gz').write_bytes(gz(proofs));(out/'v166-routing-registration.json').write_bytes(registration.read_bytes())
    rec=dict(new_fits=0,independent_issues=0,source_package=sha(package.read_bytes()),target_manifest_sha256=sha((run/'target_manifest.jsonl.gz').read_bytes()),registration_sha256=sha(registration.read_bytes()),frozen_registry_git_blob='f7925228a606048adc3094b21664c37361226a92',family_count=len(families),families=families,settings_per_population=len(allrecipes),decisions=n_votes,all_scorecards=len(cards),grading='Each policy is regraded separately on its original held native contract, including family removals and paired controls. Forward issue count zero.',source_coverage=evidence,public_files={p.name:sha(p.read_bytes()) for p in out.iterdir() if p.is_file() and p.name!='v166-routing-summary.json'})
    (out/'v166-routing-summary.json').write_bytes(json.dumps(rec,indent=2).encode()+b'\n');print(rec)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('run',type=pathlib.Path);ap.add_argument('package',type=pathlib.Path);ap.add_argument('registration',type=pathlib.Path);ap.add_argument('out',type=pathlib.Path);a=ap.parse_args();go(a.run,a.package,a.registration,a.out)
