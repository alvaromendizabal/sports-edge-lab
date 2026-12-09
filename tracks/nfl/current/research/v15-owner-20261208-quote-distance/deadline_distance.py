"""Reconcile fixed full-population policies on successively tighter price windows."""
import argparse
import csv
import gzip
import hashlib
import io
import json
import math
import os
from collections import defaultdict
from datetime import datetime
from itertools import product
from pathlib import Path

HORIZONS = ('T-5d', 'T-1d', 'T-1h', 'T-15m')
MARKETS = ('winner', 'spread', 'total')
RULES = ('strict', 'ontime-first', 'nearest')
LIMITS = (0, 60, 300, 900, 3600, 21600, 86400, None)


def read(path):
    opener = gzip.open if path.suffix == '.gz' else open
    with opener(path, 'rt', newline='', encoding='utf8') as handle:
        yield from csv.DictReader(handle)


def csv_bytes(rows):
    buf = io.StringIO(newline='')
    w = csv.DictWriter(buf, fieldnames=rows[0], lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue().encode()


def utc(s):
    dt = datetime.fromisoformat(s.replace('Z', '+00:00'))
    if dt.tzinfo is None:
        raise ValueError('Quote or fixture timestamp has no timezone')
    return dt


def yes(s):
    return str(s).lower() == 'true'


def value(row, *keys):
    return next((row[k] for k in keys if row.get(k)), '')


def ranking_key(rule, horizon, market):
    if market == 'winner' and (rule != 'strict' or horizon != 'T-15m'):
        return 'winner ticket ' + rule, horizon, market, 'actual'
    return rule, horizon, market, 'observed' if rule == 'strict' else 'actual'


def build(args):
    reference, folder = args.reference, args.root
    eligible = {r['game_id']: r for r in read(folder/'official-fixtures.csv')
                if r['season']=='2026' and r['season_type']=='REG'}
    ledger = {(r['game_id'], r['market']): r for r in read(args.ledger)
              if r['game_id'] in eligible}
    games = sorted({r['game_id'] for r in ledger.values() if r['settlement_utc']} |
                   {g for g, row in eligible.items()
                    if value(row, 'status', 'fixture_status').lower() in ('completed','final')})
    assert games
    early = {(r['horizon'], r['game_id'], r['market']): r for h in HORIZONS[:-1]
             for r in read(args.quotes/(h+'.csv')) if r['game_id'] in eligible}
    coverage = {(rule, r['horizon'], r['game_id'], r['market']): r for rule in RULES[1:]
                for r in read(reference/(rule+'-coverage.csv'))}
    tickets = {(r['rule'], r['horizon'], r['game_id']): r
               for r in read(reference/'winner-ticket-coverage.csv')}
    rank_file = reference/(args.ranking_prefix+'-top-five.csv')
    vote_file = reference/(args.ranking_prefix+'-game-picks.csv.gz')
    keys = {ranking_key(*spec) for spec in product(RULES,HORIZONS,MARKETS)}
    ranks, picks = defaultdict(list), {}
    for row in read(rank_file):
        key = tuple(row[x] for x in ('design','horizon','market','lane'))
        if row['roster']=='combined' and key in keys:
            ranks[key].append(row)
    for row in read(vote_file):
        key = tuple(row[x] for x in ('design','horizon','market','lane'))
        if key in keys:
            idx = (*key, int(row['rank']), row['game_id'])
            if idx in picks:
                raise ValueError('Duplicated policy ballot '+str(idx))
            picks[idx] = row
    summaries, games_rows = [], []
    for step,(rule,h,m) in enumerate(product(RULES,HORIZONS,MARKETS),1):
        key = ranking_key(rule,h,m)
        models = sorted(ranks[key], key=lambda r:int(r['rank']))
        assert len(models)==5, key
        panel = []
        for g in games:
            f = eligible[g]
            if key[0].startswith('winner ticket'):
                raw = tickets.get((rule,h,g), {})
            elif rule != 'strict':
                raw = coverage.get((rule,h,g,m), {})
            elif h=='T-15m':
                raw = ledger.get((g,m), {})
            else:
                raw = early.get((h,g,m), {})
            first = picks.get((*key,1,g), {})
            target = value(raw,'target_utc','cutoff_utc') or first.get('target_utc','')
            ticker = raw.get('ticker','')
            priced = bool(ticker and raw.get('yes_gross') and raw.get('no_gross'))
            quote = value(raw,'quote_utc','provider_snapshot_utc') if priced else ''
            if first:
                assert priced and ticker==first['ticker'], (key,g,ticker,first['ticker'])
                assert utc(first['quote_utc'])==utc(quote) and utc(first['target_utc'])==utc(target), (key,g,quote,first['quote_utc'])
            kickoff = f['scheduled_start_utc']
            offset = (utc(quote)-utc(target)).total_seconds() if quote else None
            if offset is not None:
                assert utc(quote)<utc(kickoff) and (rule!='strict' or offset<=0), (rule,g,offset)
            settled = value(raw,'settled_native_side','score_derived_side')
            reason = ('Graded' if first else 'Official tie' if settled=='TIE' else
                      value(raw,'status','coverage_status','reason') or 'No verified purchase pair')
            row = dict(rule=rule,horizon=h,market=m,game_id=g,week=f['week'],away=f['away'],home=f['home'],
                       kickoff_utc=kickoff,target_utc=target,quote_utc=quote,
                       bookmaker_update_utc=value(raw,'bookmaker_update_utc','market_update_utc') if priced else '',
                       decision_utc=(raw.get('effective_decision_utc') or quote) if priced else '',
                       signed_seconds=offset if priced else '',priced=priced,grade=reason,ticker=ticker,
                       first_ticket=raw.get('first_ticket') or ticker,first_side=raw.get('first_ticket_side') or ('YES' if priced else ''),
                       second_ticket=raw.get('second_ticket') or ticker,second_side=raw.get('second_ticket_side') or ('NO' if priced else ''),
                       first_label=raw.get('yes_label',''),second_label=raw.get('no_label',''),
                       first_gross=raw.get('yes_gross',''),second_gross=raw.get('no_gross',''),
                       control_side=raw.get('control_side',''),settled_side=settled,
                       settlement_utc=raw.get('settlement_utc',''),control_correct=first.get('control_correct',''),
                       source_sha256=value(raw,'source_sha256','provider_raw_sha256') or first.get('source_sha256',''),
                       terms_sha256=value(raw,'terms_sha256','native_terms_sha256'),settlement_sha256=raw.get('settlement_sha256',''),
                       source_model_issue_utc=value(raw,'original_source_model_issue_utc','original_model_issue_utc'),
                       source_side_issue_utc=value(raw,'original_source_side_issue_utc','original_side_issue_utc'))
            for n, model in enumerate(models,1):
                vote = picks.get((*key,n,g),{})
                assert bool(vote)==bool(first), (key,g,n)
                if vote:
                    assert vote['candidate']==model['candidate'] and all(vote[x]==first[x] for x in
                          ('ticker','quote_utc','target_utc','control_side','settled_native_side','control_correct'))
                for dst,src in (('policy','candidate'),('pick','pick'),('side','side'),('correct','correct'),
                                ('purchase','purchased_ticker'),('purchase_side','purchased_native_side'),('probability_yes','p_yes'),
                                ('mode','source_mode'),('model_issue_utc','original_model_issue_utc'),('side_issue_utc','original_side_issue_utc'),
                                ('fit_lock_utc','fit_lock_utc'),('feature_source_utc','source_utc')):
                    row[f'rank{n}_{dst}']=vote.get(src,'') if dst!='policy' else model['candidate']
            panel.append(row)
        games_rows.extend(panel)
        available = sorted((abs(r['signed_seconds']),r['game_id']) for r in panel if r['priced'])
        worst = available[-1][0] if available else ''
        limits_games = ','.join(g for dist,g in available if dist==worst)
        for n,model in enumerate(models,1):
            for limit in LIMITS:
                group=[r for r in panel if r['priced'] and (limit is None or abs(r['signed_seconds'])<=limit)]
                graded=[r for r in group if r['grade']=='Graded']
                correct=sum(yes(r[f'rank{n}_correct']) for r in graded)
                control=sum(yes(r['control_correct']) for r in graded)
                if limit is None:
                    assert (correct,len(graded),control)==tuple(int(model[k]) for k in ('correct','graded','control_correct')), (key,n)
                modes=[r[f'rank{n}_mode'] for r in graded]
                summaries.append(dict(rule=rule,horizon=h,market=m,rank=n,tolerance_seconds='all' if limit is None else limit,
                    policy=model['candidate'],fixtures=len(games),priced=len(group),graded=len(graded),correct=correct,
                    kalshi_correct=control,model_only=sum(yes(r[f'rank{n}_correct']) and not yes(r['control_correct']) for r in graded),
                    kalshi_only=sum(yes(r['control_correct']) and not yes(r[f'rank{n}_correct']) for r in graded),
                    before=sum(r['signed_seconds']<0 for r in group),exact=sum(r['signed_seconds']==0 for r in group),
                    after=sum(r['signed_seconds']>0 for r in group),unpriced=len(games)-len(available),
                    outside_window=len(available)-len(group),official_ties=sum(r['grade']=='Official tie' for r in group),
                    with_source_model_issue=sum(bool(r[f'rank{n}_model_issue_utc']) for r in graded),
                    with_source_side_issue=sum(bool(r[f'rank{n}_side_issue_utc']) for r in graded),
                    explicit_fallback_votes=sum('fallback' in mode.lower() for mode in modes),
                    minimum_seconds_for_all=worst if len(available)==len(games) else '',farthest_priced_seconds=worst,
                    farthest_games=limits_games,median_priced_seconds=available[(len(available)-1)//2][0] if available else '',
                    p90_priced_seconds=available[math.ceil(len(available)*.9)-1][0] if available else '',
                    family=model['family'],features=model['feature_set']))
        print(f'Deadline distance {step}/36 | {rule} {h} {m} | {len(available)}/{len(games)} prices',flush=True)
    return summaries,games_rows


def write(path,payload):
    tmp=path.with_suffix(path.suffix+'.tmp')
    tmp.write_bytes(payload)
    os.replace(tmp,path)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for arg in ('root','quotes','ledger','reference','output'):
        parser.add_argument('--'+arg,type=Path,required=True)
    parser.add_argument('--ranking-prefix',default='conditional')
    args=parser.parse_args()
    summary,games=build(args)
    args.output.mkdir(parents=True,exist_ok=True)
    receipt={'registration':'a7fcd84a2e6f8c409cf8375880a15a2c2102df7f','ranking':args.ranking_prefix,
             'fixtures':len({r['game_id'] for r in games}),'fixture_rule_rows':len(games),'fixed_policy_panels':len(summary)//len(LIMITS),
             'tolerance_rows':len(summary),'sha256':{}}
    for name,data in [('deadline-distance-summary.csv',csv_bytes(summary)),('deadline-distance-games.csv.gz',csv_bytes(games)),
                      ('deadline-distance.html',render(summary,games).encode())]:
        receipt['sha256'][name]=hashlib.sha256(data).hexdigest()
        if name.endswith('.gz'):
            out=io.BytesIO()
            with gzip.GzipFile(fileobj=out,mode='wb',mtime=0,filename='') as gz:
                gz.write(data)
            data=out.getvalue()
        write(args.output/name,data)
    write(args.output/'deadline-distance-receipt.json',(json.dumps(receipt,indent=2,sort_keys=True)+'\n').encode())

def render(rows,games):
    # Keep the standalone page small. The full ballots, ticket IDs and clocks are in the export.
    metrics=('priced','graded','correct','kalshi_correct','before','exact','after','model_only','kalshi_only',
             'outside_window','unpriced','with_source_model_issue','with_source_side_issue')
    body={}
    for r in rows:
        key='/'.join([r['rule'],r['horizon'],r['market']])
        panel=body.setdefault(key,{'policies':{},'windows':{},'fixtures':r['fixtures'],'farthest':r['farthest_priced_seconds'],
                                   'limiting':r['farthest_games'],'all':r['minimum_seconds_for_all'],
                                   'median':r['median_priced_seconds'],'p90':r['p90_priced_seconds']})
        n=str(r['rank'])
        panel['policies'][n]=[r['policy'],r['family'],r['features']]
        panel['windows'].setdefault(n,{})[str(r['tolerance_seconds'])]=[r[k] for k in metrics]
    for r in games:
        key='/'.join([r['rule'],r['horizon'],r['market']])
        body[key].setdefault('exceptions',[]).append([r['game_id'],r['signed_seconds'],r['grade'],r['quote_utc']])
    payload=json.dumps(body,sort_keys=True,separators=(',',':')).replace('<','\\u003c')
    return PAGE.replace('DATAHERE',payload)


PAGE="""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>NFL · Quote timing &amp; accuracy</title>
<style>
*{box-sizing:border-box}body{margin:0;color:#173836;background:#f3f6f3;font:16px/1.5 system-ui,sans-serif}main,header>div{max-width:1160px;margin:auto;padding:24px clamp(16px,4vw,48px)}header{background:#12342f;color:#f7fbf7}header a{color:#c5e9de}a{color:#126455}h1,h2,h3,p{margin:0 0 .65rem}h1{font-size:clamp(2rem,5vw,3.6rem);line-height:1.06;letter-spacing:-.04em}h2{font-size:1.4rem}header p{max-width:80ch;color:#d2e1d9}nav{display:flex;gap:1.2rem;flex-wrap:wrap;margin:.5rem 0 1.5rem}section{background:white;border:1px solid #cfddd6;border-radius:12px;margin:0 0 16px;padding:20px}.controls,.kpis{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(145px,1fr))}label,.sm{font-size:.8rem;font-weight:650;color:#475f55}select{display:block;background:#f5f9f5;color:#133e32;width:100%;font:inherit;border:1px solid #abc0b4;padding:.55rem .2rem;border-radius:6px}label{display:block}b.big{display:block;font-weight:700;font-size:1.85rem;color:#124a3d;font-variant-numeric:tabular-nums}.kpis>div{border-top:3px solid #cbdbcc;padding:.5rem 0}.kpis>div:first-child{border-color:#277c67}.duo{display:grid;grid-template-columns:1.15fr 1fr;gap:16px}.scroll{overflow-x:auto}address{font-style:normal}.bar{height:8px;background:#e5eee8;border-radius:5px;overflow:hidden}.bar>i{display:block;background:#368571;height:100%}.ex{max-height:320px;overflow:auto}table{width:100%;border-collapse:collapse;font-size:.86rem}td,th{text-align:left;border-bottom:1px solid #dfe8e1;padding:.42rem .2rem}th{color:#496056}.num{font-variant-numeric:tabular-nums}summary{cursor:pointer;font-weight:650}.sub{color:#53665d}.rule{display:inline-block;margin-top:.6rem}@media(max-width:730px){.duo{display:block}.controls{grid-template-columns:1fr 1fr}main,header>div{padding:16px}section{padding:14px}.kpis{grid-template-columns:1fr 1fr}}:focus-visible{outline:3px solid #a36009}
</style></head><body><header><div><nav><a href="./">NFL dashboard</a><a href="model-review.html">Model review</a></nav><h1>Quote timing &amp; accuracy</h1><p>How close was the available Kalshi price to the requested kickoff deadline? Set a window to see which games qualify and how the same reviewed policy and shorter-payout control performed.</p></div></header>
<main><section class="controls" aria-label="Comparison controls">
<label>Kickoff deadline<select id="h"><option value="T-5d">5 days before</option><option value="T-1d">1 day before</option><option value="T-1h">1 hour before</option><option value="T-15m">15 minutes before</option></select></label>
<label>Market<select id="m"><option value="spread">Spread</option><option value="total">Total</option><option value="winner">Winner</option></select></label>
<label>Price selection<select id="r"><option value="strict">At or before</option><option value="ontime-first">On-time first</option><option value="nearest">Closest either side</option></select></label>
<label>Held policy<select id="n"><option value="1">Rank 1</option><option value="2">Rank 2</option><option value="3">Rank 3</option><option value="4">Rank 4</option><option value="5">Rank 5</option></select></label>
<label>Time tolerance<select id="t"><option value="all">All distances</option><option value="0">Exact second</option><option value="60">1 minute</option><option value="300">5 minutes</option><option value="900">15 minutes</option><option value="3600">1 hour</option><option value="21600">6 hours</option><option value="86400">1 day</option></select></label></section>
<section aria-live="polite"><div class="kpis" id="metrics"></div><p class="rule" id="timing"></p></section>
<div class="duo"><section><h2>Review on matched contracts</h2><h3 id="name"></h3><p class="sub" id="family"></p><p id="features"></p><p id="paired"></p><p id="stamp"></p></section>
<section><h2>Prices by distance</h2><p id="dist"></p><div class="scroll"><table><thead><tr><th>Within</th><th>Games priced</th><th>Model</th><th>Kalshi</th></tr></thead><tbody id="ladder"></tbody></table></div></section></div>
<section><h2>Fixture audit</h2><p id="limiting"></p><label>Show games<select id="filter"><option value="exceptions">Missing, outside window or ungraded</option><option value="all">Every game</option></select></label>
<div class="ex"><table><thead><tr><th>Fixture</th><th>Quote vs target</th><th>Quote time · UTC</th><th>Grade</th></tr></thead><tbody id="games"></tbody></table></div></section>
<section><h2>Definitions &amp; data</h2><p>At or before uses the latest eligible pair by the deadline. On-time first uses the first later pregame pair when the earlier search finds none. Closest either side chooses the smallest absolute difference. A later price is evaluated at its actual pregame decision clock.</p><p>Each policy keeps its rank from the full comparison as you tighten the tolerance. Exact clock alignment here measures quote timing. The model review reports native exact and market-wide certification separately. Source issue times in the export belong to original records. Retrospective rankings have their own forward record.</p>
<nav><a href="deadline-distance-summary.csv">All accuracy counts (CSV)</a><a href="deadline-distance-games.csv.gz">Every fixture and ballot (compressed CSV)</a></nav></section></main>
<script type="application/json" id="data">DATAHERE</script><script>
const data=JSON.parse(document.getElementById('data').textContent),el=id=>document.getElementById(id),limits={'0':'Exact','60':'1 min','300':'5 min','900':'15 min','3600':'1 hr','21600':'6 hr','86400':'1 day','all':'All distances'};
function time(s){if(s==='')return 'unavailable';if(s===0)return 'exact';let v=Math.abs(s);return v<60?v.toFixed(v%1?1:0)+' s':v<3600?(v/60).toFixed(1)+' min':v<86400?(v/3600).toFixed(1)+' hr':(v/86400).toFixed(2)+' days'}
function tag(name,txt){let x=document.createElement(name);x.textContent=txt;return x}
function row(values){let tr=document.createElement('tr');values.forEach(v=>tr.append(tag('td',v)));return tr}
function show(){let a=data[[el('r').value,el('h').value,el('m').value].join('/')],n=el('n').value,t=el('t').value,w=a.windows[n][t],den=w[1],k=el('metrics');
k.replaceChildren();[['Games priced',w[0]+' / '+a.fixtures],['Model correct',w[2]+' / '+den],['Kalshi correct',w[3]+' / '+den],['Model accuracy',den?(100*w[2]/den).toFixed(2)+'%':'—']].forEach(([l,v])=>{let d=tag('div',''),b=tag('b',v);b.className='big';d.append(b,tag('span',l));k.append(d)});
el('name').textContent=a.policies[n][0];el('family').textContent=a.policies[n][1];el('features').textContent=a.policies[n][2];
el('timing').textContent=w[4]+' before · '+w[5]+' exact · '+w[6]+' later pregame · '+w[9]+' outside the selected tolerance · '+w[10]+' without a pair';
el('paired').textContent='Only the model was correct on '+w[7]+' games. Only the control was correct on '+w[8]+'.';el('stamp').textContent='Original source clocks on graded rows: '+w[11]+' model / '+w[12]+' side.';
el('dist').textContent='Median absolute distance '+time(a.median)+'. The 90th percentile was '+time(a.p90)+'.';el('limiting').textContent=a.all===''?'Available evidence prices '+a.windows[n].all[0]+' of '+a.fixtures+' fixtures under this rule.':'All '+a.fixtures+' fixtures are priced when the tolerance reaches '+time(a.all)+'. Limiting fixture(s): '+a.limiting+'.';
el('ladder').replaceChildren();Object.entries(limits).forEach(([l,txt])=>{let s=a.windows[n][l];el('ladder').append(row([txt,s[0],s[2]+'/'+s[1],s[3]+'/'+s[1]]))});
let rs=a.exceptions.filter(x=>el('filter').value==='all'||x[1]===''||(t!=='all'&&Math.abs(x[1])>Number(t))||x[2]!=='Graded').sort((a,b)=>(b[1]==='')-(a[1]==='')||Math.abs(b[1])-Math.abs(a[1])||a[0].localeCompare(b[0]));
el('games').replaceChildren();rs.forEach(x=>el('games').append(row([x[0],time(x[1])+(x[1]<0?' before':x[1]>0?' after':''),x[3]||'—',x[2]])));if(!rs.length)el('games').append(row(['All fixtures qualify','—','—','—']));}
document.querySelectorAll('select').forEach(x=>x.addEventListener('change',show));show();
</script></body></html>"""


if __name__=='__main__':
    main()
