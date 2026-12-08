"""Reconcile all released historical scorecards from their per-game public decisions and gaps."""
import csv
import gzip
from collections import Counter
from datetime import datetime
from pathlib import Path

def rows(path):
    reader = gzip.open if path.suffix == '.gz' else open
    with reader(path, 'rt') as source:
        return list(csv.DictReader(source))

def scope(row):
    return tuple(row[key] for key in ('league','season','cohort','market'))

def clock(value):
    return datetime.fromisoformat(value.replace('Z','+00:00'))

def main():
    root=Path(__file__).resolve().parent
    cards=rows(root/'scorecards.csv')
    decisions=rows(root/'decisions.csv.gz')
    gaps=rows(root/'missing-games.csv.gz')
    reasons={(scope(g),g['game_id']) for g in gaps}
    assert len(reasons)==len(gaps)
    votes=set()
    for r in decisions:
        key=(scope(r),r['game_id'],r['policy'])
        assert key not in votes and (key[0],key[1]) not in reasons
        votes.add(key)
        assert clock(r['quote_time'])<=clock(r['cutoff_utc'])
        if r['route']=='direct':
            assert int(r['siblings'])>=2 and r['curve_sources']
            assert clock(r['latest_prior_input']).year<=int(r['season'][:4])
            assert clock(r['latest_prior_input'])<clock(r['season'][:4]+'-10-01T00:00:00Z')
            assert clock(r['curve_quote_utc'])<=clock(r['provider_snapshot_utc'])<=clock(r['cutoff_utc'])
        else:
            assert r['fallback_reason'] and r['pick']==r['control']
    missing=Counter(s for s,_ in reasons)
    assert len({(scope(r),r['policy']) for r in cards})==len(cards)
    for c in cards:
        rs=[r for r in decisions if scope(r)==scope(c) and r['policy']==c['policy']]
        assert len(rs)+missing[scope(c)]==int(c['fixtures'])
        assert len(rs)==int(c['matched']) and missing[scope(c)]==int(c['missing'])
        assert sum(r['route']=='direct' for r in rs)==int(c['direct'])
        assert sum(r['actual']==r['pick'] for r in rs)==int(c['correct'])
        assert sum(r['actual']==r['control'] for r in rs)==int(c['kalshi_correct'])
        assert sum(r['actual']==r['pick']!=r['control'] for r in rs)==int(c['model_only'])
        assert sum(r['actual']==r['control']!=r['pick'] for r in rs)==int(c['kalshi_only'])
    print(f'{len(cards)} scorecards, {len(votes)} unique decisions and {len(reasons)} named missing game-markets reconciled.')

if __name__=='__main__':
    main()
