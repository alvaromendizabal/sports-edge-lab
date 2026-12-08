"""Reprice the saved score law, with only earlier-year stadium-area forecast corrections."""
from datetime import timedelta
from pathlib import Path
from collections import Counter,defaultdict
import csv,gzip,hashlib,io,json,sys,zipfile,math
import numpy as np
from receiving import load_inputs,tape,dt,week,wilson,iso,canon,sha
from observed168 import load_laws
P=Path(__file__).resolve().parent
METHODS={'weather_fixed':None,'weather_intercept':(),'weather_all':(0,1,2),'weather_without_wind':(1,2),'weather_without_gust':(0,2),'weather_without_precipitation':(0,1)}
def table(rows):
    stream=io.StringIO();fields=list(dict.fromkeys(k for r in rows for k in r))
    w=csv.DictWriter(stream,fields,lineterminator='\n');w.writeheader();w.writerows(rows);return stream.getvalue().encode()
def regress(pool,cols):
    x=np.asarray([r[1] for r in pool],dtype=float)[:,list(cols)]
    y=np.asarray([r[2] for r in pool],dtype=float)
    mu=x.mean(axis=0);scale=x.std(axis=0);scale[scale==0]=1
    xx=(x-mu)/scale
    coefs=np.linalg.solve(xx.T@xx+32*np.eye(len(cols)),xx.T@(y-y.mean(axis=0)))
    return mu,scale,coefs,y.mean(axis=0)
def evaluate(ret,manifest,vintages,archive,out):
    m=json.loads(Path(manifest).read_bytes())
    with zipfile.ZipFile(ret) as z:
        names=['V15_SOURCE_SCHEDULE.json','V15_SCHEDULE.json','targets.jsonl','settlements.jsonl','VALIDATION_PICKS.csv.gz','V168_PROVIDER_TARGETS.csv.gz','archive-reprice-targets.csv.gz','V166_WINNER_CONTROL_ROWS.csv.gz']
        inputs={n:z.read(n) for n in names}
    assert all(sha(b)==m['logical_members'][n]['sha256'] for n,b in inputs.items())
    fx,targets,maturity,source=load_inputs(inputs)
    weather=json.loads(gzip.decompress((out/'weather-fixtures.json.gz').read_bytes()))
    direct={r['game_id']:[r['wind_knots'],r['gust_increment_knots'],r['precipitation']] for r in weather if not r['status']}
    eds=[e for e in json.load(gzip.open(vintages)).values() if str(e['season'])=='2025']
    grade,index,ids,pre,law_sha=load_laws(archive)
    laws={}; clocks={}; errors={};means={}; by=defaultdict(list)
    for t in targets:by[t['game_id']].append(t)
    for gid,g in sorted(fx.items()):
        start=dt(g['scheduled_start_utc']).timestamp();cut=start-900
        f=[r for r in index.get(gid,[]) if r[4]==start]
        chosen=next((r for r in grade.forecast_rows(g,ids,{gid:f},pre,cut) if r['model']=='ridge2020'),None)
        if chosen:
            record=next(r for r in f if r[0]=='ridge2020' and r[7]==chosen['hash'])
            laws[gid]=chosen;means[gid]=np.array([chosen['h'],chosen['a']]);errors[gid]=np.asarray(record[9])[chosen['local']];clocks[gid]=chosen['clock']
            zero=np.rint(np.maximum(0,means[gid]+errors[gid])).astype(np.int16)
            assert np.array_equal(zero,chosen['draw'][chosen['local']])
    season_freeze=min(week(dt(g['scheduled_start_utc'])-timedelta(minutes=15)) for g in fx.values() if str(g['season'])=='2026')
    roster={}; folds=[];decisions=[];fit_by_freeze={}; diagnostics=Counter(); hashes={}
    for t in sorted(targets,key=lambda r:(r['cut'],r['game_id'],r['kind'],r['panel'])):
        gid=t['game_id'];season=str(t['season']);held=t['week'];freeze=season_freeze if season=='2026' else held
        if freeze not in fit_by_freeze:
            editions=[e for e in eds if dt(e['published_utc'])<freeze]
            e=max(editions,key=lambda e:dt(e['published_utc'])) if editions else None
            known=tape(e,fx,maturity,freeze)[0] if e else []
            pool=[]
            for end,g,_,_,h,a,_ in known:
                if str(fx[g]['season'])!='2025' or week(dt(fx[g]['scheduled_start_utc'])-timedelta(minutes=15))>=freeze:continue
                if g in direct and g in laws:
                    hp,ap=means[g];pool.append((g,direct[g],[h-a-hp+ap,h+a-hp-ap]))
            assert len(pool)==len({r[0] for r in pool})
            fit={pid:regress(pool,cols) for pid,cols in METHODS.items() if cols is not None and len(pool)>=50}
            fit_by_freeze[freeze]=fit; roster[iso(freeze)]=sorted(r[0] for r in pool)
            folds.append(dict(freeze_utc=iso(freeze),training_games=len(pool),edition=e['commit'] if e else '',published_utc=e['published_utc'] if e else '',coefficients={n:[a.tolist() for a in fit[n]] for n in fit}))
        sig=t['target_sha256'];fixed=t['fixed'];base=laws.get(gid);matched=base is not None and grade.probability(t,base,'local')[1]==fixed
        diagnostics['with_law']+=int(base is not None);diagnostics['fixed_disagreements']+=int(base is not None and not matched);diagnostics['fixed_reproduced']+=int(matched)
        for method,cols in METHODS.items():
            avail=matched and gid in direct and method in fit_by_freeze[freeze];side=fixed
            if avail:
                key=gid,method
                if key not in hashes:
                    mu,scale,b,intercept=fit_by_freeze[freeze][method];exposure=np.asarray(direct[gid])[list(cols)];margin,total=intercept+((exposure-mu)/scale)@b
                    loc=means[gid]+np.array([(total+margin)/2,(total-margin)/2])
                    draws=np.rint(np.maximum(0,loc+errors[gid])).astype(np.int16)
                    hashes[key]=dict(h=loc[0],a=loc[1],draw=draws,local=slice(None))
                side=grade.probability(t,hashes[key],'local')[1]
            decisions.append(dict(season=season,panel=t['panel'],market=t['kind'],game_id=gid,ticker=t['ticker'],target_sha256=sig,cutoff_utc=iso(t['cut']),quote_utc=t['quote_utc'],freeze_utc=iso(freeze),policy=method,side=side,direct=int(matched if cols is None else avail),fixed=fixed,kalshi=t['control_side']))
    raw=table(decisions);seal=sha(raw);results={(str(t['season']),t['panel'],t['kind'],t['game_id'],t['target_sha256']):t['result'] for t in targets};acc=defaultdict(Counter)
    for row in decisions:
        ans=results[tuple(row[k] for k in ('season','panel','market','game_id','target_sha256'))];row['result']=ans
        a=acc[tuple(row[k] for k in ('season','panel','market','policy'))];yes=row['side']==ans;fy=row['fixed']==ans;cy=row['kalshi']==ans
        for k,val in dict(graded=1,correct=yes,fixed_correct=fy,kalshi_correct=cy,direct=row['direct'],fallback=1-row['direct'],changed=row['side']!=row['fixed'],gained=yes and not fy,lost=fy and not yes,model_only=yes and not cy,kalshi_only=cy and not yes).items():a[k]+=val
    cards=[]
    for k,a in sorted(acc.items()):
        lo,hi=wilson(a['graded'],a['correct']);cards.append(dict(zip(('season','panel','market','policy'),k),**a,wilson95_low=lo,wilson95_high=hi))
    proof=dict(registration='FBS_V171_PREGAME_AIRPORT_FORECAST_R1',production_manifest_sha256=sha(Path(manifest).read_bytes()),source_inputs=source,score_law_sha256=law_sha,decisions_before_results_sha256=seal,decisions=len(decisions),scorecards=len(cards),forecast_eligible_by_season=dict(Counter(r['season'] for r in weather if not r['status'])),cohort_by_season=dict(Counter(r['season'] for r in weather)),local_law_replay=dict(diagnostics),locked_2026_freeze_utc=iso(season_freeze),locked_2025_training_games=len(roster[iso(season_freeze)]),base_refits=0,prospective_grades=0)
    for name,obj in [('weather-decisions.csv.gz',gzip.compress(table(decisions),mtime=0)),('weather-scorecards.csv',table(cards)),('weather-proof.json',canon(proof)),('weather-folds.json',canon(folds)),('weather-training-rosters.json',canon(roster))]:(out/name).write_bytes(obj)
    print(json.dumps(proof,indent=1))
if __name__=='__main__':evaluate(*sys.argv[1:5],Path(sys.argv[5]))
