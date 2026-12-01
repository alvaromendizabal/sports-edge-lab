"""Dated V128 failure evidence and separately qualified V129 preparation."""
from __future__ import annotations

from datetime import datetime
from html import escape
import json
import re

if __package__:
    from .owner_status_v128 import clock
else:
    from owner_status_v128 import clock

ROOT_KEYS = set('schema owner observed_at_utc owner_attempt preparation requested_policy planned_research prior_work displayed_snapshot evidence graphics'.split())
ATTEMPT_KEYS = set('release run_id status started_at_utc finished_at_utc elapsed_seconds child_exit_code new_model_fits new_calibrator_fits reused_fit_states fit_counts_complete source_calls new_forecast_rows primary_failure portable_return_verified verified_return_pointer_advanced latest_verified_scientific_release'.split())
PREPARATION_KEYS = set('release status qualification_status qualification_completed_at_utc installation_verified_at_utc qualification_summary release_sha256 installation_receipt_sha256 owner_research_executions_by_preparation new_owner_model_fits new_owner_calibrator_fits full_campaign_completion_guaranteed'.split())
POLICY_KEYS = set('default_wall_minutes maximum_wall_minutes maximum_workers compute_budget_usd supported_instances safe_admission_required stall_guard_preserved cancellation_preserved'.split())
RESEARCH_KEYS = set('status maximum_new_base_fits weather_opponent_maximum_base_fits conditional_availability_maximum_base_fits separate_checkpoint_namespace completed_comparison_required training_years selection_year selection_status availability_missing_is_unknown'.split())
PRIOR_KEYS = set('release known_base_fits_lower_bound known_calibrations_lower_bound counts_complete prior_unresolved_jobs combined_selection_complete partial_selection_promoted weather_winner_correct weather_winner_games exposed_2026_selection native_kalshi_historical_accuracy_available spread_totals_70_percent_established'.split())
SNAPSHOT_KEYS = set('forecast_input_cutoff_utc market_capture_utc replay_generated_at_utc data_sha256 forecasts_preserved phone_cards_preserved quotes_executable'.split())
EVIDENCE_KEYS = set('observed_exit_sha256 delivery_failure_sha256 diagnostic_copy_sha256 diagnostic_copy_is_native_byte_receipt qualification_report_sha256'.split())
GRAPHIC_KEYS = set('file title alt width height bytes sha256'.split())
FORBIDDEN = re.compile(r'/home/|s3://|arn:aws:|AKIA[A-Z0-9]{16}|BEGIN (?:RSA |EC )?PRIVATE KEY|owner_relative_path|fit_identity|feature_names|model_state|api_key|access_token|password|\.pyz\b', re.I)


def require(value, message):
    if not value:
        raise ValueError(message)


def digest(value):
    return isinstance(value, str) and re.fullmatch('[0-9a-f]{64}', value) is not None


def validate(status):
    require(set(status) == ROOT_KEYS, 'V129 status root allowlist')
    require(status['schema'] == 'fbs.v129.failure-and-preparation-public-status.v1'
            and status['owner'] == 'FBS', 'V129 public status scope')
    require(not FORBIDDEN.search(json.dumps(status)), 'private V129 public status material')
    for key, allowed in [('owner_attempt', ATTEMPT_KEYS), ('preparation', PREPARATION_KEYS),
            ('requested_policy', POLICY_KEYS), ('planned_research', RESEARCH_KEYS),
            ('prior_work', PRIOR_KEYS), ('displayed_snapshot', SNAPSHOT_KEYS), ('evidence', EVIDENCE_KEYS)]:
        require(set(status[key]) == allowed, 'V129 nested status allowlist: ' + key)
    attempt, prep, policy, research, prior, snapshot, evidence = (status[key] for key in
        ('owner_attempt', 'preparation', 'requested_policy', 'planned_research', 'prior_work', 'displayed_snapshot', 'evidence'))
    require(attempt['release'] == 'V128' and attempt['run_id'] == '20261201T190558Z-d35f0fc145-fbs128'
            and attempt['status'] == 'RETURN_CREATION_FAILED_NATIVE_CHECKPOINTS_ONLY'
            and attempt['primary_failure'] == 'SELECTED_INPUT_CONTROL_CONTAINER_BOUND_EXCEEDED',
            'observed V128 metadata failure')
    require(all(type(attempt[k]) is int and attempt[k] == v for k, v in {
        'child_exit_code': 2, 'new_model_fits': 0, 'new_calibrator_fits': 0,
        'reused_fit_states': 0, 'new_forecast_rows': 0, 'source_calls': 2}.items())
        and attempt['fit_counts_complete'] is True, 'V128 exact owner counts')
    require(attempt['portable_return_verified'] is False and attempt['verified_return_pointer_advanced'] is False
            and attempt['latest_verified_scientific_release'] == 'V125', 'failed attempt cannot promote science')
    require(abs(attempt['elapsed_seconds'] - 484.08475045399996) < 1e-9, 'actual observed elapsed time')
    require(prep['release'] == 'V129' and prep['status'] in ('IN_PREPARATION', 'QUALIFIED_AND_INSTALLED'), 'V129 preparation state')
    require(all(type(prep[k]) is int and prep[k] == 0 for k in
            ('owner_research_executions_by_preparation', 'new_owner_model_fits', 'new_owner_calibrator_fits'))
            and prep['full_campaign_completion_guaranteed'] is False, 'preparation is not owner research')
    receipt_keys = ('qualification_completed_at_utc', 'installation_verified_at_utc',
                    'qualification_summary', 'release_sha256', 'installation_receipt_sha256')
    if prep['status'] == 'IN_PREPARATION':
        require(prep['qualification_status'] == 'PENDING' and all(prep[k] is None for k in receipt_keys),
                'pending preparation has no invented qualification or installation')
        require(research['status'] == 'PLANNED', 'unqualified research is planned')
    else:
        require(prep['qualification_status'] == 'PASS' and all(prep[k] for k in receipt_keys)
                and digest(prep['release_sha256']) and digest(prep['installation_receipt_sha256']),
                'qualified installed release requires receipt evidence')
        require(research['status'] == 'REGISTERED_FOR_OWNER_RUN', 'qualified research registration')
    require(policy['default_wall_minutes'] == 0 and policy['maximum_wall_minutes'] is None
            and policy['maximum_workers'] == 42 and policy['compute_budget_usd'] == 200,
            'unlimited wall time retains worker and cost limits')
    require(policy['supported_instances'] == ['ml.c7i.2xlarge', 'ml.c7i.4xlarge', 'ml.c7i.8xlarge', 'ml.c7i.12xlarge']
            and all(policy[k] is True for k in ('safe_admission_required', 'stall_guard_preserved', 'cancellation_preserved')),
            'instance and resource safeguards')
    require((research['maximum_new_base_fits'], research['weather_opponent_maximum_base_fits'],
            research['conditional_availability_maximum_base_fits']) == (28, 14, 14), 'finite interaction fit budget')
    require(research['training_years'] == [2024, 2025] and research['selection_year'] == 2026
            and research['selection_status'] == 'EXPOSED_2026_DEVELOPMENT'
            and all(research[k] is True for k in ('separate_checkpoint_namespace', 'completed_comparison_required',
                                                  'availability_missing_is_unknown')), 'research identity and exposure')
    require(prior['release'] == 'V126' and prior['known_base_fits_lower_bound'] == 103
            and prior['known_calibrations_lower_bound'] == 206 and prior['prior_unresolved_jobs'] == 1
            and prior['weather_winner_correct'] == 690 and prior['weather_winner_games'] == 891
            and prior['counts_complete'] is False and prior['combined_selection_complete'] is False
            and prior['partial_selection_promoted'] is False and prior['exposed_2026_selection'] is True
            and prior['native_kalshi_historical_accuracy_available'] is False
            and prior['spread_totals_70_percent_established'] is False, 'prior scientific evidence retained')
    require(snapshot['forecasts_preserved'] is True and snapshot['phone_cards_preserved'] is True
            and snapshot['quotes_executable'] is False and digest(snapshot['data_sha256']), 'dated forecast snapshot')
    require(evidence['observed_exit_sha256'] == '48fc0804e5ea01697a4466fa2c2d9f08be4f5d8c7f2150e12b84affb4b67107f'
            and evidence['delivery_failure_sha256'] == '57ad34cfacd1e9b06205b09ba76d407adce035003f90ce85ab922b225c35c896'
            and digest(evidence['diagnostic_copy_sha256'])
            and evidence['diagnostic_copy_is_native_byte_receipt'] is False, 'native failure and diagnostic evidence')
    require(evidence['qualification_report_sha256'] is None if prep['status'] == 'IN_PREPARATION'
            else digest(evidence['qualification_report_sha256']), 'native qualification report digest')
    clocks = [status['observed_at_utc'], attempt['started_at_utc'], attempt['finished_at_utc']]
    if prep['status'] == 'QUALIFIED_AND_INSTALLED':
        clocks += [prep['qualification_completed_at_utc'], prep['installation_verified_at_utc']]
    for value in clocks:
        require(datetime.fromisoformat(value.replace('Z', '+00:00')).tzinfo is not None, 'explicit operational clock')
    require(isinstance(status['graphics'], list) and len(status['graphics']) <= 1, 'one operational card')
    for image in status['graphics']:
        require(set(image) == GRAPHIC_KEYS and image['file'] == 'graphics/fbs_v129_execution_status.png'
                and (image['width'], image['height']) == (1290, 2796)
                and type(image['bytes']) is int and 0 < image['bytes'] < 2_000_000 and digest(image['sha256']),
                'V129 operational graphic identity')
    return status


def render(status):
    validate(status)
    attempt, prep = status['owner_attempt'], status['preparation']
    qualified = prep['status'] == 'QUALIFIED_AND_INSTALLED'
    heading = 'V129 qualified and installed' if qualified else 'V129 is in preparation'
    qualification = ('<p><strong>V129 native qualification passed; installation verified.</strong> '
        + escape(prep['qualification_summary']) + '</p><p class="tiny">Installation verified '
        + escape(clock(prep['installation_verified_at_utc'])) + '. These receipts cover preparation only '
        'and do not track a later owner-started run.</p>') if qualified else (
        '<p class="warning"><strong>V129 is in preparation.</strong> Native qualification, installation '
        'and the owner launch command are not established by this status note.</p>')
    plan_label = 'Registered next owner work' if qualified else 'Planned next owner work'
    return ('<section id="owner-attempt-status" class="status" aria-labelledby="owner-status-heading">'
        '<h3 id="owner-status-heading">V128 failed before fitting · '+heading+'</h3>'
        '<p class="tiny">Latest inspected attempt: '+escape(clock(attempt['started_at_utc']))+'–'
        +escape(clock(attempt['finished_at_utc']))+' · 8 minutes 4 seconds · observed exit 2.</p>'
        '<p><strong>V128: 0 new model fits · 0 new calibrations · 0 reused fit states.</strong> '
        'Two source calls completed. Metadata traversal hit its container limit before scientific dispatch, '
        'and final return creation hit the same limit. The latest verified scientific return remains V125.</p>'
        +qualification+
        '<p><strong>'+plan_label+': at most 28 additional interaction fits.</strong> '
        'Fourteen weather-by-opponent challengers and up to fourteen availability challengers have separate '
        'checkpoint identities. Availability work depends on adequate authentic source support; missing reports remain unknown. '
        'A completed comparison is required before these results can replace an incumbent.</p>'
        '<p class="tiny">Requested execution: no wall-time limit, USD 200 compute guard and up to 42 safely admitted workers. '
        'Stall detection and cancellation remain active. Preparation adds zero owner fits and proves no new predictive gain.</p>'
        '<details><summary>Failure, recovery plan and preserved results</summary>'
        '<p>The metadata failure was a fixed container-count bound, not evidence that weather or availability features failed a model comparison. '
        'The repair addresses traversal of large reference structures, measured parent return finalization, '
        'completed-artifact verification and progress reporting for the interaction branch. '
        'Four c7i sizes remain in scope: 2xlarge, 4xlarge, 8xlarge and 12xlarge, with CPU and memory admission.</p>'
        '<p><strong>Prior V126: 103 committed base fits · 206 calibration components · 1 unresolved optimizer.</strong> '
        'These are known lower bounds. The combined weather/frontier selection did not finish. '
        'The newest durable checkpoints must be resolved again when the owner launches.</p>'
        '<p>The earlier weather-inclusive CatBoost winner remains 690/891 (77.44%) in exposed 2026 replay. '
        'The matched LightGBM weather spread comparison remains 453/854 versus 421/854. '
        'No saved displayed model uses the restored availability reports. The 70% spread/totals target and native Kalshi '
        'historical edge remain unestablished.</p>'
        '<p>The new spread/totals interaction branch uses 2024–2025 training and 2026 exposed development selection. '
        'Those results must not be described as pristine holdout performance. Saved native positions remain YES or NO '
        'under exact contract terms; sportsbook refunds retain their separate grading.</p>'
        '<p>All saved forecasts and the original six phone cards retain their earlier snapshot and source clocks. '
        'Prices remain stale and nonexecutable. This status update adds no game forecasts. '
        'The V128 failure and V129 preparation do not promote an incomplete scientific return.</p>'
        '<p>Owner execution, GitHub publication and hosted deployment are separate. '
        '<a href="owner-status-v129.json" download>Sanitized execution evidence</a> · '
        '<a href="graphics/fbs_v129_execution_status.png" download>Operational phone card</a></p>'
        '</details></section>')


def graphics(status):
    validate(status)
    return ('<section class="operational-graphics" aria-label="Current operational card">'
        '<h3>Current execution update · V129</h3><p class="callout">Dated operational evidence. '
        'The six saved game/research cards retain their original forecasts and source dates.</p><div class="graphic-grid">'
        + ''.join('<article class="operational-card graphic-card"><a href="'+escape(row['file'])+'" download>'
            '<img loading="lazy" width="1290" height="2796" src="'+escape(row['file'])+'" alt="'+escape(row['alt'])+'"></a>'
            '<h3>'+escape(row['title'])+'</h3><a download href="'+escape(row['file'])+'">Download operational PNG</a></article>'
            for row in status['graphics']) + '</div></section>')
