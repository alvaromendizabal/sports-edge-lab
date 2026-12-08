"""Run the unchanged NFL frontier on actual observed quotes with separate nominal offsets."""
from collections import Counter,defaultdict
from fractions import Fraction
from pathlib import Path
import numpy as np
from cutoff_rank import M,Panel,clock,freeze,iso,read_csv,yes
from multicutoff import effective_weekly,valid_sha
from frontier_inputs import H,steps
from frontier_models import numerical,designs
def lane_data(path,design,asof):
    df=defaultdict(list);clocks=defaultdict(list);idx=set()
    for r in read_csv(path):
        g,h,m=r['game_id'],r['horizon'],r['market'];k=(g,h,m)
        if k in idx:raise ValueError('Repeated actual-clock fixture market')
        idx.add(k)
        if not r['ticker'] or r['settled_native_side'] not in ('YES','NO','TIE'):continue
        q=clock(r['quote_utc']);target=clock(r['target_utc']);kick=clock(r['kickoff_utc']);receipt=clock(r.get('bookmaker_update_utc'));settle=clock(r['settlement_utc'])
        assert q<kick and q<=asof and (not receipt or receipt<=q) and settle>q and valid_sha(r['source_sha256']) and valid_sha(r['terms_sha256']) and valid_sha(r['settlement_sha256'])
        x,y=Fraction(r['yes_gross']),Fraction(r['no_gross']);assert min(x,y)>1 and 1/x+1/y>=1 and ('YES' if x<y else 'NO')==r['control_side']
        t=dict(r,design=design,nominal_target_utc=r['target_utc'],target_utc=r['quote_utc'],market_p=float((1/x)/(1/x+1/y)),can_issue=False,issue_utc='',exact=q==target,certified=yes(r.get('certified','')),price_offset_seconds=int(q-target),grade_evidence=r['grade_evidence'])
        if settle>asof:t['settled_native_side']=''
        df[design,h,m].append(t);clocks[h].append(t)
    for rs in df.values():rs.sort(key=lambda r:(int(r['week']),clock(r['kickoff_utc']),r['game_id']))
    return df,{h:freeze(rs) for h,rs in clocks.items()}
def study(a,laws,out,checks):
    near=a.nearest;ontime=a.ontime_first
    if not ontime and near:ontime=near.with_name('ontime-first-coverage.csv')
    for design,path,prefix in [('closest actual pregame',near,'actual-nearest'),('on-time first then pregame fallback',ontime,'actual-ontime-first')]:
        if not path or not path.is_file():continue
        data,cal=lane_data(path,design,clock(a.as_of));local=defaultdict(list);numerical(data,laws,local)
        for idx,((d,h,m),rs) in enumerate(sorted(data.items())):
            pool=[r for (d1,h1,m1),grp in data.items() if m1==m for r in grp];panel=Panel(h,m,rs);panel.locks=cal[h];aux=defaultdict(list)
            designs(panel,pool,aux,checks);n=len(panel.config);effective_weekly(panel,aux);panel.summarize('observed',aux);by={r['game_id']:r for r in rs}
            for name,vals in aux.items():
                if name=='cutoffs-scores.csv.gz':continue
                if name.startswith('cutoffs-'):
                    dest=prefix+'-'+name.removeprefix('cutoffs-')
                    if dest.endswith('game-picks.csv'):dest+='.gz'
                    for row in vals:
                        rr=dict(comparison=design,**row)
                        if 'game_id' in rr:
                            r=by[rr['game_id']];rr.update(nominal_target_utc=r['nominal_target_utc'],actual_decision_utc=r['quote_utc'],price_offset_seconds=r['price_offset_seconds'],source_sha256=r['source_sha256'],terms_sha256=r['terms_sha256'])
                        out[dest].append(rr)
                elif name=='frontier-fit-folds.csv':out[prefix+'-fit-folds.csv'].extend(vals)
            actual=np.array([r['price_offset_seconds'] for r in rs]);g=panel.graded
            out[prefix+'-scope.csv'].append(dict(comparison=design,horizon=h,market=m,fixtures=len(rs),graded=int(g.sum()),late_priced=int(((actual>0)&g).sum()),timely_priced=int(((actual<=0)&g).sum()),exact_priced=int(((actual==0)&g).sum()),fixed_settings=n,weekly_nominee=1))
            steps('Registered frontier on '+design+' at its real observation clock',idx+1,len(data),horizon=h,market=m)
