"""Rank genuine two-team YES offers; keep the two independently purchasable tickers separate."""
from collections import defaultdict
from fractions import Fraction
import json
from cutoff_rank import Panel,clock,iso,read_csv,freeze
from cutoff_models import sports_panel
from model_laws import team
def rank_two_yes(path,horizons,laws,asof,out,menu_load,elect,qualified,source_fix):
    if not path.is_file():return
    loaded=read_csv(path);groups=defaultdict(list);allrows=defaultdict(list);index={}
    seconds={'T-5d':432000,'T-1d':86400,'T-1h':3600}
    for r in loaded:
        h=r['horizon']
        if h not in horizons:continue
        g=r['game_id'];m='winner';k=clock(r['kickoff_utc']);at=clock(r['target_utc']);q=clock(r['quote_utc']);ss=clock(r['score_utc'])
        a,b=r['team_a'],r['team_b'];base=dict(game_id=g,season_type=r['season_type'],market=m,kickoff_utc=r['kickoff_utc'],target_utc=r['target_utc'],quote_utc=r['quote_utc'],week=r['week'])
        ka,kb=r['team_a_ticker'],r['team_b_ticker'];has=bool(ka and kb);status=r['result_winner']
        out['team-yes-coverage.csv'].append(dict(horizon=h,game_id=g,season_type=r['season_type'],week=r['week'],team_a=a,team_b=b,team_a_ticker=ka,team_b_ticker=kb,target_utc=r['target_utc'],quote_utc=r['quote_utc'],result_winner=status,paired_observed=has,source_sha256=r['source_sha256'],disposition=r['disposition']))
        if k is None or at is None:continue
        assert k-at==seconds[h]
        allrows[h,r['season_type']].append(base)
        if not has or r['season_type']!='REG':continue
        if not (ka!=kb and ka.rsplit('-',1)[0]==kb.rsplit('-',1)[0] and q is not None and clock(r['bookmaker_update_utc'])<=q<=at<k and q<=asof and qualified(r['source_sha256']) and qualified(r['terms_sha256'])):raise ValueError('Invalid two-YES source '+g)
        x,y=Fraction(r['team_a_yes_gross']),Fraction(r['team_b_yes_gross']);assert min(x,y)>1
        canonical=a if x<y else b
        if canonical!=r['shorter_payout_team']:raise ValueError('Two-YES price control mismatch')
        result='YES' if status==a else 'NO' if status==b else 'TIE' if status.upper() in ('TIE','VOID','PUSH') else ''
        if result:
            assert ss and ss>k and qualified(r['official_score_sha256'])
            assert (int(r['team_a_score'])>int(r['team_b_score']))==(result=='YES') and (int(r['team_a_score'])<int(r['team_b_score']))==(result=='NO')
        comp='YES' if canonical==a else 'NO';base.update(away=team(a),home=team(b),ticker=ka+' & '+kb,yes_label=a,no_label=b,market_p=float((1/x)/(1/x+1/y)),control_side=comp,settled_native_side=result,settlement_utc=r['score_utc'],grade_evidence='Winner corroborated by both team contracts and official final score',exact=q==at,certified=False,can_issue=not result and asof<k,reached=at<=asof,issue_utc=iso(asof))
        groups[h].append(base);index[h,g]=r
    for h,rows in groups.items():
        temp=defaultdict(list);pg=Panel(h,'winner',sorted(rows,key=lambda r:(int(r['week']),clock(r['kickoff_utc']),r['game_id'])));pg.locks=freeze(allrows[h,'REG']);sports_panel(pg,laws,menu_load(path.parent,h),temp);elect(pg,temp)
        for lane in ('observed','exact'):pg.summarize(lane,temp)
        for n,arr in temp.items():
            target=n.replace('cutoffs-','team-yes-')
            for row in arr:
                r=dict(row)
                if r.get('game_id') and (h,r['game_id']) in index:
                    src=index[h,r['game_id']];r.update(team_a=src['team_a'],team_b=src['team_b'],team_a_ticker=src['team_a_ticker'],team_b_ticker=src['team_b_ticker'],team_a_yes_gross=src['team_a_yes_gross'],team_b_yes_gross=src['team_b_yes_gross'],shorter_payout_team=src['shorter_payout_team'],result_winner=src['result_winner'])
                    if 'side' in r:
                        away=r.pop('side')=='YES';r['selected_team']=src['team_a'] if away else src['team_b'];r['p_away']=r.pop('p_yes','');r['selected_ticker']=src['team_a_ticker'] if away else src['team_b_ticker']
                    for k in ('control_side','settled_native_side','yes_label','no_label','ticker'):r.pop(k,None)
                    if 'eligible_source_p_yes' in r:r['eligible_source_p_away']=r.pop('eligible_source_p_yes')
                r['contract_design']='Two separately priced named-team YES purchases; independent of native single-ticker cohort'
                out[target].append(r)

        pg.details.clear()
        del pg,temp
        import gc
        gc.collect()
