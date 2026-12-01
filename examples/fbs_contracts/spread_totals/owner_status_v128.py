"""Sanitized failure and preparation status over unchanged dated FBS forecasts."""
from __future__ import annotations

from datetime import datetime
from html import escape
import json
import re
from zoneinfo import ZoneInfo

ROOT_KEYS = set('schema owner observed_at_utc owner_attempt preparation prior_work displayed_snapshot evidence graphics'.split())
ATTEMPT_KEYS = set('release run_id status started_at_utc finished_at_utc elapsed_seconds child_exit_code new_model_fits new_calibrator_fits reused_snapshot_fit_states fit_counts_complete primary_failure secondary_failures return_failure requested_metadata_memory_bytes available_after_reserve_bytes verified_return_pointer_advanced new_scientific_improvement_established'.split())
PREPARATION_KEYS = set('release qualification_status qualification_completed_at_utc installation_verified_at_utc qualification_groups regression_tests new_regression_tests retained_regression_tests engineering_base_fits engineering_calibration_components original_driver_reused_jobs completed_branch_receipts_reused owner_research_executions_by_preparation new_owner_model_fits new_owner_calibrator_fits default_wall_minutes maximum_wall_minutes maximum_workers compute_budget_usd supported_instances actual_scientific_throughput_proved full_campaign_completion_guaranteed'.split())
PRIOR_KEYS = set('release known_base_fits_lower_bound known_calibrations_lower_bound counts_complete prior_unresolved_jobs combined_selection_complete partial_selection_promoted weather_winner_correct weather_winner_games exposed_2026_selection native_kalshi_historical_accuracy_available spread_totals_70_percent_established'.split())
SNAPSHOT_KEYS = set('forecast_input_cutoff_utc market_capture_utc replay_generated_at_utc data_sha256 forecasts_preserved phone_cards_preserved quotes_executable'.split())
EVIDENCE_KEYS = set('observed_attempt_sha256 native_capture_manifest_sha256 qualification_report_sha256 installation_receipt_sha256 prior_partial_return_sha256 weather_matched_comparison_source_sha256'.split())
GRAPHIC_KEYS = set('file title alt width height bytes sha256'.split())
FORBIDDEN = re.compile(r'/home/|s3://|arn:aws:|AKIA[A-Z0-9]{16}|BEGIN (?:RSA |EC )?PRIVATE KEY|owner_relative_path|fit_identity|feature_names|model_state|api_key|access_token|password|\.pyz\b', re.I)


def require(value, message):
    if not value:
        raise ValueError(message)


def exact_counts(row, expected, message):
    require(all(type(row.get(key)) is int and row[key] == value for key, value in expected.items()), message)


def validate(status):
    require(set(status) == ROOT_KEYS, 'V128 status root allowlist')
    require(status['schema'] == 'fbs.v128.failure-and-preparation-public-status.v1'
            and status['owner'] == 'FBS', 'V128 public status scope')
    require(not FORBIDDEN.search(json.dumps(status)), 'private V128 public status material')
    attempt, prep, prior, snapshot, evidence = (status[key] for key in
        ('owner_attempt', 'preparation', 'prior_work', 'displayed_snapshot', 'evidence'))
    require(set(attempt) == ATTEMPT_KEYS and set(prep) == PREPARATION_KEYS
            and set(prior) == PRIOR_KEYS and set(snapshot) == SNAPSHOT_KEYS
            and set(evidence) == EVIDENCE_KEYS, 'V128 nested status allowlist')
    require(attempt['release'] == 'V127'
            and attempt['run_id'] == '20261201T041839Z-3ab4987416-fbs127'
            and attempt['status'] == 'BLOCKED_RESOURCE_RESUMABLE'
            and attempt['fit_counts_complete'] is True, 'observed V127 resource failure')
    exact_counts(attempt, {'child_exit_code': 2, 'new_model_fits': 0, 'new_calibrator_fits': 0,
        'reused_snapshot_fit_states': 7, 'requested_metadata_memory_bytes': 4294967296,
        'available_after_reserve_bytes': 875483136}, 'V127 exact failure counts')
    require(attempt['verified_return_pointer_advanced'] is False
            and attempt['new_scientific_improvement_established'] is False, 'failed attempt cannot promote science')
    require(attempt['primary_failure'] == 'MEMORY_RESERVATION_AT_PROCESS_POOL_BOUNDARY'
            and attempt['secondary_failures'] == ['WEATHER_MISSING_LEASE', 'FRONTIER_MISSING_LEASE']
            and attempt['return_failure'] == 'METADATA_MEMORY_RESERVATION', 'observed failure chain')
    require(prep['release'] == 'V128' and prep['qualification_status'] == 'PASS'
            and prep['qualification_completed_at_utc'] and prep['installation_verified_at_utc'],
            'qualified installed V128 evidence required')
    exact_counts(prep, {'qualification_groups': 6, 'regression_tests': 112,
        'new_regression_tests': 71, 'retained_regression_tests': 41,
        'engineering_base_fits': 14, 'engineering_calibration_components': 28,
        'original_driver_reused_jobs': 14, 'completed_branch_receipts_reused': 4,
        'owner_research_executions_by_preparation': 0, 'new_owner_model_fits': 0,
        'new_owner_calibrator_fits': 0, 'default_wall_minutes': 360,
        'maximum_wall_minutes': 1380, 'maximum_workers': 42, 'compute_budget_usd': 200},
        'engineering evidence is not owner research')
    require(prep['supported_instances'] == ['ml.c7i.2xlarge', 'ml.c7i.4xlarge',
            'ml.c7i.8xlarge', 'ml.c7i.12xlarge'], 'four supported instance sizes')
    require(prep['actual_scientific_throughput_proved'] is False
            and prep['full_campaign_completion_guaranteed'] is False, 'no unproved throughput or completion')
    exact_counts(prior, {'known_base_fits_lower_bound': 103, 'known_calibrations_lower_bound': 206,
        'prior_unresolved_jobs': 1, 'weather_winner_correct': 690, 'weather_winner_games': 891},
        'prior scientific evidence retained')
    require(prior['release'] == 'V126' and prior['counts_complete'] is False
            and prior['combined_selection_complete'] is False and prior['partial_selection_promoted'] is False
            and prior['exposed_2026_selection'] is True
            and prior['native_kalshi_historical_accuracy_available'] is False
            and prior['spread_totals_70_percent_established'] is False, 'partial prior science remains partial')
    require(snapshot['forecasts_preserved'] is True and snapshot['phone_cards_preserved'] is True
            and snapshot['quotes_executable'] is False, 'dated forecasts and stale quotes remain')
    for value in (*evidence.values(), snapshot['data_sha256']):
        require(isinstance(value, str) and re.fullmatch('[0-9a-f]{64}', value), 'public evidence digest')
    require(isinstance(status['graphics'], list) and len(status['graphics']) <= 1, 'one operational phone card')
    for image in status['graphics']:
        require(set(image) == GRAPHIC_KEYS and image['file'] == 'graphics/fbs_v128_execution_status.png'
                and (image['width'], image['height']) == (1290, 2796)
                and type(image['bytes']) is int and 0 < image['bytes'] < 2_000_000
                and re.fullmatch('[0-9a-f]{64}', image['sha256']), 'V128 operational graphic identity')
    for value in (status['observed_at_utc'], attempt['started_at_utc'], attempt['finished_at_utc'],
            prep['qualification_completed_at_utc'], prep['installation_verified_at_utc']):
        require(datetime.fromisoformat(value.replace('Z', '+00:00')).tzinfo is not None,
                'explicit operational clock required')
    return status


def clock(value):
    return datetime.fromisoformat(value.replace('Z', '+00:00')).astimezone(
        ZoneInfo('America/Los_Angeles')).strftime('%b %d, %Y at %-I:%M %p %Z')


def render(status):
    validate(status)
    attempt, prep = status['owner_attempt'], status['preparation']
    return (
        '<section id="owner-attempt-status" class="status" aria-labelledby="owner-status-heading">'
        '<h3 id="owner-status-heading">V127 stopped on memory admission · V128 installed</h3>'
        '<p class="tiny">Latest inspected attempt ended '+escape(clock(attempt['finished_at_utc']))+
        ' · engineering installation verified '+escape(clock(prep['installation_verified_at_utc']))+'</p>'
        '<p><strong>V127: 0 new model fits · 0 new calibrations · 7 selected states reused.</strong> '
        'The resource wait exhausted its budget; later weather/frontier errors followed the released lease. '
        'Return metadata then requested more memory than was safely available. No verified scientific return was promoted.</p>'
        '<p class="warning"><strong>V128 native qualification passed · installation verified.</strong> '
        'Six native groups and 112 regression tests passed. Four actual completed branch receipts were reused without dispatching science. '
        'The separate tiny invented-data test fitted 14 models and 28 calibration components, then reused all 14 states. '
        'Preparation launched zero owner research runs and produced zero new owner fits.</p>'
        '<p class="tiny">Qualification completed '+escape(clock(prep['qualification_completed_at_utc']))+
        '. These receipts cover preparation only and do not track a later owner-started run.</p>'
        '<p><strong>Prior V126: 103 committed base fits · 206 calibration components · 1 unresolved optimizer.</strong> '
        'These are known lower bounds. The combined weather/frontier selection did not finish.</p>'
        '<p class="tiny">The forecasts and original six phone cards below retain their earlier snapshot and source clocks. '
        'This status update adds no forecasts; quoted prices remain stale and nonexecutable. '
        'The operational card is a release update, not a new game prediction.</p>'
        '<details><summary>Memory repair, preserved research and stage numbers</summary>'
        '<p>V127 final metadata admission requested 4 GiB after only about 835 MiB remained above the existing reserve. '
        'V128 checks completed receipts before asking for scientific workers, measures metadata separately, '
        'releases only verified idle transient contexts, and stops later dispatch after a resource refusal. '
        'Scientific memory safeguards remain active; capacity and full campaign completion are not guaranteed.</p>'
        '<p>Stages are stable workflow IDs. Stage 13 is the weather board; 14–51 are the 38 default-deferred legacy branches; '
        '52 is the dashboard; 53 collects checkpoint dependencies and 54 verifies them. A jump is not proof of completed or reused research. '
        'This V127 attempt failed metadata admission before stage 53 began.</p>'
        '<p>V126 partial work is authenticated, but complete return and dependency verification remains unfinished; '
        'V128 preparation does not promote that return. Its prior unresolved optimizer remains preserved without automatic retry.</p>'
        '<p>The earlier weather-inclusive CatBoost winner remains 690/891 (77.44%) in its exposed-season replay. '
        'The later partial comparison excluded that weather contender. Sparse player-availability support and unproved original weather clocks remain gaps. '
        'This failed V127 attempt does not show that weather or availability features lack value.</p>'
        '<p>The weather-spread comparison is corrected to 453/854 versus its matched LightGBM control of 421/854 (+32). '
        'The prior 418 comparison was the separate ExtraTrees reference. This derived-evidence correction changes the public JSON digest '
        'but leaves every game forecast, contract, source clock and original phone card unchanged.</p>'
        '<p>V128 supports c7i.2xlarge, 4xlarge, 8xlarge and 12xlarge with safe CPU/memory admission and a hard ceiling of 42 workers. '
        'The default total invocation is six hours, the absolute maximum is 23 hours, and the USD 200 compute guard remains independent.</p>'
        '<p>Exposed-2026 selection, unestablished native Kalshi historical accuracy and the unmet 70% spread/totals target remain disclosed. '
        'Source publication, hosted deployment and scientific execution are separate.</p>'
        '<p><a href="owner-status-v128.json" download>Download sanitized run-status evidence</a> · '
        '<a href="graphics/fbs_v128_execution_status.png" download>Download current operational phone card</a></p>'
        '</details></section>')


def graphics(status):
    validate(status)
    return ('<section class="operational-graphics" aria-label="Current operational card">'
        '<h3>Current execution update · V128</h3><p class="callout">Operational evidence only. '
        'The six saved game/research cards below keep their original forecast and source dates.</p>'
        '<div class="graphic-grid">'+''.join(
            '<article class="operational-card graphic-card"><a href="'+escape(row['file'])+'" download>'
            '<img loading="lazy" width="1290" height="2796" src="'+escape(row['file'])+'" alt="'+escape(row['alt'])+'"></a>'
            '<h3>'+escape(row['title'])+'</h3><a download href="'+escape(row['file'])+'">Download operational PNG</a></article>'
            for row in status['graphics'])+'</div></section>')
