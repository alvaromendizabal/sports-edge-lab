"""Apply the authenticated prior-season score/rest fit to scheduled NFL fixtures at a real issue time."""
import csv,gzip,hashlib,io,json,sys
from datetime import datetime,timezone
from pathlib import Path
from zipfile import ZipFile
import numpy as np

def forecast(archive,fit_zip,schedule_file,windows,dated_scores,now,out):
    """Keep earlier source-model issues intact; produce score-only forecasts for the remaining named games."""
    sys.path.insert(0,str(Path(archive).resolve()))
    try:
        from season_score_law import CAPSULE_SHA,RECIPE,EMBARGO,stamp,state_rows,game_projection,probabilities,encode
    finally:sys.path.pop(0)
    with ZipFile(archive) as z:raw=gzip.decompress(z.read('data/prior-nfl-scores.json.gz'))
    if hashlib.sha256(raw).hexdigest()!=CAPSULE_SHA:raise ValueError('Prior scoring capsule digest mismatch')
    with ZipFile(fit_zip) as z:
        meta=json.loads(z.read('public/season-score-receipt.json'))
        reg=next(f for f in meta['fitted_states'] if f['season']==2026)
        env=json.loads(z.read('checkpoints/season-score-fits/'+reg['fit_sha256']+'.json'))
        grades=list(csv.DictReader(io.StringIO(z.read('public/extension-fixtures.csv').decode())))
    model=env['model']
    if env['identity']!=reg['fit_sha256'] or hashlib.sha256(encode(model)).hexdigest()!=env['model_sha256'] or model['train_last_season']!=2025:raise ValueError('Archived fitted scoring law differs')
    cutoff=stamp(now);hist=list(json.loads(raw)['games']);current=json.loads(Path(schedule_file).read_bytes())['fixture_rows'];target={}
    settlement={r['game_id']:r['settlement_utc'] for r in grades if r.get('market')=='winner' and r.get('settlement_utc') and len(r.get('settlement_sha256') or '')==64}
    retained={r['game_id']:r for r in dated_scores}
    for r in current:
        if r['status']=='COMPLETED':
            score=r.get('score') or {}
            if not r.get('scheduled_start_utc') or r['game_id'] not in settlement or score.get('away') is None or score.get('home') is None:continue
            kick=stamp(r['scheduled_start_utc']);clock=max(kick+EMBARGO,stamp(settlement[r['game_id']]))
            if clock>cutoff or len(r.get('source_sha256',''))!=64 or stamp(r['source_observed_utc'])>cutoff:continue
            hist.append(dict(game=r['game_id'],kick=kick,season=2026,away=r['away'],home=r['home'],ys=[score['away'],score['home']],score_clock=clock))
        elif r['status']=='SCHEDULED':target[r['game_id']]=r
    lower={};upper={};inputs=[]
    for gid,f in target.items():
        if gid in retained:continue
        if f.get('scheduled_start_utc'):a=b=stamp(f['scheduled_start_utc'])
        elif str(f['week']) in windows:
            def enddate(value,end):
                if len(value)==10:value+='T23:59:59Z' if end else 'T00:00:00Z'
                return stamp(value)
            a=enddate(windows[str(f['week'])]['dateBegin'],False);b=enddate(windows[str(f['week'])]['dateEnd'],True)
        else:continue
        for tag,kick in (('EARLY',a),('LATE',b)):
            inputs.append({'game':gid+'#'+tag,'kick':kick,'away':f['away'],'home':f['home'],'season':2026,'ys':None})
    for g,x,last in state_rows(hist+inputs):
        if '#' not in g['game']:continue
        gid,tag=g['game'].rsplit('#',1)
        if last>cutoff:raise ValueError('Future observation entered forecast')
        (lower if tag=='EARLY' else upper)[gid]=(x,last)
    result=[]
    for gid,f in sorted(target.items(),key=lambda v:(v[1]['week'],v[0])):
        r={'game_id':gid,'week':f['week'],'away':f['away'],'home':f['home'],'official_kickoff_utc':f.get('scheduled_start_utc') or '','away_score':'','home_score':'','point_total':'','conditional_winner':'','winner_probability':'','forecast_issue_utc':'','method':'','training_through':'','model_sha256':'','input_available_utc':'','forecast_status':''}
        result.append(r)
        if gid in retained:
            prev=retained[gid];r.update(away_score=prev['projected_away_points'],home_score=prev['projected_home_points'],point_total=prev['projected_total'],forecast_issue_utc=prev['forecast_issued_utc'],method=prev['source'],forecast_status='Existing dated forecast',model_sha256=prev.get('source_sha256',''))
            continue
        if gid not in lower:r['forecast_status']='Official kickoff and week bounds unavailable';continue
        lo,hi=lower[gid],upper[gid]
        if lo!=hi:r['forecast_status']='Official kickoff pending; rest features vary across the week';continue
        x,last=lo;proj=game_projection(model,x);p=probabilities(model,proj,'winner',f['away'],f['away'],f['home']);winner=f['away'] if p>.5 else f['home']
        r.update(away_score=round(float(proj[0]),4),home_score=round(float(proj[1]),4),point_total=round(sum(map(float,proj)),4),conditional_winner=winner,winner_probability=round(max(p,1-p),6),forecast_issue_utc=now,method=RECIPE,training_through=2025,model_sha256=env['model_sha256'],input_available_utc=datetime.fromtimestamp(last,timezone.utc).isoformat(),forecast_status='New score-only projection' if f.get('scheduled_start_utc') else 'New score-only projection; stable across official week')
    out=Path(out);out.mkdir(exist_ok=True,parents=True)
    with (out/'all-upcoming-score-projections.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(result[0]));w.writeheader();w.writerows(result)
    manifest={'recipe':RECIPE,'prior_fit_sha256':reg['fit_sha256'],'model_sha256':env['model_sha256'],'fit_rows':model['train_games'],'last_train_season':model['train_last_season'],'issued_utc':now,'new_fits':0,'retained_original_forecasts':len(retained),'eligible_settled_current_games':sum(g['season']==2026 for g in hist),'full_future_fixtures':len(result),'issued_new':sum(r['forecast_status'].startswith('New') for r in result),'no_quote_or_graded_contract_claim':True,'csv_sha256':hashlib.sha256((out/'all-upcoming-score-projections.csv').read_bytes()).hexdigest()}
    (out/'all-upcoming-score-receipt.json').write_text(json.dumps(manifest,indent=2)+'\n')
    return manifest
