"""Bind the NFL receiving replay to original targets and independently count its grades."""
import argparse,csv,gzip,importlib.util,json,tempfile
from pathlib import Path

def check(here,source,verifier):
    spec=importlib.util.spec_from_file_location('contract_verifier',verifier);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    p=json.loads((here/'proof.json').read_text()); samples=list(csv.DictReader((here/'weekly.csv').open()))
    for row in samples:
        if row['latest_earlier_settlement']:assert module.date(row['latest_earlier_settlement'])<module.date(row['week'])
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp)
        for n in ('scorecards.csv','decisions.csv.gz'): (d/('receiving-'+n)).symlink_to((here/n).resolve())
        (d/'receiving-proof.json').write_text(json.dumps(dict(scorecards=p['scorecards'],decisions=p['held_decisions'],input_members=p['source_inputs'],clock_editions=[])))
        with (d/'receiving-weekly.csv').open('w') as f:
            w=csv.DictWriter(f,['latest_training_settlement','freeze_utc']);w.writeheader()
            w.writerows({'latest_training_settlement':r['latest_earlier_settlement'],'freeze_utc':r['week']} for r in samples)
        result=module.check(d,source);del result['earlier_score_source_freezes']
    return result

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('output',type=Path);p.add_argument('v169_return',type=Path);p.add_argument('original_verifier',type=Path);a=p.parse_args();print(json.dumps(check(a.output,a.v169_return,a.original_verifier),indent=2,sort_keys=True))
