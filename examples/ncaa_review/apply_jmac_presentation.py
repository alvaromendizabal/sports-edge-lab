"""Apply the public JMac display adapter without modifying saved game data.

This post-render adapter is independent of the sealed private owner executable.
Run after generating public cards; verify and publish the resulting asset pins
separately. It does not fetch sources, fit models, select sides or publish files.
"""
from pathlib import Path
import argparse
import hashlib
import json
import re

MARKER = '<!-- NCAA_JMAC_PRESENTATION_V1 -->'
CSS = """
/* NCAA_JMAC_PRESENTATION_V1 */
.label,.badge,.missing,details,table{font-size:16px}.fine,.meta,.source-grid span,.stats span{font-size:14px}.source-grid strong{font-size:16px}
.side-choice{margin:12px 0;padding:10px 0}.side-choice strong{display:block}
.return-choice{border-top:1px solid #294261}.expected-net{margin:8px 0;color:#5be4c3}
.negative-net{color:#efbd77}.return-board{margin:24px 0;padding:20px;background:#111f37;border:1px solid #294261;border-radius:16px}
.return-board summary{font-size:1.15rem;font-weight:700;cursor:pointer}.return-row{display:grid;grid-template-columns:1.1fr 1fr 1fr;gap:18px;border-top:1px solid #294261;padding:18px 0}
.return-row strong,.return-row .label{display:block}.return-row .label{margin-top:8px}.return-row>*{min-width:0;overflow-wrap:anywhere}
button[data-download-card]{margin-top:16px;max-width:100%;cursor:pointer}.contract,.card{overflow-wrap:anywhere}
@media(max-width:700px){.return-row{grid-template-columns:1fr;gap:8px}.return-board{padding:14px}}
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


def encoded_data(html):
    tail = html.split('const D=', 1)[1]
    _, consumed = json.JSONDecoder().raw_decode(tail)
    return tail[:consumed]


def apply_adapter(original):
    data = encoded_data(original)
    if MARKER in original:
        return original
    html = original.replace('</style>', CSS + '</style>', 1)
    html = html.replace("script-src 'unsafe-inline'", "script-src 'self' 'unsafe-inline'", 1)
    html, boundary_count = re.subn(r'<script>\s*const D=', MARKER + '\n<script src="jmac_presentation.js"></script>\n<script>const D=', html, count=1)
    if MARKER not in html:
        raise ValueError('Expected JMac script boundary is absent')
    html = html.replace(";const $=x=>document.getElementById(x);", ";const P=globalThis.NCAAJmacPresentation;const $=x=>document.getElementById(x);", 1)
    html, count = re.subn(r'^function position\(p,title\).*$','function position(p,title){return P.positionHtml(p,title)}', html, count=1, flags=re.M)
    if count != 1:
        raise ValueError('Expected JMac position renderer is absent')
    html, count = re.subn(r'^function render\(\).*$' , lambda _: RENDER.rstrip(), html, count=1, flags=re.M)
    if count != 1:
        raise ValueError('Expected JMac game renderer is absent')
    html = html.replace("esc(c.evaluation_role)", "esc(P.label(c.evaluation_role))", 1)
    html = html.replace("esc(w?.historical_prediction_role||'Prediction provenance unavailable')", "esc(P.label(w?.historical_prediction_role||'Prediction provenance unavailable'))", 1)
    html = html.replace("esc(c.source_projection_disposition||'retained observation')", "esc(P.label(c.source_projection_disposition||'retained observation'))", 1)
    html = html.replace("+'</article>'}", "+'<button type=\"button\" data-download-card=\"'+esc(c.event_id)+'\">Download iPhone card</button></article>'}", 1)
    html = html.replace('<option value="total">Total probability</option>', '<option value="total">Total probability</option><option value="net_return">Best quoted return after fees</option>', 1)
    html = html.replace('<div id="count" class="meta"></div>', '<details class="return-board"><summary>Best return at quoted prices</summary><div id="net-return-board"></div></details>\n<div id="count" class="meta"></div>', 1)
    html = html.replace('render();</script>', 'render();' + DOWNLOAD + '</script>', 1)
    if encoded_data(html) != data:
        raise ValueError('Saved data changed during presentation adaptation')
    for required in ('data-download-card', 'P.positionHtml', 'P.returnBoard', 'P.label', 'P.cardSvg', 'jmac_presentation.js'):
        if required not in html:
            raise ValueError('Missing presentation integration: ' + required)
    if "script-src 'self' 'unsafe-inline'" not in html:
        raise ValueError('The same-origin public presentation module is blocked by the page policy')
    return html


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--folder', type=Path, default=Path(__file__).resolve().parents[2] / 'docs/ncaa')
    args = parser.parse_args()
    path = args.folder / 'jmac.html'
    before = path.read_text()
    after = apply_adapter(before)
    path.write_text(after)
    print(json.dumps({'path': str(path), 'saved_data_bytes_unchanged': encoded_data(before) == encoded_data(after),
        'sha256': hashlib.sha256(after.encode()).hexdigest(), 'bytes': len(after.encode()),
        'new_forecasts': 0, 'new_model_fits': 0, 'publication_performed': False}, indent=2))


if __name__ == '__main__':
    main()
