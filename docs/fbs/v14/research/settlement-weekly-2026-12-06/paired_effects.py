"""Paired policy-minus-control effects on earlier-week picks, grouped by the weekly freeze."""
import csv, hashlib,io,json, math, random,statistics,sys
from collections import defaultdict
from pathlib import Path
from zipfile import ZipFile
SAMPLES=20000
def summarize(picks):
    groups=defaultdict(lambda: defaultdict(list))
    for row in picks:
        if row['scheme']=='earlier_settled_weeks':
            if row['correct'] not in ('True','False') or row['control_correct'] not in ('True','False'):
                raise ValueError('Ungraded pair')
            groups[row['kind']][row['week_freeze_utc']].append(int(row['correct']=='True')-int(row['control_correct']=='True'))
    result={}
    for kind,weeks in sorted(groups.items()):
        blocks=[(len(v), sum(v)) for _,v in sorted(weeks.items())]
        m=len(blocks)
        steps=[x for w in weeks.values() for x in w]
        pos=steps.count(1); neg=steps.count(-1); n=len(steps)
        rng=random.Random(int.from_bytes(hashlib.sha256(f'v158 within-market paired assessment {kind}'.encode()).digest()[:8],'big'))
        b=[]
        for _ in range(SAMPLES):
            sample=rng.choices(blocks,k=m)
            b.append(sum(y for _,y in sample)/sum(x for x,_ in sample))
        bounds=statistics.quantiles(b,n=40,method='inclusive')
        diff=pos+neg
        pval=min(1.,2*sum(math.comb(diff,k) for k in range(min(pos,neg)+1))/(1<<diff)) if diff else None
        result[kind]=dict(games=n,weeks=m,only_policy=pos,only_market=neg,accuracy_difference=(pos-neg)/n,
                          week_block_percentile95=[bounds[0],bounds[-1]],two_sided_exact_mcnemar=pval)
    return result
if __name__=='__main__':
    with ZipFile(sys.argv[1]) as archive:raw=archive.read('FBS_SETTLEMENT_WEEKLY_PICKS.csv')
    result={'input_sha256':hashlib.sha256(raw).hexdigest(),'statistics':summarize(csv.DictReader(io.StringIO(raw.decode()))),
            'scope':'Earlier-settled-week retrospective replay on all graded target rows per market; repeated outcomes across markets are evaluated separately.',
            'assumptions':'20,000 percentile bootstrap samples of Thursday decision weeks, drawing whole weeks with replacement. Weeks can be dependent; this is a sensitivity interval. Exact discordant-pair McNemar p assumes independent game pairs. No adjustments for multiple markets or model selection.'}
    print(json.dumps(result,indent=2))
