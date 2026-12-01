"""Public V130 preparation and complete saved-snapshot accounting.

This module does not fit, retrieve providers, reinterpret contract terms, or
change a forecast. All per-game accounting comes from the preserved public
projection. Historical sportsbook results remain a separate comparison.
"""
from __future__ import annotations

from collections import Counter
from datetime import datetime
from html import escape
import hashlib
import json
from pathlib import Path
import re
import struct

if __package__:
    from . import owner_status_v129 as prior
else:
    import owner_status_v129 as prior

SCHEMA = 'fbs.v130.preparation-and-preserved-replay-public.v1'
RELEASE_SHA256 = '611a217dc6cc53b2d2e9e05cce12de588ec5ee54dd29cae34c1d074728161dcd'
DATA_SHA256 = '65bfa2aa4a11f721a21d2097a3b37d9dd4cb8c5218c6d84c0f8905a60e57fd22'
PHONE_MANIFEST_SHA256 = '00958aa04b8c5866bb95d7ed5e85ef5a80458cff4f1d8e33134393ba72d02394'
ROOT_KEYS = set('schema owner observed_at_utc preparation training execution_policy scientific_status observed_schedule displayed_snapshot evidence accounting graphics phone_cards launch_repair'.split())
PREPARATION_KEYS = set('release status release_sha256 private_delivery_status software_tests_passed native_runtime_qualification owner_research_executions_by_preparation new_owner_model_fits new_owner_calibrator_fits maximum_new_base_fits maximum_new_calibration_components'.split())
TRAINING_KEYS = set('seasons rows_by_season prepared_optimizer_rows calibration_rows calibration_season calibration_begins_utc selection_season selection_status 2026_optimizer_labels_hidden season_training_weights_used actual_preparation_source_as_of'.split())
SCIENCE_KEYS = set('latest_verified_scientific_return latest_verified_attempt later_v129_owner_result new_v130_results_available native_kalshi_historical_accuracy_available 70_percent_spread_total_accuracy_established'.split())
SCHEDULE_KEYS = set('source captured_at_utc observed completed upcoming current_week forecast_values_refreshed'.split())
EVIDENCE_KEYS = set('local_qualification_sha256 private_delivery_readback_sha256 independent_review_sha256 prior_public_status_sha256'.split())
GRAPHIC_KEYS = set('file title alt width height bytes sha256'.split())
PHONE_KEYS = set('status index_path manifest_path games snapshot_sha256 new_forecasts'.split())
FORBIDDEN = re.compile(r'/home/|s3://|arn:aws:|AKIA[A-Z0-9]{16}|BEGIN (?:RSA |EC )?PRIVATE KEY|owner_relative_path|fit_identity|feature_names|model_state|api_key|access_token|password|\.pyz\b', re.I)


def require(value, message):
    if not value:
        raise ValueError(message)


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()


def sha(value):
    return hashlib.sha256(value).hexdigest()


def validate_phone_cards(data, manifest_raw, read_asset):
    """Bind the reviewed images and exact saved projection without new science."""
    require(sha(manifest_raw) == PHONE_MANIFEST_SHA256, 'V130 reviewed phone manifest changed')
    manifest = json.loads(manifest_raw)
    require(manifest['source_sha256'] == DATA_SHA256
        and manifest['V130_results_status'] == 'AWAITING_VERIFIED_RETURN'
        and (manifest['card_count'], manifest['primary_contracts']) == (11, 20)
        and all(manifest[k] == 0 for k in ('new_forecasts', 'new_owner_fits_by_renderer', 'provider_calls', 'executable_quotes')),
        'V130 phone cards cannot promote new science or prices')
    games = sorted((g for g in data['games'] if not g['completed']), key=lambda g: (g['kickoff_utc'], g['id']))
    primary = {(c['game_id'], c['market']): c for c in data['contracts'] if c['primary']}
    expected_source = {'schema': manifest['schema'], 'owner': 'FBS', 'product': 'Spread & Totals',
        'source_sha256': DATA_SHA256, 'forecast_input_cutoff_utc': data['forecast_input_cutoff_utc'],
        'market_capture_utc': data['market_capture_utc'], 'replay_generated_at_utc': data['snapshot_utc'],
        'saved_source_release': data['release'], 'new_v130_forecasts': 0, 'new_owner_fits_by_renderer': 0,
        'live_prices': 0, 'source_preparation_updates_displayed_model_inputs': False,
        'games': games, 'contracts': list(primary.values()),
        'model_aliases': [m for m in data['models'] if m['alias'] in {'W01', 'M01', 'M02', 'M04'}],
        'primary_strike_rule': data['notes']['primary_strike']}
    require(json.loads(read_asset('cards-source.json')) == expected_source,
        'V130 card source differs from exact saved values, clocks or contracts')
    expected_files = {'cards-source.json', 'index.html'}
    require([c['game_id'] for c in manifest['cards']] == [g['id'] for g in games],
        'V130 phone cards must retain every upcoming game exactly once')
    for card, game in zip(manifest['cards'], games):
        require(card['replay_only'] is True and card['new_v130_forecast'] is False
            and card['winner_calibration_verified'] is False, 'V130 card evidence status')
        for asset in card['assets']:
            suffix = asset['format']
            name = 'fbs_v130_saved_' + game['id'] + '.' + suffix
            require(suffix in ('png', 'svg') and asset['file'] == card[suffix] == name,
                'V130 phone asset identity')
            expected_files.add(name)
            raw = read_asset(name)
            require((len(raw), sha(raw)) == (asset['bytes'], asset['sha256'])
                and (asset['width'], asset['height']) == (1290, 2796), 'V130 phone asset integrity')
            if suffix == 'png':
                require(raw[:8] == b'\x89PNG\r\n\x1a\n' and struct.unpack('>II', raw[16:24]) == (1290, 2796),
                    'V130 phone image dimensions')
    require({r['file'] for r in manifest['files']} == expected_files
        and len(manifest['files']) == len(expected_files) == 24, 'V130 complete phone asset inventory')
    for item in manifest['files']:
        require(Path(item['file']).name == item['file'], 'V130 phone asset traversal')
        raw = read_asset(item['file'])
        require((len(raw), sha(raw)) == (item['bytes'], item['sha256']), 'V130 phone inventory integrity')
        if not item['file'].endswith('.png'):
            require(not FORBIDDEN.search(raw.decode()), 'private V130 phone asset material')
    require(sum(item['bytes'] for item in manifest['files']) == manifest['total_payload_bytes_excluding_manifest']
        and manifest['total_payload_bytes_excluding_manifest'] + len(manifest_raw) < 2 * 1024 * 1024,
        'V130 phone asset storage budget')
    return manifest


def accounting(data):
    """One full manifest, mutually exclusive native statuses, no invented lines."""
    games = sorted(data['games'], key=lambda g: g['id'])
    require(len(games) == 902 and len({g['id'] for g in games}) == 902, 'V130 accounting full manifest')
    by_primary = {}
    for contract in data['contracts']:
        if not contract['primary']:
            continue
        key = (contract['game_id'], contract['market'])
        require(key not in by_primary and contract['side'] in ('YES', 'NO'), 'V130 unique binary primary side')
        by_primary[key] = contract
    rows = []
    for game in games:
        item = {'game_id': game['id'], 'season': 2026, 'completed': game['completed'],
            'kickoff_utc': game['kickoff_utc'], 'forecast_input_as_of': game['input_as_of'],
            'actual_forecast_horizon_minutes': game['horizon_minutes'],
            'winner': {'status': 'SETTLED_REPLAY' if game['completed'] else 'PENDING',
                       'selection': game['winner']}}
        if game['completed']:
            item['winner']['correct'] = ((game['winner'] == game['home'] and game['home_score'] > game['away_score'])
                or (game['winner'] == game['away'] and game['away_score'] > game['home_score']))
        for market in ('spread', 'total'):
            contract = by_primary.get((game['id'], market))
            if contract is None:
                item[market] = {'status': 'NO_QUALIFIED_NATIVE_PAIR_IN_SAVED_PROJECTION',
                    'selection': None, 'primary_contract_alias': None}
            else:
                require(not game['completed'] and contract['status'] == 'pending',
                    'V130 saved native settlement cannot be invented')
                item[market] = {'status': 'PENDING_NORMAL_SETTLEMENT', 'selection': contract['side'],
                    'primary_contract_alias': contract['alias']}
        rows.append(item)
    targets = {}
    for target in ('winner', 'spread', 'total'):
        buckets = dict(sorted(Counter(r[target]['status'] for r in rows).items()))
        require(sum(buckets.values()) == len(games), 'V130 status partition loses games')
        settled = [r for r in rows if r[target]['status'] == 'SETTLED_REPLAY']
        correct = sum(r[target]['correct'] for r in settled) if settled else None
        supported = len(games) if target == 'winner' else sum((g['id'], target) in by_primary for g in games)
        targets[target] = {'full_manifest_games': len(games), 'forecast_or_native_pair_games': supported,
            'coverage': supported / len(games), 'status_buckets': buckets, 'settled_games': len(settled),
            'correct': correct, 'accuracy': correct / len(settled) if settled else None,
            'accuracy_basis': 'EXPOSED_SAVED_WINNER_REPLAY' if target == 'winner' else 'UNAVAILABLE_NATIVE_HISTORY',
            'unavailable_is_not_a_loss_or_a_push': True}
    manifest = [{'game_id': g['id'], 'season': 2026, 'kickoff_utc': g['kickoff_utc'],
                 'input_as_of': g['input_as_of'], 'horizon_minutes': g['horizon_minutes']} for g in games]
    return {'schema': 'fbs.v130.public-full-manifest-accounting.v1', 'owner': 'FBS',
        'source_snapshot_sha256': DATA_SHA256, 'manifest_sha256': sha(canonical(manifest)),
        'full_manifest_games': len(games), 'completed': sum(g['completed'] for g in games),
        'upcoming': sum(not g['completed'] for g in games), 'targets': targets,
        'rows': rows, 'scope': 'SAVED_PUBLIC_PROJECTION; NOT_ALL_PROVIDER_HOLDINGS',
        'native_contract_selections': ['YES', 'NO'], 'kalshi_half_credit': False,
        'equal_strike_uses_actual_contract_predicate': True, 'new_predictions': 0,
        'sportsbook_comparison': {'completed_manifest': 891, 'observed_threshold_games': 867,
            'missing_threshold_games': 24, 'spread_refund_games': 13, 'spread_settled_games': 854,
            'total_settled_games': 867, 'grading': 'PRESERVED_SPORTSBOOK_TERMS; NOT_KALSHI_ACCURACY'}}


def validate(status):
    require(set(status) == ROOT_KEYS and status['schema'] == SCHEMA and status['owner'] == 'FBS', 'V130 public status scope')
    require(not FORBIDDEN.search(json.dumps(status)), 'private V130 public status material')
    for key, allowed in [('preparation', PREPARATION_KEYS), ('training', TRAINING_KEYS),
            ('scientific_status', SCIENCE_KEYS), ('observed_schedule', SCHEDULE_KEYS),
            ('evidence', EVIDENCE_KEYS), ('phone_cards', PHONE_KEYS)]:
        require(set(status[key]) == allowed, 'V130 nested public allowlist: ' + key)
    require(status['launch_repair'] == {
        'reported_failure':'VIRTUALENV_SYMLINK_REJECTED_AFTER_RUNTIME_HASH_PASSED',
        'evidence_source':'OWNER_REPORTED_TERMINAL_TRACEBACK',
        'failed_phase':'BEFORE_NATIVE_QUALIFICATION_AND_RESEARCH',
        'status':'INTERPRETER_SYMLINK_HANDLING_REPAIRED',
        'runtime_target_sha256_required':True, 'original_virtualenv_invocation_preserved':True,
        'canonical_research_executable_changed':False, 'native_qualification_observed':False,
        'new_owner_fits':0, 'forecast_or_price_refresh':False},
        'V130 launch repair cannot promote native qualification or research')
    p, t, science = (status[k] for k in ('preparation', 'training', 'scientific_status'))
    require(p['release'] == 'V130' and p['status'] == 'READY_FOR_OWNER_LAUNCH'
        and p['release_sha256'] == RELEASE_SHA256 and p['software_tests_passed'] == 146
        and p['private_delivery_status'] == 'UPLOADED_AND_READBACK_VERIFIED'
        and p['native_runtime_qualification'] == 'PENDING_AT_OWNER_LAUNCH', 'V130 preparation evidence')
    require(all(type(p[k]) is int and p[k] == 0 for k in ('owner_research_executions_by_preparation', 'new_owner_model_fits', 'new_owner_calibrator_fits')),
        'V130 preparation is not new owner science')
    require((p['maximum_new_base_fits'], p['maximum_new_calibration_components']) == (168, 336), 'V130 finite planned fit budget')
    require(t['seasons'] == list(range(2020, 2026)) and t['rows_by_season'] == {'2020':570, '2021':887, '2022':896, '2023':910, '2024':919, '2025':592}
        and sum(t['rows_by_season'].values()) == t['prepared_optimizer_rows'] == 4774
        and t['calibration_rows'] == 342 and t['calibration_season'] == 2025
        and t['calibration_begins_utc'] == '2025-11-01T00:00:00Z', 'V130 authentic training population')
    require(t['selection_season'] == 2026 and t['selection_status'] == 'EXPOSED_2026_DEVELOPMENT'
        and t['2026_optimizer_labels_hidden'] is True and t['season_training_weights_used'] is False,
        'V130 exposed selection and optimizer isolation')
    require(status['execution_policy'] == {'minimum_available_cores':4, 'maximum_workers':42,
        'default_wall_minutes':0, 'maximum_wall_minutes':None, 'compute_budget_usd':200,
        'safe_cpu_memory_admission':True, 'stall_guard_preserved':True, 'cancellation_preserved':True}, 'V130 resource safeguards')
    require(science == {'latest_verified_scientific_return':'V125', 'latest_verified_attempt':'V128_FAILED_BEFORE_FITTING',
        'later_v129_owner_result':'UNVERIFIED', 'new_v130_results_available':False,
        'native_kalshi_historical_accuracy_available':False, '70_percent_spread_total_accuracy_established':False},
        'V130 pending execution cannot promote science')
    schedule = status['observed_schedule']
    require(schedule['source'] == 'CFBD_OFFICIAL_SCHEDULE' and schedule['captured_at_utc'] == '2026-12-01T20:26:12Z'
        and (schedule['observed'],schedule['completed'],schedule['upcoming'],schedule['current_week']) == (902,891,11,10)
        and schedule['forecast_values_refreshed'] is False, 'V130 schedule is not a forecast refresh')
    snapshot = status['displayed_snapshot']
    require(set(snapshot) == prior.SNAPSHOT_KEYS and snapshot['data_sha256'] == DATA_SHA256
        and snapshot['forecasts_preserved'] is True and snapshot['phone_cards_preserved'] is True
        and snapshot['quotes_executable'] is False, 'V130 saved snapshot preserved')
    require(all(prior.digest(x) for x in status['evidence'].values()), 'V130 evidence digests')
    a = status['accounting']
    require(set(a) == {'file','sha256','bytes','full_manifest_games','new_predictions'} and a['file'] == 'all-game-accounting-v130.json'
        and prior.digest(a['sha256']) and a['bytes'] > 0 and a['full_manifest_games'] == 902 and a['new_predictions'] == 0,
        'V130 complete accounting identity')
    require(len(status['graphics']) <= 1, 'V130 one operational card')
    for image in status['graphics']:
        require(set(image) == GRAPHIC_KEYS and image['file'] == 'graphics/fbs_v130_execution_status.png'
            and (image['width'], image['height']) == (1290,2796) and 0 < image['bytes'] < 500000
            and prior.digest(image['sha256']), 'V130 operational graphic identity')
    cards = status['phone_cards']
    require(cards['status'] in ('PREPARING', 'SAVED_REPLAY_CARDS_READY') and cards['index_path'] == 'phone-cards-v130/index.html'
        and cards['manifest_path'] == 'phone-cards-v130/manifest.json' and cards['games'] == 11
        and cards['snapshot_sha256'] == DATA_SHA256 and cards['new_forecasts'] == 0, 'V130 phone cards preserve forecast source')
    for value in [status['observed_at_utc'], schedule['captured_at_utc'], t['actual_preparation_source_as_of']]:
        require(datetime.fromisoformat(value.replace('Z','+00:00')).tzinfo is not None, 'V130 explicit evidence clock')
    return status


def render(status):
    validate(status)
    return ('<section id="v130-execution-status" class="status" aria-labelledby="v130-status-heading">'
        '<h3 id="v130-status-heading">V130 launch repaired · awaiting a verified return</h3>'
        '<p><strong>146 software tests passed. The private release is uploaded and hash verified.</strong> '
        'Native runtime qualification runs at owner launch. V130 results are not yet incorporated in this board; '
        'the later V129 owner result remains unverified.</p>'
        '<p><strong>The owner-reported launch stopped before native qualification or research.</strong> '
        'The wrapper rejected the virtualenv Python symlink after its runtime hash passed. '
        'The repaired wrapper verifies the resolved interpreter bytes and preserves the original virtualenv invocation. '
        'The research executable is unchanged; native qualification and the owner result are still pending.</p>'
        '<p><strong>Prepared training: 4,774 games from 2020–2025, plus 342 late-2025 calibration games.</strong> '
        'The registered campaign permits up to 168 new base fits and 336 calibration components. '
        'Those are budgets, not completed fits. Model selection uses exposed 2026 development results; '
        '2026 labels remain excluded from optimizer and calibrator inputs.</p>'
        '<p>Execution uses 4–42 safely available cores, with 42 workers as the hard ceiling, '
        'no wall-time limit and a USD 200 compute guard. Checkpoint recovery, memory admission, '
        'stall detection and cancellation remain active.</p>'
        '<p class="tiny">The December 1 official schedule refresh still contains 902 games: '
        '891 completed and 11 upcoming. The forecasts below retain their November 30 Pacific input cutoff. '
        'A schedule refresh or new card layout does not refresh a model or a price.</p>'
        '<details><summary>Exact release identity and prepared training counts</summary>'
        '<p class="release-digest">Release SHA-256: <code>'+escape(status['preparation']['release_sha256'])+'</code></p>'
        '<p>Optimizer rows by season: 2020 · 570; 2021 · 887; 2022 · 896; 2023 · 910; 2024 · 919; '
        '2025 · 592. The separate 342-game calibration period starts November 1, 2025 UTC. '
        'The authentic context preparation proof retains its original source clock; it is not a new fitted result.</p>'
        '<p><a href="owner-status-v130.json" download>Sanitized V130 preparation evidence</a> · '
        '<a href="all-game-accounting-v130.json" download>All-game status ledger</a></p></details></section>')


def accounting_html(data):
    report = accounting(data)
    return ('<section id="full-game-accounting" class="panel" aria-labelledby="accounting-heading">'
        '<h3 id="accounting-heading">One 902-game manifest; coverage and accuracy stay separate</h3>'
        '<div class="table-wrap"><table><thead><tr><th>Target</th><th>Full manifest</th><th>Supported in saved projection</th>'
        '<th>Settled / pending</th><th>Missing native pair</th></tr></thead><tbody>'
        '<tr><td>Winner forecast</td><td>902</td><td>902 forecasts</td><td>891 replay / 11 pending</td><td>Not a native market metric</td></tr>'
        '<tr><td>Kalshi spread</td><td>902</td><td>10 primary contracts</td><td>0 settled / 10 pending</td><td>892 games</td></tr>'
        '<tr><td>Kalshi total</td><td>902</td><td>10 primary contracts</td><td>0 settled / 10 pending</td><td>892 games</td></tr>'
        '</tbody></table></div><p class="tiny">Missing means no qualified native contract/forecast pair in this saved public projection. '
        'It does not establish that no market was offered or that no recoverable source exists. All 891 completed games and '
        'Army–Navy remain in the manifest. No missing pair is counted as a loss, push or half-win.</p>'
        '<p class="tiny">The separate historical sportsbook comparison has 867 observed threshold games, '
        '24 missing threshold games and 13 spread refunds, yielding 854 settled spreads and 867 settled totals. '
        'Those sportsbook refunds do not alter Kalshi YES/NO settlement.</p>'
        '<a href="all-game-accounting-v130.json" download>Download every game’s status</a></section>')


def graphics(status):
    validate(status)
    cards = status['phone_cards']
    gallery = ('<section class="v130-game-card-gallery"><h3>Individual upcoming-game phone cards · 11 games</h3>'
        '<p>Each card preserves the saved winner, margin, total, exact observed contract and original source clocks. '
        'New V130 results await a verified return. Prices remain stale and nonexecutable.</p>'
        '<p><a href="'+escape(cards['index_path'])+'">Open all 11 phone cards</a> · '
        '<a href="'+escape(cards['manifest_path'])+'" download>Card manifest and source hashes</a></p></section>')
    return ('<section class="operational-graphics" aria-label="Current operational card"><h3>Current execution update · V130</h3>'
        '<div class="graphic-grid">'+''.join('<article class="operational-card graphic-card"><a href="'+escape(r['file'])+'" download>'
        '<img loading="lazy" width="1290" height="2796" src="'+escape(r['file'])+'" alt="'+escape(r['alt'])+'"></a>'
        '<h3>'+escape(r['title'])+'</h3><a href="'+escape(r['file'])+'" download>Download operational PNG</a></article>'
        for r in status['graphics'])+'</div></section>'+gallery)
