"""Independently recount every policy and reconstruct target/control populations."""
import argparse,csv,gzip,hashlib,io,json
from collections import Counter,defaultdict
from datetime import datetime
from pathlib import Path
from zipfile import ZipFile

def date(t): return datetime.fromisoformat(t.replace('Z','+00:00'))
def csvzip(raw):return list(csv.DictReader(io.StringIO(gzip.decompress(raw).decode())))
def sha(b): return hashlib.sha256(b).hexdigest()
def check(folder,returnzip):
    info=json.loads((folder/'receiving-proof.json').read_text())
    out=csvzip((folder/'receiving-decisions.csv.gz').read_bytes())
    tables=list(csv.DictReader((folder/'receiving-scorecards.csv').open()))
    with ZipFile(returnzip) as z:
        assert all(sha(z.read(n))==h for n,h in info['input_members'].items())
        native={r['target_sha256']:r for r in map(json.loads,z.read('targets.jsonl').splitlines())}
        truth={r['target_sha256']:r for r in map(json.loads,z.read('settlements.jsonl').splitlines()) if r['settlement_status']=='verified'}
        saved={r['target_sha256']:r for r in csvzip(z.read('VALIDATION_PICKS.csv.gz')) if r['policy_id']=='ridge2020_local160'}
        filed={(r['population'],r['kind'],r['game_id'],r['ticker']):r for r in csvzip(z.read('archive-reprice-targets.csv.gz')) if r['control_side'] in ('YES','NO')}
    ledger={};agg=defaultdict(Counter);all_tapes=defaultdict(set)
    for r in out:
        k=tuple(r[n] for n in ('season','panel','market','policy'));ref=r['target_sha256']
        assert r['side'] in ('YES','NO') and r['kalshi'] in ('YES','NO') and date(r['quote_utc'])<=date(r['cutoff_utc']) and date(r['freeze_utc'])<=date(r['cutoff_utc'])
        binding=(r['game_id'],r['ticker'],ref)
        assert binding not in all_tapes[k];all_tapes[k].add(binding)
        if r['panel'].startswith('native '):
            t=native[ref];s=truth[ref];f=saved[ref]
            assert (t['game_id'],t['kind'],t['ticker'],t['control_side'],f['side'],s['result'])==(r['game_id'],r['market'],r['ticker'],r['kalshi'],r['fixed'],r['result'])
            assert date(t['quote_utc'])==date(r['cutoff_utc'])
        else:
            t=filed[r['panel'],r['market'],r['game_id'],r['ticker']]
            assert (t['control_side'],t['result'],t['fixed_side'])==(r['kalshi'],r['result'],r['fixed'])
            assert date(t['quote_utc'])==date(r['quote_utc'])
        a=agg[k];y=r['result'];p=r['side'];c=r['kalshi'];d=int(r['direct']);assert d in (0,1)
        if not d:assert r['side']==r['kalshi']
        a.update(dict(correct=int(p==y),graded=1,kalshi_correct=int(c==y),fixed_correct=int(r['fixed']==y),direct=d,fallback=1-d,direct_correct=d*int(p==y),model_only=int(c!=y==p),kalshi_only=int(c==y!=p)))
    assert len(tables)==len(agg)==info['scorecards'] and len(out)==info['decisions']
    for r in tables:
        k=tuple(r[n] for n in ('season','panel','market','policy'));assert all(int(r[n])==v for n,v in agg[k].items())
        if k[:3] in ledger:assert ledger[k[:3]]==all_tapes[k]
        else:ledger[k[:3]]=all_tapes[k]
    folds=list(csv.DictReader((folder/'receiving-weekly.csv').open()))
    for f in folds:
        if f['latest_training_settlement']:assert date(f['latest_training_settlement'])<date(f['freeze_utc'])
    for f in info['clock_editions']:
        if f['published_utc']:assert date(f['published_utc'])<date(f['freeze_utc'])
    return dict(scorecards_recounted=len(agg),individual_calls_recounted=len(out),distinct_contracts_across_overlapping_panels=sum(map(len,ledger.values())),policy_denominators_identical=True,checked_pooled_training_freezes=len(folds),earlier_score_source_freezes=len(info['clock_editions']),price_and_target_members_authenticated=True,decision_file_sha256=sha((folder/'receiving-decisions.csv.gz').read_bytes()),base_refits=0,prospective_grades=0)
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('folder',type=Path);a.add_argument('returnzip',type=Path);opt=a.parse_args()
    print(json.dumps(check(opt.folder,opt.returnzip),indent=2,sort_keys=True))
