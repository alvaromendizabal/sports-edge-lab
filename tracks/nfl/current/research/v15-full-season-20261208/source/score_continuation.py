"""Restore attributable score forecasts and apply the fitted prior-season score law to newly named games."""
import csv,io,json,sys,zipfile
from pathlib import Path
from forecast_remaining import forecast
from t15_support import digest,atomic


def rows(raw):
    return list(csv.DictReader(io.StringIO(raw.decode())))


def apply(bundle,public,parent,at):
    folder=public/'season-census'
    retained=rows(bundle.read('owner-census/all-upcoming-score-projections.csv'))
    if parent:
        p=parent/'public/season-census/all-upcoming-score-projections.csv'
        if p.is_file():
            retained += rows(p.read_bytes())
    by_game={}
    from nfl_odds_source import dt
    for r in retained:
        clock=r.get('forecast_issue_utc')
        if not clock or not r.get('away_score') or not r.get('home_score') or dt(clock)>dt(at):continue
        prior=by_game.get(r['game_id'])
        if prior is None or dt(clock)>dt(prior['forecast_issue_utc']):by_game[r['game_id']]=r
    def legacy(r):
        return dict(game_id=r['game_id'],projected_away_points=r['away_score'],projected_home_points=r['home_score'],
            projected_total=r['point_total'],forecast_issued_utc=r['forecast_issue_utc'],source=r['method'],source_sha256=r['model_sha256'])
    fit=folder.parent.parent/'score-fit-for-continuation.zip'
    local_meta=parent/'public/season-score-receipt.json' if parent else None
    local_rows=parent/'public/extension-fixtures.csv' if parent else None
    if local_meta and local_meta.is_file() and local_rows.is_file():
        states=json.loads(local_meta.read_bytes())['fitted_states']
        ident=next(r['fit_sha256'] for r in states if r['season']==2026)
        env=parent.parent.parent/'season-score-fits'/(ident+'.json')
        if env.is_file():
            with zipfile.ZipFile(fit,'w',zipfile.ZIP_DEFLATED) as z:
                z.write(local_meta,'public/season-score-receipt.json');z.write(local_rows,'public/extension-fixtures.csv')
                z.write(env,'checkpoints/season-score-fits/'+ident+'.json')
    if not fit.exists():atomic(fit,bundle.read('owner-census/verified-score-fit.zip'))
    original_schedule=public.parent/'schedule-refresh.json'
    saved_schedule=folder.parent.parent/'score-continuation-schedule.json'
    doc=json.loads(original_schedule.read_bytes())
    if not doc.get('fixture_rows'):
        doc=json.loads(bundle.read('owner-census/verified-schedule.json'))
    atomic(saved_schedule,json.dumps(doc,sort_keys=True).encode())
    summary=forecast(sys.argv[0],fit,saved_schedule,json.loads(bundle.read('owner-census/official-week-date-windows.json')),[legacy(r) for r in by_game.values()],at,folder)
    result=rows((folder/'all-upcoming-score-projections.csv').read_bytes())
    # Keep complete original provenance and conditional probabilities for carried forecasts.
    for idx,r in enumerate(result):
        previous=by_game.get(r['game_id'])
        if previous and r['forecast_status']=='Existing dated forecast':
            if (r['away'],r['home'])!=(previous['away'],previous['home']):raise ValueError('Restored scoring forecast changed teams')
            for key in ('conditional_winner','winner_probability','training_through','input_available_utc','method','model_sha256','forecast_issue_utc'):
                r[key]=previous.get(key,'')
    from owner import rows_csv
    raw=rows_csv(result) if result else b'game_id,week,away,home\n'
    atomic(folder/'all-upcoming-score-projections.csv',raw)
    summary['csv_sha256']=digest(raw); summary['fit_source']='verified native score-fit state'
    atomic(folder/'all-upcoming-score-receipt.json',json.dumps(summary,sort_keys=True,indent=2).encode())
    return summary
