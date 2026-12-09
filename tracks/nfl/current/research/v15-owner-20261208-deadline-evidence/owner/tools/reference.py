"""Execute the owner science entrypoints against sealed release inputs and hash their canonical outputs."""
import argparse
import gzip
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

owner = Path(__file__).resolve().parents[1]
work = owner.parent
root = owner/'frozen'
dest = Path(os.environ.get('NFL_REFERENCE_DIR', owner/'reference'))
dest.mkdir(parents=True, exist_ok=True)
base = work/'base/owner'
sys.path.insert(0,str(base))
from lead_time_comparison import write_comparisons, write_quote_distances

def run(script, args):
    key=os.environ.get('NFL_REFERENCE_LOG_PREFIX','')+script.stem+'-'+(args[0] if not args[0].startswith('-') else 'base')
    with (owner/'checks'/(key+'.log')).open('w') as log:
        env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1')
        env['PYTHONPATH']=os.pathsep.join(map(str,(root/'scripts',owner/'src',base)))
        subprocess.run([sys.executable,'-u',str(script),*map(str,args)],env=env,stdout=log,stderr=subprocess.STDOUT, check=True)

def main():
    args=argparse.ArgumentParser()
    args.add_argument('phases',nargs='+')
    phases=args.parse_args().phases
    config=json.loads((root/'configuration.json').read_text())
    asof=config['release_as_of_utc']
    rargs=['--root',root,'--quotes',root/'quotes','--ledger',root/'ledger.csv','--output',dest]
    if 'strict' in phases:
        run(root/'scripts/multicutoff.py',['--assets',root/'assets.json.gz','--ranking',root/'ranking-input.json.gz','--ledger',root/'ledger.csv','--quotes-dir',root/'quotes','--output',dest,'--as-of',asof])
        run(root/'scripts/certified_cohort.py',['--ranking',root/'ranking-input.json.gz','--ledger',root/'ledger.csv','--output',dest])
        write_comparisons(dest/'cutoffs-game-picks.csv',dest/'cutoffs-matched-horizons.csv')
        write_quote_distances(dest/'cutoffs-game-picks.csv',dest/'cutoffs-quote-distances.csv')
    for phase in ['coverage_books','complete_models','frontier_trials']:
        if phase in phases:
            run(root/'scripts/full_season_replay.py',[phase,*rargs,'--decisions',root/'paired-review/paired-game-decisions.csv','--live',root/'live.csv','--fixtures',root/'official-fixtures.csv','--as-of',asof])
    if 'winner' in phases:
        run(root/'scripts/winner_ticket_comparison.py',rargs+['--data',dest])
    if 'error' in phases:
        run(root/'scripts/error_distribution.py',rargs+['--reference',dest,'--live',root/'live.csv','--fixtures',root/'official-fixtures.csv','--as-of',asof,'--issued-at',config['release_issued_at_utc']])
    if 'seal' in phases:
        files={p.name:hashlib.sha256(gzip.decompress(p.read_bytes()) if p.suffix=='.gz' else p.read_bytes()).hexdigest() for p in dest.iterdir() if p.is_file() and p.suffix in ('.csv','.json','.gz','.md')}
        assert set(config['required_science_outputs'])<=files.keys()
        (owner/'expected.json').write_text(json.dumps(files,sort_keys=True,indent=2)+'\n')
        print('Sealed',len(files),'outputs')
if __name__=='__main__':main()
