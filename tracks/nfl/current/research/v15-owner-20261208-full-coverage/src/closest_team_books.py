"""Evaluate paid team-to-win YES tickets on the same two offered teams at actual pregame snapshots."""
import csv
import gzip
import json
from collections import defaultdict
from datetime import timedelta
from fractions import Fraction
from pathlib import Path
from closest_books import WINDOWS, csv_rows, frames
from cutoff_book import load_catalog
from cutoff_models import sports_panel
from cutoff_rank import Panel, clock, freeze, save
from model_laws import Laws,team
from multicutoff import current_law_inputs,effective_weekly
from nfl_odds_source import dt,stamp
from team_yes_quotes import two_offers


def run(seed,quotes,output,assets,ledger,extra=()):
    templates={r['game_id']:r for r in csv_rows(quotes/'T-1h.csv') if r['market']=='winner' and r['season_type']=='REG'
               and r['official_score_sha256'] and r['away_score']!='' and r['home_score']!=''}
    catalogs=load_catalog(seed/'native-contracts.csv.gz');available=defaultdict(dict)
    for src in (seed/'frames.zip',*extra):
        for f in frames(src):
            gid=f.get('game_id');event=f.get('event') or {};q=f.get('snapshot_utc')
            if gid not in templates or not q or not event.get('id'):continue
            r=templates[gid]
            if dt(q)>=dt(r['official_kickoff_utc']):continue
            proof=two_offers(f,dict(r,target_utc=q,provider_event_id=event['id']),catalogs)
            if not proof or not proof['score_utc'] or dt(proof['score_utc'])<=dt(r['official_kickoff_utc']):continue
            key=stamp(dt(q));available[gid].setdefault(key,[]).append(proof)
    laws=Laws(json.loads(gzip.decompress(assets.read_bytes())),current_law_inputs(ledger))
    result=defaultdict(list)
    for selection in ('nearest','ontime-first'):
        for h,minutes in WINDOWS.items():
            rows=[];locks=[];look={}
            for gid,r in sorted(templates.items()):
                k=dt(r['official_kickoff_utc']);at=k-timedelta(minutes=minutes)
                master=dict(selection=selection,horizon=h,game_id=gid,week=r['week'],away=r['away'],home=r['home'],kickoff_utc=stamp(k),target_utc=stamp(at))
                options={}
                for atime,v in available[gid].items():
                    latest=max(dt(x['bookmaker_update_utc']) for x in v)
                    options_at=[x for x in v if dt(x['bookmaker_update_utc'])==latest]
                    if len({(x['team_a_ticker'],x['team_b_ticker'],x['team_a_yes_gross'],x['team_b_yes_gross']) for x in options_at})==1:
                        options[atime]=min(options_at,key=lambda x:x['source_sha256'])
                eligible=[v for v in options if dt(v)<=at] if selection=='ontime-first' else []
                locks.append(dict(master,quote_utc=''))
                if not options:
                    result['closest-team-coverage.csv'].append(dict(master,disposition='No verified two-team YES snapshot'));continue
                q=min(eligible or options,key=lambda v:(abs((dt(v)-at).total_seconds()),dt(v)>at))
                p=options[q];a,b=Fraction(p['team_a_yes_gross']),Fraction(p['team_b_yes_gross'])
                final=int(r['away_score'])-int(r['home_score']);truth='YES' if final>0 else 'NO' if final<0 else 'TIE'
                off=int((dt(q)-at).total_seconds())
                desc=dict(master,**p,signed_seconds_from_target=off,within_nominal_deadline=off<=0,official_score_sha256=r['official_score_sha256'],
                          away_score=r['away_score'],home_score=r['home_score'],settlement=truth)
                result['closest-team-coverage.csv'].append(desc);look[gid]=desc
                locks[-1].update(target_utc=min(at,dt(q)).isoformat(),quote_utc=q)
                rows.append(dict(master,market='winner',away=team(r['away']),home=team(r['home']),ticker=p['team_a_ticker']+' & '+p['team_b_ticker'],
                    target_utc=q,quote_utc=q,yes_label=r['away'],no_label=r['home'],market_p=float((1/a)/(1/a+1/b)),control_side='YES' if a<b else 'NO',
                    settled_native_side=truth,settlement_utc=p['score_utc'],grade_evidence='Winner corroborated by both team contracts and official final score',
                    exact=off==0,certified=False,can_issue=False,reached=True))
            if not rows:continue
            panel=Panel(h,'winner',sorted(rows,key=lambda r:(int(r['week']),clock(r['kickoff_utc']),r['game_id'])))
            panel.locks=freeze(locks);out=defaultdict(list);sports_panel(panel,laws,{},out);effective_weekly(panel,out);panel.summarize('two_team_'+selection,out)
            for suffix in ('top-five','game-picks','weekly-selector','weekly-freezes','ranking-census'):
                for rec in out.get('cutoffs-'+suffix+'.csv',[]):
                    rec=dict(rec,selection=selection)
                    if rec.get('game_id'):
                        s=look[rec['game_id']]
                        if 'side' in rec:
                            side=rec['side']=='YES';rec.update(selected_team=s['away'] if side else s['home'],selected_ticker=s['team_a_ticker' if side else 'team_b_ticker'])
                        rec.update(nominal_target_utc=s['target_utc'],effective_decision_utc=s['quote_utc'],signed_seconds_from_target=s['signed_seconds_from_target'],source_sha256=s['source_sha256'])
                    result['closest-team-'+suffix+'.csv'].append(rec)
            panel.details.clear();del panel
            import gc
            gc.collect()
            print('NFL_PROGRESS '+json.dumps(dict(name='Compare separate paid team YES offers by actual time',done=list(WINDOWS).index(h)+1,total=4)),flush=True)
    for name,values in result.items():
        if values:
            fields=dict.fromkeys(k for v in values for k in v)
            save(output/name,[dict.fromkeys(fields,'')|v for v in values])
