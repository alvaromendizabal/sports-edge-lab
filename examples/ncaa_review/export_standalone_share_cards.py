"""Compile the exact saved NCAA review into a self-contained downloaded HTML.

This performs presentation assembly only. It preserves every saved game,
forecast, quote, source clock and model identity. It neither publishes nor
retrieves source data. All card export controls operate on the embedded data.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[2]
SCRIPT = '<script src="share_cards_presentation.js"></script>'
LINKS = re.compile(r'<p><a href="share_cards_latest.json" download>.*?</p>', re.S)
CONTEXT = re.compile(r'<script>\(\(\)=>\{const u=new URL\(.*?</script>', re.S)
EXTRAS = r'''<script>
document.getElementById('serving-context').textContent='Downloaded review · deployment not asserted';
document.getElementById('download-review-data').addEventListener('click',()=>{
  const blob=new Blob([JSON.stringify(D)],{type:'application/json;charset=utf-8'});
  const url=URL.createObjectURL(blob),a=document.createElement('a');
  a.href=url;a.download='NCAA_Spread_Totals_saved_review.json';
  document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);
});
</script>'''


def pin(raw):
    return {'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()}


def compile_review(folder):
    original = (folder / 'share-cards.html').read_text()
    raw_data = (folder / 'share_cards_latest.json').read_bytes()
    adapter = (folder / 'share_cards_presentation.js').read_text()
    if original.count(SCRIPT) != 1 or '</script' in adapter.lower():
        raise ValueError('Unrecognized or unsafe saved script boundary')
    tail = original.split('const D=', 1)[1]
    payload, consumed = json.JSONDecoder().raw_decode(tail)
    if payload != json.loads(raw_data):
        raise ValueError('Saved HTML and public data are not identical')
    encoded = tail[:consumed]
    output = original.replace(SCRIPT, '<script>\n' + adapter + '\n</script>')
    output, link_count = LINKS.subn('<p><button type="button" id="download-review-data">Download all saved card data</button> '
        'Each game also has iPhone PNG and SVG export controls. All filters and card exports work from this downloaded file.</p>', output)
    output, context_count = CONTEXT.subn('', output)
    if link_count != 1 or context_count != 1:
        raise ValueError('Saved download or serving-context boundary changed')
    output = output.replace('SPORTS EDGE LAB · GAME CARDS', 'SPORTS EDGE LAB · DOWNLOADED SHARE CARDS REVIEW', 1)
    output = output.replace('<h1>Spread &amp; Totals</h1>', '<h1>Spread &amp; Totals</h1>'
        '<p><strong>Downloaded review · deployment not asserted.</strong> Source capture and model availability are recorded below. '
        'This file does not refresh itself or place trades.</p>', 1)
    output = output.replace('<strong id="serving-context">Preview / copy</strong>',
                            '<strong id="serving-context">Downloaded review · deployment not asserted</strong>', 1)
    output = output.replace('</html>', EXTRAS + '</html>')
    if '<script src=' in output or re.search(r'<(?:link|img)[^>]+(?:href|src)=["\'](?:https?:|[^d#])', output):
        raise ValueError('An external presentation dependency remains')
    embedded, end = json.JSONDecoder().raw_decode(output.split('const D=', 1)[1])
    if output.split('const D=', 1)[1][:end] != encoded or embedded != payload:
        raise ValueError('The downloaded review changed saved data bytes')
    if re.search(r'href=["\'](?:share_cards_|spread_totals)', output):
        raise ValueError('A relative dependency remains in the downloaded review')
    for marker in ('s3://', '/home/sagemaker-user', '/workspace/', 'BEGIN PRIVATE KEY', 'Authorization: Bearer'):
        if marker.lower() in output.lower():
            raise ValueError('Private runtime text cannot enter a downloaded review')
    proof = {'schema': 'sel.ncaa.downloaded_review.v1', 'status': 'COMPILED_DOWNLOADED_REVIEW_NOT_A_DEPLOYMENT',
        'known_games': len(payload['games']), 'current_week_games': sum(c['this_week_pacific'] for c in payload['games']),
        'completed_games': sum(c['completed'] for c in payload['games']),
        'week_by_league': {league: sum(c['this_week_pacific'] and c['league'] == league for c in payload['games'])
                           for league in ('ncaam', 'ncaaw')},
        'source_capture': payload['source_projection']['capture_completed_at'],
        'source_request_coverage': payload['source_projection']['source_request_coverage']['status'],
        'official_census_verified': payload['official_full_census_verified'],
        'source_data_pin': pin(raw_data), 'source_html_pin': pin(original.encode()),
        'inline_adapter_pin': pin(adapter.encode()), 'encoded_saved_data_unchanged': True,
        'new_source_requests': 0, 'new_fits': 0, 'new_forecasts': 0, 'external_dependencies': 0,
        'deployment_performed': False, 'html_pin': pin(output.encode())}
    return output, proof


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-folder', type=Path, default=ROOT / 'docs/ncaa')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    output, proof = compile_review(args.source_folder)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(output)
    args.output.with_suffix('.verification.json').write_text(json.dumps(proof, indent=2, sort_keys=True) + '\n')
    print(json.dumps(proof, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
