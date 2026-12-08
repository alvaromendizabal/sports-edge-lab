"""Verify every public feature, baseline and control count from the paired ballots."""
import csv
from collections import Counter
from datetime import datetime
import gzip
from pathlib import Path
import sys

def read(path):
    with gzip.open(path,'rt',newline='') as stream:
        return list(csv.DictReader(stream))

def verify(folder,league):
    rows=lambda stem:read(folder/(league+'-'+stem+'.csv.gz'))
    pairs={r['pair']:r for r in rows('pair-registry')}
    targets={r['target_row']:r for r in rows('targets')}
    results={}
    seen=set()
    for r in rows('decisions'):
        key=(r['pair'],r['target_row'])
        assert key not in seen
        seen.add(key)
        pair=pairs[key[0]]
        t=targets[key[1]]
        cutoff=datetime.fromisoformat(t['cutoff_utc'].replace('Z','+00:00'))
        for n in ('feature_committed_at_utc','baseline_committed_at_utc'):
            assert datetime.fromisoformat(pair[n].replace('Z','+00:00'))<cutoff
        actual=t['settlement']==t['positive_side']
        control=(t['kalshi_control']==t['positive_side'])==actual
        feature=(r['feature_positive']=='1')==actual
        baseline=(r['baseline_positive']=='1')==actual
        counts=results.setdefault((pair['pair'],t['market'],t['evidence']),Counter())
        counts.update(dict(direct_both=1,feature_correct=feature,baseline_correct=baseline,kalshi_correct=control,
                          feature_only=feature and not baseline,baseline_only=baseline and not feature,
                          feature_only_vs_kalshi=feature and not control,kalshi_only_vs_feature=control and not feature,
                          baseline_only_vs_kalshi=baseline and not control,kalshi_only_vs_baseline=control and not baseline))
    output=rows('scorecards')
    for r in output:
        c=results.pop((r['pair'],r['market'],r['evidence']),{})
        for k in ('direct_both','feature_correct','baseline_correct','kalshi_correct','feature_only','baseline_only',
                  'feature_only_vs_kalshi','kalshi_only_vs_feature','baseline_only_vs_kalshi','kalshi_only_vs_baseline'):
            assert c.get(k,0)==int(r[k]),(r,k)
    assert not results
    return len(output),len(seen)
if __name__=='__main__':
    folder=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
    for league in ('ncaam','ncaaw'):
        cards,rows=verify(folder,league)
        print(f'{league}: verified {cards:,} scorecards and {rows:,} distinct pair–target decisions')
