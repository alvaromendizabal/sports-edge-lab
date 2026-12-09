"""Run the owner's reviewed market picks at the normal pregame publication step."""
import gzip
import json
from collections import defaultdict
from pathlib import Path
from datetime import datetime, timezone

from champion_picks import table, clock, run_ranked, encode, csv_bytes
from t15_support import atomic

def unpack(bundle):
    def data(filename):return bundle.read('reviewed-primary/'+filename)
    orig=json.loads(gzip.decompress(data('n202.json.gz')))
    state=json.loads(gzip.decompress(data('winner-history.json.gz')))
    state['n202']=orig
    return json.loads(data('selection.json')),state,json.loads(data('earlier-pairs.json'))

def earlier_index(rows):
    out=defaultdict(list)
    for row in rows:
        if row.get('clock') and row.get('receipt') and row.get('yes_gross') and row.get('no_gross'):
            out[row['game_id'],row['market']].append(row)
    return out

def as_pair(r):
    return dict(game_id=r['game_id'],market=r['market'],ticker=r['ticker'],clock=r['quote_utc'],available=r['quote_available_utc'],receipt=r['quote_sha256'],
                yes_label=r['yes_label'],no_label=r['no_label'],yes_gross=r['yes_gross'],no_gross=r['no_gross'])

def run(bundle,fixtures,obs,public,cache,scope,ledger_scope,qualification,progress):
    spec,state,seed=unpack(bundle)
    from menu_consensus import GRADED
    # Replace the team's previous training evidence only with rows from a complete signed return.
    prior={(r['game_id'],r['market']):r for r in state['settled']}
    if ledger_scope is not None:
        ledger=ledger_scope/'public/asof-t15-ledger.csv'
        targets=ledger_scope/'public/season-targets.csv'
        if ledger.is_file() and targets.is_file():
            from team_residual import oriented_terms
            orientations=oriented_terms(bundle,ledger.parent)
            for r in table(ledger.read_bytes()):
                if r['season'] in ('2025','2026') and r['market']=='winner' and r['status'] in GRADED and r['settlement_sha256']:
                    a,b=orientations.get((r['game_id'],'winner',r['ticker']),('',''))
                    prior[r['game_id'],r['market']]=dict(r,yes_team=a,no_team=b)
            state['settled']=list(prior.values())
    previous=table(bundle.read('reviewed-primary/champion-picks.csv'))
    paths=[cache/'promoted-calls.json']
    if scope is not None:paths.append(scope/'public/reviewed-primary/champion-picks.csv')
    for path in paths:
        if path.is_file():
            previous.extend(json.loads(path.read_bytes()) if path.suffix=='.json' else table(path.read_bytes()))
    seed.extend(as_pair(r) for r in previous if r.get('pick'))
    fx=[]
    for f in fixtures:
        start=f.get('scheduled_start_utc')
        if start and f.get('season_type','REG') in ('REG','POST') and f.get('week') is not None:
            a,h=f.get('teams') or [f['away'],f['home']]
            fx.append(dict(game_id=f['game_id'],week=f['week'],start=start,away=a,home=h))
    now=datetime.now(timezone.utc).isoformat()
    # Bounded qualification replays the published issue at its original clock.
    if qualification:
        now=spec['acceptance_as_of_utc']
    summary=run_ranked(spec,fx,obs,earlier_index(seed),previous,state,now,public/'reviewed-primary',progress)
    rows=table((public/'reviewed-primary/champion-picks.csv').read_bytes())
    from current_team_winners import run as run_current_team_winners
    team_name = 'current-team-winner-picks.csv'
    team_reference = json.loads(bundle.read('reviewed-primary/current-team-winner-receipt.json'))
    stored = table(bundle.read('reviewed-primary/'+team_name))
    team_cache = cache/'promoted-team-winner-calls.json'
    if scope is not None:
        earlier_file=scope/'public/reviewed-primary'/team_name
        if earlier_file.is_file():
            stored.extend(table(earlier_file.read_bytes()))
    if team_cache.is_file():
        stored.extend(json.loads(team_cache.read_bytes()))
    team_clock = team_reference['as_of_utc'] if qualification else now
    team_rows, team_summary = run_current_team_winners(spec,state,fx,obs,stored,rows,team_clock,public/'reviewed-primary')
    if not qualification:
        by_identity = {}
        for row in stored+team_rows:
            key = (row['game_id'],row.get('input_identity'))
            if row.get('issue_utc') and (key not in by_identity or clock(row['issue_utc'])<clock(by_identity[key]['issue_utc'])):
                by_identity[key] = row
        atomic(team_cache,encode(list(by_identity.values())))
    if progress:
        progress('Reprice available pairs of team YES winner offers',len(team_rows),len(team_rows))
    if not qualification:
        indexed={(r['game_id'],r['market'],r.get('input_identity')):r for r in previous+rows if r.get('pick')}
        atomic(paths[0],encode(list(indexed.values())))
    return rows,summary

def apply_to_board(rows,champions):
    """Retain original score-model clocks and show the actual champion as the published choice."""
    selected={(r['game_id'],r['market']):r for r in champions}
    output=[]
    for r in rows:
        r=dict(r);p=selected.get((r['game_id'],r['market']))
        if p:
            r.update(score_model_pick=r.get('pick'),score_model_probability=r.get('probability'),score_model_issue_utc=r.get('issued_utc'),
                     score_model_quote_utc=r.get('quote_observed_utc'),score_model_ticker=r.get('ticker'),model_name=p['model_name'],model_id=p['model_id'],
                     pick=p['pick'],chosen_side=p['side'],probability=p['side_probability'],probability_basis=p['probability_basis'],market_control_pick=p['fixed_control'],
                     issued_utc=p['issue_utc'],selection_utc=p['selection_utc'],quote_observed_utc=p['quote_utc'],ticker=p['ticker'],yes_label=p['yes_label'],no_label=p['no_label'],
                     yes_gross_payout=p['yes_gross'],no_gross_payout=p['no_gross'],source_pair_sha256=p['quote_sha256'],model_decision_source=p['decision_source'],
                     status=p['status'],issue_class='REVIEWED_PRIMARY_PREGAME' if p['pick'] else 'AWAITING_PAIRED_TERMS')
        output.append(r)
    return output
