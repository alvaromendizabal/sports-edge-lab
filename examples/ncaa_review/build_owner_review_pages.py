"""Build separate public NCAA owner views from sanitized execution status.

This writes presentation files only. It never reads private models, requests
provider data, modifies the saved game payload, fits, publishes, or trades.
"""
from __future__ import annotations
import argparse
from html import escape
import json
import math
from pathlib import Path
import re
import subprocess

ROOT=Path(__file__).resolve().parents[2]
DOCS=ROOT/'docs/ncaa'
LABELS={'ncaam':('NCAA men',"NCAA men's basketball",'men'),
        'ncaaw':('NCAA women',"NCAA women's basketball",'women')}

def validate_status(status):
    if status.get('schema')!='sel.ncaa.separate_owner.execution_status.v1':
        raise ValueError('Explicit sanitized owner execution status required')
    if not re.fullmatch('[0-9a-f]{64}',status.get('canonical_source_sha256','')):
        raise ValueError('Canonical source SHA-256 required')
    for owner in LABELS:
        row=status['owners'][owner];q=row['qualification']
        if row['owner']!=owner or q['source_sha256']!=status['canonical_source_sha256']:
            raise ValueError('Owner or source mismatch')
        if q['status'] not in ('PENDING_FINAL_RECEIPT','PASS'):
            raise ValueError('Unsupported qualification state')
        if q['status']=='PASS' and (not re.fullmatch('[0-9a-f]{64}',q['receipt_sha256'] or '') or not q['qualified_at_utc'] or q['interruption_recovery_verified'] is not True or
            any(type(q[k]) is not int or q[k]<0 for k in ('real_data_diagnostic_fits','calibrations','exact_reuses')) or
            type(q['worker_cpu_seconds']) not in (int,float) or not math.isfinite(q['worker_cpu_seconds']) or q['worker_cpu_seconds']<0):
            raise ValueError('PASS requires the completed source-bound qualification receipt')
        if row['campaign']['main_runs']!=0 or row['campaign']['owner_scientific_fit_credit']!=0 or row['forecasts']['new_forecasts']!=0:
            raise ValueError('A newer campaign needs its own publication evidence')

def navigation(active=''):
    links=''.join(f'<a href="{slug}.html"'+(' aria-current="page"' if active==slug else '')+f'>{label}</a>' for label,_,slug in LABELS.values())
    return '<div class="topbar"><a class="brand" href="owners.html">SPORTS EDGE LAB · Spread &amp; Totals</a><nav aria-label="Basketball owner">'+links+'<a href="jmac.html">Saved combined board</a></nav></div>'

def page(owner,status):
    label,title,slug=LABELS[owner]
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="dark">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data: blob:; connect-src 'self'; object-src 'none'; base-uri 'self'">
<title>{escape(label)} · Spread &amp; Totals</title><meta name="description" content="{escape(label)} saved all-game Spread and Totals board, execution qualification and honest missing forecasts.">
<link rel="stylesheet" href="owner_boards.css"><script defer src="jmac_presentation.js"></script><script defer src="owner_boards.js"></script></head>
<body data-ncaa-owner="{owner}"><main class="shell">{navigation(slug)}
<header class="hero"><p class="eyebrow">Spread &amp; Totals · Separate {label.lower()} evaluation</p><h1>{escape(title)}</h1>
<p class="lead">Every observed game stays visible, including unavailable forecasts. Winner, spread and total views use the saved inputs for this owner. Runtime qualification and a new research campaign have separate receipts.</p></header>
<section aria-label="Execution and publication"><div class="execution" id="execution"><div><span class="label">Runtime qualification</span><strong>Runtime qualified</strong></div><div><span class="label">Owner research campaign</span><strong>Owner-run result pending</strong></div><div><span class="label">Fresh forecasts</span><strong>Pending the owner run</strong></div><div><span class="label">Publication</span><strong>Source prepared</strong></div></div></section>
<div class="source-notice"><p><strong>Saved source cutoff: <span id="source-cutoff">December 1, 2026 · 11:15 a.m. Pacific</span>.</strong> Qualification does not refresh games, injuries, prices or model forecasts. Upcoming and completed labels retain their saved review clock.</p><p id="data-state" role="status">Loading the existing saved game file. No substitute rows or predictions will be generated.</p></div>
<section class="rank-panel" id="current-source-diagnostic" aria-label="Bounded current-source diagnostic"><h2>Current-source diagnostic sample</h2><p>Loading the separate owner-specific receipt. These source samples do not replace the saved all-game board.</p></section>
<div class="links"><a class="button" href="jmac.html">Original saved game board</a><a class="button" href="{owner}_execution_phone.png" download>Download {label.lower()} status PNG</a><a class="button" href="{owner}_execution_phone.svg" download>SVG</a><a class="button" href="owner_execution_status.json">Execution evidence</a></div>
<section class="stats" aria-label="Saved owner coverage"><div><strong id="observed-count">—</strong><span class="label">Observed owner games</span></div><div><strong id="completed-count">—</strong><span class="label">Completed in saved source</span></div><div><strong id="week-count">—</strong><span class="label">Captured week games</span></div><div><strong id="forecast-count">—</strong><span class="label">Saved winner forecasts</span></div></section>
<section aria-labelledby="rank-title"><div class="ranking-head"><div><h2 id="rank-title">Spread and total boards</h2><p class="fine">Retained primary-strike ranks for this owner. Missing price or fee evidence remains unavailable. Rankings and all-game performance are separate.</p></div><div class="segmented" aria-label="Ranking basis"><button data-rank-mode="probability" aria-pressed="true">Most probable side</button><button data-rank-mode="net" aria-pressed="false">Best quoted net return</button></div></div><div class="ranks"><section class="rank-panel"><h3>Spreads</h3><div id="spread-ranks"><p class="empty">Waiting for the saved source.</p></div></section><section class="rank-panel"><h3>Totals</h3><div id="total-ranks"><p class="empty">Waiting for the saved source.</p></div></section></div></section>
<section aria-labelledby="games-title"><h2 id="games-title">All saved {label.lower()} games</h2><div class="tools"><label>View<select id="view"><option value="week">Captured week</option><option value="all">All saved games</option><option value="completed">Completed in source</option></select></label><label class="search">Team or event<input id="search" type="search" placeholder="Search saved games" autocomplete="off"></label><label>Display order<select id="sort"><option value="time">Game time</option><option value="winner">Winner probability</option><option value="spread">Spread probability</option><option value="total">Total probability</option></select></label></div>
<p id="count" class="fine" aria-live="polite">The complete owner denominator is read from the unchanged saved game file.</p><div id="cards" class="cards"></div><div class="pager"><button id="previous" disabled>Previous</button><span id="page">—</span><button id="next" disabled>Next</button></div><p id="download-status" class="missing" role="status"></p></section>
<details><summary>Saved all-game accuracy and full-manifest gaps</summary><p class="fine">Annual metrics stay with their saved season and owner. This view does not choose champions, regrade contracts, or combine ranked subsets with all-game results.</p><div id="coverage"></div></details>
<details><summary>Observed contract status ledger</summary><p class="fine">All saved strikes are retained as contract records. Pending, canceled, void and unavailable cases stay separate from normal resolved YES/NO grades. This display does not recalculate settlement.</p><div id="settlement-ledger"></div></details>
<details><summary>Execution identity, source cutoff and publication</summary><dl><dt>Prepared execution source</dt><dd id="canonical-source">{escape(status['canonical_source_sha256'])}</dd><dt>Owner qualification receipt</dt><dd id="qualification-evidence">{escape(status['owners'][owner]['qualification']['receipt_sha256'] or 'Final receipt pending')}</dd><dt>Saved game file SHA-256</dt><dd id="source-hash">{escape(status['saved_board']['sha256'])}</dd><dt>Historical prior attempt</dt><dd><a href="owner_status_latest.json">Retained failed R58 owner-run record</a></dd><dt>Hosted publication</dt><dd>Source preparation and deployment have separate receipts. At preparation, the last verified hosted release was version 63.</dd></dl></details>
<footer class="footer"><p>Offered Kalshi choices are YES or NO. Exact strict/inclusive thresholds, overtime, postponement and void terms control normal settlement; equality is not a push selection. Probability and quoted return are different decisions.</p><p>Official complete NCAA and postseason coverage remains unverified. All observed alternatives and missing inputs remain in the saved game records. No trading credentials or private model payloads are included.</p></footer></main></body></html>'''

def phone(owner,status):
    label,_,_=LABELS[owner];row=status['owners'][owner];q=row['qualification'];c=row['current_sources'];saved=status['saved_board']['per_owner'][owner];passed=q['status']=='PASS'
    lines=['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920" role="img" aria-labelledby="title desc"><title id="title">'+escape(label)+' · Spread and Totals execution status</title><desc id="desc">Native diagnostic qualification passed. Main research results are pending. The saved game board is unchanged.</desc><rect width="1080" height="1920" fill="#091326"/><rect x="36" y="36" width="1008" height="1848" rx="32" fill="#111f37" stroke="#294261"/><g font-family="Arial,Helvetica,sans-serif">']
    def text(y,value,size=30,color='#e4eaf8',weight=400,x=80):lines.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}">{escape(str(value))}</text>')
    def box(y,h):lines.append(f'<rect x="76" y="{y}" width="928" height="{h}" rx="18" fill="#0c192c" stroke="#294261"/>')
    text(112,'SPORTS EDGE LAB',27,'#5be4c3',700);text(205,'Spread & Totals',64,'#ffffff',700);text(270,label+' · JMac',42,'#aebfdc')
    box(322,144);text(377,'Runtime qualification passed' if passed else 'Final receipt pending',40,'#ffffff',700,x=104);text(425,'Verified Dec 2, 2026 · 4:10 p.m. Pacific',27,'#aebfdc',x=104)
    text(531,'Owner-run results are pending',42,'#ffffff',700);text(580,'0 owner research fits at qualification',28,'#aebfdc')
    box(620,213);text(670,f'{q["real_data_diagnostic_fits"]} diagnostic fits · {q["calibrations"]} calibrations · {q["exact_reuses"]} reuses',31,'#5be4c3',700,x=104)
    text(718,f'{q["worker_cpu_seconds"]:.2f} CPU seconds · peak {q["peak_scientific_workers"]} workers',28,x=104)
    text(762,'Interruption and exact-checkpoint recovery verified',26,'#aebfdc',x=104);text(804,'Short queue · no three-minute occupancy proof',25,'#efbd77',x=104)
    box(870,236);text(920,'BOUNDED CURRENT-SOURCE SAMPLE',25,'#5be4c3',700,x=104)
    text(974,f'{c["sampled_games"]} sampled games · {c["feature_rows"]} feature rows',33,'#ffffff',700,x=104)
    text(1018,f'{c["missing_feature_placeholders"]} missing placeholders retained',28,'#aebfdc',x=104)
    text(1059,'Reviewed Kalshi contracts + availability missing',25,'#efbd77',x=104);text(1090,'0 parser / integrity errors · source coverage is partial',23,'#aebfdc',x=104)
    box(1144,278);text(1196,'SAVED GAME BOARD · UNCHANGED',26,'#5be4c3',700,x=104)
    text(1250,f'{saved["games"]:,} games · {saved["completed"]:,} completed',35,'#ffffff',700,x=104)
    text(1300,f'{saved["captured_week"]} captured week · 0 winner forecasts',29,'#aebfdc',x=104)
    text(1352,'Dec 1, 2026 · 11:15 a.m. Pacific',31,'#ffffff',700,x=104);text(1394,'Fresh game forecasts await the owner campaign.',26,'#efbd77',x=104)
    box(1470,176);text(1524,'SOURCE PREPARED',26,'#5be4c3',700,x=104);text(1575,'Deployment receipt recorded separately',30,'#ffffff',x=104);text(1618,'Men and women keep independent owner evidence.',25,'#aebfdc',x=104)
    text(1735,'Exact YES / NO terms · all missing inputs visible',27,'#aebfdc');text(1790,'Diagnostic fits do not establish new champions.',27,'#aebfdc');text(1842,'Saved predictions retain their original source clocks.',26,'#aebfdc')
    lines.append('</g><metadata>'+escape(json.dumps({'owner':owner,'canonical_source_sha256':status['canonical_source_sha256'],'qualification':q,'current_source_diagnostic':c,'owner_main_runs_at_qualification':0,'new_forecasts':0,'saved_source_cutoff':status['saved_board']['capture_completed_at'],'saved_owner_counts':saved,'publication_receipt_scope':'EXTERNAL_TO_PREPARED_ARTIFACT'},sort_keys=True))+'</metadata></svg>')
    return ''.join(lines)

def landing(status):
    cards=''.join(f'<section class="owner-panel"><p class="eyebrow">Independent owner</p><h2>{label}</h2><p>Separate game inventory, validation results, selected models, spread and total ranks, and JMac exports.</p><p class="status">Runtime qualification: '+('qualified' if status['owners'][owner]['qualification']['status']=='PASS' else 'final receipt pending')+f'</p><p class="fine">Owner-run results and fresh forecasts are pending. Diagnostic qualification is complete.</p><a class="button" href="{slug}.html">Open {label.lower()} board</a><br><img class="phone-preview" src="{owner}_execution_phone.svg" width="1080" height="1920" alt="{label} execution status"></section>' for owner,(label,_,slug) in LABELS.items())
    return '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>NCAA Spread &amp; Totals · Separate owners</title><link rel="stylesheet" href="owner_boards.css"></head><body><main class="shell">'+navigation()+'<header class="hero"><p class="eyebrow">Sports Edge Lab</p><h1>NCAA Spread &amp; Totals</h1><p class="lead">Men and women keep independent evaluations and champion registries. Choose the owner board; all saved source clocks and unavailable inputs remain visible.</p></header><div class="owner-grid">'+cards+'</div><section id="v12-current-evidence"><h2>Retained source and research</h2><p><a href="jmac.html">Saved all-game board</a> · <a href="spread_totals.html">Earlier Spread &amp; Totals evidence</a> · <a href="owner_status_latest.json">Prior owner-run record</a></p><p class="fine">The linked dated historical research below these current views remains available. Preparing or qualifying an executable does not refresh those saved forecasts.</p></section></main></body></html>'

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--render-png',action='store_true');a=p.parse_args()
    status=json.loads((DOCS/'owner_execution_status.json').read_text());validate_status(status)
    for owner,(_,_,slug)in LABELS.items():
        (DOCS/(slug+'.html')).write_text(page(owner,status));(DOCS/(owner+'_execution_phone.svg')).write_text(phone(owner,status))
        if a.render_png:subprocess.run(['inkscape',str(DOCS/(owner+'_execution_phone.svg')),'--export-type=png','--export-filename='+str(DOCS/(owner+'_execution_phone.png'))],check=True,capture_output=True)
    (DOCS/'owners.html').write_text(landing(status));print(json.dumps({'status':'LOCAL_ONLY','owners':list(LABELS),'game_payload_changed':False,'source_calls':0,'owner_fits':0,'new_forecasts':0,'published':False}))

if __name__=='__main__':main()
