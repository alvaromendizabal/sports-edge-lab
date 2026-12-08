"""Transfer the predefined NCAA/FBS original-or-inverse weekly election onto NFL Extra Trees totals."""
from pathlib import Path
from collections import defaultdict
import argparse,gzip,json
from cutoff_rank import clock,iso,read_csv,unpack,yes,save
def score(horizon,rows,output,logs):
    for wk in sorted({r['week'] for r in rows}):
        held=[r for r in rows if r['week']==wk];lock=min(r['lock'] for r in held)
        prev=[r for r in rows if r['week']<wk and r['settle']<lock]
        compare=lambda n:sum(r[n]==r['truth'] for r in prev)
        chosen='inv' if compare('inv')>compare('orig') else 'orig'
        for r in held:r['weekly']=r[chosen]
        logs.append(dict(horizon=horizon,week=wk,freeze_utc=iso(lock),earlier_settled=len(prev),prior_original_correct=compare('orig'),prior_inverse_correct=compare('inv'),chosen=chosen))
    for k in ['orig','inv','weekly']:
        output.append(dict(horizon=horizon,market='total',policy=k,correct=sum(r[k]==r['truth'] for r in rows),graded=len(rows),control_correct=sum(r['ctrl']==r['truth'] for r in rows),direct=sum(bool(r['direct']) for r in rows),independent_graded=0))
def run(science,quotes,ranking,dest):
    out=[];weeks=[]
    inp=read_csv(science/'cutoffs-source-per-pick.csv.gz');freezes={(r['horizon'],int(r['week'])):clock(r['freeze_utc']) for r in read_csv(science/'cutoffs-weekly-freezes.csv') if r['market']=='total'}
    for h in ('T-5d','T-1d','T-1h'):
        q={r['game_id']:r for r in read_csv(quotes/(h+'.csv')) if r['market']=='total' and r['season_type']=='REG' and r['settled_native_side'] in ('YES','NO')}
        s={r['game_id']:r for r in inp if r['horizon']==h and r['market']=='total' and r['source']=='N202'};rows=[]
        for g,r in q.items():
            f=s[g];assert f['ticker']==r['ticker'] and f['pricing_snapshot']==r['provider_snapshot_utc'];ctrl=r['control_side']=='YES';direct=yes(f['available']);p=float(f['eligible_source_p_yes']) if direct else .5;week=int(r['week'])
            rows.append(dict(orig=(p>.5) if direct and abs(p-.5)>1e-12 else ctrl,inv=(p<.5) if direct and abs(p-.5)>1e-12 else ctrl,ctrl=ctrl,truth=r['settled_native_side']=='YES',week=week,lock=freezes[h,week],settle=clock(r['settlement_utc']),direct=direct))
        score(h,rows,out,weeks)
    a=json.loads(gzip.decompress(ranking.read_bytes()));rs=a['rows']['total'];pol={p['name']:p for p in a['policies']['total']};stem='Repriced N202 / verified inputs by quote / total|football_control/extra_trees/raw|1|1/2|'
    p=pol[stem+'ORIGINAL'];v=unpack(p['v'],len(rs));d=unpack(p['d'],len(rs));inv=unpack(pol[stem+'INVERTED_NEGATIVE_CONTROL']['v'],len(rs))
    for scope in ('observed','exact','marketwide certified'):
        members=[dict(orig=bool(v[i]),inv=bool(inv[i]),ctrl=r['control_side']=='YES',truth=r['settled_native_side']=='YES',week=int(r['week']),lock=r['lock'],settle=clock(r['settlement_utc']),direct=bool(d[i])) for i,r in enumerate(rs) if scope=='observed' or yes(r['native_exact_eligible' if scope=='exact' else 'native_marketwide_certified'])]
        score('T-15m '+scope,members,out,weeks)
    dest.mkdir(exist_ok=True,parents=True);save(dest/'donor-orientation-scores.csv',out);save(dest/'donor-orientation-weeks.csv',weeks)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('science','quotes','ranking','output'):p.add_argument('--'+n,type=Path,required=True)
    a=p.parse_args();run(a.science,a.quotes,a.ranking,a.output)
