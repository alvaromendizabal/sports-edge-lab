"""Render every finished NFL fixture against named observation and source policies."""
import csv
import gzip
import json
from collections import Counter
from datetime import datetime
from pathlib import Path
from html import escape

HORIZONS = (('T-5d','observed','5d'),('T-1d','observed','1d'),('T-1h','observed','1h'),('T-15m','observed','15m'),('T-15m','exact','exact'))
MARKETS = ('winner','spread','total')

def read(path):
    if not path.exists():return []
    with (gzip.open(path,'rt') if path.suffix=='.gz' else path.open()) as stream:
        return list(csv.DictReader(stream))

def idx(rows, fields):
    return {tuple(r.get(k,'') for k in fields):r for r in rows}

def yes(value):return str(value).lower() in ('true','1','yes')
def parse(s):return datetime.fromisoformat(s.replace('Z','+00:00'))
def side_label(s,r):
    return r.get('yes_label' if s.upper()=='YES' else 'no_label','') if s and s.upper() in ('YES','NO') else ''
def number(r,k,default=''):return r.get(k,'') or default

def render(folder, helpers):
    d=Path(folder);h=helpers
    hist=read(d/'contract-source-grades.csv')
    games={r['game_id']:[r['game_id'],int(r['week']),r['away'],r['home'],r['away_points'],r['home_points'],r['kickoff_utc']] for r in hist}
    anchored=idx(read(d/'nearest-coverage.csv'),('horizon','game_id','market'))
    ontime=idx(read(d/'ontime-first-coverage.csv'),('horizon','game_id','market'))
    teamother=idx(read(d/'closest-team-coverage.csv'),('selection','horizon','game_id'))
    teamother_votes=idx([r for r in read(d/'closest-team-game-picks.csv.gz') if r.get('rank')=='1'],('selection','horizon','game_id'))
    audit=idx(read(d/'fixture-source-audit.csv'),('horizon','game_id','market'))
    strict=idx(read(d/'cutoffs-raw-coverage.csv'),('horizon','game_id','market'))
    cov=idx(read(d/'cutoffs-coverage.csv'),('horizon','game_id','market'))
    t15=idx(hist,('game_id','market'))
    team=idx(read(d/'team-yes-coverage.csv'),('horizon','game_id'))
    datevotes=idx([r for r in read(d/'cutoffs-game-picks.csv') if r['rank']=='1'],('horizon','lane','game_id','market'))
    teamvotes=idx([r for r in read(d/'team-yes-game-picks.csv') if r['rank']=='1'],('horizon','game_id'))
    near=idx([r for r in (read(d/'nearest-combined-game-picks.csv.gz') or read(d/'nearest-game-picks.csv.gz') or read(d/'nearest-game-picks.csv')) if r.get('rank')=='1'],('horizon','game_id','market'))
    onvotes=idx([r for r in read(d/'ontime-first-combined-game-picks.csv.gz') or read(d/'ontime-first-game-picks.csv.gz') or read(d/'ontime-first-game-picks.csv') if r.get('rank')=='1'],('horizon','game_id','market'))
    upgraded=read(d/'frontier-game-picks.csv.gz')
    for r in upgraded:
        if r.get('roster')=='combined' and r.get('rank')=='1':datevotes[(r['horizon'],r['lane'],r['game_id'],r['market'])]=r
    for r in read(d/'frontier-team-yes-game-picks.csv.gz'):
        if r.get('roster')=='combined' and r.get('rank')=='1':teamvotes[(r['horizon'],r['game_id'])]=r
    allrows=[]
    def add(record):
        rec={k:record.get(k,'') for k in ['view','horizon','game_id','market','status','target_utc','quote_utc','seconds_from_target','ticker','yes_label','no_label','model_pick','control_pick','result','model_correct','source','reason','certified','model','original_issue_utc','price_source','bookmaker_update_utc','gross_yes','gross_no','menu_evidence']}
        if rec['target_utc'] and rec['quote_utc']:rec['seconds_from_target']=round((parse(rec['quote_utc'])-parse(rec['target_utc'])).total_seconds(),3)
        if rec['status']=='tie':rec['reason']='Official tied final. Both team winner contracts have no binary model grade.'
        allrows.append(rec)
    for g in games:
        for horizon,lane,display in HORIZONS:
            for market in MARKETS:
                v=datevotes.get((horizon,lane,g,market),{});key=(horizon,g,market)
                if horizon=='T-15m':
                    r=t15[g,market];ok=bool(r['ticker']) and (lane!='exact' or yes(r['exact']))
                    quote=r['provider_snapshot_utc'] if ok else '';tar=r['cutoff_utc'];status=r['settled_side'] if ok else ''
                    why=r['reason'] if ok else 'Closest verified purchase pair preceded the exact target; see the observed T−15 view.'
                    result=r['settled_pick'];control=r['control_pick'];cert=r['certified']
                else:
                    r=strict.get(key,{});cm=cov.get(key,{});ok=yes(cm.get('valid_pair',''));quote=cm.get('quote_utc','') if ok else '';tar=cm.get('target_utc','');status=cm.get('result','')
                    why=cm.get('reason','');result=side_label(r.get('settled_native_side',''),r);control=side_label(r.get('control_side',''),r);cert=cm.get('certified','')
                tie=ok and market=='winner' and games[g][4]==games[g][5]
                add(dict(view='strict',horizon=display,game_id=g,market=market,status='tie' if tie else 'paired' if ok else 'gap',target_utc=tar,quote_utc=quote,ticker=r.get('ticker','') if ok else '',yes_label=r.get('yes_label','') if ok else '',no_label=r.get('no_label','') if ok else '',model_pick=side_label(v.get('side',''),v),control_pick=control if ok else '',result=result if ok else '',model_correct=v.get('correct',''),source=v.get('source_mode','') or ('Verified same-ticker pair' if ok else ''),model=v.get('candidate',''),reason=why,price_source=(r.get('source_lane') or 'Verified native T−15 archive') if ok else '',bookmaker_update_utc=r.get('bookmaker_update_utc','') or r.get('market_update_utc',''),gross_yes=r.get('yes_gross','') if ok else '',gross_no=r.get('no_gross','') if ok else '',menu_evidence=r.get('selection_certification',''),certified=cert if ok else '',original_issue_utc=v.get('original_source_side_issue_utc','')))
                if lane=='exact':continue
                for design,pairs,votes in [('closest',anchored,near),('ontime',ontime,onvotes)]:
                    r=pairs.get(key,{})
                    if not r:continue
                    v=votes.get(key,{});tie=market=='winner' and games[g][4]==games[g][5]
                    add(dict(view=design,horizon=display,game_id=g,market=market,status='tie' if tie else 'paired',target_utc=r['target_utc'],quote_utc=r['quote_utc'],ticker=r['ticker'],yes_label=r['yes_label'],no_label=r['no_label'],model_pick=side_label(v.get('side',''),r) or v.get('pick',''),control_pick=side_label(r['control_side'],r),result=side_label(r['settled_native_side'],r),model_correct=v.get('correct',''),model=v.get('candidate',''),source=v.get('source_mode',''),price_source=r.get('source',''),bookmaker_update_utc=r.get('bookmaker_update_utc',''),gross_yes=r.get('yes_gross',''),gross_no=r.get('no_gross',''),menu_evidence=r.get('menu_evidence',''),reason=r.get('status',''),certified=r.get('certified',''),original_issue_utc=r.get('original_source_side_issue_utc','')))
            if lane!='exact':
                for selector,mode in [('nearest','teamsclosest'),('ontime-first','teamsontime')]:
                    tr=teamother.get((selector,horizon,g))
                    if not tr:continue
                    v=teamother_votes.get((selector,horizon,g),{});valid=bool(tr['team_a_ticker'] and tr['team_b_ticker']);tie=valid and games[g][4]==games[g][5]
                    add(dict(view=mode,horizon=display,game_id=g,market='winner',status='tie' if tie else 'paired' if valid else 'gap',target_utc=tr['target_utc'],quote_utc=tr['quote_utc'] if valid else '',ticker=' / '.join(t for t in (tr['team_a_ticker'],tr['team_b_ticker']) if t),yes_label=tr['away'],no_label=tr['home'],model_pick=v.get('selected_team',''),control_pick=tr['shorter_payout_team'],result=tr.get('settlement',''),model_correct=v.get('correct',''),source=v.get('source_mode',''),reason=tr.get('disposition',''),model=v.get('candidate',''),price_source='Two separately signed team offers' if valid else '',bookmaker_update_utc=tr.get('bookmaker_update_utc',''),gross_yes=tr.get('team_a_yes_gross',''),gross_no=tr.get('team_b_yes_gross','')))
            if horizon=='T-15m':continue
            r=team.get((horizon,g),{});v=teamvotes.get((horizon,g),{});ok=yes(r.get('paired_observed',''));tie=ok and games[g][4]==games[g][5]
            add(dict(view='teams',horizon=display,game_id=g,market='winner',status='tie' if tie else 'paired' if ok else 'gap',target_utc=r.get('target_utc',''),quote_utc=r.get('quote_utc','') if ok else '',ticker=' / '.join(t for t in (r.get('team_a_ticker'),r.get('team_b_ticker')) if t),yes_label=r.get('team_a',''),no_label=r.get('team_b',''),model_pick=v.get('selected_team',''),control_pick=v.get('shorter_payout_team','') or side_label(v.get('control_side',''),v),result=r.get('result_winner','') if ok else '',model_correct=v.get('correct',''),source=v.get('source_mode',''),reason=r.get('disposition',''),price_source='Two separately signed team offers' if ok else '',gross_yes=v.get('team_a_yes_gross',''),gross_no=v.get('team_b_yes_gross',''),model=v.get('candidate','')))
    for rec in allrows:
        if rec['view']=='strict' and rec['status']=='gap':
            horizon=next(h for h,_,tag in HORIZONS if tag==rec['horizon'])
            a=audit.get((horizon,rec['game_id'],rec['market']),{})
            note=a.get('source_cause') or a.get('reason') or a.get('cause') or a.get('status')
            if note:rec['reason']=note
    import ticket_dashboard
    ticket_dashboard.add_sources(d,read,allrows)
    counts=Counter(r['view'] for r in allrows);assert len(games)==193 and counts['strict']==2895 and counts['teams']==579 and counts.get('closest',0) in (0,2316)
    with (d/'fixture-cutoff-coverage.csv.gz').open('wb') as raw:
        import io
        with gzip.GzipFile(fileobj=raw,mode='wb',mtime=0) as z:
            with io.TextIOWrapper(z,encoding='utf8',newline='') as f:
                w=csv.DictWriter(f,fieldnames=list(allrows[0]));w.writeheader();w.writerows(allrows)
    # Repeated evidence strings are dictionary-encoded to keep every game available offline.
    words=[];codes={}
    def code(v):
        v=str(v)
        if v not in codes:codes[v]=len(words);words.append(v)
        return codes[v]
    keys=list(allrows[0]);compact=[[code(r[k]) for k in keys] for r in allrows]
    rankdata=[]
    for mode,files in [('strict',['frontier-top-five.csv','cutoffs-top-five.csv']),('teams',['frontier-team-yes-top-five.csv','team-yes-top-five.csv']),('ontime',['ontime-first-combined-top-five.csv','ontime-first-top-five.csv']),('closest',['nearest-combined-top-five.csv','nearest-top-five.csv']),('teamsontime',['closest-team-top-five.csv']),('teamsclosest',['closest-team-top-five.csv'])]:
        available={}
        for file in reversed(files):
            for row in read(d/file):
                if row.get('roster','combined')!='combined':continue
                if mode in ('teamsontime','teamsclosest') and row.get('selection')!=('ontime-first' if mode=='teamsontime' else 'nearest'):continue
                if not row.get('rank','').isdigit():continue
                hh=next((tag for horizon,lane,tag in HORIZONS if row['horizon']==horizon and ((mode=='strict' and row['lane']==lane) or (mode!='strict' and lane=='observed'))),'')
                q=[mode,hh,row['market'],int(row['rank']),row['candidate'],row['correct'],row['graded'],row['control_correct'],row['direct'],row['fallback'],row['feature_set'],row.get('independent_graded','0')]
                available[tuple(q[:4])]=q
        rankdata.extend(available.values())
    rankdata=ticket_dashboard.add_ranks(d,read,rankdata)
    sports=read(d/'sports-all-games.csv');sportcols=['game_id','horizon','candidate','winner_pick','p_away','away_points','home_points','latest_source_utc','source','direct','clock_role','original_forecast_issue_utc']
    sportdata=[[code(r.get(k,'')) for k in sportcols] for r in sports if r['game_id'] in games]
    weekly=[]
    for mode,file in [('strict','frontier-weekly-selector.csv'),('ontime','ontime-first-weekly-selector.csv'),('closest','nearest-weekly-selector.csv'),('teams','team-yes-weekly-selector.csv'),('teamsclosest','closest-team-weekly-selector.csv'),('teamsontime','closest-team-weekly-selector.csv')]:
        for v in read(d/file):
            if v.get('design') and v['design']!='native':continue
            if mode in ('teamsclosest','teamsontime') and v.get('selection')!=('nearest' if mode=='teamsclosest' else 'ontime-first'):continue
            tag=next((t for hh,ln,t in HORIZONS if hh==v['horizon'] and ((mode=='strict' and ln==v.get('lane')) or (mode!='strict' and ln=='observed'))),'')
            weekly.append([mode,tag,v['market'],v['correct'],v['graded'],v['control_correct']])
    frozen={(r[0],r[1],r[2]):r for r in weekly}
    for r in read(d/'winner-ticket-weekly-selector.csv'):
        if ticket_dashboard.include_ticket(r):
            k=ticket_dashboard.MODES[r['rule']],ticket_dashboard.TAGS[r['horizon']],'winner'
            frozen[k]=[*k,r['correct'],r['graded'],r['control_correct']]
    data={'ticket_census':read(d/'winner-ticket-census.csv'),'weekly':list(frozen.values()),'ranks':rankdata,'sports':sportdata,'sportcols':sportcols,'games':sorted(games.values(),key=lambda g:(g[1],g[6],g[0])),'words':words,'columns':keys,'rows':compact}
    (d/'fixture-review-data.js').write_text('window.FIXTURE_REVIEW='+json.dumps(data,separators=(',',':'),ensure_ascii=False)+';\n')
    opts=lambda o:''.join('<option value="'+escape(k)+'">'+escape(v)+'</option>' for k,v in o)
    modes=[('strict','Available by deadline'),('closest','Closest pregame quote'),('teams','Two team YES contracts')] if anchored else [('strict','Available by deadline'),('teams','Two team YES contracts')]
    if teamother:modes += [('teamsontime','Two team YES · on time first'),('teamsclosest','Two team YES · closest pregame')]
    if ontime:modes=[('ontime','On time first · fill gaps before kickoff')]+modes
    timeline=[('5d','5 days'),('1d','1 day'),('1h','1 hour'),('15m','15 minutes · at or before'),('exact','15 minutes · exact')]
    body='<div class="coverage-controls"><label>Quote policy<select id="cv-view">'+opts(modes)+'</select></label><label>Before kickoff<select id="cv-time">'+opts(timeline)+'</select></label><label>Week<select id="cv-week">'+opts([('','All 13 played weeks')]+[(str(i),str(i)) for i in range(1,14)])+'</select></label><label>Team or game<input id="cv-search" type="search" placeholder="e.g. Dallas or DAL"></label><label>Show<select id="cv-status">'+opts([('all','Every game'),('missing','Missing any quote'),('late','Quote after target'),('tie','Tied final')])+'</select></label></div>'
    if sports:
        sportlabels={'F':'F · fitted score/rest','R':'R · eight-game scoring form','O':'O · opponent-adjusted eight-game form','N202':'N202 · original margin and total laws','Xraw':'Xraw · uncalibrated XGBoost margin','Xbeta':'Xbeta · calibrated XGBoost margin','N231issued':'N231 · originally issued law','N231sealed':'N231 · verified original state','score trio':'Median of three score models','all available median':'Median of dated available models'}
        optsports=opts([('','Hide score-only view')]+[(c,sportlabels.get(c,c)) for c in sorted(set(r['candidate'] for r in sports))]);body+='<label class="sport-selector">Independent score projection<select id="cv-sport">'+optsports+'</select></label><p class="cv-footnote">Price-free forecasts use only dated football information. F fits scoring and rest on 2025 data. R averages eight-game team and opponent form. O adjusts that form for opponents faced. Incomplete score heads may supply directions alone. A reconstructed prediction carries its own source clock.</p>'
    body+='<div id="cv-tickets" class="cv-team-highlight"></div><p id="cv-explain" class="lede"></p><div id="cv-totals" class="review-totals"></div><div id="cv-ranks"></div><div class="cv-heading"><h2>Game ledger</h2><span id="cv-count" aria-live="polite"></span></div><div id="cv-results"></div><noscript><p>Open the complete fixture CSV below for all 193 games and their quote times.</p></noscript>'
    body+=h.sec('Data and methods','<div class="actions">'+h.dl('fixture-cutoff-coverage.csv.gz','Every game and market · CSV')+h.dl('ontime-first-combined-top-five.csv','On-time-first ranks')+h.dl('nearest-combined-top-five.csv','Nearest pregame ranks')+h.dl('ontime-first-rank-comparison.csv','Cohort matching')+h.dl('sports-top-five.csv','Top five score-only forecasts')+h.dl('frontier-top-five.csv','Strict cutoff comparison')+h.dl('sports-season.csv','Price-free forecasts')+h.dl('cutoffs.html','Cutoff model ranks')+h.dl('historical-picks.html','T−15 picks and grades')+h.dl('fixture-source-audit.csv','2,178 source investigations')+h.dl('closest-team-top-five.csv','Closest team YES ranks')+h.dl('season.html','Full season and upcoming fixtures')+'</div>')
    body+='<script src="fixture-review-data.js"></script><script defer src="fixture-review.js"></script>'
    html=h.doc('coverage','All 193 played games','Find the model side, fixed shorter-payout control and settled outcome for a game. Each quote is shown against the cutoff you select.',body)
    return html
