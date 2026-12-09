"""Reconcile dated picks with the current NFL fixture, event and offer census."""
import csv
import hashlib
import json
import sys
from collections import Counter
from datetime import datetime
from fractions import Fraction
from pathlib import Path
from zipfile import ZipFile

ROOT=Path(__file__).resolve().parents[2]
SOURCE=ROOT/'site/.sites-checkout/dist/upcoming-game-cards'
OUT=Path(__file__).parent
sys.path.insert(0,str(ROOT/'science/src/owner'))
from reviewed_projections import capture
from season_paid_pairs import KEY_MAP, NAMES, opened_book, selected_pair
from current_team_winners import current_offers

def read(path):
    with open(path,newline='') as f:return list(csv.DictReader(f))
def save(path,data,fields=None):
    with open(path,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields or list(data[0]));w.writeheader();w.writerows(data)
def sha(b):return hashlib.sha256(b).hexdigest()
def dt(s):return datetime.fromisoformat(s.replace('Z','+00:00'))

def rebuild():
    path=ROOT/'odds/live.zip'
    frames=capture(path)
    with ZipFile(path) as z:
        listed={r['id']:r for r in json.loads(z.read('current-events.json'))}
        inventory=json.loads(z.read('current-events.receipt.json'))
        direct={r['event_id']:r for r in json.loads(z.read('archived-direct-status.json'))}
    assert set(listed)==set(frames)
    issued=read(ROOT/'board/issued/latest-available-picks.csv')
    w15=read(ROOT/'board/extended/further-out-winners.csv')
    asof=max([r['latest_check_utc'] for r in issued]+[r['last_checked_utc'] for r in w15],key=dt)
    for r in w15:
        if not r['pick']:continue
        issued.append(dict(game_id=r['game_id'],market='winner',pick=r['pick'],quote_utc=r['quote_utc'],receipt_utc=r['quote_available_utc'],issue_utc=r['issue_utc'],source_sha256=r['quote_sha256'],purchase_design=r['contract_design'],purchased_ticker=r['purchased_ticker'],purchased_side='YES',source_status=r['status'],gross=r['pick_gross'],model_id=r['model_id']))
    ix={(r['game_id'],r['market']):r for r in issued}
    assert len(ix)==len(issued)==60
    prior={r['provider_event_id']:r for r in read(SOURCE/'latest-provider-checks.csv')}
    assert set(prior)==set(direct)
    for eid,x in direct.items():
        prior[eid].update(http_status=x['status'],received_utc=x['received_utc'],response_sha256=x['sha256'],current_inventory=x['in_current'])
    fixture=read(SOURCE/'season-fixture-census.csv');markets=read(SOURCE/'season-market-census.csv');teams=read(SOURCE/'provider-events.csv')
    games={r['game_id']:r for r in fixture}; bymarket={};byevent={r['provider_event_id']:r for r in teams}
    assert set(byevent)==set(listed) and len(games)==len(fixture)==321 and len(markets)==963
    for eid,r in byevent.items():
        ev,receipt=frames[eid];q=listed[eid];f=games[r['game_id']]
        assert (NAMES[ev['away_team']],NAMES[ev['home_team']],dt(ev['commence_time']))==(f['away'],f['home'],dt(f['scheduled_start_utc']))
        assert (q['away_team'],q['home_team'],dt(q['commence_time']))==(ev['away_team'],ev['home_team'],dt(ev['commence_time']))
        keys=sorted({m['key'] for b in ev.get('bookmakers',[]) if b['key']=='kalshi' for m in b.get('markets',[])})
        r.update(event_response_utc=receipt['received_utc'],event_response_sha256=receipt['body_sha256'],kalshi_book_present=bool(keys),provider_markets=','.join(keys))
    for r in markets:
        g,m=r['game_id'],r['market'];f=games[g];eid=r['provider_event_id'];aid=r['archived_direct_ids']
        assert (g,m) not in bymarket
        r.update(current_two_team_yes=False,team_yes_away_ticker='',team_yes_home_ticker='',team_yes_away_gross='',team_yes_home_gross='',team_yes_quote_utc='',latest_model_purchase_design='',latest_model_purchased_ticker='',latest_model_purchase_side='',latest_model_purchase_gross='',latest_model_source_sha256='',latest_model_receipt_utc='',latest_model_source_status='')
        if aid in direct:
            r.update(archived_direct_status=direct[aid]['status'],archived_direct_last_response_utc=direct[aid]['received_utc'])
        if eid in frames:
            ev,rec=frames[eid];ff=dict(start=f['scheduled_start_utc'],away=f['away'],home=f['home'])
            keys=sorted(k for k in byevent[eid]['provider_markets'].split(',') if KEY_MAP.get(k)==m)
            parsed=opened_book(ff,m,ev,rec);selected=selected_pair(parsed['pairs'],m)
            anybook=byevent[eid]['kalshi_book_present']
            r.update(captured_utc=rec['received_utc'],source_sha256=rec['body_sha256'],kalshi_book_present=anybook,market_keys=','.join(keys),listed_tickers=parsed['listed'],same_ticker_pairs=len(parsed['pairs']),one_sided_tickers=len({k for k,side in parsed['single']}-set(parsed['pairs'])),reason=parsed['reason'] or '',selected_ticker='',yes_terms='',no_terms='',yes_gross='',no_gross='',lower_gross='',control='',offer_quote_utc='')
            if selected:
                a,b=selected['yes_gross'],selected['no_gross']
                r.update(current_status='Two-sided same-ticker offer',selected_ticker=selected['ticker'],yes_terms=selected['yes_label'],no_terms=selected['no_label'],yes_gross=str(a),no_gross=str(b),lower_gross=str(min(a,b)),control=selected['yes_label'] if a<b else selected['no_label'],offer_quote_utc=selected['clock'])
            elif keys:r['current_status']='Offered with no verified two-sided ticker'
            elif anybook:r['current_status']='Market absent on current Kalshi book'
            else:r['current_status']='Kalshi bookmaker absent on this event'
            pair=current_offers(ff,{'event':ev,'receipt':rec},asof) if m=='winner' else None
            if pair:
                a,b,_,proof=pair;assert proof==r['source_sha256']
                r.update(current_two_team_yes=True,team_yes_away_ticker=a[0],team_yes_home_ticker=b[0],team_yes_away_gross=str(a[1]),team_yes_home_gross=str(b[1]),team_yes_quote_utc=a[2])
                if not selected:r.update(current_status='Two independently purchasable team YES offers', reason='Both team YES purchases verified. No same-ticker YES/NO pair in this response.')
        issue=ix.get((g,m))
        if issue:
            assert dt(issue['quote_utc'])<=dt(issue['receipt_utc'])<=dt(issue['issue_utc'])<dt(r['scheduled_start_utc'])
            r.update(latest_model_pick=issue['pick'],latest_model_quote_utc=issue['quote_utc'],latest_model_issue_utc=issue['issue_utc'],latest_model_receipt_utc=issue['receipt_utc'],latest_model_purchase_design=issue['purchase_design'],latest_model_purchased_ticker=issue['purchased_ticker'],latest_model_purchase_side=issue['purchased_side'],latest_model_purchase_gross=issue['gross'],latest_model_source_sha256=issue['source_sha256'],latest_model_source_status=issue['source_status'])
            if 'Retained' not in issue['source_status']:
                assert r['source_sha256']==issue['source_sha256']
                if r['current_two_team_yes']:
                    assert r['team_yes_quote_utc']==issue['quote_utc'] and issue['purchased_ticker'] in (r['team_yes_away_ticker'],r['team_yes_home_ticker'])
                else:
                    assert r['selected_ticker']==issue['purchased_ticker'] and r['offer_quote_utc']==issue['quote_utc']
        bymarket[g,m]=r
    for f in fixture:
        g=f['game_id'];eid=f['provider_event_id'];aid=f['archived_direct_ids'];mm=[bymarket[g,m] for m in ('winner','spread','total')]
        if aid in direct:f.update(archived_direct_status=direct[aid]['status'],archived_direct_last_response_utc=direct[aid]['received_utc'])
        f['current_executable_markets']=0
        if eid in byevent:
            event=byevent[eid]
            f.update(provider_capture_utc=event['event_response_utc'],has_current_kalshi_book=event['kalshi_book_present'],current_offered_markets=sum(bool(r['market_keys']) for r in mm),current_paired_markets=sum(int(r['same_ticker_pairs'])>0 for r in mm),current_executable_markets=sum(int(r['same_ticker_pairs'])>0 or r['current_two_team_yes'] for r in mm))
        for r in mm:
            m=r['market'];f[m+'_status']=r['current_status']
            if (g,m) in ix:f[m+'_pick']=ix[g,m]['pick']
    save(OUT/'season-fixture-census.csv',fixture);save(OUT/'season-market-census.csv',markets);save(OUT/'provider-events.csv',teams);save(OUT/'latest-provider-checks.csv',list(prior.values()))
    (OUT/'unmatched-provider-events.csv').write_bytes((SOURCE/'unmatched-provider-events.csv').read_bytes())
    s=json.loads((SOURCE/'season-census-receipt.json').read_bytes());files=['season-fixture-census.csv','season-market-census.csv','provider-events.csv','latest-provider-checks.csv','unmatched-provider-events.csv']
    current=[r for r in markets if r['provider_event_id'] in frames]
    s.update(asof_utc=asof,inventory_receipt_utc=inventory['received_utc'],inventory_sha256=inventory['body_sha256'],capture_sha256=sha(path.read_bytes()),catalog_events=len(listed),matched_catalog_events=len(teams),paid_event_responses=len(frames),archived_direct_checks=len(direct),archived_http_status_counts=dict(Counter(x['status'] for x in direct.values())),kalshi_books_now=sum(r['kalshi_book_present'] for r in teams),offered_markets=dict(Counter(r['market'] for r in current if r['market_keys'])),two_sided_markets=dict(Counter(r['market'] for r in current if int(r['same_ticker_pairs'])>0)),two_team_yes_winner_pairs=sum(r['current_two_team_yes'] for r in current),currently_executable_markets=dict(Counter(r['market'] for r in current if int(r['same_ticker_pairs'])>0 or r['current_two_team_yes'])),current_canonical_and_further_issues=len(ix),week14_issued=45,week15_issued_winners=15,week15_unavailable_winners=1,week15_available_spreads=0,week15_available_totals=0,directly_repriced_issues=sum('Retained' not in r['source_status'] for r in issued),retained_previously_issued=3,files={n:sha((OUT/n).read_bytes()) for n in files})
    assert s['currently_executable_markets']==dict(winner=29,spread=14,total=14) and s['directly_repriced_issues']==57
    assert all(not r['latest_model_pick'] for r in markets if r['week']=='15' and r['season_type']=='REG' and r['market']!='winner')
    assert all(len([r for r in markets if r['game_id']==g])==3 for g in games)
    (OUT/'season-census-receipt.json').write_text(json.dumps(s,indent=2,sort_keys=True)+'\n')
    print(s)
if __name__=='__main__':rebuild()
