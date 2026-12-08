"""Merge comparable all-game model families and independently regrade the selected top five."""
import csv
import gzip
from collections import defaultdict
from pathlib import Path
from cutoff_report import save_csv


def read(path):
    with (gzip.open(path,'rt',newline='') if path.suffix=='.gz' else path.open(newline='')) as src:
        return list(csv.DictReader(src))


def combine(destination):
    output=[];picks=[]
    for design in ('ontime-first','nearest'):
        groups=defaultdict(list);ballots={}
        sources=[(design,'Retained NFL and cross-sport models'),('actual-'+design,'New registered frontier')]
        for source,origin in sources:
            ranks=read(destination/(source+'-top-five.csv'))
            fname=source+'-game-picks.csv'+('.gz' if source.startswith('actual-') else '')
            votes=read(destination/fname);pool=defaultdict(list)
            for v in votes:pool[v['horizon'],v['market'],v['candidate']].append(v)
            for r in ranks:
                key=(r['horizon'],r['market'],r['candidate'])
                chosen=pool[key];cohort=tuple(sorted((v['game_id'],v['ticker'],v['settled_native_side'],v['control_side']) for v in chosen))
                assert len(chosen)==len({v['game_id'] for v in chosen})==int(r['graded'])
                assert sum(v['side']==v['settled_native_side'] for v in chosen)==int(r['correct'])
                assert sum(v['control_side']==v['settled_native_side'] for v in chosen)==int(r['control_correct'])
                signature=tuple(sorted((v['game_id'],v['side']) for v in chosen))
                groups[key[:2]].append((int(r['correct']),source,r,cohort,signature,origin))
                ballots[source,key]=chosen
        for (h,m),entries in sorted(groups.items()):
            if len({entry[3] for entry in entries})!=1:raise ValueError('Unmatched frontier and retained books '+h+' '+m)
            seen=set()
            for correct,source,r,_,signature,origin in sorted(entries,key=lambda x:(-x[0],x[1]!=design,int(x[2]['rank']),x[2]['candidate'])):
                if signature in seen:continue
                seen.add(signature);rank=len(seen)
                output.append(dict(r,comparison=design,model_roster=origin,source_table=source+'-top-five.csv',source_rank=r['rank'],rank=rank))
                for v in ballots[source,(h,m,r['candidate'])]:
                    picks.append(dict(v,comparison=design,model_roster=origin,rank=rank))
                if rank==5:break
    save_csv(destination/'all-game-combined-top-five.csv',output)
    save_csv(destination/'all-game-combined-picks.csv.gz',picks)
