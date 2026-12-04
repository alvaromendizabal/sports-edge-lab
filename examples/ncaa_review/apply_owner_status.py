"""Display a verified failed owner run without changing saved research data.

This only applies an explicitly sanitized operational capsule. Game observations,
forecasts, contracts, ranks and their clocks retain their original bytes. Prior
preparation and research snapshots remain dated evidence, not current readiness.
"""
from __future__ import annotations

import argparse
import hashlib
from html import escape
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
BEGIN = '<!-- NCAA_CURRENT_OWNER_STATUS_BEGIN -->'
END = '<!-- NCAA_CURRENT_OWNER_STATUS_END -->'
BLOCK = re.compile(re.escape(BEGIN) + r'.*?' + re.escape(END), re.S)


def pin(raw):
    return {'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()}


def saved_data(text):
    tail = text.split('const D=', 1)[1]
    _, end = json.JSONDecoder().raw_decode(tail)
    return tail[:end]


def validate(capsule):
    if capsule.get('schema') != 'sel.ncaa.current_owner_status.v1':
        raise ValueError('Unrecognized operational status')
    if capsule.get('status') != 'FAILED_RESUMABLE_SUCCESSOR_QUALIFICATION_PENDING':
        raise ValueError('This adapter only records a failed owner execution')
    run = capsule['owner_run']
    if run['status'] != 'FAILED_PARTIAL_WORK_PRESERVED' or run['new_committed_fits'] != 0:
        raise ValueError('Unexpected owner execution evidence')
    if capsule['owner_command_available'] or capsule['successor_qualified']:
        raise ValueError('A failed owner run cannot establish successor readiness')
    returned = run['verified_partial_return']
    if not returned['archive_sha256_verified'] or not returned['zip_crc_verified']:
        raise ValueError('The failed return needs observed archive integrity')
    if not re.fullmatch(r'[0-9a-f]{64}', returned['sha256']):
        raise ValueError('An exact return pin is required')
    encoded = json.dumps(capsule)
    for marker in ('s3://', '/home/sagemaker-user', '/workspace/', 'BEGIN PRIVATE KEY',
                   'Authorization: Bearer', 'AKIA', 'http.extraheader'):
        if marker.lower() in encoded.lower():
            raise ValueError('Private runtime content cannot enter public status')


def notice(capsule, *, retained=False):
    run = capsule['owner_run']
    historical = ('<p><strong>Retained research snapshot below.</strong> Its earlier execution and preparation '
                  'labels describe the saved review. The current owner status is the failed R58 run above. '
                  '<a href="share-cards.html">Open the current all-game cards</a>.</p>') if retained else ''
    return (BEGIN + '<section class="owner-status-current" aria-label="Current owner execution" '
        'style="margin:20px auto;padding:20px;max-width:1240px;border:2px solid #bd7552;'
        'border-radius:14px;background:#fff4e9;color:#30271f;overflow-wrap:anywhere">' + \
        '<strong style="font-size:20px">R58 main run failed · successor qualification pending</strong>' + \
        '<p>The owner launched R58 after its preparation checks passed. The run stopped before the first '
        'science stage: <strong>0 of 21 stages, 0 new committed fits and 0 qualified current forecasts.</strong> '
        'The partial return was preserved and its archive SHA-256 and ZIP CRCs were independently verified.</p>' + \
        '<p>' + escape(run['failure']['public_summary']) + '</p>' + \
        '<p>Execution ended December 1 at 12:28 p.m. Pacific. The next executable remains unqualified. '
        'Game observations remain at December 1, 11:15 a.m. Pacific: <strong>3,990 visible games; '
        '712 this week.</strong> This status correction creates no forecasts or new source observations.</p>' + \
        historical + '</section>' + END).replace('<p>', '<p style="color:inherit">')


def apply(folder, capsule, expected_publication_sha256):
    validate(capsule)
    pub_path = folder / 'publication.json'
    prior_pub_raw = pub_path.read_bytes()
    if pin(prior_pub_raw)['sha256'] != expected_publication_sha256:
        raise ValueError('Publication metadata changed; inspect the new revision')
    pub = json.loads(prior_pub_raw)
    before_data = (folder / 'share_cards_latest.json').read_bytes()
    expected_data = capsule['source_display']['saved_card_data_pin']
    if pin(before_data) != expected_data:
        raise ValueError('Status capsule does not bind the exact saved game data')
    prior_share_cards = (folder / 'share-cards.html').read_text()
    encoded = saved_data(prior_share_cards)
    prior_research = (folder / 'spread_totals.html').read_text()
    research_payload = re.search(r'<script id="board-data"[^>]*>(.*?)</script>', prior_research, re.S).group(1)
    capsule_raw = (json.dumps(capsule, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()
    (folder / 'owner_status_latest.json').write_bytes(capsule_raw)

    share_cards = BLOCK.sub('', prior_share_cards)
    share_cards = share_cards.replace('<main><header>', '<main>' + notice(capsule) + '<header>', 1)
    previous_note = ('R58 passed 773 native engineering checks, return-packaging verification and the exact '
        'guarded launch-preparation check. Final owner-delivery publication is pending; the user launches '
        'the main research campaign. The December 1 source-only capture completed all 74 planned date/league '
        'requests. There are zero new research fits and zero qualified current forecasts.')
    revised_note = ('The subsequent R58 main run failed before scientific work. Its verified partial return '
        'preserves prior work; successor qualification is pending. Earlier preparation passed 773 engineering '
        'checks, but those checks did not establish successful owner execution. The December 1 source-only '
        'capture completed all 74 planned date/league requests. There are zero new research fits and zero '
        'qualified current forecasts.')
    if previous_note not in share_cards:
        raise ValueError('The preparation note changed; inspect the current board')
    share_cards = share_cards.replace(previous_note, revised_note, 1)
    share_cards = share_cards.replace('<strong>R58 · launch preparation verified</strong>',
                        '<strong>R58 · main run failed</strong>', 1)
    share_cards = share_cards.replace('const svg=P.cardSvg(c,D);let blob;',
                        'const svg=P.cardSvg(c,currentCardDisplay());let blob;', 1)
    operational_script = ('<script>const OWNER_STATUS=' + json.dumps(capsule, ensure_ascii=True,
        sort_keys=True, separators=(',', ':')).replace('<', '\\u003c') + ';\n'
        "function currentCardDisplay(){return {...D,source_projection:{...D.source_projection,release_label:OWNER_STATUS.release_label}}}\n"
        "$('release').textContent=OWNER_STATUS.release_label;\n"
        "$('release-evidence').innerHTML+='<dt>Current owner status</dt><dd>R58 failed before stage 1; successor qualification pending.</dd><dt>Status evidence recorded · UTC</dt><dd>'+esc(OWNER_STATUS.recorded_at)+'</dd><dt>Saved data remains dated</dt><dd>Preparation labels inside the saved JSON describe its earlier assembly. The current status above supersedes launch readiness.</dd>';\n"
        '</script>')
    anchor = '<script>(()=>{const u=new URL('
    if share_cards.count(anchor) != 1:
        raise ValueError('Serving-context boundary changed')
    share_cards = share_cards.replace(anchor, operational_script + anchor, 1)
    if saved_data(share_cards) != encoded:
        raise ValueError('Operational display changed saved game data')
    (folder / 'share-cards.html').write_text(share_cards)

    research = BLOCK.sub('', prior_research)
    if research.count('<body>') != 1:
        raise ValueError('Retained research layout changed')
    research = research.replace('<body>', '<body>' + notice(capsule, retained=True), 1)
    if re.search(r'<script id="board-data"[^>]*>(.*?)</script>', research, re.S).group(1) != research_payload:
        raise ValueError('Operational notice changed frozen research bytes')
    (folder / 'spread_totals.html').write_text(research)

    proof_path = folder / 'share_cards_verification.json'
    proof = json.loads(proof_path.read_text())
    proof['files']['share-cards.html'] = pin(share_cards.encode())
    proof['files']['owner_status_latest.json'] = pin(capsule_raw)
    proof['current_owner_status'] = {'status': capsule['status'], 'capsule_pin': pin(capsule_raw),
        'saved_game_json_and_embedded_data_unchanged': True, 'source_cutoff_unchanged': True,
        'new_source_requests': 0, 'new_fits': 0, 'new_forecasts': 0, 'website_deployment_performed': False}
    proof_path.write_text(json.dumps(proof, ensure_ascii=False, sort_keys=True, indent=2) + '\n')

    pub.setdefault('prior_owner_status_snapshots', []).append({
        'artifact_prepared_at': pub['artifact_prepared_at'],
        'current_owner_return': pub['current_owner_return'],
        'latest_observed_attempt': pub['latest_observed_attempt'],
        'engineering_preparation_status': pub['engineering_preparation_status'],
        'scope': 'DATED_PREPARATION_AND_RETURN_REVIEW_BEFORE_THE_LATER_R58_MAIN_FAILURE'})
    pub['release'] = 'V13 NCAA Spread & Totals · R58 failed owner execution; successor qualification pending'
    pub['status'] = capsule['status']
    pub['operational_status_updated_at'] = capsule['recorded_at']
    pub['current_owner_status'] = {'path': 'owner_status_latest.json', **pin(capsule_raw)}
    pub['current_owner_return'] = capsule['owner_run']['verified_partial_return']
    pub['latest_observed_attempt'] = capsule['owner_run']
    pub['engineering_preparation_status'] = 'HISTORICAL_PREPARATION_PASS_SUPERSEDED_BY_FAILED_MAIN_RUN'
    pub['main_owner_research_launched'] = True
    pub['main_owner_research_launch_actor'] = 'OWNER'
    pub['main_owner_research_launched_by_status_update'] = False
    pub['owner_command_available'] = False
    pub['retained_research_snapshot'] = {'path': 'spread_totals.html',
        'embedded_data_unchanged': True, 'status_labels_inside_saved_review_are_historical': True}
    for name in ['share-cards.html', 'spread_totals.html', 'share_cards_verification.json', 'owner_status_latest.json']:
        pub['current_assets'][name] = pin((folder / name).read_bytes())
    pub['current_assets']['index.html'] = pub['current_assets']['share-cards.html']
    pub_path.write_text(json.dumps(pub, ensure_ascii=False, sort_keys=True, indent=2) + '\n')
    if (folder / 'share_cards_latest.json').read_bytes() != before_data:
        raise ValueError('Saved source/forecast JSON changed')
    return {'status': capsule['status'], 'capsule_pin': pin(capsule_raw),
        'share_cards_html_pin': pin(share_cards.encode()), 'retained_research_html_pin': pin(research.encode()),
        'saved_game_data_pin': pin(before_data), 'encoded_card_data_unchanged': True,
        'encoded_research_data_unchanged': True, 'new_source_requests': 0, 'new_fits': 0,
        'new_forecasts': 0, 'website_deployment_performed': False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--folder', type=Path, default=ROOT / 'docs/ncaa')
    parser.add_argument('--capsule', type=Path, required=True)
    parser.add_argument('--expected-publication-sha256', required=True)
    args = parser.parse_args()
    print(json.dumps(apply(args.folder, json.loads(args.capsule.read_bytes()),
                           args.expected_publication_sha256), indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
