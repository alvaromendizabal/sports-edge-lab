"""Choose real winner purchase offers by their timing across both verified Kalshi contract designs."""
import argparse
import csv
import gc
import gzip
import hashlib
import json
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

from closest_books import WINDOWS
from closest_models import promoted_ids, add_ballots
from cutoff_models import sports_panel
from cutoff_rank import Panel, clock, freeze, read_csv
from cutoff_report import save_csv
from model_laws import Laws
from multicutoff import current_law_inputs, effective_weekly

RULES = ('strict', 'ontime-first', 'nearest', 'strict-decision-at-target')


def native_choice(r):
    if not r.get('ticker'):
        return None
    out = dict(r, first_ticket=r['ticker'], second_ticket=r['ticker'],
               first_ticket_side='YES', second_ticket_side='NO', design='Native YES and NO')
    return out


def two_team_choice(r):
    if not r.get('team_a_ticker'):
        return None
    away, home = r['away'], r['home']
    a, b = r['team_a_ticker'], r['team_b_ticker']
    assert a != b and a.rsplit('-', 1)[0] == b.rsplit('-', 1)[0]
    assert away != home and r['shorter_payout_team'] in (away,home)
    return dict(r, market='winner', ticker=a+' & '+b, first_ticket=a, second_ticket=b,
                first_ticket_side='YES', second_ticket_side='YES', design='Two team YES offers',
                yes_label=away, no_label=home, yes_gross=r['team_a_yes_gross'], no_gross=r['team_b_yes_gross'],
                away_points=r['away_score'],home_points=r['home_score'],
                control_side='YES' if r['shorter_payout_team']==away else 'NO',
                settled_native_side=r['settlement'], settlement_utc=r['score_utc'],
                settlement_sha256=r['official_score_sha256'],certified=False,source='The Odds API / Kalshi H2H',
                grade_evidence='Both team settlement clocks and authenticated NFL final score',
                original_source_model_issue_utc='',original_source_side_issue_utc='')


def validate(r):
    quote, kick, deadline = map(clock, (r['quote_utc'],r['kickoff_utc'],r['target_utc']))
    assert clock(r['bookmaker_update_utc'])<=quote<kick and quote<clock(r['settlement_utc'])
    assert int(quote-deadline)==int(r['signed_seconds_from_target'])
    assert all(len(r[k])==64 for k in ('source_sha256','terms_sha256','official_score_sha256','settlement_sha256'))
    a, b = Fraction(r['yes_gross']),Fraction(r['no_gross'])
    assert min(a,b)>1 and r['control_side']==('YES' if a<b else 'NO')
    scores={r['away']:int(r['away_points']),r['home']:int(r['home_points'])}
    diff=scores[r['yes_label']]-scores[r['no_label']]
    assert r['settled_native_side']==('YES' if diff>0 else 'NO' if diff<0 else 'TIE')
    return dict(r, price_first=str(a),price_second=str(b),market_p=float((1/a)/(1/a+1/b)),
                nominal_target_utc=r['target_utc'],exact=quote==deadline,certified=str(r['certified']).lower()=='true',
                can_issue=False,reached=True)


def choices(data,quotes):
    teams=defaultdict(lambda:defaultdict(list))
    strict=defaultdict(list)
    for r in read_csv(quotes/'team-yes.csv'):
        if r['season_type']!='REG' or not r['team_a_ticker'] or not r['team_b_ticker'] or not r['score_utc'] or not r['result_winner']:continue
        signed=dict(r,away=r['team_a'],home=r['team_b'],away_score=r['team_a_score'],home_score=r['team_b_score'],
                 settlement='YES' if r['result_winner']==r['team_a'] else 'NO' if r['result_winner']==r['team_b'] else 'TIE')
        strict[r['game_id']].append(two_team_choice(signed))
    for r in read_csv(data/'closest-team-coverage.csv'):
        if r['selection'] in ('nearest','ontime-first'):
            teams[r['selection']][r['horizon'],r['game_id']].append(two_team_choice(r))
    output=[];active=defaultdict(list)
    for strategy in ('nearest','ontime-first'):
        for n in read_csv(data/(strategy+'-coverage.csv')):
            if n['market']!='winner':continue
            key=n['horizon'],n['game_id']
            candidates=[c for c in (native_choice(n),*teams[strategy].get(key,()),*strict[n['game_id']]) if c]
            candidates=[dict(c,horizon=n['horizon'],target_utc=n['target_utc'],signed_seconds_from_target=int(clock(c['quote_utc'])-clock(n['target_utc']))) for c in candidates]
            for c in candidates:
                gap=c['signed_seconds_from_target']
                c.update(within_nominal_deadline=gap<=0,absolute_seconds_from_target=abs(gap))
            assert all(clock(c['kickoff_utc'])==clock(n['kickoff_utc']) for c in candidates)
            for rule in (('nearest',) if strategy=='nearest' else ('strict','strict-decision-at-target','ontime-first')):
                target=clock(n['target_utc'])
                timely=[r for r in candidates if clock(r['quote_utc'])<=target]
                eligible=candidates if rule=='nearest' else timely or (candidates if rule=='ontime-first' else [])
                if not eligible:
                    output.append(dict(rule=rule,game_id=n['game_id'],week=n['week'],horizon=n['horizon'],away=n.get('away',''),home=n.get('home',''),target_utc=n['target_utc'],quote_utc='',kickoff_utc=n['kickoff_utc'],status='No verified purchase pair by deadline'));continue
                def order(r):
                    q=clock(r['quote_utc'])
                    return abs(q-target), q>target, r['design']!='Native YES and NO'
                r=validate(min(eligible,key=order))
                decision=r['target_utc'] if rule=='strict-decision-at-target' else r['quote_utc']
                r.update(rule=rule,effective_decision_utc=decision,
                         timing='On time' if clock(r['quote_utc'])<=target else 'Later pregame',
                         status='Official tie' if r['settled_native_side']=='TIE' else 'Graded')
                metrics=dict(r,target_utc=decision,nominal_utc=r['nominal_target_utc'])
                active[rule,r['horizon']].append(metrics)
                output.append(r)
    return output,active


def run(data,root,ledger,quotes,output):
    if not ledger.is_file():
        raise FileNotFoundError(ledger)
    output.mkdir(parents=True,exist_ok=True)
    coverage,active=choices(data,quotes)
    save_csv(output/'winner-ticket-coverage.csv',coverage)
    laws=Laws(json.loads(gzip.decompress((root/'assets.json.gz').read_bytes())),current_law_inputs(ledger))
    cap=promoted_ids('winner',json.loads(gzip.decompress((root/'ranking-input.json.gz').read_bytes())))
    result=defaultdict(list);done=0
    for rule in RULES:
        for h in WINDOWS:
            allrows=[r for r in coverage if r['rule']==rule and r['horizon']==h]
            dates=allrows
            rows=sorted(active[rule,h],key=lambda r:(int(r['week']),clock(r['kickoff_utc']),r['game_id']))
            lengths=Counter(r['timing'] for r in rows)
            result['census'].append(dict(rule=rule,horizon=h,fixtures=len(allrows),priced=len(rows),
                graded=sum(r['settled_native_side'] in ('YES','NO') for r in rows),ties=sum(r['settled_native_side']=='TIE' for r in rows),
                on_time=lengths['On time'],later_pregame=lengths['Later pregame'],native=sum(r['first_ticket']==r['second_ticket'] for r in rows),
                two_team=sum(r['first_ticket']!=r['second_ticket'] for r in rows),unpriced=len(allrows)-len(rows)))
            if rows:
                panel=Panel(h,'winner',rows);panel.locks=freeze(dates);work=defaultdict(list)
                sports_panel(panel,laws,{},work);effective_weekly(panel,work)
                matched=add_ballots(panel,cap);panel.summarize('matched_ticket',work)
                lookup={r['game_id']:r for r in rows}
                for rec in work['cutoffs-game-picks.csv']:
                    r=lookup[rec['game_id']];yes=rec['side']=='YES';ctrl=r['control_side']=='YES'
                    assert not rec.get('source_utc') or clock(rec['source_utc'])<=clock(r['effective_decision_utc'])
                    rec.update(actual_pick=r['yes_label'] if yes else r['no_label'],contract_design=r['design'],
                        purchased_ticker=r['first_ticket'] if yes else r['second_ticket'],
                        purchased_side=r['first_ticket_side'] if yes else r['second_ticket_side'],
                        pick_gross=r['price_first'] if yes else r['price_second'],
                        control_pick=r['yes_label'] if ctrl else r['no_label'],
                        control_ticker=r['first_ticket'] if ctrl else r['second_ticket'],
                        control_purchase_side=r['first_ticket_side'] if ctrl else r['second_ticket_side'],
                        effective_decision_utc=r['effective_decision_utc'],nominal_target_utc=r['nominal_target_utc'],
                        signed_seconds_from_target=r['signed_seconds_from_target'],source_sha256=r['source_sha256'],terms_sha256=r['terms_sha256'])
                for suffix in ('top-five','game-picks','weekly-freezes','weekly-selector','ranking-census'):
                    for rec in work.get('cutoffs-'+suffix+'.csv',[]):
                        if suffix=='weekly-selector' and rec['lane']!='observed':continue
                        result[suffix].append(dict(rec,rule=rule,source_matched_archive_games=matched))
                panel.details.clear();del panel,work;gc.collect()
            done+=1
            print('NFL_PROGRESS '+json.dumps(dict(name='Compare purchasable winner tickets and same-book controls',done=done,total=len(RULES)*len(WINDOWS))),flush=True)
    for name,rows in result.items():
        save_csv(output/('winner-ticket-'+name+('.csv.gz' if name=='game-picks' else '.csv')),rows)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('data','root','ledger','quotes','output'):p.add_argument('--'+n,type=Path,required=True)
    a=p.parse_args();run(a.data,a.root,a.ledger,a.quotes,a.output)
