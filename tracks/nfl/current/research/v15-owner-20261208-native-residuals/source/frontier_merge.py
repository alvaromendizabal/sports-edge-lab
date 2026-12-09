"""Merge independently verified challenger ranks into the original index, preserving all price clocks."""
import csv
import gzip
from pathlib import Path
def records(path):
    with (gzip.open if path.suffix=='.gz' else open)(path,'rt',newline='') as stream:return list(csv.DictReader(stream))
def apply(root,groups,ranks):
    updated={}
    for r in records(root/'combined-top-five.csv'):
        key=r['population'],r['deadline'],r['market']
        assert key in ranks,key
        updated.setdefault(key,[]).append([int(r['rank']),r['candidate'],int(r['correct']),int(r['graded']),int(r['control_correct']),r.get('features') or r.get('feature_set') or r['family']])
    assert len(updated)==42
    ranks.update(updated)
    new={(r['population'],r['deadline'],r['market'],r['game_id']):r for r in records(root/'selected-fixture-picks.csv.gz')}
    for key,rows in groups.items():
        for r in rows:
            if r['correct'] is None:continue
            v=new[key+(r['game'],)]
            assert v['selected']==ranks[key][0][1] and v['ticker']==r['ticker'] and v['control_correct']==str(bool(r['control_correct'])) and v['quote_source_sha256']==r['source_sha256']
            r['pick']=v['pick']; r['correct']=int(v['correct']=='True')

