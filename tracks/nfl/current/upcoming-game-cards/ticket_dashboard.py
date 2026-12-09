"""Join winning model decisions to their exact purchased tickets and snapshot clocks."""
from collections import defaultdict

MODES={'strict':'strict','nearest':'closest','ontime-first':'ontime','strict team YES':'teams','nearest team YES':'teamsclosest','ontime-first team YES':'teamsontime'}
TAGS={'T-5d':'5d','T-1d':'1d','T-1h':'1h','T-15m':'15m'}

def display(row):
    return 'exact' if row.get('lane')=='exact' else TAGS[row['horizon']]

def include_ticket(row):
    return row.get('rule') in ('strict','nearest','ontime-first')

def add_sources(folder, read, records):
    winners={(r['rule'],r['horizon'],r['game_id']):r for r in read(folder/'winner-ticket-game-picks.csv.gz') if r['rank']=='1' and include_ticket(r)}
    grade_rows=read(folder/'error-game-picks.csv.gz')
    frontier={(r['design'],r['horizon'],r['game_id'],r['market'],r['lane']):r for r in grade_rows if r['rank']=='1'}
    # Rewrite only the displayed policy and contract when the comparison rule changes.
    lookup={(r['view'],r['horizon'],r['game_id'],r['market']):r for r in records}
    for rec in records:
        rec.update(contract_design='',purchased_ticker='',purchased_side='',control_ticker='',control_purchase_side='',effective_decision_utc='')
        design=next((k for k,v in MODES.items() if v==rec['view']),None)
        if not design:continue
        h='T-15m' if rec['horizon']=='exact' else next((k for k,v in TAGS.items() if v==rec['horizon']),None)
        if not h:continue
        lane='exact' if rec['horizon']=='exact' else 'observed' if design.startswith('strict') else 'actual'
        vote=frontier.get((design,h,rec['game_id'],rec['market'],lane))
        if vote:
            assert (rec['ticker']==vote['ticker'] or rec['view'].startswith('teams') or rec['status']=='gap'), (design,h,rec['game_id'],rec['market'],rec['ticker'],vote['ticker'])
            rec.update(model_pick=vote['pick'],model_correct=vote['correct'],source=vote['source_mode'],model=vote['candidate'],original_issue_utc=vote.get('original_side_issue_utc',''))
    for raw in read(folder/'winner-ticket-coverage.csv'):
        if not include_ticket(raw):continue
        rule,h,g=raw['rule'],raw['horizon'],raw['game_id']
        rec=lookup[MODES[rule],TAGS[h],g,'winner']
        archived=winners.get((rule,h,g),{})
        vote=frontier.get(('winner ticket '+rule,h,g,'winner','actual'),archived)
        paired=bool(raw.get('quote_utc') and raw.get('ticker'))
        tie=paired and raw['away_points']==raw['home_points']
        side=vote.get('side','');ctrl=raw.get('control_side','')
        leg='first' if side=='YES' else 'second' if side=='NO' else ''
        control_leg='first' if ctrl=='YES' else 'second' if ctrl=='NO' else ''
        actual=lambda side: raw.get('yes_label','') if side=='YES' else raw.get('no_label','') if side=='NO' else ''
        rec.update(status='tie' if tie else 'paired' if paired else 'gap',target_utc=raw.get('nominal_target_utc','') or raw['target_utc'],quote_utc=raw.get('quote_utc',''),ticker=raw.get('ticker',''),yes_label=raw.get('yes_label',''),no_label=raw.get('no_label',''),seconds_from_target=raw.get('signed_seconds_from_target',''),model_pick=actual(side),control_pick=actual(ctrl),result=actual(raw.get('settled_native_side','')),model_correct=vote.get('correct',''),source=vote.get('source_mode',''),model=vote.get('candidate',''),original_issue_utc=vote.get('original_side_issue_utc') or vote.get('original_source_side_issue_utc',''),price_source=raw.get('source',''),bookmaker_update_utc=raw.get('bookmaker_update_utc',''),gross_yes=raw.get('price_first',''),gross_no=raw.get('price_second',''),reason='Official tied final. No binary grade.' if tie else raw.get('disposition') or raw.get('status',''),menu_evidence=raw.get('grade_evidence',''),certified=raw.get('certified',''),contract_design=raw.get('design',''),purchased_ticker=raw.get(leg+'_ticket','') if leg else '',purchased_side=raw.get(leg+'_ticket_side','') if leg else '',control_ticker=raw.get(control_leg+'_ticket','') if control_leg else '',control_purchase_side=raw.get(control_leg+'_ticket_side','') if control_leg else '',effective_decision_utc=raw.get('effective_decision_utc',''))

def add_ranks(folder,read,rankdata):
    ranks={tuple(r[:4]):r for r in rankdata}
    def put(v,mode,tag):
        r=[mode,tag,v['market'],int(v['rank']),v['candidate'],v['correct'],v['graded'],v['control_correct'],v['direct'],v['fallback'],v['feature_set'],v.get('independent_graded','0')]
        ranks[tuple(r[:4])]=r
    for v in read(folder/'winner-ticket-top-five.csv'):
        if include_ticket(v):put(v,MODES[v['rule']],TAGS[v['horizon']])
    for v in read(folder/'error-top-five.csv'):
        if v.get('roster')!='combined' or v['lane']=='certified':continue
        design=v['design']
        if design not in MODES:continue
        if v['market']=='winner' and design in ('strict','nearest','ontime-first') and v['lane']!='exact':continue
        put(v, MODES[design],display(v))
    for v in read(folder/'error-top-five.csv'):
        if v.get('roster')=='combined' and v['design'].startswith('winner ticket '):
            rule=v['design'].removeprefix('winner ticket ')
            if rule in MODES:put(v,MODES[rule],TAGS[v['horizon']])
    return list(ranks.values())
