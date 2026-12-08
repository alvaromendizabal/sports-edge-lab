"""Grade the registered NFL prior-playoff and all-game transfer on fixed FBS contracts."""
import argparse,csv,gzip,hashlib,io,json,sys
from pathlib import Path
from zipfile import ZipFile
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
import importlib.util

FIXED=('playoff4_points','playoff4_distribution','playoff4_offense','playoff4_defense',
       'playoff2_distribution','all4_distribution','all4_points','playoff4_market_equal',
       'playoff4_all4_equal','playoff4_all4_agreement','playoff4_on_postseason')
SELECT=('fixed_from_2025','weekly_earlier_graded')
CAND=sorted(FIXED[:5])

def evaluate(m,v167,helpers):
    _,targets,_,hashes=helpers.load_inputs(m)
    with ZipFile(v167) as z:b=z.read('fbs_postseason_inputs.json.gz')
    assert helpers.sha(b)=='dfcb0f082e5a37e72e39225bffae1e74b5b4ab262fee8df02efb45d5cc9f9694'
    source=json.loads(gzip.decompress(b));post=set(source['postseason_ids'])
    groups=defaultdict(list)
    def pred(t,field,n,mode):
        teams=source['teams'][str(t['season'])];names=source['names'];h=t['home'];a=t['away'];w=t['week']
        def get(team):
            rows=teams.get(names.get(team),{}).get(field,[])[:n]
            if len(rows)!=n or any(not r[4] or helpers.dt(r[4])>=w for r in rows):return []
            return [(r[2],r[3]) for r in rows]
        home,away=get(h),get(a)
        if not home or not away:return None
        hs=[u for u,v in home] if mode!='defense' else []
        av=[u for u,v in away] if mode!='defense' else []
        if mode!='offense':hs.extend(v for u,v in away);av.extend(v for u,v in home)
        k=t['kind'];flip=1 if t.get('yes_team')==h else -1
        def inside(hscore,ascore):
            if k=='total':return hscore+ascore>F(t['threshold'])
            edge=flip*(hscore-ascore)+(F(t['yes_handicap']) if k=='spread' else 0)
            return edge>0
        if mode=='points':return F(int(inside(F(sum(hs),len(hs)),F(sum(av),len(av)))))
        values=[inside(u,v) for u,v in product(hs,av) if k!='winner' or u!=v]
        return F(sum(values),len(values)) if values else None
    for t in targets:
        val={}
        for k in FIXED[:7]:
            field,mode=k.split('_');val[k]=pred(t,'all' if field=='all4' else 'bowl',2 if field=='playoff2' else 4,mode)
        u=val['playoff4_distribution'];a=val['all4_distribution']
        y,n=F(t['yes_ask']),F(t['no_ask']);market=y/(y+n)
        val['playoff4_market_equal']=(u+market)/2 if u is not None else None
        val['playoff4_all4_equal']=(u+a)/2 if u is not None and a is not None else None
        val['playoff4_all4_agreement']=u if u is not None and a is not None and (u>F(1,2))==(a>F(1,2)) else None
        val['playoff4_on_postseason']=u if t['game_id'] in post else None
        t['options']={k:(helpers.yes(v>F(1,2)),True) if v is not None else (t['control_side'],False) for k,v in val.items()}
        groups[t['panel'],t['kind']].append(t)
    calls=[];folds=[]
    def select(hist):
        eligible={k:sum(t['options'][k][0]==t['result'] for t in hist) for k in CAND if sum(t['options'][k][1] for t in hist)>=20}
        return min(eligible,key=lambda k:(-eligible[k],k)) if eligible else None
    for (cohort,k),ts in sorted(groups.items()):
        for w in sorted(set(r['week'] for r in ts)):
            current=[t for t in ts if t['week']==w];season=str(current[0]['season'])
            mature=[t for t in ts if t['week']<w and t['settled'] is not None and t['settled']<w]
            # Fixed prior-season choice is frozen at the first 2026 week on the same panel.
            first=min((r['week'] for r in ts if str(r['season'])=='2026'),default=w)
            prior=[t for t in mature if str(t['season'])=='2025' and t['settled']<first] if season=='2026' else []
            rules=(select(prior),select(mature));folds.append(dict(season=season,market=k,panel=cohort,week=helpers.iso(w),prior_count=len(prior),earlier_count=len(mature),prior_choice=rules[0] or 'market',weekly_choice=rules[1] or 'market',latest_earlier_settlement=helpers.iso(max((t['settled'] for t in mature),default=None))))
            for t in current:
                opts=t['options'].copy()
                opts.update({s:opts[r] if r else (t['control_side'],False) for s,r in zip(SELECT,rules)})
                for method,(side,direct) in opts.items():calls.append(dict(season=season,panel=cohort,market=k,game_id=t['game_id'],ticker=t['ticker'],target_sha256=t['target_sha256'],cutoff_utc=helpers.iso(t['cut']),quote_utc=t['quote_utc'],freeze_utc=helpers.iso(w),policy=method,side=side,direct=int(direct),fixed=t['fixed'],kalshi=t['control_side']))
    sealed=helpers.sha(helpers.csvbytes(calls));answer={(str(t['season']),t['panel'],t['kind'],t['game_id'],t['ticker']):t['result'] for t in targets};cc=defaultdict(Counter)
    for r in calls:
        ans=answer[tuple(r[k] for k in ('season','panel','market','game_id','ticker'))];r['result']=ans
        hit=r['side']==ans;ctl=r['kalshi']==ans;d=r['direct']
        c=cc[tuple(r[k] for k in ('season','panel','market','policy'))]
        for field,v in [('correct',hit),('graded',1),('kalshi_correct',ctl),('fixed_correct',r['fixed']==ans),('direct',d),('direct_correct',hit*d),('fallback',1-d),('model_only',hit and not ctl),('kalshi_only',ctl and not hit)]:c[field]+=v
    cards=[]
    for key,c in sorted(cc.items()):
        lo,hi=helpers.wilson(c['graded'],c['correct']);cards.append(dict(zip(('season','panel','market','policy'),key),**c,wilson95_low=lo,wilson95_high=hi))
    return {'decisions.csv.gz':gzip.compress(helpers.csvbytes(calls),mtime=0),'weekly.csv':helpers.csvbytes(folds),'scorecards.csv':helpers.csvbytes(cards),'proof.json':helpers.canon(dict(source_inputs=hashes,source_archive_sha256=helpers.sha(b),decisions_before_results_sha256=sealed,policies=len(FIXED)+len(SELECT),held_decisions=len(calls),scorecards=len(cards),freezes=len(folds),base_refits=0,prospective_grades=0))+b'\n'}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('owner_return');p.add_argument('release167');p.add_argument('receiving_helpers');p.add_argument('out',type=Path);a=p.parse_args()
    s=importlib.util.spec_from_file_location('receiving_helpers',a.receiving_helpers);helpers=importlib.util.module_from_spec(s);s.loader.exec_module(helpers)
    with ZipFile(a.owner_return) as z:
        class Members:
            def __getitem__(self,k):return z.read(k)
        out=evaluate(Members(),a.release167,helpers)
        a.out.mkdir(exist_ok=True)
        for k,b in out.items():(a.out/k).write_bytes(b)
