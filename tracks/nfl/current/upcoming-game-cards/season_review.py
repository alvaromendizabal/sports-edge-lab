"""Build the 2026 leaderboard from signed historical scorecards and frozen policies."""
import csv
import json
from collections import defaultdict
from html import escape
from pathlib import Path

HORIZONS = [('T-5d', '5 days'), ('T-1d', '1 day'), ('T-1h', '1 hour'), ('T-15m', '15 minutes')]
MODES = {'strict': 'At or before the target', 'ontime-first': 'On time first, then closest later pregame', 'nearest': 'Closest pregame on either side'}
MARKETS = ('winner', 'spread', 'total')

def rows(folder, name):
    path = folder / name
    if not path.is_file():
        return []
    with path.open(newline='') as stream:
        return list(csv.DictReader(stream))

def option(key, label):
    return '<option value="' + escape(key) + '">' + escape(label) + '</option>'

def draw(data, web):
    ranks = [r for r in rows(data, 'error-top-five.csv') if r['roster'] == 'combined']
    if not ranks:
        return ''
    cohorts = rows(data, 'error-scope.csv')
    improvements = rows(data, 'error-improvement.csv')
    future = [r for r in rows(data, 'error-future.csv') if r['combined_rank'] == '1' and r['beats_incumbent'] == 'True']
    feature_keys = ['design','horizon','market','lane','rank','candidate','correct','graded','control_correct','direct','fallback','feature_set','family','independent_graded']
    payload = {'rows':[{k:r[k] for k in feature_keys} for r in ranks], 'ticket_census':rows(data,'winner-ticket-census.csv'),'scope':cohorts, 'improvements':improvements, 'future':future}
    import gzip
    from collections import Counter
    origins=defaultdict(Counter)
    with gzip.open(data/'error-game-picks.csv.gz','rt') as stream:
        for row in csv.DictReader(stream):
            if row['rank']=='1':
                origins['|'.join([row['design'],row['horizon'],row['lane'],row['market']])][row['source_mode']]+=1
    payload['origins']={k:dict(v) for k,v in origins.items()}
    encoded = json.dumps(payload,separators=(',',':'),ensure_ascii=False).replace('</','<\\/')
    (data/'season-review-data.js').write_text('window.SEASON_REVIEW='+encoded+';\n')
    tab='<div class="study-controls"><label>Before kickoff <select id="study-horizon">'+''.join(option(k,v) for k,v in HORIZONS)+'</select></label><label>Quote selection <select id="study-mode">'+''.join(option(k,v) for k,v in MODES.items())+'</select></label><label id="population-wrap">15-minute population <select id="study-lane">'+option('observed','At or just before 15 minutes')+option('exact','Exact 15 minutes')+option('certified','Certified native market')+'</select></label></div>'
    body=tab+'<p id="study-timing"></p><div id="study-summary" class="review-totals"></div><div id="study-native"></div><div id="study-ranked"></div><div id="study-future"></div>'
    body+=web.sec('Reproduce this review','<div class="actions">'+''.join(web.dl(name,label) for name,label in [('error-top-five.csv','Top five and features'),('error-scope.csv','Candidate counts and coverage'),('error-game-picks.csv.gz','Individual votes and settlements'),('error-fit-folds.csv','Training and validation clocks'),('error-weekly-freezes.csv','Week-by-week policy selection'),('error-improvement.csv','Challenger gains'),('error-future.csv','Current challenger issues'),('coverage.html','Game-by-game ledger')])+'</div>')
    body+='<script src="season-review-data.js"></script><script defer src="season-review.js"></script>'
    return web.doc('study','Season model review','Compare the highest-accuracy policies by market, quote time and source across all 193 completed games.',body)

def upcoming_cards(folder,game,clock,asof):
    """Show issued decisions on each cutoff's own contract under the model that leads its defined population."""
    from datetime import datetime
    from functools import lru_cache
    if not hasattr(upcoming_cards,'cache'):
        institutions=defaultdict(list)
        for r in rows(folder,'error-top-five.csv'):
            if r['rank']=='1' and r['roster']=='combined' and r['lane'] in ('observed','actual') and r['design'] in ('strict','strict team YES','winner ticket strict'):
                institutions[r['horizon'],r['market']].append((r['design'],r['candidate']))
        issues=defaultdict(list)
        sources = [('cutoffs-future.csv','strict'),('frontier-future.csv','strict'),('team-yes-future.csv','strict team YES'),('frontier-team-yes-future.csv','strict team YES'),('error-future.csv','')]
        for name,default in sources:
            for r in rows(folder,name):
                design=(r['design'] if name=='error-future.csv' else default)
                if r.get('roster','combined')!='combined' or r.get('lane') not in ('observed','actual') or not r.get('quote_utc') or not r.get('issue_utc'):
                    continue
                leaders=institutions[r['horizon'],r['market']]
                if (design,r['candidate']) not in leaders:continue
                if name=='error-future.csv' and r['combined_rank']!='1':continue
                side=r.get('side','')
                pick=r.get('pick') or r.get('selected_team') or (r.get(side.lower()+'_label') if side else '')
                if not pick:continue
                t=lambda value: datetime.fromisoformat(value.replace('Z','+00:00'))
                if t(r['quote_utc'])>t(r['target_utc']) or t(r['issue_utc'])>t(asof):continue
                actual=dict(r,pick=pick,comparison_design=design)
                issues[r['game_id'],r['horizon'],r['market']].append(actual)
        calendar={(r['game_id'],r['horizon']):r['target_utc'] for r in rows(folder,'cutoff-calendar.csv')}
        upcoming_cards.cache=(calendar,issues)
    calendar,issues=upcoming_cards.cache
    out=[]
    to_time=lambda value: datetime.fromisoformat(value.replace('Z','+00:00'))
    for h,tag,name in [('T-5d','5d','Five days'),('T-1d','1d','One day'),('T-1h','1h','One hour')]:
        target=calendar.get((game,tag))
        if not target:continue
        ranked=any(issues.get((game,h,m)) for m in MARKETS)
        title=escape(name)+' before kickoff · '+escape(clock(target))
        if not ranked:
            text='Deadline ahead.' if to_time(target)>to_time(asof) else 'No verified issue from a leading policy on a qualifying pair.'
            out.append('<div><b>'+title+'</b><p>'+text+'</p></div>')
            continue
        legs=[]
        for market in MARKETS:
            offers=issues.get((game,h,market),[])
            if not offers:
                legs.append('<li><b>'+market.title()+'</b> · No verified issued leader for this cutoff.</li>')
                continue
            by_source={}
            for r in offers:
                key=r['comparison_design']
                if key not in by_source or to_time(r['issue_utc'])<to_time(by_source[key]['issue_utc']):by_source[key]=r
            for design,r in by_source.items():
                timing='Issued by target' if to_time(r['issue_utc'])<=to_time(target) else 'Reconstructed on an earlier quote, issued after the target'
                target_source={'strict':'Native ticker','strict team YES':'Two team YES purchases','winner ticket strict':'Matched winner tickets'}[design]
                legs.append('<li><b>'+market.title()+' · '+escape(r['pick'])+'</b><small>'+escape(target_source)+' · '+escape(r['candidate'])+'</small><small>Quote '+escape(clock(r['quote_utc']))+' · Issue '+escape(clock(r['issue_utc']))+'</small><small>'+timing+'</small></li>')
        out.append('<div><b>'+title+'</b><ul>'+''.join(legs)+'</ul></div>')
    return '<details class="cutoff-card"><summary>Issued picks at 5 days, 1 day and 1 hour</summary><div>'+''.join(out)+'</div><a href="model-review.html">Compare the cutoff leaders</a></details>'
