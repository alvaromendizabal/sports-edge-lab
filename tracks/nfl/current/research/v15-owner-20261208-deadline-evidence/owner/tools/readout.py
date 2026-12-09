"""Build the 193-game decision sheet from the committed per-contract ballots and prove the score totals."""
import csv
import gzip
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

work=Path(__file__).resolve().parents[2]
reference=work/'owner/reference'
quotes=work/'owner/frozen/quotes'
out=work/'delivery'
out.mkdir(exist_ok=True)

def read(p):
    with (gzip.open(p,'rt',newline='') if p.suffix=='.gz' else p.open(newline='')) as f:
        yield from csv.DictReader(f)

def save(name,rows):
    keys=list(dict.fromkeys(k for r in rows for k in r))
    with (out/name).open('w',newline='') as f:
        w=csv.DictWriter(f,keys,lineterminator='\n');w.writeheader();w.writerows(rows)

def yes(v):
    return str(v).lower()=='true'

def selection(h,m):
    if h=='T-15m exact':return 'strict','T-15m','exact'
    if h=='T-15m certified':return 'strict','T-15m','certified'
    if h=='T-15m at/before':return 'strict','T-15m','observed'
    return ('winner ticket strict',h,'actual') if m=='winner' else ('strict',h,'observed')

markets=['winner','spread','total']
fixtures={r['game_id']:r for r in read(work/'owner/frozen/official-fixtures.csv') if r['season']=='2026' and r['season_type']=='REG'}
native={(r['game_id'],r['market']):r for r in read(work/'owner/frozen/ledger.csv') if r['season']=='2026' and r['game_id'] in fixtures and r['settlement_utc']}
games={gid for gid,_ in native}
assert len(games)==193 and len(native)==579
early={(r['horizon'],r['game_id'],r['market']):r for h in ['T-5d','T-1d','T-1h'] for r in read(quotes/(h+'.csv')) if r['game_id'] in games}
tw={(r['rule'],r['horizon'],r['game_id']):r for r in read(reference/'winner-ticket-coverage.csv')}
paid={(r['selection_rule'],r['horizon'],r['game_id'],r['market']):r for r in read(reference/'ontime-first-coverage.csv')}
native_paid={(r['horizon'],r['game_id'],r['market']):r for r in paid.values()}
candidates=[r for r in read(reference/'error-top-five.csv') if r['roster']=='combined']
top={(r['design'],r['horizon'],r['lane'],r['market']):r for r in candidates if r['rank']=='1'}
ballots={(r['design'],r['horizon'],r['lane'],r['market'],r['game_id']):r for r in read(reference/'error-game-picks.csv.gz') if r['rank']=='1'}
rows=[];score=[];ranked=[]
for title in ['T-5d','T-1d','T-1h','T-15m at/before','T-15m exact','T-15m certified']:
    for market in markets:
        d,h,lane=selection(title,market);k=d,h,lane,market
        leader=top[k]
        graded=win=ctl=0
        for gid in sorted(games):
            f=fixtures[gid]
            pair=tw.get(('strict',h,gid),{}) if d=='winner ticket strict' else early.get((h,gid,market),{}) if h!='T-15m' else native[gid,market]
            practical=tw['ontime-first',h,gid] if market=='winner' else native_paid[h,gid,market]
            ballot=ballots.get((*k,gid),{})
            reason=''
            if not ballot:
                if market=='winner' and (native[gid,market]['settled_native_side']=='TIE' or native[gid,market]['status'].lower().find('tie')>=0 or practical.get('settled_native_side')=='TIE'):
                    reason='Official tie, no binary winner grade'
                elif h=='T-15m' and lane=='certified':
                    reason='No exact eligible pair with proven market-wide selection'
                elif h=='T-15m' and lane=='exact':
                    reason='No verified exact-cutoff eligible pair'
                else:
                    reason=pair.get('coverage_status') or pair.get('status') or 'No eligible offer with verified terms and settlement at this deadline'
            else:
                assert ballot['candidate']==leader['candidate'] and ballot['quote_utc']
                graded+=1;win+=yes(ballot['correct']);ctl+=yes(ballot['control_correct'])
            rows.append(dict(deadline=title,week=f['week'],game_id=gid,away=f['away'],home=f['home'],official_kickoff_utc=f['scheduled_start_utc'],market=market,
                evaluation=d,policy=leader['candidate'],target_utc=pair.get('target_utc') or pair.get('cutoff_utc',''),grade='Graded' if ballot else reason,
                quote_utc=ballot.get('quote_utc',''),ticker=ballot.get('ticker',''),model_pick=ballot.get('pick',''),
                control_pick=ballot.get('yes_label','') if ballot.get('control_side')=='YES' else ballot.get('no_label',''),
                correct=ballot.get('correct',''),control_correct=ballot.get('control_correct',''),settled_side=ballot.get('settled_native_side',''),
                original_source_model_issue_utc=ballot.get('original_model_issue_utc',''),original_source_side_issue_utc=ballot.get('original_side_issue_utc',''),
                actual_purchased_ticker=ballot.get('purchased_ticker',''),actual_purchase_side=ballot.get('purchased_native_side',''),
                closest_on_time_first_quote_utc=practical['quote_utc'],closest_on_time_first_signed_seconds=practical['signed_seconds_from_target'],
                closest_on_time_first_ticker=practical['ticker'],quote_source_sha256=ballot.get('source_sha256','')))
        assert (win,ctl,graded)==tuple(int(leader[k]) for k in ('correct','control_correct','graded')), (title,market,win,ctl,graded,leader)
        score.append(dict(deadline=title,market=market,policy=leader['candidate'],correct=win,graded=graded,accuracy=round(win/graded,5),kalshi_correct=ctl,coverage=f'{graded}/193',target_70=win*10>=7*graded,more_correct_needed=max(0,(7*graded+9)//10-win),model_only=int(leader['model_only']),kalshi_only=int(leader['control_only']),independent_new_grades=0))
        ranked.extend(dict(reported_deadline=title,**r) for r in candidates if (r['design'],r['horizon'],r['lane'],r['market'])==k)
assert len(rows)==193*6*3
save('all-games-and-exceptions.csv',rows)
save('every-ungraded-row.csv',[r for r in rows if r['grade']!='Graded'])
save('market-leaders.csv',score)
save('top-five-with-features.csv',ranked)
save('all-comparison-top-five.csv',candidates)
print('Reconciled',len(rows),'deadline-game-market records,',len(ranked),'top-five positions and',len(score),'matched scorecards.')
practical_scores=[]
for design_label in ['ontime-first','nearest']:
    cover={(r['horizon'],r['game_id'],r['market']):r for r in read(reference/(design_label+'-coverage.csv'))}
    for h in ('T-5d','T-1d','T-1h','T-15m'):
        for market in markets:
            design='winner ticket '+design_label if market=='winner' else design_label
            leader=top[design,h,'actual',market]
            observations=[tw[design_label,h,g] if market=='winner' else cover[h,g,market] for g in games]
            gaps=sorted(int(float(r['signed_seconds_from_target'])) for r in observations)
            assert len(gaps)==193 and all(r['quote_utc'] for r in observations)
            practical_scores.append(dict(selection=design_label,deadline=h,market=market,candidate=leader['candidate'],priced=len(gaps),correct=leader['correct'],graded=leader['graded'],kalshi_correct=leader['control_correct'],accuracy=leader['accuracy'],on_time=sum(x<=0 for x in gaps),later_pregame=sum(x>0 for x in gaps),median_signed_seconds=gaps[len(gaps)//2],earliest_signed_seconds=min(gaps),latest_signed_seconds=max(gaps),independent_new_grades=0))
save('all-193-practical-leaders.csv',practical_scores)
