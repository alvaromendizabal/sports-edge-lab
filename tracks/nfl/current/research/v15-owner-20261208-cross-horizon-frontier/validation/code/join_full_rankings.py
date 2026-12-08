"""Reconcile the owner and new-frontier full-cohort finalists by actual signed contracts and votes."""
import argparse,csv,gzip,hashlib,json
from collections import defaultdict
from pathlib import Path
def read(p):
    with gzip.open(p,'rt') if p.suffix=='.gz' else p.open() as f:return list(csv.DictReader(f))
def save(p,rows):
    import io
    s=io.StringIO(newline='');w=csv.DictWriter(s,rows[0],lineterminator='\n');w.writeheader();w.writerows(rows);b=s.getvalue().encode();p.write_bytes(gzip.compress(b,mtime=0) if p.suffix=='.gz' else b)
def run(owner,front,out):
    out.mkdir(exist_ok=True,parents=True);ranked=[];picks=[]
    for design in ('nearest','ontime-first'):
        groups=defaultdict(list);targets={}
        for priority,(folder,prefix,label,suffix) in enumerate([(owner,design,'Retained NFL roster','.csv'),(front,'actual-'+design,'Registered frontier','.csv.gz')]):
            tapes=defaultdict(list)
            for r in read(folder/(prefix+'-game-picks'+suffix)):
                tapes[r['horizon'],r['market'],int(r['rank'])].append(r)
            for r in read(folder/(prefix+'-top-five.csv')):
                if r['lane']!='observed':continue
                h,m=r['horizon'],r['market'];rr=sorted(tapes[h,m,int(r['rank'])],key=lambda z:z['game_id']);assert rr
                cohort=tuple((z['game_id'],z['ticker'],z['quote_utc'].replace('+00:00','Z'),z['yes_label'],z['no_label'],z['settled_native_side'],z['control_side']) for z in rr);sig=tuple(z['side'] for z in rr)
                assert len(rr)==int(r['graded']) and sum(z['side']==z['settled_native_side'] for z in rr)==int(r['correct']) and sum(z['control_side']==z['settled_native_side'] for z in rr)==int(r['control_correct'])
                if (h,m) in targets and targets[h,m]!=cohort:raise ValueError(f'Different contract populations {design}/{h}/{m}')
                targets[h,m]=cohort;groups[h,m].append((r,rr,sig,priority,label))
        for (h,m),combined in groups.items():
            seen=set()
            for r,rr,sig,priority,label in sorted(combined,key=lambda t:(-int(t[0]['correct']),t[3],int(t[0]['rank']))):
                if sig in seen:continue
                seen.add(sig);n=len(seen)
                ranked.append(dict(horizon=h,market=m,population=design,rank=n,candidate=r['candidate'],source=label,correct=r['correct'],graded=r['graded'],control_correct=r['control_correct'],direct=r['direct'],fallback=r['fallback'],model_only=r['model_only'],control_only=r['control_only'],wilson_low=r['wilson_low'],wilson_high=r['wilson_high'],independent_graded=0,feature_set=r['feature_set']))
                for z in rr:picks.append(dict(horizon=h,market=m,population=design,rank=n,candidate=r['candidate'],game_id=z['game_id'],ticker=z['ticker'],yes_label=z['yes_label'],no_label=z['no_label'],quote_utc=z['quote_utc'],side=z['side'],control_side=z['control_side'],settled_native_side=z['settled_native_side'],correct=z['correct'],control_correct=z['control_correct']))
                if n==5:break
    assert len(ranked)==120
    save(out/'actual-combined-top-five.csv',ranked);save(out/'actual-combined-game-picks.csv.gz',picks)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--owner',type=Path,required=True);p.add_argument('--frontier',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();run(a.owner,a.frontier,a.output)
