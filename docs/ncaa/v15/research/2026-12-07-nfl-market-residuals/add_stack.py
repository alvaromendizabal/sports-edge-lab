"""Apply the previously frozen NCAA ridge-16 fallbacks to newly recovered price pairs."""
import argparse,csv,gzip,json,math
from datetime import datetime,timedelta
from zoneinfo import ZoneInfo
from pathlib import Path
from replay import read,write,clock
import numpy as np

def main(args):
    result=[]
    for l in ('ncaam','ncaaw'):
        opts=json.loads((args.offset/'weekly-expert-registration.json').read_text())
        fam=dict(opts['families']);fam.pop('market')
        if l=='ncaaw':fam.pop('component_2')
        previous={(r['game_id'],r['market'],r['evidence'],r['contract'],clock(r['cutoff']),r['method']):r['pick'] for r in read(args.previous/(l+'-prior.csv.gz')) if r['route']=='direct' and clock(r['direct_latest_input'])<=clock(r['cutoff'])}
        frozen={(r['market'],r['evidence'],clock(r['freeze'])):r for r in read(args.offset/(l+'-offset-weights.csv.gz')) if r['penalty']=='16'}
        source=[r for r in read(args.new) if r['league']==l]
        for r in source:
            dt=datetime.fromtimestamp(clock(r['cutoff']),ZoneInfo('America/Los_Angeles'))
            lock=(dt-timedelta(days=dt.weekday())).replace(hour=0,minute=0,second=0,microsecond=0)
            weights=frozen[r['market'],r['evidence'],lock.timestamp()];prob=''
            assert not weights['latest_settlement'] or clock(weights['latest_settlement'])<lock.timestamp()
            arch=json.loads(r['archive_vote_and_last_input']);assert not arch, 'bind the newly available saved-score probability before applying stack'
            if weights['coefficients']:
                p=float(r['selected_market_probability']);curve=float(r['fixed_leave_out']) if r['fixed_leave_out'] else None
                arb=(r['game_id'],r['market'],r['evidence'],r['ticker'],clock(r['cutoff']))
                opinion=np.mean([np.mean([previous.get((*arb,method),r['control'])==r['positive'] for method in methods]) for methods in fam.values()])-.5
                off=math.log(p/(1-p));xs=np.array([opinion,np.clip(curve-p,-.5,.5) if curve is not None else 0.,0.,opinion*abs(off)])
                rms=json.loads(weights['rms']);v=off+np.r_[1,xs/rms]@np.asarray(json.loads(weights['coefficients']))
                prob=1/(1+np.exp(-np.clip(v,-45,45)))
            result.append(dict(r,stack16=prob,stack_original_freeze=lock.isoformat(),stack_prior_settled=weights['training']))
    write(args.out,result)
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for k in ('new','offset','previous','out'):ap.add_argument('--'+k,type=Path,required=True)
    main(ap.parse_args())
