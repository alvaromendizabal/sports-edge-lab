"""Review a pinned NCAA source-only capture and verified launch preparation.

Reads existing receipts and public observations only. It never retrieves data,
fits a model, changes the scientific owner return, or publishes. Raw response
objects and private runtime paths are excluded from the public projection.
"""
from __future__ import annotations

import argparse
import base64
import copy
from datetime import datetime, timezone
import gzip
import hashlib
from html import escape
import json
from pathlib import Path
import re
import subprocess

from refresh_observed_source import refresh_observed_source
from update_spread_totals_status import apply_status, canonical, read_projection


ROOT = Path(__file__).resolve().parents[2]
STATE = 'PREPARE_QUALIFIED_DELIVERY_PUBLICATION_PENDING'
SOURCE_SCHEMA = 'sel.ncaa.r58.calendar_diagnostic.v1'
DATA_TAG = re.compile(r'(<script id="board-data"[^>]*>)(.*?)(</script>)', re.S)
PRIVATE_MARKERS = ('s3://', '/home/sagemaker-user', '/workspace/', 'BEGIN PRIVATE KEY',
                   'Authorization: Bearer', 'http.extraheader')


def pin(raw):
    return {'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()}


def save_json(path, value, compact=False):
    text = json.dumps(value, ensure_ascii=False, sort_keys=True,
                      **({'separators': (',', ':')} if compact else {'indent': 2})) + '\n'
    for marker in PRIVATE_MARKERS:
        if marker.lower() in text.lower():
            raise ValueError('Private marker in public output')
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def clock(value):
    result = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if result.tzinfo is None:
        raise ValueError('A timezone-qualified evidence clock is required')
    return result


def validate_prepare(inner, outer, owner, source):
    if inner.get('status') != 'VERIFIED_PREPARATION_ONLY_NO_OWNER_STARTED' or inner.get('exit_code') != 0:
        raise ValueError('The exact launch preparation has not passed')
    if outer.get('status') != 'STAGE_COMPLETED_RESOURCES_RELEASED' or outer.get('child_exit_code') != 0:
        raise ValueError('Preparation resource envelope did not complete')
    if owner.get('status') != 'PREPARED_NO_OWNER_STARTED' or owner.get('preparation_only') is not True:
        raise ValueError('A preparation-only owner receipt is required')
    if inner.get('source_pin') != source or outer.get('source_pin') != source:
        raise ValueError('Preparation receipts do not bind this exact source')
    if {key: owner.get('source_' + key) for key in ('sha256', 'bytes')} != source:
        raise ValueError('Owner preparation source identity differs')
    for record, keys in ((inner, ('new_owner_executions', 'scientific_fits', 'process_signals', 'owner_return_pointer_writes')),
                         (outer, ('new_owner_executions', 'scientific_fit_credit', 'body_retries', 'foreign_processes_signalled')),
                         (owner, ('owner_executions', 'scientific_fits', 'automatic_restarts', 'signals_sent'))):
        if any(record.get(key) != 0 for key in keys):
            raise ValueError('Preparation evidence cannot receive owner-science credit')
    if outer.get('body_invocations') != 1 or outer.get('unchanged_canonical_guard_adapter_and_launcher') is not True:
        raise ValueError('Preparation invocation is not the reviewed exact command')
    if inner.get('production_worker_occupancy_certified') is not False:
        raise ValueError('Engineering preparation does not certify scientific occupancy')
    clock(inner['verified_at']); clock(outer['finished_at']); clock(owner['created_at'])


def read_inputs(evidence_root, expected_transfer_sha256, expected_rejected_sha256):
    transfer_raw = (evidence_root / 'EXACT_TRANSFER_MANIFEST.json').read_bytes()
    if pin(transfer_raw)['sha256'] != expected_transfer_sha256:
        raise ValueError('Exact transfer manifest changed')
    entries = {row['relative']: row for row in json.loads(transfer_raw)}
    names = {
        'observed': 'current_calendar_20261201/observed_games.json',
        'summary': 'current_calendar_20261201/summary.json',
        'inner': 'final_prepare_only_06/R58_FINAL_LAUNCH_PREPARE_ONLY.json',
        'outer': 'final_prepare_envelope_06/R58_PREPARATION_STAGE_ENVELOPE.json',
        'owner': 'actual_owner_launch/preparation_receipt.json',
    }
    values, pins = {}, {}
    for role, relative in names.items():
        raw = (evidence_root / relative).read_bytes()
        expected = {key: entries[relative][key] for key in ('sha256', 'bytes')}
        if pin(raw) != expected:
            raise ValueError('Input differs from the authenticated transfer: ' + role)
        values[role], pins[role] = json.loads(raw), expected
    rejected_raw = (evidence_root / 'current_calendar_20261201/NCAA_R58_REJECTED_EVENT_DETAILS_20261201.json').read_bytes()
    if pin(rejected_raw)['sha256'] != expected_rejected_sha256:
        raise ValueError('Rejected-event source evidence changed')
    values['rejected'], pins['rejected'] = json.loads(rejected_raw), pin(rejected_raw)
    summary = values['summary']
    if summary.get('schema') != SOURCE_SCHEMA or values['observed'].get('summary') != summary:
        raise ValueError('Capture summary and observed rows disagree')
    if not summary.get('source_only_not_model_input') or summary.get('model_cache_modified'):
        raise ValueError('Only source-only observations may use this updater')
    if any(summary.get(key) != 0 for key in ('new_target_fits', 'new_calibrations', 'paid_requests')):
        raise ValueError('Source display cannot claim science or paid retrieval')
    source = values['inner']['source_pin']
    if summary['source_sha256'] != source['sha256']:
        raise ValueError('Capture and preparation bind different source executables')
    validate_prepare(values['inner'], values['outer'], values['owner'], source)
    return values, pins


def rejected_display_rows(details, summary):
    if details.get('schema') != 'sel.ncaa.r58.rejected_event_source_evidence.v1':
        raise ValueError('Unexpected rejected-event evidence schema')
    if details.get('new_http_requests') != 0 or details.get('new_model_fits') != 0 or details.get('model_cache_modified'):
        raise ValueError('Rejected-event evidence must reuse the captured response')
    request, receipt = details['request'], details['receipt']
    known = {row['request_id']: row for row in summary['request_dispositions']}
    saved = known.get(request['request_id'], {}).get('receipt')
    if saved != receipt or receipt['http_status'] != 200:
        raise ValueError('Rejected rows are not bound to the observed source response')
    rows = []
    for event in details['events']:
        competition = event['competitions'][0]
        teams = {row['homeAway']: row for row in competition['competitors']}
        if set(teams) != {'home', 'away'}:
            raise ValueError('Rejected source matchup orientation is ambiguous')
        row = {'league': request['league'], 'event_id': str(event['id']),
               'native_event_uid': event.get('uid'), 'event_time_utc': event['date'],
               'season_end_year': 2027, 'status': 'scheduled', 'completed_reported': False,
               'home_score': None, 'away_score': None, 'display_only_reason': details['normalizer_rejection'],
               'source_row_qualification': 'UNQUALIFIED_DISPLAY_ONLY_TBD_TEAM',
               'strict_normalization_passed': False, 'strict_rejection_reason': details['normalizer_rejection'],
               'qualified_for_model_inputs': False, 'may_enter_fitting_feature_selection_or_promotion': False,
               'is_model_forecast_or_executable_quote': False, 'monitoring_only': True,
               'observed_at_utc': receipt['observed_completed_utc'],
               'observed_started_utc': receipt['observed_started_utc'],
               'source_sha256': receipt['raw_response']['sha256'], 'source_bytes': receipt['raw_response']['bytes'],
               'source_url': request['url'], 'request_id': request['request_id'], 'query_date': request['query_date'],
               'phase_qualification': 'SOURCE_REPORTED_NOT_COMPLETE_OFFICIAL_PHASE',
               'capture_disposition': 'AUTHENTIC_SOURCE_TBD_ROW_DISPLAY_ONLY',
               'missing_input': 'Opponent not yet named by source (TBD); no model input eligibility'}
        for side in ('home', 'away'):
            row[side + '_team'] = teams[side]['team']['displayName']
            row[side + '_team_id_reported'] = str(teams[side]['id'])
        if not any(row[side + '_team'] == 'TBD' and row[side + '_team_id_reported'] == '-1' for side in ('home', 'away')):
            raise ValueError('Expected an authentic unresolved source identity')
        status = competition['status']['type']
        if status.get('completed') or status.get('state') != 'pre':
            raise ValueError('Unqualified final or in-progress source needs separate review')
        clock(row['event_time_utc']); rows.append(row)
    return rows


def source_section(data, note):
    projection = data['source_projection']; coverage = projection['source_request_coverage']
    unresolved = projection['unqualified_source_display_games']
    return ('<section class="source-projection"><div class="eyebrow">CURRENT SOURCE REVIEW</div>'
        '<h2>Every captured matchup stays visible</h2><p>' + escape(note) + '</p>'
        '<p><strong>0 qualified model forecasts.</strong> The source-only capture updates game results and schedules. '
        'It does not establish the official NCAA census, availability coverage or a model winner.</p>'
        '<div class="source-grid"><div><span>RELEASE</span><strong>' + escape(projection['release_label']) + '</strong></div>'
        '<div><span>LATEST ACTUAL SOURCE OBSERVATION</span><strong id="source-last-observation">' + escape(projection['capture_completed_at']) + '</strong></div>'
        '<div><span>VISIBLE GAMES / CURRENT WEEK</span><strong>' + str(data['known_games']) + ' / ' + str(data['current_week_games']) + '</strong></div>'
        '<div><span>SERVING CONTEXT</span><strong id="serving-context">Preview / copy</strong></div></div>'
        '<p>' + str(projection['diagnostic_observed_games']) + ' strictly normalized games; ' + str(unresolved) +
        ' additional unresolved matchups and one retained older observation remain visible. '
        'This week contains 709 normalized games plus 3 unresolved matchups. All earlier observations remain preserved.</p>'
        '<details class="source-date-gaps"><summary>' + str(coverage['captured_source_dates']) + ' of 74 source date/league captures · ' +
        str(coverage['uncaptured_source_dates']) + ' not captured</summary><p>Every planned November 1–December 7 provider-date query completed. '
        'The displayed Pacific population ends December 6. Complete official NCAA and postseason coverage remain unverified.</p>'
        '<p>Three December 5 men’s source events have unresolved team identities: 401929278, 401929279 and 401929280. '
        'Their exact source names and times appear on display-only cards; they cannot enter modeling.</p></details>'
        '<p><a href="share_cards_latest.json" download>Download all card data</a> · <a href="share_cards_sample.png" download>Download example iPhone PNG</a> · '
        '<a href="share_cards_sample.svg" download>SVG version</a> · <a href="spread_totals.html">Open the full research board</a></p></section>')


def update(root, values, input_pins, expected_publication_sha256, reviewed_at):
    folder = root / 'docs/ncaa'
    publication_raw = (folder / 'publication.json').read_bytes()
    if pin(publication_raw)['sha256'] != expected_publication_sha256:
        raise ValueError('Publication base changed; inspect the newer state')
    previous_raw = (folder / 'share_cards_latest.json').read_bytes()
    previous = json.loads(previous_raw)
    proof_before_raw = (folder / 'share_cards_verification.json').read_bytes()
    previous_proof = json.loads(proof_before_raw)
    summary = values['summary']; source = values['inner']['source_pin']
    if previous['release_source_sha256'] != source['sha256'] or clock(reviewed_at) < clock(summary['prepared_at']):
        raise ValueError('Source identity or review clock is inconsistent')
    display_only = rejected_display_rows(values['rejected'], summary)
    data, union_proof = refresh_observed_source(previous, values['observed'], summary, display_only_rows=display_only)
    data['asof_utc'] = summary['prepared_at']
    data['presentation_review_prepared_at'] = reviewed_at
    data['source_projection']['prior_public_board_games'] = len(previous['games'])
    data['source_projection']['retained_public_games'] = 3910
    data['source_projection']['unqualified_source_display_games'] = len(display_only)
    data['source_projection']['release_label'] = 'R58 · launch preparation verified'
    note = ('R58 passed 773 native engineering checks, return-packaging verification and the exact guarded launch-preparation check. '
            'Final owner-delivery publication is pending; the user launches the main research campaign. '
            'The December 1 source-only capture completed all 74 planned date/league requests. '
            'There are zero new research fits and zero qualified current forecasts.')
    data['source_projection']['release_note'] = note
    data['source_projection']['provider_scope'] = 'ESPN group50 observed rows; official NCAA and postseason completeness unproved'
    captures = {row['request_id']: row for row in summary['request_dispositions']}
    coverage = {'status': 'PLANNED_SOURCE_CAPTURE_COMPLETE_OFFICIAL_CENSUS_UNVERIFIED',
                'planned_source_dates': summary['requested_date_pairs'], 'captured_source_dates': summary['observed_date_pairs'],
                'uncaptured_source_dates': summary['missing_date_pairs'], 'missing_requests': [],
                'official_NCAA_census_complete': False, 'source_date_timezone': 'America/New_York',
                'display_timezone': 'America/Los_Angeles', 'captured_requests': [
                    {'league': r['league'], 'query_date': r['query_date'], 'request_id': r['request_id'],
                     'observed_at': captures[r['request_id']]['receipt']['observed_completed_utc']} for r in summary['requests']]}
    data['source_projection']['source_request_coverage'] = coverage
    data['source_projection']['capture_completed_at'] = summary['latest_source_capture']
    data['source_projection']['diagnostic_observed_games'] = summary['unique_games']
    data['source_projection']['known_source_union_games'] = data['known_games']
    data['source_projection']['source_only_diagnostic_is_new_scientific_evidence'] = False
    candidates = [c for c in data['games'] if c['this_week_pacific'] and not c['completed'] and clock(c['event_time']) > clock(reviewed_at)]
    sample = sorted(candidates, key=lambda c: (-clock(c['source_observed_at']).timestamp(), c['event_time'], c['event_id']))[0]
    data['source_projection']['sample_card'] = {key: sample[key] for key in ('event_id', 'event_time', 'league', 'source_observed_at')}
    data['source_projection']['sample_card']['selection_rule'] = 'UPCOMING_THIS_WEEK_NEWEST_ACTUAL_SOURCE_THEN_EARLIEST_GAME'
    archive_name = 'history/share_cards_prior_projection_' + pin(previous_raw)['sha256'][:20] + '.json.gz'
    archive_proof_name = 'history/share_cards_prior_verification_' + pin(proof_before_raw)['sha256'][:20] + '.json.gz'
    (folder / archive_name).write_bytes(gzip.compress(previous_raw, mtime=0))
    (folder / archive_proof_name).write_bytes(gzip.compress(proof_before_raw, mtime=0))
    public_observed = {'schema': 'sel.ncaa.r58.public_share_cards_adapter.v1.new_public_history', 'rows': values['observed']['rows']}
    observation_name = 'history/share_cards_calendar_observations_' + input_pins['observed']['sha256'][:20] + '.json.gz'
    (folder / observation_name).write_bytes(gzip.compress(canonical(public_observed) + b'\n', mtime=0))
    gap_ledger = {'schema': 'sel.ncaa.r58.public_calendar_source_gaps.v1', 'rows': display_only,
        'purpose': 'AUTHENTIC_UNQUALIFIED_SCHEDULE_ROWS_FOR_DISPLAY_ONLY', 'normalized_public_rows_sha256': input_pins['observed']['sha256'],
        'strict_normalized_public_rows': summary['unique_games'], 'unqualified_display_rows': len(display_only),
        'qualified_for_model_inputs': False, 'new_model_forecasts': 0, 'official_NCAA_census_complete': False,
        'source_clocks_preserved': True, 'source_capture_completed_at': summary['latest_source_capture'], 'source_request_coverage': coverage}
    gap_name = 'history/share_cards_source_gap_observations_' + input_pins['rejected']['sha256'][:20] + '.json'
    save_json(folder / gap_name, gap_ledger)
    observation_updates_name = 'history/share_cards_previous_source_updates_' + input_pins['observed']['sha256'][:20] + '.json.gz'
    (folder / observation_updates_name).write_bytes(gzip.compress(canonical({
        'schema': 'sel.ncaa.r58.previous_source_updates.v1', 'rows': union_proof['previous_observations']}) + b'\n', mtime=0))
    save_json(folder / 'share_cards_latest.json', data, compact=True)
    html = (folder / 'share-cards.html').read_text()
    tail = html.split('const D=', 1)[1]; _, length = json.JSONDecoder().raw_decode(tail)
    html = html.replace('const D=' + tail[:length], 'const D=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')), 1)
    html, n = re.subn(r'<section class="source-projection">.*?</section>', lambda _: source_section(data, note), html, count=1, flags=re.S)
    if n != 1: raise ValueError('Current source presentation boundary changed')
    html = html.replace('Latest partial source capture · UTC', 'Latest source capture · UTC')
    (folder / 'share-cards.html').write_text(html)
    board_html, _, board = read_projection(folder / 'spread_totals.html')
    old_summary = board['engineering_preparation']['public_summary']
    prep = copy.deepcopy(board['engineering_preparation'])
    prep['prior_observed_prepare_checks'] = prep.get('prior_observed_prepare_checks', []) + [copy.deepcopy(prep['observed_prepare_check'])]
    prep.update({'status': STATE, 'actual_prepare_only_status': 'PASS_PREPARATION_ONLY',
        'actual_prepare_only_receipt': input_pins['inner'], 'actual_prepare_envelope_receipt': input_pins['outer'],
        'actual_owner_preparation_receipt': input_pins['owner'], 'owner_command_available': False,
        'public_summary': note, 'graphic_title': 'Launch preparation verified', 'graphic_note': 'Final delivery publication pending',
        'public_detail': 'The exact source and guarded launcher completed prepare-only verification with zero owner executions, zero scientific fits and no signals to other processes. The user launches the main campaign. Production worker occupancy and current model accuracy remain unproved.',
        'observed_prepare_check': {'attempt': 6, 'status': 'VERIFIED_PREPARATION_ONLY_NO_OWNER_STARTED',
            'exit_code': 0, 'authenticated_completion_receipt_available': True, 'owner_launched': False,
            'wall_seconds': values['inner']['full_invocation_wall_seconds'], 'completed_at': values['inner']['verified_at'],
            'source_unchanged': True, 'new_scientific_fits': 0, 'production_worker_occupancy_certified': False}})
    review = copy.deepcopy(board['current_review'])
    review.update({'reviewed_at_utc': reviewed_at, 'prepared_executable_state': STATE,
                  'current_AWS_state': 'R57_FAILED_BEFORE_SCIENCE; R56_VERIFIED_RETURN_PRESERVED; R58_PREPARE_QUALIFIED_DELIVERY_PUBLICATION_PENDING'})
    publication_context = copy.deepcopy(board['current_publication'])
    publication_context['artifact_prepared_at'] = reviewed_at
    refresh = copy.deepcopy(board['source_refresh_status'])
    refresh['public_source_only_capture'] = {'status': coverage['status'], 'latest_source_capture': summary['latest_source_capture'],
        'planned_requests': summary['requested_date_pairs'], 'observed_requests': summary['observed_date_pairs'],
        'new_http_requests': summary['new_http_dispatches'], 'model_cache_modified': False, 'new_model_fits': 0,
        'normalized_games': summary['unique_games'], 'normalized_current_week_games': summary['current_review_week_games'],
        'unqualified_display_games': len(display_only), 'retained_older_games_absent_from_capture': len(union_proof['retained_absent_games']),
        'official_full_census_verified': False, 'capture_document_pin': input_pins['observed'],
        'capture_summary_pin': input_pins['summary'], 'collector_script_sha256': summary['script_sha256']}
    board = apply_status(board, {'release': 'V13 NCAA Spread & Totals · R58 launch preparation verified',
        'review_updated_at': reviewed_at, 'engineering_preparation': prep, 'current_review': review,
        'current_publication': publication_context, 'source_refresh_status': refresh})
    fresh = copy.deepcopy(board['fresh_public_game_cards'])
    fresh.update({'known_games': data['known_games'], 'current_week_games': data['current_week_games'],
        'normalized_current_week_games': summary['current_review_week_games'], 'unqualified_current_week_games': len(display_only),
        'source_capture_completed_at': summary['latest_source_capture'], 'capture_label_pacific': 'Dec 1 · 11:15 a.m. PT',
        'source_request_coverage': {k: coverage[k] for k in ('status', 'planned_source_dates', 'captured_source_dates', 'uncaptured_source_dates')},
        'summary_pin': pin((folder / 'share_cards_latest.json').read_bytes())})
    board['fresh_public_game_cards'] = fresh
    raw = canonical(board)
    board_html = DATA_TAG.sub(lambda m: m[1] + base64.b64encode(gzip.compress(raw, mtime=0)).decode() + m[3], board_html, count=1)
    board_html = board_html.replace(escape(old_summary), escape(note))
    board_html = board_html.replace('4 of 74 date/league responses captured', '74 of 74 date/league responses captured').replace('70 remain uncaptured', '0 remain uncaptured')
    board_html = board_html.replace('3,913 known games', '3,990 known games').replace('709 games this week', '712 games this week')
    board_html = board_html.replace('709 this week', '712 this week (709 normalized + 3 unresolved)')
    board_html = board_html.replace('R58 · qualifying', 'R58 · prepare verified')
    board_html = board_html.replace('Nov 30 · 4:32 p.m. PT', 'Dec 1 · 11:15 a.m. PT')
    (folder / 'spread_totals.html').write_text(board_html)
    board_summary = {k: v for k, v in board.items() if k != 'games'}
    board_summary['public_projection_sha256'] = hashlib.sha256(raw).hexdigest()
    save_json(folder / 'spread_totals_latest.json', board_summary)
    review_proof = json.loads((folder / 'spread_totals_verification.json').read_text())
    review_proof.update({'prepared_at': reviewed_at, 'fresh_game_cards': fresh})
    review_proof['engineering'].update({'owner_command_available': False, 'exact_command_prepare': 'PASS_PREPARATION_ONLY',
        'actual_prepare_only_receipt': input_pins['inner'], 'actual_prepare_envelope_receipt': input_pins['outer']})
    save_json(folder / 'spread_totals_verification.json', review_proof)
    proof = copy.deepcopy(previous_proof)
    proof.update({'known_games': data['known_games'], 'current_week_games': data['current_week_games'],
        'source_projection': data['source_projection'], 'decisions': union_proof['decisions'],
        'verified_source_refresh': {**{k: v for k, v in union_proof.items() if k not in ('decisions', 'previous_observations')}, 'input_pins': input_pins,
            'collector_script_sha256': summary['script_sha256'], 'new_owner_runs': 0, 'new_scientific_fits': 0},
        'prior_projection': {'file': archive_name, 'pin': pin((folder / archive_name).read_bytes()), 'uncompressed_pin': pin(previous_raw)},
        'prior_verification': {'file': archive_proof_name, 'pin': pin((folder / archive_proof_name).read_bytes()), 'uncompressed_pin': pin(proof_before_raw)},
        'previous_source_updates': {'file': observation_updates_name, 'pin': pin((folder / observation_updates_name).read_bytes()), 'rows': len(union_proof['previous_observations'])}})
    proof['inputs']['calendar_public_json'] = input_pins['observed']
    proof['inputs']['unqualified_source_gap_ledger'] = pin((folder / gap_name).read_bytes())
    proof['files'] = {name: value for name, value in proof['files'].items()
                      if not name.startswith(('history/share_cards_calendar_observations_', 'history/share_cards_source_gap_observations_'))}
    for name in (observation_name, gap_name): proof['files'][name] = pin((folder / name).read_bytes())
    proof['verified_preparation_update'] = {'status': STATE, 'reviewed_at': reviewed_at,
        'owner_command_available': False, 'inner_receipt': input_pins['inner'], 'outer_receipt': input_pins['outer'],
        'owner_preparation_receipt': input_pins['owner'], 'new_owner_runs': 0, 'new_scientific_fits': 0}
    node_code = "const fs=require('fs'),P=require('./docs/ncaa/share_cards_presentation.js');const D=JSON.parse(fs.readFileSync('docs/ncaa/share_cards_latest.json'));const s=D.source_projection.sample_card;const c=D.games.find(x=>x.event_id===s.event_id&&x.league===s.league);fs.writeFileSync('docs/ncaa/share_cards_sample.svg',P.cardSvg(c,D));"
    subprocess.run(['node', '-e', node_code], cwd=root, check=True, capture_output=True, text=True)
    replacements = {'>709<': '>712<', '>361<': '>364<', '361 men · 348 women · completeness unverified': '364 men · 348 women · 3 unresolved TBD',
        'Launch check incomplete': 'Launch preparation verified', '773 checks + packaging verified.': 'Final delivery publication pending.',
        '773 checks + packaging verified': 'Delivery publication pending', 'Owner command remains unavailable.': 'The user launches the main research run.',
        'Latest capture Nov 30 · 4:32 p.m. PT': 'Latest capture Dec 1 · 11:15 a.m. PT',
        '4/74 captures · 70 gaps · older clocks retained.': '74/74 captures · 709 normalized week games.',
        'Nov 30, 2026 · 4:32 p.m. Pacific': 'Dec 1, 2026 · 11:15 a.m. Pacific',
        'Partial capture: 4 of 74 source responses.': '74 of 74 source responses captured.',
        '70 gaps · 3,913 known games retained.': '3,990 visible games · 3 unresolved TBD.', 'November 30 review': 'December 1 review'}
    for stem in ('spread_totals_phone', 'spread_totals_desktop'):
        svg = (folder / (stem + '.svg')).read_text()
        svg = re.sub(r'(<desc id="description">).*?(</desc>)', lambda m: m[1] + escape(note + ' 712 visible week matchups: 709 normalized and 3 unresolved. Official completeness remains unverified.') + m[2], svg, count=1, flags=re.S)
        for old, new in replacements.items(): svg = svg.replace(old, new)
        if stem == 'spread_totals_desktop':
            svg = svg.replace('font-size="26" font-weight="600">Launch preparation verified',
                              'font-size="23" font-weight="600">Launch preparation verified')
        (folder / (stem + '.svg')).write_text(svg)
    for stem in ('share_cards_sample', 'spread_totals_phone', 'spread_totals_desktop'):
        subprocess.run(['inkscape', str(folder / (stem + '.svg')), '--export-type=png',
                        '--export-filename=' + str(folder / (stem + '.png'))], check=True, capture_output=True, text=True)
    adapter = proof['presentation_adapter']
    adapter['saved_data_pin'] = pin((folder / 'share_cards_latest.json').read_bytes())
    adapter['saved_data_bytes_unchanged_scope'] = 'PRESENTATION_ONLY; VERIFIED_SOURCE_REFRESH_RECORDED_SEPARATELY'
    adapter['known_games_retained'] = data['known_games']; adapter['current_week_games_retained'] = data['current_week_games']
    count_code = "const fs=require('fs'),P=require('./docs/ncaa/share_cards_presentation.js');const D=JSON.parse(fs.readFileSync('docs/ncaa/share_cards_latest.json'));const C={};for(const c of D.games){const s=P.gameState(c,D).code;C[s]=(C[s]||0)+1;}process.stdout.write(JSON.stringify(C));"
    counts = json.loads(subprocess.run(['node', '-e', count_code], cwd=root, check=True, capture_output=True, text=True).stdout)
    adapter['source_status_display']['display_counts'] = counts
    adapter['source_status_display']['review_clock'] = reviewed_at
    adapter['scope'] = 'PUBLIC_PRESENTATION_AFTER_SEPARATELY_VERIFIED_SOURCE_REFRESH_SCIENCE_UNCHANGED'
    adapter['static_phone_image_visual_review'].update({'status': 'RENDERED_UPDATED_SOURCE_REVIEW_PENDING',
        'sample_image_pin': pin((folder / 'share_cards_sample.png').read_bytes()), 'public_sample_event_id': sample['event_id']})
    for name in ('share-cards.html', 'share_cards_latest.json', 'share_cards_presentation.js', 'share_cards_sample.svg', 'share_cards_sample.png'):
        proof['files'][name] = pin((folder / name).read_bytes())
    save_json(folder / 'share_cards_verification.json', proof)
    publication = json.loads(publication_raw)
    publication.update({'artifact_prepared_at': reviewed_at, 'current_publication': publication_context,
        'fresh_game_cards': fresh, 'engineering_preparation_status': STATE, 'owner_command_available': False})
    for name in publication['current_assets']:
        target = folder / ('share-cards.html' if name == 'index.html' else name)
        publication['current_assets'][name] = pin(target.read_bytes())
    publication['public_card_presentation']['known_source_rows_and_clocks_unchanged'] = False
    publication['public_card_presentation']['verified_source_refresh_preserves_prior_history'] = True
    save_json(folder / 'publication.json', publication)
    return {'status': STATE, 'reviewed_at': reviewed_at, 'source_pin': source, 'input_pins': input_pins,
            'display_games': data['known_games'], 'completed_games': data['completed_games'], 'current_week_games': data['current_week_games'],
            'normalized_games': summary['unique_games'], 'normalized_current_week_games': summary['current_review_week_games'],
            'unqualified_display_games': len(display_only), 'new_model_fits': 0, 'new_forecasts': 0, 'published': False,
            'publication_pin': pin((folder / 'publication.json').read_bytes()), 'public_data_pin': pin((folder / 'share_cards_latest.json').read_bytes())}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--evidence-root', type=Path, required=True)
    p.add_argument('--expected-transfer-sha256', required=True)
    p.add_argument('--expected-rejected-sha256', required=True)
    p.add_argument('--expected-publication-sha256', required=True)
    p.add_argument('--reviewed-at', default=datetime.now(timezone.utc).isoformat())
    args = p.parse_args()
    values, pins = read_inputs(args.evidence_root, args.expected_transfer_sha256, args.expected_rejected_sha256)
    result = update(ROOT, values, pins, args.expected_publication_sha256, args.reviewed_at)
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
