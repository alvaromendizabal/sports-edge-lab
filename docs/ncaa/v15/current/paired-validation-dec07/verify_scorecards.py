"""Reconcile full-population leaders, ties and matched controls using the published files."""
import argparse
import csv
from collections import Counter, defaultdict
import gzip
import hashlib
import json
from pathlib import Path


def records(path):
    with (gzip.open if path.suffix=='.gz' else open)(path,'rt') as handle:
        return list(csv.DictReader(handle))


def main():
    base=Path(__file__).resolve().parent
    parser=argparse.ArgumentParser()
    parser.add_argument('--contracts',type=Path,default=base/'cohorts.csv.gz')
    parser.add_argument('--gaps',type=Path,default=base/'missing-games.csv.gz')
    parser.add_argument('--ties',type=Path,default=base/'best-observed.json' if (base/'best-observed.json').exists() else base.parent/'best-observed.json')
    args=parser.parse_args()
    receipt=json.loads((base/'comparison-receipt.json').read_text())
    paths={'cohorts_sha256':args.contracts,'missing_sha256':args.gaps,'comparisons_sha256':base/'complete-comparisons.csv.gz'}
    for field,path in paths.items():
        assert hashlib.sha256(path.read_bytes()).hexdigest()==receipt[field]
    panels=defaultdict(dict)
    missing=defaultdict(set)
    for r in records(args.contracts):
        key=(r['division'],r['market'],r['evidence'])
        assert r['game_id'] not in panels[key] and all(r[k] for k in ('actual','kalshi','contract','cutoff_utc'))
        panels[key][r['game_id']]=r['actual']==r['kalshi']
    for r in records(args.gaps):
        key=(r['division'],r['market'],r['evidence'])
        assert r['game_id'] not in panels[key] and r['game_id'] not in missing[key] and r['reason']
        missing[key].add(r['game_id'])
    scores=records(base/'complete-comparisons.csv.gz')
    groups=defaultdict(list)
    for r in scores:
        k=(r['league'],r['market'],r['evidence'])
        actual,control,n=[int(r[v]) for v in ('c','control','n')]
        assert n==len(panels[k]) and control==sum(panels[k].values())
        assert int(r['matched_direct'])+int(r['matched_fallback'])==n
        assert actual-control==int(r['model_only'])-int(r['kalshi_only'])
        groups[k].append(r)
    ties=json.loads(args.ties.read_text())
    assert len(groups)==len(ties)==16
    source=lambda r:(r['source'],r['policy'],r.get('archive_object') or '',int(r['matched_direct']),int(r['model_only']),int(r['kalshi_only']))
    for t in ties:
        k=(t['league'],t['market'],t['evidence'])
        peak=max(int(r['c']) for r in groups[k])
        expected=Counter(source(r) for r in groups[k] if int(r['c'])==peak)
        assert expected==Counter(source(r) for r in t['top'])
        assert t['models_tied']==sum(expected.values())
    leaders=records(base/'leaders.csv')
    native=records(base/'native-scorecards.csv')
    assert len(leaders)==16 and len(native)==10
    names={'Verified':'verified','Certified':'certified','Best observed':'observed','Provider':'provider_observed'}
    for r in leaders+native:
        k=('ncaam' if r['division']=='Men' else 'ncaaw',r['market'].lower(),names[r['evidence']])
        n=len(panels[k]);c=int(r.get('correct') or r['best_correct'])
        assert c==max(int(s['c']) for s in groups[k])
        assert int(r['finals'])==n+len(missing[k])
        assert int(r['matched'])==n and int(r['kalshi_correct'])==sum(panels[k].values())
        assert int(r.get('more_correct_for_70') or r['additional_correct_for_70'])==max(0,(7*n+9)//10-c)
    assert len(scores)==receipt['complete_comparison_records']
    print(f"{len(scores):,} complete comparisons, {len(groups)} populations, {sum(map(len,panels.values())):,} matched rows and {sum(map(len,missing.values())):,} named gaps verified.")


if __name__=='__main__':
    main()
