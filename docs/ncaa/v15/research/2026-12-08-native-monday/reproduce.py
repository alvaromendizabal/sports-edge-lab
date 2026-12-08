"""Replay the published, pinned NCAA inputs from an existing repository checkout."""
import argparse
import hashlib
import json
import shutil
import tempfile
from pathlib import Path
from receiver import run
from verify_delta import combine

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('repo',type=Path)
    p.add_argument('output',type=Path)
    ns=p.parse_args()
    here=Path(__file__).resolve().parent
    spec=json.loads((here/'verification.json').read_text())
    root=ns.repo/'docs/ncaa/v15'
    source={
        'cohorts.csv.gz':root/'current/paired-validation-dec07/cohorts.csv.gz',
        'semifinals.json':root/'current/historical_validation.json',
        'held-contracts.csv.gz':root/'research/2026-12-07-nfl-market-residuals/held-contracts.csv.gz',
        'nba149-native-settlement-witnesses.csv':root/'research/2026-12-07-nfl-market-residuals/nba149-native-settlement-witnesses.csv',
    }
    for league in ('ncaam','ncaaw'):
        source[league+'-candidate-witnesses.csv.gz']=root/('research/2026-12-07-fbs173-binary-score-tail/'+league+'-candidate-witnesses.csv.gz')
        source[league+'-neighbors.csv.gz']=root/('research/2026-12-07-expanded-provider-cohort/neighbors/'+league+'-decisions.csv.gz')
    for name,src in source.items():
        if hashlib.sha256(src.read_bytes()).hexdigest()!=spec['input_sha256'][name]:
            raise RuntimeError('Published input changed: '+str(src))
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        for name,src in source.items():shutil.copyfile(src,tmp/name)
        run(tmp,tmp/'cohorts.csv.gz',ns.output)
    for name,expected in spec['output_sha256'].items():
        assert hashlib.sha256((ns.output/name).read_bytes()).hexdigest()==expected
    combine(ns.output,root/'current/paired-validation-dec07',True)
if __name__=='__main__':main()
