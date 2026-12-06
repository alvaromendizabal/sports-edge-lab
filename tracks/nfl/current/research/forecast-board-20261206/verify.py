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

# Latest genuinely new inference remains a separate observation.
native=json.loads((root/'current-model-native-preview.json').read_text())
controls=json.loads((root/'current-matched-market-controls.json').read_text())
points=json.loads((root/'current-score-forecasts.json').read_text())
assert native['new_estimator_inferences']==40 and native['forecasts_issued']==20 and native['new_fits']==0
assert len(native['rows'])==81 and len(points['rows'])==27
assert not native['graded_accuracy_eligible'] and not native['exact_T15_claim']
assert not native['complete_fresh_feature_claim']
active=[r for r in native['rows'] if r['pick_label']]
assert len(active)==34 and len({r['game_id'] for r in active})==20
assert {m:sum(r['market']==m for r in active) for m in ['winner','spread','total']}=={'winner':20,'spread':7,'total':7}
cm={(r['game_id'],r['market']):r for r in controls['rows']}
for r in active:
    control=cm[r['game_id'],r['market']]
    assert control['market_control_pick']==r['market_control_pick']
    assert control['quote_observed_utc']==r['quote_observed_utc']
    assert dt(r['quote_observed_utc'])<=dt(r['issued_utc'])<dt(r['cutoff_utc'])
    assert dt(r['model_inference_issued_utc'])<=dt(r['issued_utc'])
    assert not r['current_model_inputs_refreshed'] and not r['graded_accuracy_eligible']
assert sum(bool(r['model_winner']) for r in points['rows'])==20
assert not any(r['graded_accuracy_eligible'] for r in points['rows'])
for p in [root/'current-model-native-preview.json',root/'current-score-forecasts.json']:
    text=p.read_text()
    assert 'presence_freshness_append' not in text and 'recomputed_columns' not in text
print('PASS: 20 new game forecasts, 34 native picks, 34 controls from identical observations; no full-refresh or T15-grade claim')


combined=json.loads((root/'all-27-dated-forecasts.json').read_text())
assert len(combined['rows'])==27 and len({r['game_id'] for r in combined['rows']})==27
assert {s:sum(r['source_classification']==s for r in combined['rows']) for s in combined['source_counts']}=={'NEW_DEC6_RETAINED_INPUT':20,'ORIGINAL_DEC4_AS_ISSUED':7}
assert not combined['exact_T15_claim'] and not combined['graded_accuracy_eligible'] and not combined['qualified_package_changed']
assert combined['new_fits']==0 and combined['new_native_contract_queries']==0
assert {r['game_id'] for r in combined['rows']}=={r['game_id'] for r in points['rows']}
for r in combined['rows']:
    assert r['model_winner'] in (r['away_team'],r['home_team'])
    assert dt(r['original_model_issue_utc'])<dt(r['cutoff_utc'])
    assert not r['graded_accuracy_eligible'] and not r['native_handicap_claim']
    assert 0<=r['winner_probability_conditional_non_tie']<=1
    assert r['original_unconditional_winner_probability'] is not None and r['tie_probability'] is not None
    assert r['expected_away_minus_home'] is not None and r['expected_combined_points'] is not None
text=(root/'all-27-dated-forecasts.json').read_text()
assert 'presence_freshness_append' not in text and 'beaten_lost_control' not in text and 'recomputed_columns' not in text
print('PASS: all 27 dated forecasts, 20 new / 7 original, probability bases and issue clocks retained; no new target grades')
