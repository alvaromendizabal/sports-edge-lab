"""Re-rank the sealed T-15 roster using each market's verified complete native menu."""
import argparse
import json
from collections import defaultdict
from pathlib import Path
import cutoff_rank
def run(ranking,ledger,output):
    staged=defaultdict(list)
    summarize=cutoff_rank.Panel.summarize
    def only_certified(panel,lane,destination,number=5):
        if lane!='observed':return
        original=panel.graded.copy()
        try:
            panel.graded=original&panel.cert
            summarize(panel,'certified',destination,number)
        finally:
            panel.graded=original
    cutoff_rank.Panel.summarize=only_certified
    try:
        cutoff_rank.t15(ranking,ledger,staged)
    finally:
        cutoff_rank.Panel.summarize=summarize
    output.mkdir(parents=True,exist_ok=True)
    for n in ('top-five','ranking-census','game-picks'):
        file=output/('t15-certified-'+n+'.csv'+('.gz' if n=='game-picks' else ''))
        cutoff_rank.save(file,staged['cutoffs-'+n+'.csv'])
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--ranking',type=Path,required=True);p.add_argument('--ledger',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();run(a.ranking,a.ledger,a.output)
