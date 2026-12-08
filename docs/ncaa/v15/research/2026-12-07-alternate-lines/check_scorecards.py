"""Independently reconstruct every published result from the public decision rows."""
import csv
import gzip
import json
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

def time(s):
    return datetime.fromisoformat(s.replace('Z','+00:00'))

def audit(out):
    meta=json.loads((out/'study.json').read_text())
    names=meta['candidate_order']
    for league in ('ncaam','ncaaw'):
        counts=defaultdict(Counter)
        seen=set()
        with gzip.open(out/(league+'-decisions.csv.gz'),'rt') as stream:
            for row in csv.DictReader(stream):
                g,m,e=row['game_id'],row['market'],row['evidence']
                assert (g,m,e) not in seen
                seen.add((g,m,e))
                a,c=row['actual'],row['control']
                assert a in [row['positive'],row['negative']] and c in [row['positive'],row['negative']]
                assert len(row['positive_picks_bitmap'])==len(row['source_bitmap'])==len(names)
                for name,bit,source in zip(names,row['positive_picks_bitmap'],row['source_bitmap']):
                    assert bit in '01' and source in 'CAF'
                    pick=row['positive'] if bit=='1' else row['negative']
                    ctr=counts[m,e,name]
                    ctr['graded']+=1
                    ctr['correct']+=pick==a
                    ctr['kalshi']+=c==a
                    ctr['model_only']+=pick==a and c!=a
                    ctr['kalshi_only']+=c==a and pick!=a
                    ctr[{'C':'curve','A':'archived_vote','F':'fallback'}[source]]+=1
                    if source=='F':
                        assert pick==c
                    else:
                        ctr['direct_correct']+=pick==a
                        ctr['direct_matched_kalshi']+=c==a
                    if source=='C':
                        assert int(row['siblings'])>=2
                        assert time(row['curve_quote_utc'])<=time(row['curve_snapshot_utc'])<=time(row['cutoff'])
                    if source=='A':
                        assert time(json.loads(row['archive_vote_and_last_input'])[name.split('__')[0]][1])<=time(row['cutoff'])
                if e!='provider_observed':
                    assert time(row['selected_quote_utc'])==time(row['cutoff'])
                else:
                    assert time(row['selected_quote_utc'])<=time(row['cutoff'])
        audit_rows=list(csv.DictReader((out/(league+'-scorecards.csv')).open()))
        assert len(audit_rows)==len(counts)
        for card in audit_rows:
            ctr=counts[card['market'],card['evidence'],card['candidate']]
            for n in ('graded','correct','kalshi','model_only','kalshi_only','curve','archived_vote','fallback','direct_correct','direct_matched_kalshi'):
                assert ctr[n]==int(card[n]), (league,card,n)
        with gzip.open(out/(league+'-gaps.csv.gz'),'rt') as h:
            gaps=list(csv.DictReader(h))
        assert all(r['reason'] and (r['game_id'],r['market'],r['evidence']) not in seen for r in gaps)
        assert len(seen)+len(gaps)==8*len(set(k[0] for k in seen)|{r['game_id'] for r in gaps})
        print(league,len(counts),'scorecards independently reproduced;',len(seen),'target rows and',len(gaps),'specific gaps')
if __name__=='__main__':
    audit(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent)
