"""Independent bit-level recount of derived output, prior-commit checks and paired week uncertainty."""
from collections import defaultdict
from datetime import datetime
from pathlib import Path
import csv,gzip,json,math,random

def records(file):
    with (gzip.open if str(file).endswith('.gz') else open)(file,'rt') as f:return list(csv.DictReader(f))
def stamp(value):return datetime.fromisoformat(value.replace('Z','+00:00')).timestamp() if value else 0.
def ci(c,n):
    if not n:return [None,None]
    z=1.959963984540054;p=c/n;den=1+z*z/n;ctr=(p+z*z/(2*n))/den;dx=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return [round(ctr-dx,7),round(ctr+dx,7)]
def verify(folder):
    folder=Path(folder);cs=records(folder/'archive-committee-cards.csv.gz');gs=records(folder/'archive-committee-games.csv.gz')
    vs=records(folder/'archive-committee-votes.csv.gz');locks=records(folder/'archive-committee-locks.csv.gz');summary=json.loads((folder/'archive-committees.json').read_bytes());out=[]
    for m in ('outright','winner','spread','total'):
        g=sorted((r for r in gs if r['panel']==m),key=lambda r:int(r['index']));n=len(g)
        assert [int(r['index']) for r in g]==list(range(n)) and len({r['game_id'] for r in g})==n
        cards={c['setting']:c for c in cs if c['panel']==m}
        def bits(check):return sum(1<<i for i,r in enumerate(g) if check(r))
        truth=bits(lambda r:r['actual']==r['positive']);ctl=bits(lambda r:r['kalshi']==r['positive']);paired=bits(lambda r:bool(r['kalshi']));inc=bits(lambda r:r['incumbent']==r['positive']);valid=(1<<n)-1
        for row in (r for r in vs if r['panel']==m):
            cid=row['setting'];c=cards[cid];d=int(row['used_hex'],16);p=int(row['positive_hex'],16)&d|inc&(valid^d)
            assert (valid&~(truth^p)).bit_count()==int(c['correct'])
            assert (paired&~(truth^p)).bit_count()==int(c['matched_model'])
            assert (paired&~(truth^ctl)).bit_count()==int(c['matched_kalshi'])
            assert (d&~(truth^p)).bit_count()==int(c['direct_correct'])
            if cid!=next(q['setting'] for q in summary['leaders'] if q['panel']==m):continue
            diff=defaultdict(lambda:[0,0]);result=defaultdict(int)
            for i,r in enumerate(g):
                if not (paired>>i)&1:continue
                bm=((p^truth)>>i)&1;bc=((ctl^truth)>>i)&1
                diff[r['week']][0]+=bc-bm;diff[r['week']][1]+=1
            blocks=list(diff.values());rng=random.Random(2200);boot=[]
            if blocks:
                for _ in range(4000):
                    rr=rng.choices(blocks,k=len(blocks));boot.append(sum(x for x,y in rr)/sum(y for x,y in rr))
            boot.sort();out.append(dict(panel=m,correct=int(c['correct']),graded=n,wilson=ci(int(c['correct']),n),matched_model=int(c['matched_model']),matched_kalshi=int(c['matched_kalshi']),matched_graded=int(c['matched_graded']),paired_weeks=len(blocks),block95=[round(boot[99],7),round(boot[3899],7)] if boot else [None,None]))
        for r in (x for x in locks if x['panel']==m):
            wk=stamp(r['week_utc']);past=[x for x in g if float(x['week'])<wk and stamp(x['cutoff_utc'])<stamp(x['result_available_utc'])<wk]
            assert len(past)==int(r['earlier_settled'])
            for f in r['representatives'].split('|'):
                if f:assert stamp(cards[f.split('=',1)[1]]['object_commit'])<=wk
            for f in r['top_three_each'].split('|'):
                if f:
                    for key in f.split('=',1)[1].split(','):assert stamp(cards[key]['object_commit'])<=wk
    return dict(division=summary['league'],verified_scorecards=len(cs),verified_source_rows=len(gs),verified_weekly_locks=len(locks),uncertainty=out)
if __name__=='__main__':
    import sys
    print(json.dumps(verify(sys.argv[1]),separators=(',',':')))
