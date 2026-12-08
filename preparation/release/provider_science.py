"""Use independent provider observations, never promoted into original exact-native denominators."""
import csv
import datetime as dt
import io
import json
from collections import defaultdict
from fractions import Fraction
from storage import atomic,enc,save,sha
from validation import clocked_issues,forecast_side,score_history,statistics,probability,timestamp
M=('winner','spread','total')
def point(o,f,wall,hist,historical):
    tip=timestamp(f.get('scheduled_start'));cut=tip-dt.timedelta(minutes=15) if tip else None
    x,_=clocked_issues(f,o.assets,cut if historical else wall,wall)
    timeline=hist.get(f['game_id'],{});v=timeline.get(5,{})
    if x:return dict(home_margin=x.get('home_margin'),predicted_total=x.get('predicted_total'),winner_pick=x.get('winner_pick'),forecast_issued_at=x.get('forecast_issued_at'),latest_feature_at=x.get('latest_feature_at'),route='archived pregame score',scale=timeline.get('scale',{}))
    return dict(home_margin=v.get('margin'),predicted_total=v.get('total'),winner_pick=None,forecast_issued_at=None if historical or not v else wall.isoformat(),latest_feature_at=timeline.get('last_source_release'),route='chronological held-game score',scale=timeline.get('scale',{}))
def pick(f,m,p,c):
    if m=='winner' and p['winner_pick'] in (f['home'],f['away']):return p['winner_pick']
    return forecast_side(m,p['home_margin'],p['predicted_total'],f,c)[0] if m=='winner' or c else None
def actual(o,f,m,c):
    if f.get('status')!='completed' or None in (f.get('home_points'),f.get('away_points')):return None
    h,a=int(f['home_points']),int(f['away_points'])
    if m=='winner':return None if h==a else f['home'] if h>a else f['away']
    if not c:return None
    val=h+a if m=='total' else h-a if c['yes_team']==f['home'] else a-h
    threshold=Fraction(c['threshold'])
    if val!=threshold:return 'YES' if val>threshold else 'NO'
    for q in o.targets.get(m,{}).get(f['game_id'],{}).values():
        if isinstance(q,dict) and q.get('ticker') and q['ticker']==c.get('ticker') and q.get('yes_team')==c['yes_team'] and q.get('native_result') in ('YES','NO') and Fraction(q['threshold'])==threshold:return q['native_result']
    return None

def freeze(o,f,m,p,obs,stamp,tip):
    c=obs.get('selection');v=pick(f,m,p,c)
    q=dict(source_kind='The Odds API Kalshi',state=obs.get('status','unavailable'),selection=c,model_pick=None,model_side=None,
           refresh_issue=obs.get('reason') or None,source_sha256=obs.get('source_sha256'),quote_observed_at=obs.get('quote_time'),quote_received_at=obs.get('received_at'),board_published_at=stamp,side_issued_at=None,seconds_to_start=(tip-timestamp(stamp)).total_seconds() if f.get('scheduled_start') else None)
    if m=='winner':
        price=obs.get('team_prices',{}).get(v)
        if price:q.update(model_side=v,model_pick=v,provider_gross=price['gross'],quote_observed_at=price['quote_time'],selection=dict(c or {},ticker=price.get('ticker'),yes_label=f['home'],no_label=f['away']))
        else:q['refresh_issue']=q['refresh_issue'] or ('winner score missing' if v is None else 'modeled winner price missing')
    elif c and v:
        q.update(model_side=v,model_pick=c['yes_label' if v=='YES' else 'no_label'],provider_gross=c['yes_gross' if v=='YES' else 'no_gross'])
    elif c:q['refresh_issue']='score input unavailable for provider line'
    if q['model_pick']:
        distance=p['home_margin'] if m=='winner' else forecast_side(m,p['home_margin'],p['predicted_total'],f,c)[1]
        q['side_probability']=probability(distance,p['scale'].get('total' if m=='total' else 'margin'))
        fingerprint=sha(enc([o.league,f['game_id'],f.get('scheduled_start'),m,q['selection'],q['model_pick'],q['provider_gross'],q['quote_observed_at'],p['latest_feature_at'],p['route']]))
        file=o.state/'provider_issues'/(fingerprint+'.json')
        if file.exists():q['side_issued_at']=json.loads(file.read_bytes())['side_issued_at']
        else:
            q['side_issued_at']=stamp
            save(file,dict(q,league=o.league,game_id=f['game_id'],market=m,model=p['route']))
    return q

def historical(o):
    present=timestamp(o.as_of);hist=score_history(list(o.fixtures.values()),o.assets,present)
    cells=defaultdict(list);samples=[]
    for gid,ms in o.provider_history.items():
        f=o.fixtures.get(gid)
        if not f or f['status']!='completed' or not f.get('scheduled_start'):continue
        cutoff=timestamp(f['scheduled_start'])-dt.timedelta(minutes=15)
        p=point(o,f,present,hist,True)
        for m,obs in ms.items():
            c=obs.get('selection')
            if not c or timestamp(obs.get('cutoff'))!=cutoff or timestamp(obs.get('schedule'))!=timestamp(f['scheduled_start']):continue
            if not obs.get('quote_time') or not obs.get('snapshot_time') or max(timestamp(obs['quote_time']),timestamp(obs['snapshot_time']))>cutoff:raise ValueError('Historical clock validation failed')
            truth=actual(o,f,m,c)
            if truth is None:continue
            ctl=c['shorter_side'];selected=pick(f,m,p,c)
            if m=='winner':ctl=c['yes_team'] if ctl=='YES' else c['no_team'] if ctl=='NO' else None
            elif Fraction(c['yes_gross'])==Fraction(c['no_gross']) and not c.get('native_orientation_verified'):ctl=None
            for name,v in [('saved_points_else_earlier_scores',selected),('shorter_provider_payout',ctl)]:
                row=dict(league=o.league,game_id=gid,market=m,policy=name,ticker=c.get('ticker'),provider_key=c['provider_contract_id'],line=c.get('threshold'),cutoff=cutoff.isoformat(),snapshot_time=obs['snapshot_time'],quote_time=obs['quote_time'],source_sha256=obs['source_sha256'],pick=v,control=ctl,actual=truth,correct=bool(v==truth) if v else None,route='direct' if v else 'missing',forecast_issue_at=p['forecast_issued_at'] if name.startswith('saved') else None)
                samples.append(row);cells[m,name].append(row)
    cols=list(samples[0]) if samples else ['league','game_id','market','policy','cutoff','snapshot_time','quote_time','pick','control','actual']
    buf=io.StringIO(newline='');w=csv.DictWriter(buf,cols);w.writeheader();w.writerows(samples);atomic(o.out/'provider_validation_rows.csv',buf.getvalue().encode())
    save(o.out/'provider_validation.json',dict(league=o.league,acquisition='The Odds API Kalshi observed at or before T-15',actual='official final score. Equality requires matching native settled predicate.',population='current-season held-game retrospective research; no canonical selection',native_certified_rows_from_provider=0,native_exact_rows_from_provider=0,completed=sum(f['status']=='completed' for f in o.fixtures.values()),markets={m:{name:statistics(cells[m,name]) for name in ('saved_points_else_earlier_scores','shorter_provider_payout')} for m in M}))
