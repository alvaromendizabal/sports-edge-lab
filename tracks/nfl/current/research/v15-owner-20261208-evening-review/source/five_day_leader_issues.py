"""Issue the observed five-day winning football/market policies on current five-day tickets."""
import gzip
import hashlib
import json
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

import numpy as np
from compare_score_analogues import rows
from score_analogues import dt,utc,write_csv

def run(root,quotes,cutoffs,dest,issued,previous=None):
    import sys
    root,quotes,cutoffs,dest=map(Path,(root,quotes,cutoffs,dest))
    sys.path.insert(0,str((root/'scripts').resolve()))
    from cutoff_rank import Panel,freeze
    from cutoff_models import prior_calibration
    from model_laws import Laws
    assets=json.loads(gzip.decompress((root/'assets.json.gz').read_bytes()))
    laws=Laws(assets)
    names={'winner':'N231issued / earlier-settled market-offset ridge16','spread':'Frontier / available sport median / sport 0.25 / YES 0.5'}
    now=dt(issued)
    offered=defaultdict(list); dates=[]
    for r in rows(quotes/'T-5d.csv'):
        if r['season_type'].upper() not in ('REG','POST'):continue
        if r['fixture_status'].upper() in ('SCHEDULED','PENDING') and r['market']=='winner':
            dates.append(dict(r,quote_utc=r['provider_snapshot_utc'],kickoff_utc=r['official_kickoff_utc']))
        if not r['ticker'] or r['market'] not in names or not r['provider_snapshot_utc']:continue
        if r['fixture_status'].upper() not in ('SCHEDULED','PENDING') and (r['market']=='winner' or r['settled_native_side'] not in ('YES','NO')):continue
        v=dict(r,quote_utc=r['provider_snapshot_utc'],kickoff_utc=r['official_kickoff_utc'],first_ticket=r['ticker'],second_ticket=r['ticker'],first_ticket_side='YES',second_ticket_side='NO')
        offered[r['game_id'],r['market']].append(v)
    for r in rows(quotes/'team-yes.csv'):
        if r['horizon']!='T-5d' or r['fixture_status'].upper() not in ('SCHEDULED','PENDING') or not r['team_a_ticker']:continue
        assert r['team_b_ticker'] and r['team_a_ticker']!=r['team_b_ticker']
        v=dict(r,ticker=r['team_a_ticker']+' & '+r['team_b_ticker'],away=r['team_a'],home=r['team_b'],yes_label=r['team_a'],no_label=r['team_b'],yes_gross=r['team_a_yes_gross'],no_gross=r['team_b_yes_gross'],control_side='YES' if r['shorter_payout_team']==r['team_a'] else 'NO',settled_native_side='',settlement_utc='',first_ticket=r['team_a_ticker'],second_ticket=r['team_b_ticker'],first_ticket_side='YES',second_ticket_side='YES')
        offered[r['game_id'],'winner'].append(v)
    for r in rows(cutoffs/'winner-ticket-coverage.csv'):
        if r['rule']!='strict' or r['horizon']!='T-5d':continue
        dates.append(r)
        if r['status']=='Graded':
            offered[r['game_id'],'winner']=[r]
    panels=defaultdict(list)
    for (gid,market),book in offered.items():
        good=[v for v in book if dt(v['quote_utc'])<=dt(v['target_utc']) and dt(v['bookmaker_update_utc'] or v['quote_utc'])<=dt(v['quote_utc']) and (v['settled_native_side'] or dt(v['quote_utc'])<=now<dt(v['kickoff_utc']))]
        if not good:continue
        r=max(good,key=lambda v:(dt(v['quote_utc']),v['first_ticket']==v['second_ticket']))
        yes,no=Fraction(r['yes_gross']),Fraction(r['no_gross'])
        assert ('YES' if yes<no else 'NO')==r['control_side']
        panels[market].append(dict(r,market_p=float((1/yes)/(1/yes+1/no)),exact=False,certified=False))
    checked={};forward=[];older={}
    for old in (() if previous is None or not Path(previous).exists() else rows(Path(previous))):
        older[old['forecast_identity_sha256']]=old
    saved=rows(cutoffs/'error-game-picks.csv.gz')
    original_winners={r['game_id']:r for r in rows(cutoffs/'frontier-team-yes-future.csv') if r['horizon']=='T-5d' and r['market']=='winner' and r['candidate']==names['winner'] and r['lane']=='observed' and r['roster']=='combined'}
    training_parent={r['game_id']:r for r in rows(quotes/'team-yes.csv') if r['season_type'].upper() in ('REG','POST') and r['horizon']=='T-5d' and r['team_a_ticker'] and r['score_utc'] and r['result_winner'] in (r['team_a'],r['team_b'])}
    custody=[]
    original_spreads={r['game_id']:r for r in rows(cutoffs/'frontier-future.csv') if r['horizon']=='T-5d' and r['market']=='spread' and r['candidate']==names['spread'] and r['lane']=='observed' and r['roster']=='combined'}
    for m,records in panels.items():
        records.sort(key=lambda r:(int(r['week']),dt(r['kickoff_utc']),r['game_id']))
        panel=Panel('T-5d',m,records)
        if m=='winner':
            panel.locks=freeze([r for r in dates if r.get('kickoff_utc') and r.get('target_utc')])
        forecasts=[laws.forecast(r) for r in records];q=np.array([r['market_p'] for r in records]);ts=[];src=[]
        if m=='winner':
            sport=np.array([law.get('N231issued',{}).get('p',mp) for law,mp in zip(forecasts,q)])
            p,used,cl,folds=prior_calibration(records,panel,q,(sport-q)[:,None],panel.truth)
            for n,(r,law) in enumerate(zip(records,forecasts)):
                src.append('N231issued with earlier-settled ridge calibration' if 'N231issued' in law and used[n] else ('Earlier-settled market intercept, original issued score law unavailable' if used[n] else 'Fixed shorter-payout warmup'))
                ts.append(max(float(cl[n]),dt(law['N231issued']['clock']) if 'N231issued' in law else 0,dt(r['quote_utc'])))
        else:
            p=[]
            for r,mp,law in zip(records,q,forecasts):
                subset=[k for k in ('F','R','O','N202','Xbeta','N231issued') if k in law]
                p.append(.75*mp+.25*float(np.median([law[k]['p'] for k in subset])) if subset else mp)
                src.append(' + '.join(subset) if subset else 'Fixed shorter payout')
                ts.append(max([dt(r['quote_utc'])]+[dt(law[k]['clock']) for k in subset]))
        archived={r['game_id']:r for r in saved if r['candidate']==names[m] and r['market']==m and r['horizon']=='T-5d' and r['design']==('winner ticket strict' if m=='winner' else 'strict') and r['lane']==('actual' if m=='winner' else 'observed')}
        checked[m]=0
        for i,r in enumerate(records):
            pyes=float(p[i]);side=('YES' if pyes>.5 else 'NO') if abs(pyes-.5)>1.e-12 else r['control_side']
            assert ts[i]<=dt(r['quote_utc'])
            if r['settled_native_side']:
                old=archived[r['game_id']];assert r['ticker']==old['ticker'] and side==old['side'] and dt(r['quote_utc'])==dt(old['quote_utc']),(r['game_id'],m,r['ticker'],side,old['side'])
                checked[m]+=1;continue
            assert r['source_received_utc'] and dt(r['source_received_utc'])<=now and dt(r['kickoff_utc'])>now
            label=r['yes_label' if side=='YES' else 'no_label']
            ticket=r['first_ticket' if side=='YES' else 'second_ticket']
            buy=r['first_ticket_side' if side=='YES' else 'second_ticket_side']
            lock=panel.locks[int(r['week'])]
            identity=hashlib.sha256(json.dumps([names[m],r['game_id'],r['ticker'],r['source_sha256'],r['terms_sha256'],r['quote_utc'],r['target_utc'],r['yes_gross'],r['no_gross'],r['bookmaker_update_utc'],label,buy,format(pyes,'.17g'),float(ts[i]),lock,src[i]],separators=(',',':')).encode()).hexdigest()
            actual_issued=older.get(identity,{}).get('issue_utc',issued)
            original=(original_spreads if m=='spread' else original_winners).get(r['game_id'],{})
            previous_time=original.get('issue_utc','')
            train_sha_differences=0;different_point_inputs=0;cohort_mismatch=False;donor_count=0
            if m=='winner' and original:
                prior_records={v['game_id']:v for v in records if v['settled_native_side'] in ('YES','NO') and int(v['week'])<int(r['week']) and dt(v['settlement_utc'])<lock}
                earlier={g:v for g,v in training_parent.items() if int(v['week'])<int(r['week']) and dt(v['score_utc'])<lock}
                cohort_mismatch=set(prior_records)!=set(earlier);donor_count=len(prior_records)
                for game in prior_records.keys()&earlier.keys():
                    a=prior_records[game];b=earlier[game]
                    train_sha_differences+=a['source_sha256']!=b['source_sha256']
                    same=(a['ticker']==b['team_a_ticker']+' & '+b['team_b_ticker'] and
                          Fraction(a['yes_gross'])==Fraction(b['team_a_yes_gross']) and Fraction(a['no_gross'])==Fraction(b['team_b_yes_gross']) and
                          a['terms_sha256']==b['terms_sha256'] and a['settlement_sha256']==b['official_score_sha256'] and
                          dt(a['quote_utc'])==dt(b['quote_utc']) and dt(a['settlement_utc'])==dt(b['score_utc']) and
                          a['settled_native_side']==('YES' if b['result_winner']==b['team_a'] else 'NO'))
                    different_point_inputs+=not same
            previous_p=original.get('p_yes','')
            matches=(bool(original) and original['ticker']==r['ticker'] and original['side']==side and float(original['p_yes'])==round(pyes,11 if m=='spread' else 12) and original['source_receipt_sha256']==r['source_sha256'] and dt(original['quote_utc'])==dt(r['quote_utc']) and dt(original['source_utc'])==ts[i] and dt(original['target_utc'])==dt(r['target_utc']))
            if matches and not (train_sha_differences or different_point_inputs or cohort_mismatch):
                actual_issued=min(actual_issued,original['issue_utc'],key=dt)
                decision='Original issue retained'
            elif matches:
                decision='Both issues retained. Mixed-design winner replay has separate raw historical receipt identities.'
            elif original:
                decision='Both issues retained. Previous five-day evaluation has different ticket, probability or source.'
            else:
                decision='First verified issue of this five-day policy and purchase.'
            custody.append(dict(game_id=r['game_id'],market=m,source_mode=decision,first_original_issue_utc=previous_time,original_p_yes=previous_p,replayed_p_yes=round(pyes,12),issued_utc=actual_issued,matched_prior_donors=donor_count,different_donor_raw_sha256=train_sha_differences,different_donor_values=different_point_inputs,donor_ids_differ=cohort_mismatch,matching_issue_inputs=matches))
            forward.append(dict(forecast_identity_sha256=identity,source_original_issue_utc=previous_time,source_original_p_yes=previous_p,issue_custody=decision,game_id=r['game_id'],week=r['week'],market=m,horizon='T-5d',policy=names[m],ticker=r['ticker'],side=side,pick=label,p_yes=round(pyes,11 if m=='spread' else 12),purchase_gross=r['yes_gross' if side=='YES' else 'no_gross'],purchased_ticker=ticket,purchase_side=buy,fixed_side=r['control_side'],kickoff_utc=r['kickoff_utc'],quote_utc=r['quote_utc'],bookmaker_update_utc=r['bookmaker_update_utc'],quote_received_utc=r['source_received_utc'],quote_source_sha256=r['source_sha256'],target_utc=r['target_utc'],feature_max_utc=utc(ts[i]),freeze_utc=utc(lock),issue_utc=actual_issued,issued_by_target=dt(actual_issued)<=dt(r['target_utc']),eligible_for_independent_five_day_validation=dt(actual_issued)<=dt(r['target_utc']),status=src[i]))
        assert checked[m]==len(archived)
    write_csv(dest/'upcoming-five-day-winner-spread.csv',forward);write_csv(dest/'five-day-winner-spread-issue-audit.csv',custody)
    return checked,forward
