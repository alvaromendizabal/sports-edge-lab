"""Reprice FBS agreement and three-point gates using two archived NFL scoring heads."""
import csv,gzip,io,zipfile,json,sys,tempfile
from pathlib import Path
from collections import defaultdict
import numpy as np
from datetime import datetime
def epoch(v):return datetime.fromisoformat(v.replace('Z','+00:00')).timestamp()
def run(pyz,inputs,out):
    with zipfile.ZipFile(pyz) as z,zipfile.ZipFile(io.BytesIO(z.read('data/multi-cutoff/inputs.zip'))) as q,tempfile.TemporaryDirectory() as td:
        for name in q.namelist():
            if name.startswith('scripts/') and name.endswith('.py'):q.extract(name,td)
        sys.path.insert(0,str(Path(td)/'scripts'));from model_laws import Laws,terms
        assets=json.loads(gzip.decompress(q.read('assets.json.gz')));model=Laws(assets)
        fixture={x['game_id']:x for x in assets['fixture'] if 'game_id' in x}
        rows=json.load(gzip.open(inputs,'rt'))['rows'];fold=defaultdict(list);decisions=[]
        for r in rows:
            market=r['market'];gid=r['game_id'];played=epoch(r['official_kickoff_utc']);qt=epoch(r['quote_utc'])
            # FBS agreement requires one-hour data or earlier and the same fixture kickoff.
            cutoff=min(played-3600,qt,epoch(r['target_utc'])) if r['population']=='strict' else min(played-3600,qt)
            pts,clock=model.score_points(gid,played,min(cutoff,played-7200))['F'];assert clock<=cutoff
            margin_or_total='total' if market=='total' else 'margin';head=assets['n202']['targets'][margin_or_total];obs=head['games'].get(gid);first=float(pts.sum() if market=='total' else pts[0]-pts[1]);second=None;second_clock=''
            if obs:
                second_clock=obs.get('witness_clock') or obs['feature_cutoff_utc']; guard=max(epoch(second_clock),epoch(obs['feature_cutoff_utc']))
                if guard<=cutoff and epoch(obs['source_kickoff_utc'])==played:
                    weights=np.asarray(obs['pmf']);second=float(np.average(head['support'],weights=weights))
            direction,strike=terms(r['away'],r['home'],market,r['yes_label'])
            def edge(center):return direction*(center-strike) if market=='total' else direction*center-strike
            def side(x):
                if x is None or abs(x)<1e-10:return ''
                return 'YES' if x>0 else 'NO'
            older=edge(first);newer=edge(second) if second is not None else None
            left,right=side(older),side(newer);same=left if left and left==right else ''
            choices={'fixed_score':left,'archived_N202':right,'equal_centers':side((older+newer)/2) if newer is not None else '', 'agreement_else_market':same,'three_point_score_gate':left if abs(older)>=3 else ''}
            if gid not in fixture or epoch(fixture[gid]['scheduled_start_utc'])!=played:
                choices=dict.fromkeys(choices,'')
            for name,pick in choices.items():
                used=bool(pick);pick=pick or r['control_side'];y=r['settled_native_side']
                key=r['population'],r['deadline'],market,name
                fold[key].append((pick==y,r['control_side']==y,used))
                decisions.append([*key,gid,r['ticker'],r['quote_utc'],r['target_utc'],pick,r['control_side'],y,int(used)])
        with open(out/'receiving-scorecards.csv','w',newline='') as f:
            w=csv.writer(f);w.writerow(['population','deadline','market','policy','correct','graded','kalshi_correct','direct','fallback']);w.writerows([*k,sum(x for x,y,d in rs),len(rs),sum(y for x,y,d in rs),sum(d for x,y,d in rs),sum(not d for x,y,d in rs)] for k,rs in sorted(fold.items()))
        with gzip.open(out/'receiving-decisions.csv.gz','wt',newline='') as f:
            w=csv.writer(f);w.writerow(['population','deadline','market','policy','game_id','ticker','quote_utc','nominal_target_utc','pick','control','settled_side','direct']);w.writerows(decisions)
        print(len(fold),len(decisions))
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
