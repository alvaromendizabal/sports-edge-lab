"""Check public forecast clocks, coverage and separation from measured T15 scores."""
from pathlib import Path
import json,hashlib,datetime

root=Path(__file__).parent
market=json.loads((root/'current-market-preview.json').read_text())
model=json.loads((root/'frozen-dec4-model-preview.json').read_text())
archive=json.loads((root/'archived-dec4-forecasts.json').read_text())
dt=datetime.datetime.fromisoformat
for records in [market['rows'],model['rows']]:
    assert len(records)==81
    assert len({(r['game_id'],r['market']) for r in records})==81
    assert len({r['game_id'] for r in records})==27
    assert not any(r['graded_accuracy_eligible'] for r in records)
available=[r for r in market['rows'] if r['preview_pick_label']]
assert len(available)==33
assert {m:sum(r['market']==m for r in available) for m in ['winner','spread','total']}=={'winner':20,'spread':7,'total':6}
for r in available:
    assert r['target_status']=='NOT_SEALED'
    assert dt(r['preview_quote_observed_utc'])<=dt(r['preview_issue_utc'])<dt(r['cutoff_utc'])
available=[r for r in model['rows'] if r['pick_label']]
assert len(available)==model['distribution_queries']==17
assert len({r['game_id'] for r in available})==6
assert model['new_fits']==0 and not model['exact_T15_claim']
for r in available:
    assert not r['current_model_inputs_refreshed'] and r['original_issued_distribution_reused']
    assert dt(r['original_model_issue_utc'])<dt(r['native_quote_observed_utc'])<=dt(r['issued_utc'])<dt(r['cutoff_utc'])
assert len(archive['rows'])==13
assert sum(archive['original_bound_native_picks'].values())==19
assert not archive['included_in_current_target_accuracy']
for r in archive['rows']:
    assert dt(r['original_model_issued_utc'])<dt(r['scheduled_start_utc'])
    assert not r['eligible_for_current_target_accuracy']
assert not archive['individual_return_member_hash_independently_verified']
prior=root.parent/'t15-20261206/summary.json'
assert hashlib.sha256(prior.read_bytes()).hexdigest()=='ad91a5665d36a73c0e7e2ee32a5c741e229011c88e96a37939154e8dd42a2da7'
for p in root.iterdir():
    if p.suffix in ['.json','.csv','.html','.md']:
        text=p.read_text()
        assert not any(s in text for s in ['s3://','/home/sagemaker-user','T15_RETAINED/N','T15_WINNER/N','yes_ask','no_ask','cdf_beta','all_no_market','football_control','RECOVERED_EARLY_'])
print('PASS: 33 market previews, 17 frozen-model previews, 13 original forecasts; clocks valid and measured T15 summary unchanged')
