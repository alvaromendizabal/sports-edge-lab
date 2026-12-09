"""Create an offline 18-week board and matched comparisons between price horizons."""
import argparse
import csv
import gzip
import json
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

MARKETS=('winner','spread','total')
HORIZONS=('T-5d','T-1d','T-1h','T-15m')
PAIRS=(('T-5d','T-1d'),('T-1d','T-1h'),('T-1h','T-15m'),('T-5d','T-15m'))
def read(path):
    with (gzip.open if path.suffix=='.gz' else open)(path,'rt',newline='') as file:return list(csv.DictReader(file))
def iso(s):return datetime.fromisoformat(s.replace('Z','+00:00'))
def write(path,rows):
    with open(path,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def compare(board,out):
    ledger=read(board/'season-contract-ledger.csv.gz')
    idx={(r['view'],r['deadline'],r['market'],r['game']):r for r in ledger}
    gids=sorted(set(r['game'] for r in ledger))
    assert len(idx)==len(ledger)==8106 and len(gids)==193
    detail=[];summary=[]
    for view in ('strict','ontime-first','nearest'):
        for early,late in PAIRS:
            left_key=early;right_key='T-15m at/before' if view=='strict' and late=='T-15m' else late
            for market in MARKETS:
                rows=[]
                for gid in gids:
                    a=idx[view,left_key,market,gid];b=idx[view,right_key,market,gid]
                    row=dict(view=view,earlier=early,later=late,market=market,game_id=gid,week=a['week'],earlier_ticker=a['ticker'],later_ticker=b['ticker'],earlier_quote_utc=a['quote'],later_quote_utc=b['quote'],earlier_source_sha256=a['source_sha256'],later_source_sha256=b['source_sha256'],earlier_pick=a['pick'],later_pick=b['pick'],earlier_correct=a['correct'],later_correct=b['correct'],earlier_kalshi=a['control_correct'],later_kalshi=b['control_correct'],comparable=bool(a['correct'] and b['correct']),contract='ungraded')
                    if row['comparable']:
                        assert a['ticker'] and b['ticker']
                        row['contract']='same' if frozenset(a['ticker'].split(' & '))==frozenset(b['ticker'].split(' & ')) else 'changed'
                    rows.append(row)
                detail.extend(rows)
                for scope in ('all','same','changed'):
                    rs=[r for r in rows if r['comparable'] and (scope=='all' or r['contract']==scope)]
                    score=lambda k:sum(int(r[k]) for r in rs)
                    gain=sum(r['earlier_correct']=='0' and r['later_correct']=='1' for r in rs)
                    loss=sum(r['earlier_correct']=='1' and r['later_correct']=='0' for r in rs)
                    assert gain-loss==score('later_correct')-score('earlier_correct')
                    summary.append(dict(view=view,earlier=early,later=late,market=market,contracts=scope,paired=len(rs),early_correct=score('earlier_correct'),late_correct=score('later_correct'),early_kalshi=score('earlier_kalshi'),late_kalshi=score('later_kalshi'),gains=gain,losses=loss,same_quote=sum(r['earlier_quote_utc']==r['later_quote_utc'] and r['contract']=='same' and r['earlier_source_sha256']==r['later_source_sha256'] for r in rs)))
    assert len(detail)==6948 and len(summary)==108
    write(out/'timing-comparisons.csv',summary)
    with gzip.open(out/'timing-decisions.csv.gz','wt',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(detail[0]));writer.writeheader();writer.writerows(detail)
    schedule=[]
    for r in read(board/'season-fixture-census.csv'):
        if r['season_type']=='REG':schedule.append(dict(game=r['game_id'],week=int(r['week']),away=r['away'],home=r['home'],kickoff=r['scheduled_start_utc'],status=r['fixture_status']))
    assert len(schedule)==272 and set(gids)<=set(r['game'] for r in schedule)
    results={r['game_id']:[r['away_points'],r['home_points']] for r in read(board/'historical-picks.csv')}
    projections={r['game_id']:[r['away_score'],r['home_score'],r['forecast_issue_utc']] for r in read(board/'all-upcoming-score-projections.csv')}
    issues=[]
    files=[('latest','latest-available-picks.csv'),('latest','further-out-winners.csv'),('five','upcoming-five-day-winner-spread.csv'),('five','upcoming-five-day-totals.csv'),('one','upcoming-nearest-one-day-spreads.csv')]
    for mode,name in files:
        for r in read(board/name):
            if not r['pick']:continue
            assert r['quote_utc'] and iso(r['quote_utc'])<=iso(r['issue_utc'])<iso(r['kickoff_utc'])
            issues.append(dict(game=r['game_id'],market=r['market'],view=mode,pick=r['pick'],quote=r['quote_utc'],issue=r['issue_utc'],model=r.get('model_name') or r.get('policy') or r.get('model_id',''),ticker=r.get('purchased_ticker') or r.get('ticker',''),gross=r.get('gross') or r.get('pick_gross',''),target=r.get('target_utc','')))
    def emit(r,mode):
        assert iso(r['quote_utc'])<=iso(r['issue_utc'])<iso(r['kickoff_utc'])
        return dict(game=r['game_id'],market=r['market'],view=mode,pick=r['pick'],quote=r['quote_utc'],issue=r['issue_utc'],model=r.get('policy') or r.get('candidate',''),ticker=r.get('purchased_ticker') or r.get('model_purchased_ticker',''),gross=r.get('purchase_gross') or r.get('gross',''),target=r['target_utc'])
    issues=[x for x in issues if x['view']!='five' or x['market']=='total']
    for r in read(board/'upcoming-five-day-reviewed.csv'):
        issues.append(emit(r,{'strict':'five','ontime-first':'five-full','nearest':'five-near'}[r['population']]))
    for r in read(board/'early-reviewed-horizon-picks.csv'):issues.append(emit(r,{'T-1d':'one-strict','T-1h':'hour'}[r['horizon']]))
    assert len({(i['game'],i['view'],i['market']) for i in issues})==len(issues)
    assert len(issues)==300, len(issues)
    weekly=read(board/'top-five-by-week.csv')
    assert len(weekly)==2730
    payload=dict(weeklyRanks=weekly,schedule=schedule,issues=issues,finals=results,projections=projections,timing=summary)
    (out/'week-data.js').write_text('window.NFL_WEEKS='+json.dumps(payload,separators=(',',':'))+';\n')
    return summary
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('board',type=Path);p.add_argument('out',type=Path);a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True);compare(a.board,a.out)
