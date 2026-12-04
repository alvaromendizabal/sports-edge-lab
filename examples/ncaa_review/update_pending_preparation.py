"""Report verified engineering progress while the owner launch remains unqualified.

This is deliberately separate from the PASS-only readiness updater. It cannot
produce a ready command, launch science, fetch sources, commit or publish. Local
receipt paths are inputs only; public outputs contain aggregate facts and pins.
"""
from __future__ import annotations

import argparse
import base64
import copy
from datetime import datetime
import gzip
import hashlib
from html import escape
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

from update_spread_totals_status import apply_status

ROOT = Path(__file__).resolve().parents[2]
STATE = 'NATIVE_AND_PACKAGING_VERIFIED_LAUNCH_UNQUALIFIED'
DATA_TAG = re.compile(r'(<script id="board-data"[^>]*>)(.*?)(</script>)', re.S)
PUBLIC_FILES = (
    'spread_totals.html', 'spread_totals_latest.json', 'spread_totals_verification.json',
    'spread_totals_phone.svg', 'spread_totals_phone.png', 'spread_totals_desktop.svg', 'spread_totals_desktop.png',
    'share-cards.html', 'share_cards_latest.json', 'share_cards_presentation.js', 'share_cards_sample.svg', 'share_cards_sample.png',
    'share_cards_verification.json', 'publication.json',
)


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=True, separators=(',', ':')).encode()


def pin(body):
    return {'bytes': len(body), 'sha256': hashlib.sha256(body).hexdigest()}


def save(path, value, compact=False):
    options = {'ensure_ascii': False, 'sort_keys': True}
    options.update({'separators': (',', ':')} if compact else {'indent': 2})
    Path(path).write_text(json.dumps(value, **options) + '\n')


def read_proof(record):
    expected = {name: record[name] for name in ('sha256', 'bytes')}
    raw = Path(record['local_path']).read_bytes()
    if pin(raw) != expected:
        raise ValueError('An engineering proof does not match the reviewed pin')
    return json.loads(raw), expected


def validate_observed_prepare(evidence):
    if evidence.get('status') != STATE or evidence.get('owner_command_available') is not False:
        raise ValueError('Pending-status reporting cannot assert owner readiness')
    if evidence.get('main_owner_runs_launched') != 0 or evidence.get('new_scientific_fits') != 0:
        raise ValueError('A scientific execution requires its own owner-return review')
    observed = evidence['observed_prepare_check']
    if observed.get('status') != 'STAGE_FAILED_OR_DEFERRED_NO_AUTOMATIC_RETRY' or observed.get('exit_code') != 1:
        raise ValueError('This update requires the actually observed incomplete preparation check')
    if observed.get('authenticated_completion_receipt_available') is not False or observed.get('cause') is not None:
        raise ValueError('Do not upgrade an observed interruption to authenticated evidence or invent its cause')
    if observed.get('owner_launched') is not False or not isinstance(observed.get('wall_seconds'), (int, float)):
        raise ValueError('Observed preparation scope is incomplete')
    when = datetime.fromisoformat(evidence['reviewed_at'].replace('Z', '+00:00'))
    if when.tzinfo is None:
        raise ValueError('Public review timestamp needs its timezone')
    return copy.deepcopy(observed)


def validate_evidence(evidence):
    observed = validate_observed_prepare(evidence)
    native, native_pin = read_proof(evidence['native_receipt'])
    gate, gate_pin = read_proof(evidence['packaging_gate_receipt'])
    delivery, delivery_pin = read_proof(evidence['delivery_receipt'])
    source = evidence['source']
    if native['status'] != 'PASS' or native['test_counts'] != {'PASS': 773} or native['source_sha256'] != source['sha256']:
        raise ValueError('Native PASS and exact 773-case source binding are required')
    if native['source_unchanged'] is not True or native['new_owner_executions'] != 0 or native['owner_scientific_fit_credit'] != 0:
        raise ValueError('Native qualification exceeded the preparation-only scope')
    if gate['status'] != 'PASS' or {key: gate['source_pin'][key] for key in ('sha256', 'bytes')} != source:
        raise ValueError('Packaging gate does not bind the same source')
    if {key: gate['actual_final_delivery_pin'][key] for key in ('sha256', 'bytes')} != delivery_pin:
        raise ValueError('Packaging gate does not bind the supplied actual delivery')
    if gate['full_reconstruction_verification']['status'] != 'VERIFIED_COMPLETE_LOGICAL_ARCHIVE':
        raise ValueError('Reconstruction has not passed')
    if gate['new_owner_executions'] != 0 or gate['scientific_fit_credit'] != 0 or gate['owner_return_or_preparation_pointers_changed'] is not False:
        raise ValueError('Packaging must remain an engineering diagnostic')
    if delivery['release'] != 'B063R58' or delivery['science_complete'] is not False or delivery['latest_owner_return_pointer_changed'] is not False:
        raise ValueError('A preparation delivery cannot replace the scientific owner return')
    return {
        'native': native_pin, 'packaging_gate': gate_pin, 'delivery': delivery_pin,
        'native_completed_at': native['finished_at'], 'delivery_recorded_at': delivery['recorded_at'],
        'observed_prepare_check': observed,
    }


def replace_required(text, old, new):
    if old not in text:
        raise ValueError('Expected current wording changed; inspect the newer public source')
    return text.replace(old, new)


def replace_notice(text, start, end, old, new):
    prefix, tail = text.split(start, 1)
    current, suffix = tail.split(end, 1)
    return prefix + start + replace_required(current, old, new) + end + suffix


def update(root, evidence, verified, expected_publication_sha256):
    folder = root / 'docs/ncaa'
    if pin((folder / 'publication.json').read_bytes())['sha256'] != expected_publication_sha256:
        raise ValueError('Publication base changed; inspect before applying a new status')
    main_html = (folder / 'spread_totals.html').read_text()
    match = DATA_TAG.search(main_html)
    before = json.loads(gzip.decompress(base64.b64decode(match.group(2), validate=True)))
    share_cards_before = json.loads((folder / 'share_cards_latest.json').read_text())
    if before['engineering_preparation']['source_sha256'] != evidence['source']['sha256'] or share_cards_before['release_source_sha256'] != evidence['source']['sha256']:
        raise ValueError('Public boards do not describe the qualified source')
    summary = ('R58 passed 773 native engineering checks and the actual return-packaging check. '
               'Its exact command-preparation check stopped before research and did not establish launch readiness. '
               'The owner command remains unavailable; current model forecasts remain unavailable.')
    old_summary = before['engineering_preparation']['public_summary']
    prep = copy.deepcopy(before['engineering_preparation'])
    prep.update({
        'status': STATE, 'native_qualification_status': 'PASS', 'engineering_cases_verified': 773,
        'native_qualification_completed_at': verified['native_completed_at'],
        'native_qualification_receipt': verified['native'], 'actual_packaging_gate_receipt': verified['packaging_gate'],
        'verified_delivery_receipt': verified['delivery'], 'verified_delivery_recorded_at': verified['delivery_recorded_at'],
        'actual_recovery_gate_status': 'PASS_NATIVE_ENGINEERING_ONLY',
        'actual_final_delivery_gate_status': 'PASS_ENGINEERING_DIAGNOSTIC_ONLY',
        'actual_prepare_only_status': 'OBSERVED_FAILED_OR_DEFERRED', 'actual_prepare_only_receipt': None,
        'observed_prepare_check': verified['observed_prepare_check'],
        'owner_command_available': False, 'main_owner_run_launched_by_this_preparation': False,
        'new_scientific_fits_by_this_preparation': 0,
        'graphic_title': 'Launch check incomplete', 'graphic_note': '773 checks + packaging verified',
        'public_summary': summary,
        'public_detail': ('The preparation check was observed failed or deferred with exit 1, before the owner campaign. '
            'Follow-up authenticated receipt retrieval is currently blocked. That access issue does not establish why the check stopped; the cause remains unverified. '
            'R58 includes binary grading, separate winner accuracy, causal opponent-quality and availability challengers. Engineering checks do not establish predictive gains.'),
    })
    review = copy.deepcopy(before['current_review'])
    review.update({'reviewed_at_utc': evidence['reviewed_at'], 'prepared_executable_state': STATE,
                   'current_AWS_state': 'R57_FAILED_BEFORE_SCIENCE; R56_VERIFIED_RETURN_PRESERVED; R58_NATIVE_AND_PACKAGING_PASS_COMMAND_UNQUALIFIED'})
    publication_context = copy.deepcopy(before['current_publication'])
    publication_context.update({'artifact_prepared_at': evidence['reviewed_at'],
        'canonical_current_routes': ['/', '/index.html', '/share-cards.html', '/spread_totals.html'],
        'primary_game_board_route': '/share-cards.html', 'retained_research_board_route': '/spread_totals.html'})
    data = apply_status(before, {'release': 'V13 NCAA Spread & Totals · R58 engineering verified / launch check incomplete',
        'review_updated_at': evidence['reviewed_at'], 'engineering_preparation': prep,
        'current_review': review, 'current_publication': publication_context})
    share_cards = copy.deepcopy(share_cards_before)
    share_cards['source_projection']['release_label'] = 'R58 · launch check incomplete'
    share_cards['source_projection']['release_note'] = (summary + ' The latest partial source capture still contains four of 74 date/league responses, 70 gaps, and zero qualified current forecasts. Each game retains its actual source clock.')
    share_cards['presentation_review_prepared_at'] = evidence['reviewed_at']
    for key in share_cards_before:
        if key != 'source_projection' and canonical(share_cards[key]) != canonical(share_cards_before[key]):
            raise ValueError('Preparation status changed saved game/science data: ' + key)
    for key in share_cards_before['source_projection']:
        if key not in ('release_label', 'release_note') and canonical(share_cards['source_projection'][key]) != canonical(share_cards_before['source_projection'][key]):
            raise ValueError('Preparation status changed source evidence: ' + key)
    with tempfile.TemporaryDirectory(prefix='ncaa-public-pending-', dir=root) as temporary:
        stage = Path(temporary)
        for name in PUBLIC_FILES:
            shutil.copy2(folder / name, stage / name)
        save(stage / 'share_cards_latest.json', share_cards, compact=True)
        html = (stage / 'share-cards.html').read_text()
        tail = html.split('const D=', 1)[1]
        _, used = json.JSONDecoder().raw_decode(tail)
        html = html.replace('const D=' + tail[:used], 'const D=' + json.dumps(share_cards, ensure_ascii=False, separators=(',', ':')), 1)
        for key in ('release_label', 'release_note'):
            html = replace_required(html, escape(share_cards_before['source_projection'][key]), escape(share_cards['source_projection'][key]))
        (stage / 'share-cards.html').write_text(html)
        data['fresh_public_game_cards']['summary_pin'] = pin((stage / 'share_cards_latest.json').read_bytes())
        raw = canonical(data)
        main_html = DATA_TAG.sub(lambda m: m.group(1) + base64.b64encode(gzip.compress(raw, mtime=0)).decode() + m.group(3), main_html, count=1)
        main_html = replace_required(main_html, escape(old_summary), escape(summary))
        (stage / 'spread_totals.html').write_text(main_html)
        main_summary = {key: value for key, value in data.items() if key != 'games'}
        main_summary['public_projection_sha256'] = hashlib.sha256(raw).hexdigest()
        save(stage / 'spread_totals_latest.json', main_summary)
        review_proof = json.loads((stage / 'spread_totals_verification.json').read_text())
        review_proof.update({'prepared_at': evidence['reviewed_at'], 'fresh_game_cards': data['fresh_public_game_cards'],
            'engineering': {'source_sha256': evidence['source']['sha256'], 'cases_verified': 773,
                'native_receipt': verified['native'], 'actual_packaging_gate_receipt': verified['packaging_gate'],
                'owner_command_available': False, 'exact_command_prepare': 'OBSERVED_FAILED_OR_DEFERRED_NO_AUTHENTICATED_COMPLETION_RECEIPT'}})
        save(stage / 'spread_totals_verification.json', review_proof)
        description = ('709 source-union matchups: 361 men and 348 women. Zero qualified current forecasts. '
            'Latest partial capture November 30 at 4:32 p.m. Pacific: four of 74 responses, with 70 gaps. '
            'Individual source clocks remain preserved. R57 failed before fitting; R56 verified work is retained. ' + summary)
        for name in ('spread_totals_phone.svg', 'spread_totals_desktop.svg'):
            svg = (stage / name).read_text()
            svg = re.sub(r'(<desc id="description">).*?(</desc>)', lambda m: m.group(1) + escape(description) + m.group(2), svg, count=1, flags=re.S)
            for old, new in (
                ('>706<', '>709<'), ('361 men · 345 women', '361 men · 348 women'), ('>345<', '>348<'),
                ('Native check pending', 'Launch check incomplete'),
                ('Last observed Nov 24 · 8:21 p.m. PT', 'Latest capture Nov 30 · 4:32 p.m. PT'),
                ('Nov 24, 2026 · 8:21 p.m. Pacific', 'Nov 30, 2026 · 4:32 p.m. Pacific'),
                ('Current game status and lineups are unverified.', '4/74 captures · 70 gaps · older clocks retained.'),
                ('Current status, lineups and full-week coverage', 'Partial capture: 4 of 74 source responses.'),
                ('are unverified. All 3,910 archived rows remain.', '70 gaps · 3,913 known games retained.'),
                ('The owner launches the main research run.</text>', '773 checks + packaging verified.</text>'),
                ('Winner, spread, total · binary side scoring.', 'Owner command remains unavailable.'),
                ('Owner launches main research.', '773 checks + packaging verified'),
            ):
                svg = svg.replace(old, new)
            (stage / name).write_text(svg)
        node_code = "const fs=require('fs'),path=require('path');const d=process.argv[1],P=require(path.resolve(d,'share_cards_presentation.js'));const D=JSON.parse(fs.readFileSync(path.join(d,'share_cards_latest.json')));const s=D.source_projection.sample_card;const c=D.games.find(x=>x.event_id===s.event_id&&x.league===s.league);if(!c)throw Error('Saved sample absent');fs.writeFileSync(path.join(d,'share_cards_sample.svg'),P.cardSvg(c,D));"
        subprocess.run(['node', '-e', node_code, str(stage)], check=True, capture_output=True, text=True)
        for stem in ('spread_totals_phone', 'spread_totals_desktop', 'share_cards_sample'):
            subprocess.run(['inkscape', str(stage / (stem + '.svg')), '--export-type=png', '--export-filename=' + str(stage / (stem + '.png'))], check=True, capture_output=True, text=True)
        proof = json.loads((stage / 'share_cards_verification.json').read_text())
        proof['source_projection'] = copy.deepcopy(share_cards['source_projection'])
        proof['pending_preparation_update'] = {
            'status': STATE, 'reviewed_at': evidence['reviewed_at'], 'owner_command_available': False,
            'native_receipt': verified['native'], 'packaging_gate_receipt': verified['packaging_gate'],
            'observed_prepare_check': verified['observed_prepare_check'],
            'previous_public_data_pin': pin((folder / 'share_cards_latest.json').read_bytes()),
            'current_public_data_pin': pin((stage / 'share_cards_latest.json').read_bytes()),
            'all_game_rows_source_clocks_coverage_rankings_unchanged': True,
            'new_owner_runs': 0, 'new_scientific_fits': 0,
        }
        adapter = proof['presentation_adapter']
        adapter.update({'saved_data_pin': pin((stage / 'share_cards_latest.json').read_bytes()),
            'module_pin': pin((stage / 'share_cards_presentation.js').read_bytes()),
            'saved_data_bytes_unchanged_scope': 'PRESENTATION_ADAPTER_ONLY; PREPARATION_METADATA_UPDATE_RECORDED_SEPARATELY',
            'readable_pacific_clocks_and_root_aliases_checked': True})
        adapter['static_phone_image_visual_review']['status'] = 'RENDERED_UPDATED_LABEL_REVIEW_PENDING'
        proof['browser_visual_review_performed'] = False
        for name in ('share-cards.html', 'share_cards_latest.json', 'share_cards_presentation.js', 'share_cards_sample.svg', 'share_cards_sample.png'):
            proof['files'][name] = pin((stage / name).read_bytes())
        save(stage / 'share_cards_verification.json', proof)
        publication = json.loads((stage / 'publication.json').read_text())
        publication.update({'current_publication': publication_context, 'fresh_game_cards': data['fresh_public_game_cards'],
            'engineering_preparation_status': STATE, 'owner_command_available': False,
            'primary_route_alias': {'index.html': 'share-cards.html', 'research_board_retained': 'spread_totals.html'}})
        publication['public_card_presentation'].update({'static_phone_card_reviewed': False,
            'browser_visual_review_performed': False, 'preparation_metadata_changed_without_science': True})
        for name in PUBLIC_FILES:
            if name != 'publication.json':
                publication['current_assets'][name] = pin((stage / name).read_bytes())
        publication['current_assets']['index.html'] = pin((stage / 'share-cards.html').read_bytes())
        save(stage / 'publication.json', publication)
        changes = {str(Path('docs/ncaa') / name): (stage / name).read_bytes() for name in PUBLIC_FILES}
        changes['README.md'] = replace_notice((root / 'README.md').read_text(), '<!-- NCAA_R58_CURRENT_STATUS_START -->', '<!-- NCAA_R58_CURRENT_STATUS_END -->', old_summary, summary).encode()
        old_track = '**R58 source is sealed; native qualification and the exact prepare-only launch check remain pending.** The owner launches the main research run after readiness is verified.'
        new_track = ('**R58 passed 773 native engineering checks and the actual return-packaging check.** '
            'The exact command-preparation check was observed failed or deferred before research; its cause remains unverified. '
            '**The owner command remains unavailable.** No new owner campaign or current forecasts were produced.')
        for league in ('ncaam', 'ncaaw'):
            name = f'tracks/{league}/README.md'
            changes[name] = replace_notice((root / name).read_text(), '<!-- NCAA_SPREAD_TOTALS_CURRENT_START -->', '<!-- NCAA_SPREAD_TOTALS_CURRENT_END -->', old_track, new_track).encode()
        for name, body in changes.items():
            if name.startswith('docs/ncaa/') and not name.endswith('.png'):
                for forbidden in ('s3://', '/home/sagemaker-user', 'BEGIN PRIVATE KEY', 'Authorization: Bearer'):
                    if forbidden in body.decode():
                        raise ValueError('Private-source marker reached public output')
        for name, body in changes.items():
            (root / name).write_bytes(body)
        result = {'schema': 'sel.ncaa.local_pending_public_update.v1', 'status': 'APPLIED_LOCALLY_NOT_PUBLISHED',
            'preparation_state': STATE, 'owner_command_available': False, 'owner_runs_launched': 0,
            'science_and_source_clocks_unchanged': True, 'readiness_PASS_updater_invoked': False,
            'changed_files': {name: pin(body) for name, body in changes.items()}}
        save(root / 'public_pending_update_receipt.json', result)
        return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--evidence', type=Path, required=True)
    parser.add_argument('--expected-publication-sha256', required=True)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    evidence = json.loads(args.evidence.read_text())
    verified = validate_evidence(evidence)
    result = update(args.root, evidence, verified, args.expected_publication_sha256) if args.apply else {
        'status': 'PENDING_EVIDENCE_VERIFIED_NO_FILES_CHANGED', 'owner_command_available': False, 'proofs': verified}
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
