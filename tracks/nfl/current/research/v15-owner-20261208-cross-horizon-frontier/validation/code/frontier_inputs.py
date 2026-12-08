"""Authenticated fixtures, clock eligibility and canonical event orientation."""
import csv,gzip,json,math
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import numpy as np
from cutoff_rank import M,Panel,clock,digest,freeze,iso,read_csv,unpack,yes
from cutoff_models import sports_panel
from multicutoff import row_inputs,current_law_inputs,menu_load,valid_sha
from model_laws import Laws,team,terms
H=('T-5d','T-1d','T-1h','T-15m')
SEC=dict(zip(H,(432000,86400,3600,900)))
SOURCES=('F','R','O','N202','N202selected','Xraw','Xbeta','N231issued','N231sealed')
def steps(name,done,total,**kwargs):
    print('NFL_PROGRESS '+json.dumps(dict(name=name,done=done,total=total,**kwargs)),flush=True)
def read_data(a):
    source=json.loads(gzip.decompress(a.assets.read_bytes()));extra={g['game']:g for g in current_law_inputs(a.ledger)}
    for horizon in H[:-1]:
        for r in read_csv(a.quotes_dir/(horizon+'.csv')):
            if r.get('season_type')!='REG' or not valid_sha(r.get('official_score_sha256')) or not valid_sha(r.get('settlement_sha256')) or not r.get('settlement_utc') or any(r.get(k) in ('',None) for k in ('away_score','home_score')):continue
            g=r['game_id'];rec=dict(game=g,away=team(r['away']),home=team(r['home']),kick=int(clock(r['official_kickoff_utc'])),score_clock=int(clock(r['settlement_utc'])),season=int(g[:4]),ys=[int(r['away_score']),int(r['home_score'])])
            if g in extra:
                if extra[g]['ys']!=rec['ys']:raise ValueError('Conflicting official final '+g)
                extra[g]['score_clock']=min(extra[g]['score_clock'],rec['score_clock'])
            else:extra[g]=rec
    laws=Laws(source,extra.values())
    f={r['game_id']:r for r in source['fixture']}
    if a.fixtures:
        for r in read_csv(a.fixtures):
            if r.get('season_type')=='REG':f[r['game_id']]=r
    return laws,f
def panel_rows(a,laws,fixtures,cap):
    data=defaultdict(list);cal=defaultdict(list);asof=clock(a.as_of)
    for h in H[:3]:
        for r in read_csv(a.quotes_dir/(h+'.csv')):
            if r.get('season_type')!='REG':continue
            rr,ok=row_inputs(r,h,fixtures,asof,laws.ys)
            if rr['target_utc'] and rr['kickoff_utc']:cal['native',h].append(rr)
            if not ok:continue
            if clock(rr['settlement_utc']) and clock(rr['settlement_utc'])>asof:rr['settled_native_side']='';rr['can_issue']=False
            rr.update(horizon=h,design='native',source_capture_issue_utc=r.get('original_issue_utc',''),original_model_issue_utc=r.get('original_model_issue_utc',''),original_side_issue_utc=r.get('original_side_issue_utc',''))
            data['native',h,rr['market']].append(rr)
    for r in read_csv(a.quotes_dir/'team-yes.csv'):
        if r.get('season_type')!='REG' or not r.get('kickoff_utc'):continue
        h=r['horizon'];rr=dict(game_id=r['game_id'],week=r['week'],market='winner',kickoff_utc=r['kickoff_utc'],target_utc=r['target_utc'],quote_utc=r['quote_utc'])
        cal['two-team YES',h].append(rr)
        t=r['team_a_ticker'];u=r['team_b_ticker'];q=clock(r['quote_utc']);s=clock(r['score_utc'])
        if not t or not u:continue
        assert t!=u and t.rsplit('-',1)[0]==u.rsplit('-',1)[0] and clock(r['bookmaker_update_utc'])<=q<=min(clock(rr['target_utc']),asof) and valid_sha(r['source_sha256']) and valid_sha(r['terms_sha256'])
        x,y=Fraction(r['team_a_yes_gross']),Fraction(r['team_b_yes_gross']);away,home=team(r['team_a']),team(r['team_b'])
        assert min(x,y)>1 and r['shorter_payout_team']==(r['team_a'] if x<y else r['team_b'])
        winner=team(r['result_winner']);outcome='YES' if winner==away else 'NO' if winner==home else 'TIE' if winner.upper() in ('TIE','VOID') else ''
        if outcome and (s is None or not valid_sha(r['official_score_sha256'])):raise ValueError('Unverified team winner')
        if s and s>asof:outcome=''
        rr.update(design='two-team YES',horizon=h,ticker=t+' & '+u,yes_label=away,no_label=home,away=away,home=home,source_sha256=r['source_sha256'],terms_sha256=r['terms_sha256'],market_p=float((1/x)/(1/x+1/y)),control_side='YES' if x<y else 'NO',settled_native_side=outcome,settlement_utc=r['score_utc'],grade_evidence='Both team YES contract settlements and official score',bookmaker_update_utc=r['bookmaker_update_utc'],can_issue=not outcome and asof<clock(r['kickoff_utc']),issue_utc=iso(asof),exact=q==clock(r['target_utc']),certified=False,team_a_ticker=t,team_b_ticker=u,team_a_yes_gross=str(x),team_b_yes_gross=str(y))
        data['two-team YES',h,'winner'].append(rr)
    lookup={(r['game_id'],m):r for m,rs in cap['rows'].items() for r in rs}
    if a.nearest and a.nearest.is_file():
        for rec in read_csv(a.nearest):
            if rec['horizon']=='T-15m':lookup.setdefault((rec['game_id'],rec['market']),rec)
    live={}
    for r in read_csv(a.ledger):
        if r.get('season')!='2026' or r['game_id'] not in fixtures:continue
        live[r['game_id'],r['market']]=r
        if not r['ticker'] or not r['provider_snapshot_utc']:continue
        q=clock(r['provider_snapshot_utc']);t=clock(r['cutoff_utc']);settled=clock(r['settlement_utc']);assert q<=t and (clock(r['market_update_utc'])<=q if r['market_update_utc'] else 'retained' in r['source_lane'].lower() and 'native' in r['source_lane'].lower()) and valid_sha(r['provider_raw_sha256']) and valid_sha(r['native_terms_sha256'] or r['terms_sha256'])
        if q>asof:continue
        x,y=Fraction(r['yes_gross']),Fraction(r['no_gross']);f=fixtures[r['game_id']]
        rr=dict(r,design='native',horizon=H[-1],away=team(f['away']),home=team(f['home']),target_utc=r['cutoff_utc'],quote_utc=r['provider_snapshot_utc'],kickoff_utc=r['official_kickoff_utc'],source_sha256=r['provider_raw_sha256'],term_sha256=r['native_terms_sha256'] or r['terms_sha256'],grade_evidence='Verified signed native settlement',bookmaker_update_utc=r['market_update_utc'],market_p=float((1/x)/(1/x+1/y)),exact=yes(r['native_exact_eligible']),certified=yes(r['native_marketwide_certified']),can_issue=False,issue_utc=iso(asof))
        if not rr['yes_label']:
            matched=lookup.get((r['game_id'],r['market']))
            if matched and matched['ticker']==r['ticker'] and (matched.get('provider_raw_sha256') or matched.get('source_sha256'))==r['provider_raw_sha256']:
                rr.update(yes_label=matched['yes_label'],no_label=matched['no_label'])
            elif r['market']=='winner' and r['ticker'].split('-')[-1] in (rr['away'],rr['home']):
                side=r['ticker'].split('-')[-1];rr.update(yes_label=side,no_label=rr['home'] if side==rr['away'] else rr['away'])
            else:
                raise ValueError('Signed native term labels are absent: '+r['game_id']+' '+r['market'])
        if settled and settled>asof:rr['settled_native_side']=''
        data['native',H[-1],rr['market']].append(rr);cal['native',H[-1]].append(rr)
    if a.live and a.live.is_file():
        for r in read_csv(a.live):
            g,m=r['game_id'],r['market'];q=clock(r['quote_utc']);k=clock(r['kickoff_utc']);s=clock(r['quote_available_utc']) or q
            if m not in M or k<=asof or q>asof or s>asof or q>k-SEC[H[-1]]:continue
            if not valid_sha(r['quote_sha256']) or not all(r.get(j) for j in ('ticker','yes_label','no_label','yes_gross','no_gross')):continue
            x,y=Fraction(r['yes_gross']),Fraction(r['no_gross']);ctrl='YES' if x<y else 'NO';assert r['fixed_control']==r['yes_label' if ctrl=='YES' else 'no_label']
            rr=dict(r,design='native',horizon=H[-1],away=team(r['away']),home=team(r['home']),target_utc=iso(k-SEC[H[-1]]),source_sha256=r['quote_sha256'],term_sha256='',grade_evidence='Pregame authenticated owner pair',bookmaker_update_utc='',market_p=float((1/x)/(1/x+1/y)),control_side=ctrl,settled_native_side='',settlement_utc='',exact=False,certified=False,can_issue=True,issue_utc=iso(asof),existing_live_id=r['model_id'],existing_side=r['side'],existing_issue_utc=r['issue_utc'])
            if (g,m) in live:continue
            data['native',H[-1],m].append(rr);cal['native',H[-1]].append(rr)
    for k,v in data.items():v.sort(key=lambda r:(int(r['week']),clock(r['kickoff_utc']),r['game_id']))
    return data,{k:freeze(v) for k,v in cal.items()},live
def canon(r):
    d,strike=terms(r['away'],r['home'],r['market'],r['yes_label']);return d,(d*strike if r['market']=='spread' else strike)
def project(p,orientation):return p if orientation==1 else 1-p
def logit(v):
    z=np.clip(v,1.e-6,1-1.e-6);return np.log(z/(1-z))
def logistic(v):return 1/(1+np.exp(-np.clip(v,-40,40)))
def add_legacy(panel,a,cap,live,menus,laws,cache):
    if panel.h!='T-15m':
        sports_panel(panel,laws,menus,cache)
        return len(panel.config),len(panel.rs)
    m=panel.m;prior=cap['rows'][m];where={}
    exact_keys=('ticker','control_side','settled_native_side','cutoff_utc','provider_snapshot_utc','provider_raw_sha256','native_terms_sha256','yes_gross','no_gross','native_exact_eligible','native_marketwide_certified','settlement_sha256')
    index={r['game_id']:i for i,r in enumerate(prior)}
    for i,r in enumerate(panel.rs):
        g=r['game_id'];old=index.get(g);src=live.get((g,m),{})
        if old is not None and all(src[k]==prior[old][k] for k in exact_keys):where[i]=old
    if not where:return 0,0
    dst=np.asarray(list(where));take=np.asarray(list(where.values()));fn=lambda s:unpack(s,len(prior))[take]
    for p in cap['policies'][m]:
        vv=panel.ctrl.copy();dd=np.zeros(len(vv),bool);vv[dst]=fn(p['v']);dd[dst]=fn(p['d'])
        priority=0 if p['origin']=='Fixed archived grid' or (p['origin']=='team-residual' and 'selector' not in p['name']) else 1
        panel.add(p['name'],vv,dd,p['origin'],p['features'],priority=priority,weekly=p['weekly_eligible'])
    # Reproduce the original 36,228th-setting cohort-wide nomination from earlier exact settlements.
    ids=sorted((i for i,p in enumerate(panel.config) if p['weekly']),key=lambda i:(panel.config[i]['priority'],panel.config[i]['candidate']))
    v=np.asarray(panel.v);d=np.asarray(panel.d);held=panel.ctrl.copy();direct=np.zeros(len(held),bool)
    for wk,lock in panel.locks.items():
        tr=panel.graded&(panel.w<wk)&panel.exact&(panel.settle<lock);test=panel.w==wk
        if tr.sum()>=32 and test.any():
            idx=ids[np.argmax((v[ids][:,tr]==panel.truth[tr]).sum(axis=1))];held[test]=v[idx,test];direct[test]=d[idx,test]
    panel.add('All eligible recipes / earlier-settled weekly nomination',held,direct,'Weekly model selection','Archived exact-horizon prior-settled election',weekly=False)
    return len(panel.config),len(where)
