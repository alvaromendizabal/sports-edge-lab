"""Apply the public Share cards display adapter without modifying saved game data.

This post-render adapter is independent of the sealed private owner executable.
Run after generating public cards; verify and publish the resulting asset pins
separately. It does not fetch sources, fit models, select sides or publish files.
"""
from pathlib import Path
import argparse
import hashlib
import json
import re

MARKER = '<!-- NCAA_SHARE_CARDS_PRESENTATION_V1 -->'
CSS = """
/* NCAA_SHARE_CARDS_PRESENTATION_V1 */
.label,.badge,.missing,details,table{font-size:16px}.fine,.meta,.source-grid span,.stats span{font-size:14px}.source-grid strong{font-size:16px}
.side-choice{margin:12px 0;padding:10px 0}.side-choice strong{display:block}
.return-choice{border-top:1px solid #294261}.expected-net{margin:8px 0;color:#5be4c3}
.negative-net{color:#efbd77}.return-board{margin:24px 0;padding:20px;background:#111f37;border:1px solid #294261;border-radius:16px}
.return-board summary{font-size:1.15rem;font-weight:700;cursor:pointer}.return-row{display:grid;grid-template-columns:1.1fr 1fr 1fr;gap:18px;border-top:1px solid #294261;padding:18px 0}
.return-row strong,.return-row .label{display:block}.return-row .label{margin-top:8px}.return-row>*{min-width:0;overflow-wrap:anywhere}
button[data-download-card]{margin-top:16px;max-width:100%;cursor:pointer}.contract,.card{overflow-wrap:anywhere}
.release-details{max-width:100%;margin:12px 0}.release-details dt{margin-top:10px;font-weight:700}.release-details dd{margin:4px 0;overflow-wrap:anywhere;font-size:14px}
@media(max-width:700px){.return-row{grid-template-columns:1fr;gap:8px}.return-board{padding:14px}}
@media(max-width:480px){.models{grid-template-columns:1fr}.model.winner{grid-column:1/-1}}
"""
RENDER = """function render(){
  let query=$('search').value.toLowerCase(),view=$('view').value,sort=$('sort').value,league=$('league').value;
  const board=P.returnBoard(D,{league,query}),netIndex=P.gameNetIndex(board);
  $('net-return-board').innerHTML=P.returnBoardHtml(board);
  let rows=D.games.filter(c=>(league==='all'||c.league===league)&&(view==='all'||view==='week'&&c.this_week_pacific||view==='completed'&&c.completed)&&(!query||(c.home_team+' '+c.away_team+' '+c.event_id).toLowerCase().includes(query)));
  const netAvailable=rows.some(c=>netIndex.has(c.league+':'+c.event_id));
  $('sort').querySelector('option[value="net_return"]').disabled=!netAvailable;
  if(sort==='net_return'&&!netAvailable){sort='time';$('sort').value='time'}
  const metric=c=>sort==='net_return'?(netIndex.get(c.league+':'+c.event_id)??-Infinity):(sort==='winner'?c.winner?.side_probability:c['preferred_'+sort]?.selected_side_probability)??-Infinity;
  rows.sort((a,b)=>sort==='time'?String(a.event_time||'9999').localeCompare(String(b.event_time||'9999')):metric(b)-metric(a)||String(a.event_time||'9999').localeCompare(String(b.event_time||'9999')));
  let pages=Math.max(1,Math.ceil(rows.length/size));page=Math.max(0,Math.min(page,pages-1));
  $('count').textContent=rows.length+' games · all unavailable rows retained';
  $('cards').innerHTML=rows.slice(page*size,(page+1)*size).map(card).join('')||'<p class="empty">No captured game matches this filter. This is not a claim that no games are scheduled.</p>';
  $('page').textContent=(page+1)+' / '+pages;$('previous').disabled=page===0;$('next').disabled=page===pages-1;
}
"""
DOWNLOAD = """
$('cards').addEventListener('click',event=>{
  const button=event.target.closest('button[data-download-card]');if(!button)return;
  const c=D.games.find(game=>game.event_id===button.dataset.downloadCard);if(!c)return;
  const url=URL.createObjectURL(new Blob([P.cardSvg(c,D)],{type:'image/svg+xml;charset=utf-8'}));
  const anchor=document.createElement('a');anchor.href=url;anchor.download='ncaa-'+c.event_id.replace(/[^a-zA-Z0-9_-]/g,'_')+'.svg';
  anchor.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
});
"""
PNG_DOWNLOAD = """
$('cards').addEventListener('click',async event=>{
  const button=event.target.closest('button[data-download-card]');if(!button||button.disabled)return;
  const c=D.games.find(game=>game.event_id===button.dataset.downloadCard);if(!c)return;
  const format=button.dataset.exportFormat==='svg'?'svg':'png';
  const status=button.closest('.card').querySelector('[data-export-status]');
  const previousLabel=button.textContent;button.disabled=true;button.textContent='Preparing '+format.toUpperCase()+'…';
  if(status)status.textContent='Preparing the saved card…';
  try{
    const svg=P.cardSvg(c,D);let blob;
    if(format==='svg')blob=new Blob([svg],{type:'image/svg+xml;charset=utf-8'});
    else{
      const bitmap=new Image();
      const loaded=new Promise((resolve,reject)=>{bitmap.onload=resolve;bitmap.onerror=()=>reject(new Error('Image render unavailable'))});
      bitmap.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(svg);await loaded;
      const canvas=document.createElement('canvas');canvas.width=1080;canvas.height=1920;
      const context=canvas.getContext('2d');if(!context)throw new Error('Image export unavailable');
      context.drawImage(bitmap,0,0,1080,1920);
      blob=await new Promise((resolve,reject)=>canvas.toBlob(value=>value?resolve(value):reject(new Error('PNG export unavailable')),'image/png'));
    }
    const url=URL.createObjectURL(blob),anchor=document.createElement('a');
    anchor.href=url;anchor.download='ncaa-'+c.event_id.replace(/[^a-zA-Z0-9_-]/g,'_')+'.'+format;
    anchor.style.display='none';document.body.append(anchor);anchor.click();anchor.remove();
    setTimeout(()=>URL.revokeObjectURL(url),1000);
    if(status)status.textContent=format.toUpperCase()+' prepared · 1080 × 1920.';
  }catch(error){if(status)status.textContent=format.toUpperCase()+' export could not be prepared. Try the other format.';}
  finally{button.disabled=false;button.textContent=previousLabel;}
});
"""


def encoded_data(html):
    tail = html.split('const D=', 1)[1]
    _, consumed = json.JSONDecoder().raw_decode(tail)
    return tail[:consumed]


def refresh_readable_clocks(html):
    """Format public clocks without changing any saved clock or game data."""
    mobile_stats = '@media(max-width:720px){.stats{display:grid;grid-template-columns:repeat(2,minmax(0,1fr))}.stats>div{min-width:0}}'
    if mobile_stats not in html:
        html = html.replace('</style>', mobile_stats + '</style>', 1)
    phone_models = '@media(max-width:480px){.models{grid-template-columns:1fr}.model.winner{grid-column:1/-1}}'
    if phone_models not in html:
        html = html.replace('</style>', phone_models + '</style>', 1)
    marker = '<!-- NCAA_SHARE_CARDS_READABLE_CLOCKS_V1 -->'
    if marker in html:
        return html
    saved_data = encoded_data(html)
    if '.release-details{' not in html:
        html = html.replace('</style>', '.release-details{max-width:100%;margin:12px 0}.release-details dt{margin-top:10px;font-weight:700}.release-details dd{margin:4px 0;overflow-wrap:anywhere;font-size:14px}</style>', 1)
    evidence = marker + '<details class="release-details"><summary>Release and exact source clocks</summary><dl id="release-evidence"></dl></details>'
    html = html.replace('<p class="fine" id="release"></p>', '<p class="fine" id="release"></p>' + evidence, 1)
    html = html.replace('<span>LATEST ACTUAL SOURCE OBSERVATION</span><strong>', '<span>LATEST ACTUAL SOURCE OBSERVATION</span><strong id="source-last-observation">', 1)
    html = re.sub(r"^\$\('subtitle'\)\.textContent=.*$", "$('subtitle').textContent=P.pacificDate(D.week.start_utc)+' through '+P.pacificDate(new Date(new Date(D.week.end_exclusive).getTime()-1000).toISOString())+' · Pacific · Review prepared '+P.pacificClock(D.presentation_review_prepared_at||D.asof_utc);", html, count=1, flags=re.M)
    release = """$('release').textContent=D.source_projection?.release_label||'Release unavailable';
$('source-last-observation').textContent=P.pacificClock(D.source_projection?.capture_completed_at);
$('release-evidence').innerHTML='<dt>Release source SHA-256</dt><dd>'+esc(D.release_source_sha256)+'</dd><dt>Review prepared · UTC</dt><dd>'+esc(D.presentation_review_prepared_at||D.asof_utc)+'</dd><dt>Game-board assembly cutoff · UTC</dt><dd>'+esc(D.asof_utc)+'</dd><dt>Latest partial source capture · UTC</dt><dd>'+esc(D.source_projection?.capture_completed_at)+'</dd><dt>Publication evidence</dt><dd>Serving context is shown above. Publication receipts are recorded separately.</dd>';"""
    html = re.sub(r"^\$\('release'\)\.textContent=.*$", lambda _: release, html, count=1, flags=re.M)
    html = html.replace("esc(c.event_time_pacific||'Time unavailable')", "esc(P.eventTime(c.event_time_pacific||c.event_time))", 1)
    html = html.replace("esc(c.source_observed_at||'unavailable')", "esc(P.pacificClock(c.source_observed_at))", 1)
    html = html.replace("esc(w?.feature_cutoff||'unavailable')", "esc(P.pacificClock(w?.feature_cutoff))", 1)
    html = html.replace("location.origin===u.origin&&location.pathname===u.pathname", "location.origin===u.origin&&['/','/index.html',u.pathname].includes(location.pathname)", 1)
    if encoded_data(html) != saved_data:
        raise ValueError('Unexpected saved data change while formatting clocks')
    for required in ('release-evidence', 'P.pacificClock', "['/','/index.html',u.pathname]"):
        if required not in html:
            raise ValueError('Missing clock or canonical-route integration: ' + required)
    return html


def refresh_source_status(html):
    """Distinguish an old scheduled observation from current pregame status."""
    marker = '<!-- NCAA_SHARE_CARDS_SOURCE_STATUS_V1 -->'
    if marker in html:
        return html
    saved_data = encoded_data(html)
    html = html.replace(MARKER, MARKER + '\n' + marker, 1)
    html = html.replace('function card(c){let w=c.winner;', 'function card(c){let w=c.winner;const display=P.gameState(c,D);', 1)
    html = html.replace("esc(c.completed?'Completed · '+outcome:c.source_status)", "esc(display.label+(c.completed?' · '+outcome:''))", 1)
    html = html.replace("+'</span><div class=\"label\">'+esc(P.label(c.evaluation_role))", "+'</span><div class=\"fine\">'+esc(display.detail)+'</div><div class=\"label\">'+esc(P.evaluationLabel(c,D))", 1)
    if encoded_data(html) != saved_data:
        raise ValueError('Saved observations changed while adding display status')
    for required in ('P.gameState(c,D)', 'esc(display.detail)', 'P.evaluationLabel(c,D)'):
        if required not in html:
            raise ValueError('Missing source-aware status integration: ' + required)
    return html


def refresh_png_exports(html):
    """Offer phone-ready PNG from the same SVG; no external image requests."""
    marker = '<!-- NCAA_SHARE_CARDS_PNG_EXPORT_V1 -->'
    if marker in html:
        return html
    saved_data = encoded_data(html)
    html = html.replace(MARKER, MARKER + '\n' + marker, 1)
    old = "<button type=\"button\" data-download-card=\"'+esc(c.event_id)+'\">Download iPhone card</button>"
    new = "<div class=\"card-downloads\"><button type=\"button\" data-export-format=\"png\" data-download-card=\"'+esc(c.event_id)+'\">Download iPhone PNG</button><button type=\"button\" data-export-format=\"svg\" data-download-card=\"'+esc(c.event_id)+'\">Download SVG</button></div><p class=\"fine\" role=\"status\" data-export-status aria-live=\"polite\"></p>"
    if old not in html:
        raise ValueError('Expected card export button is absent')
    html = html.replace(old, new, 1)
    html, count = re.subn(r"\$\('cards'\)\.addEventListener\('click',event=>\{.*?\n\}\);\n", lambda _: PNG_DOWNLOAD, html, count=1, flags=re.S)
    if count != 1:
        raise ValueError('Expected original card export handler is absent')
    html = html.replace('<a href="share_cards_sample.svg" download>Download example iPhone card</a>', '<a href="share_cards_sample.png" download>Download example iPhone PNG</a> · <a href="share_cards_sample.svg" download>SVG version</a>', 1)
    html = html.replace('</style>', '.card-downloads{display:flex;gap:8px;flex-wrap:wrap;margin-top:16px}.card-downloads button[data-download-card]{margin-top:0}</style>', 1)
    if encoded_data(html) != saved_data:
        raise ValueError('Saved values changed while adding PNG export')
    return html


def refresh_observed_results(html):
    """Display only internally consistent completed observations; keep data exact."""
    marker = '<!-- NCAA_SHARE_CARDS_OBSERVED_FINAL_V1 -->'
    if marker in html:
        return html
    saved_data = encoded_data(html)
    boundary = "esc(display.detail)+'</div><div class=\"label\">'"
    if html.count(boundary) != 1:
        raise ValueError('Expected source-status card boundary is absent or ambiguous')
    html = html.replace(boundary, "esc(display.detail)+'</div>'+P.observedResultHtml(c,D)+'<div class=\"label\">'", 1)
    html = html.replace(MARKER, MARKER + '\n' + marker, 1)
    css = '.observed-result{margin:14px 0;padding:12px;border:1px solid #395375;border-radius:10px}.result-line{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:14px;margin:6px 0}.result-line strong{font-size:21px;color:#5be4c3}'
    html = html.replace('</style>', css + '</style>', 1)
    if encoded_data(html) != saved_data:
        raise ValueError('Saved outcomes changed while adding final-score display')
    return html


def refresh_training_history(html):
    """Explain the dated retained-history audit without changing any game data."""
    marker = '<!-- NCAA_TRAINING_HISTORY_20261201 -->'
    if marker in html:
        return html
    saved_data = encoded_data(html)
    boundary = '<div class="controls">'
    if html.count(boundary) != 1:
        raise ValueError('Expected game-control boundary is absent or ambiguous')
    panel = '''<!-- NCAA_TRAINING_HISTORY_20261201 -->
<details class="training-history" id="training-history"><summary>Model training spans 9–10 seasons</summary>
<p><strong>2024–25 and 2025–26 are the validation seasons.</strong> Retained base-model fits use expanding earlier history, with these season ranges documented in the saved training contracts:</p>
<div class="training-periods"><div><span class="label">Before 2024–25 validation</span><strong>2015–16 through 2023–24</strong><p>9 training seasons</p></div><div><span class="label">Before 2025–26 validation</span><strong>2015–16 through 2024–25</strong><p>10 training seasons</p></div></div>
<p><strong>2026–27 is the test season.</strong> Its outcomes cannot select features, models or thresholds, or update optimizer weights. Prior test exposure remains disclosed. Men’s and women’s evaluations and champions stay separate.</p>
<p><strong>Still missing:</strong> a final base-model fit through the completed 2025–26 season is not implemented in the current board path. Source and feature coverage from <strong>January 1, 2020</strong> still needs a complete annual audit; the training ranges do not prove that every injury, availability or market feature exists in every year.</p>
<p class="fine">December 1 retained-history audit · training seasons describe saved research, not new fits or current forecasts. The game/source cutoff and failed-run status above are unchanged. Evidence: retained recipe contracts and the league-specific historical-study ledger; the NCAA training-history report records aggregate counts and evidence hashes.</p></details>
'''
    html = html.replace(boundary, panel + boundary, 1)
    css = '.training-history{margin:22px 0;padding:18px;border:1px solid #395375;border-radius:14px;background:#102037}.training-history summary{font-size:20px;font-weight:700;line-height:1.4}.training-history p{margin:14px 0}.training-periods{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}.training-periods>div{padding:14px;border:1px solid #294261;border-radius:10px;min-width:0}.training-periods strong{font-size:18px}.training-periods p{margin:7px 0 0}@media(max-width:600px){.training-periods{grid-template-columns:1fr}.training-history{padding:16px}}'
    html = html.replace('</style>', css + '</style>', 1)
    if encoded_data(html) != saved_data:
        raise ValueError('Saved observations changed while explaining training history')
    return html


def apply_adapter(original):
    data = encoded_data(original)
    if MARKER in original:
        return refresh_training_history(refresh_observed_results(refresh_png_exports(refresh_source_status(refresh_readable_clocks(original)))))
    html = original.replace('</style>', CSS + '</style>', 1)
    html = html.replace("script-src 'unsafe-inline'", "script-src 'self' 'unsafe-inline'", 1)
    html, boundary_count = re.subn(r'<script>\s*const D=', MARKER + '\n<script src="share_cards_presentation.js"></script>\n<script>const D=', html, count=1)
    if MARKER not in html:
        raise ValueError('Expected Share cards script boundary is absent')
    html = html.replace(";const $=x=>document.getElementById(x);", ";const P=globalThis.NCAAShareCardPresentation;const $=x=>document.getElementById(x);", 1)
    html, count = re.subn(r'^function position\(p,title\).*$','function position(p,title){return P.positionHtml(p,title)}', html, count=1, flags=re.M)
    if count != 1:
        raise ValueError('Expected Share cards position renderer is absent')
    html, count = re.subn(r'^function render\(\).*$' , lambda _: RENDER.rstrip(), html, count=1, flags=re.M)
    if count != 1:
        raise ValueError('Expected Share cards game renderer is absent')
    html = html.replace("esc(c.evaluation_role)", "esc(P.label(c.evaluation_role))", 1)
    html = html.replace("esc(w?.historical_prediction_role||'Prediction provenance unavailable')", "esc(P.label(w?.historical_prediction_role||'Prediction provenance unavailable'))", 1)
    html = html.replace("esc(c.source_projection_disposition||'retained observation')", "esc(P.label(c.source_projection_disposition||'retained observation'))", 1)
    html = html.replace("+'</article>'}", "+'<button type=\"button\" data-download-card=\"'+esc(c.event_id)+'\">Download iPhone card</button></article>'}", 1)
    html = html.replace('<option value="total">Total probability</option>', '<option value="total">Total probability</option><option value="net_return">Best quoted return after fees</option>', 1)
    html = html.replace('<div id="count" class="meta"></div>', '<details class="return-board"><summary>Best return at quoted prices</summary><div id="net-return-board"></div></details>\n<div id="count" class="meta"></div>', 1)
    html = html.replace('render();</script>', 'render();' + DOWNLOAD + '</script>', 1)
    if encoded_data(html) != data:
        raise ValueError('Saved data changed during presentation adaptation')
    for required in ('data-download-card', 'P.positionHtml', 'P.returnBoard', 'P.label', 'P.cardSvg', 'share_cards_presentation.js'):
        if required not in html:
            raise ValueError('Missing presentation integration: ' + required)
    if "script-src 'self' 'unsafe-inline'" not in html:
        raise ValueError('The same-origin public presentation module is blocked by the page policy')
    return refresh_training_history(refresh_observed_results(refresh_png_exports(refresh_source_status(refresh_readable_clocks(html)))))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--folder', type=Path, default=Path(__file__).resolve().parents[2] / 'docs/ncaa')
    args = parser.parse_args()
    path = args.folder / 'share-cards.html'
    before = path.read_text()
    after = apply_adapter(before)
    path.write_text(after)
    print(json.dumps({'path': str(path), 'saved_data_bytes_unchanged': encoded_data(before) == encoded_data(after),
        'sha256': hashlib.sha256(after.encode()).hexdigest(), 'bytes': len(after.encode()),
        'new_forecasts': 0, 'new_model_fits': 0, 'publication_performed': False}, indent=2))


if __name__ == '__main__':
    main()
