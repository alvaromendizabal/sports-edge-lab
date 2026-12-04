"""Add the audited Share cards presentation to an already-rendered owner card export.

This local post-render bridge does not import private research, change saved
data, fetch sources, fit models, or publish. The caller supplies an existing
NCAA all-game card HTML projection. Raw owner archives are not accepted.
"""
from pathlib import Path
import argparse
import hashlib
import json

try:
    from .apply_share_cards_presentation import apply_adapter, encoded_data
except ImportError:
    from apply_share_cards_presentation import apply_adapter, encoded_data


NATIVE_SCHEMA = 'sel.ncaa.r58.all_game_cards.v1'
MARKER = '<!-- NCAA_OWNER_SHARE_CARDS_BRIDGE_V1 -->'


def adapt_owner_html(original):
    """Preserve the exact encoded payload while adding presentation controls."""
    saved = encoded_data(original)
    payload = json.loads(saved)
    if payload.get('schema') != NATIVE_SCHEMA or payload.get('product') != 'Spread & Totals':
        raise ValueError('Expected a native NCAA all-game Spread & Totals projection')
    games = payload.get('games')
    if not isinstance(games, list) or any(c.get('league') not in ('ncaam', 'ncaaw') for c in games):
        raise ValueError('Separate NCAA men/women identities are required')
    identities = [(c['league'], str(c.get('event_id'))) for c in games]
    if len(identities) != len(set(identities)):
        raise ValueError('Duplicate league/game identity')
    if MARKER in original:
        raise ValueError('Use the original native export, not an already adapted file')
    html = original
    if 'id="league"' not in html:
        boundary = '<div class="controls">'
        if html.count(boundary) != 1:
            raise ValueError('Native controls boundary is missing or ambiguous')
        html = html.replace(boundary, boundary + '<select id="league" aria-label="League">'
                            '<option value="all">Men and women · separate records</option>'
                            '<option value="ncaam">NCAA men</option><option value="ncaaw">NCAA women</option></select>', 1)
        listener = "['view','search','sort'].forEach"
        if html.count(listener) != 1:
            raise ValueError('Native filter binding is missing or ambiguous')
        html = html.replace(listener, "['league','view','search','sort'].forEach", 1)
    # The public wrapper has these elements; the native renderer intentionally
    # does not depend on a deployment. Supply honest local review equivalents.
    header = '<p class="fine" id="release"></p>'
    if html.count(header) != 1:
        raise ValueError('Native release boundary is missing or ambiguous')
    additions = ('<p class="meta" id="owner-serving-status">Owner review artifact · deployment not verified.</p>'
                 '<p class="fine"><span>LATEST ACTUAL SOURCE OBSERVATION</span><strong>Unavailable</strong></p>')
    html = html.replace(header, header + MARKER + additions, 1)
    # This is a real serving-context check with no declared public deployment.
    # It satisfies the shared wrapper's canonical-route integration without
    # inventing a deployment URL, source capture, or publication receipt.
    serving = """
const ownerPresentationContext={canonical_url:null,publication_status:'OWNER_ARTIFACT_NOT_DEPLOYED'};
function ownerServingContext(){
  if(!ownerPresentationContext.canonical_url)return 'Owner review artifact · deployment not verified';
  const u=new URL(ownerPresentationContext.canonical_url);
  return location.origin===u.origin&&location.pathname===u.pathname
    ? 'Expected published route · verify its separate deployment receipt'
    : 'Separate review route · deployment not verified';
}
$('owner-serving-status').textContent=ownerServingContext();
"""
    if 'render();</script>' not in html:
        raise ValueError('Native script completion boundary is absent')
    html = html.replace('render();</script>', serving + 'render();</script>', 1)
    html = apply_adapter(html)
    html = html.replace("$('release').textContent=D.source_projection?.release_label||'Release unavailable';",
                        "$('release').textContent=D.source_projection?.release_label||('Owner executable '+(D.release_source_sha256||'identity unavailable'));", 1)
    html = html.replace("$('source-last-observation').textContent=P.pacificClock(D.source_projection?.capture_completed_at);",
                        "const ownerSourceClocks=D.games.map(c=>c.source_observed_at).filter(v=>typeof v==='string'&&Number.isFinite(Date.parse(v))).sort((a,b)=>Date.parse(a)-Date.parse(b));\n$('source-last-observation').textContent=P.pacificClock(D.source_projection?.capture_completed_at||ownerSourceClocks.at(-1));", 1)
    # Native source event IDs need not be globally unique across leagues.
    html = html.replace('data-download-card="\'+esc(c.event_id)+\'"',
                        'data-download-card="\'+esc(c.event_id)+\'" data-download-league="\'+esc(c.league)+\'"')
    html = html.replace('game.event_id===button.dataset.downloadCard',
                        'String(game.event_id)===button.dataset.downloadCard&&game.league===button.dataset.downloadLeague')
    if encoded_data(html) != saved:
        raise ValueError('Saved scientific payload changed during owner rendering')
    required = ('P.positionHtml(p,title)', 'P.returnBoard(D,{league,query})',
                'P.gameState(c,D)', 'P.cardSvg(c,D)', 'canvas.toBlob',
                'data-download-league', 'ownerServingContext')
    if any(value not in html for value in required):
        raise ValueError('Owner presentation bridge is incomplete')
    return html


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input-native-html', required=True, type=Path)
    parser.add_argument('--output-folder', required=True, type=Path)
    args = parser.parse_args()
    before = args.input_native_html.read_bytes()
    html = adapt_owner_html(before.decode('utf-8')).encode('utf-8')
    folder = args.output_folder.resolve()
    folder.mkdir(parents=True, exist_ok=True)
    if (folder / 'share-cards.html').resolve() == args.input_native_html.resolve():
        raise ValueError('Output must not overwrite the native export')
    asset = Path(__file__).resolve().parents[2] / 'docs/ncaa/share_cards_presentation.js'
    files = {'share-cards.html': html, 'share_cards_presentation.js': asset.read_bytes()}
    for name, content in files.items():
        target = folder / name
        if target.exists() and target.read_bytes() != content:
            raise ValueError('Output already contains a different presentation: ' + name)
        target.write_bytes(content)
    report = {'schema': 'sel.ncaa.owner_share_cards_bridge.v1',
              'input_html_sha256': hashlib.sha256(before).hexdigest(),
              'saved_encoded_payload_sha256': hashlib.sha256(encoded_data(before.decode()).encode()).hexdigest(),
              'saved_data_bytes_unchanged': True, 'new_forecasts': 0, 'new_model_fits': 0,
              'source_retrieval_performed': False, 'publication_performed': False,
              'files': {name: {'bytes': len(content), 'sha256': hashlib.sha256(content).hexdigest()}
                        for name, content in files.items()}}
    (folder / 'presentation_manifest.json').write_text(json.dumps(report, sort_keys=True, indent=2) + '\n')
    print(json.dumps(report, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
