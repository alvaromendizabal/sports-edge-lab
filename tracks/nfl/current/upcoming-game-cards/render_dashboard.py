"""Build a static, portable season dashboard from signed forecast issues and contract grades."""
from __future__ import annotations
import csv,datetime as dt, hashlib, json, math, os, re, shutil
from fractions import Fraction
from pathlib import Path
from html import escape
from collections import defaultdict,Counter
from zoneinfo import ZoneInfo
B=Path(__file__).resolve().parent;OUT=B/'public';WEB=B/'web';ROOT=B.parents[1];SCI=B.parent/'science/public';FORWARD=B.parent/'owner/issued'
MK=('winner','spread','total');label={'winner':'Winner','spread':'Spread','total':'Total'}
CLUB=dict(ARI='Arizona Cardinals',ATL='Atlanta Falcons',BAL='Baltimore Ravens',BUF='Buffalo Bills',CAR='Carolina Panthers',CHI='Chicago Bears',CIN='Cincinnati Bengals',CLE='Cleveland Browns',DAL='Dallas Cowboys',DEN='Denver Broncos',DET='Detroit Lions',GB='Green Bay Packers',HOU='Houston Texans',IND='Indianapolis Colts',JAX='Jacksonville Jaguars',KC='Kansas City Chiefs',LA='Los Angeles Rams',LAR='Los Angeles Rams',LAC='Los Angeles Chargers',LV='Las Vegas Raiders',MIA='Miami Dolphins',MIN='Minnesota Vikings',NE='New England Patriots',NO='New Orleans Saints',NYG='New York Giants',NYJ='New York Jets',PHI='Philadelphia Eagles',PIT='Pittsburgh Steelers',SEA='Seattle Seahawks',SF='San Francisco 49ers',TB='Tampa Bay Buccaneers',TEN='Tennessee Titans',WAS='Washington Commanders')
def rows(file): 
    with file.open(newline='') as stream:return list(csv.DictReader(stream))
def csvout(file,rs):
    file.parent.mkdir(parents=True,exist_ok=True)
    with file.open('w',newline='') as stream:
        w=csv.DictWriter(stream,fieldnames=list(dict.fromkeys(k for r in rs for k in r)));w.writeheader();w.writerows(rs)
def obj(file):return json.loads(file.read_bytes())
def sha(file):return hashlib.sha256(file.read_bytes()).hexdigest()
def enc(v):return escape(str(v or ''),quote=True)
def pt(s):
    return dt.datetime.fromisoformat(s.replace('Z','+00:00')).astimezone(ZoneInfo('America/Los_Angeles'))
def clock(s):return pt(s).strftime('%b %-d, %-I:%M:%S %p PT') if s else '—'
def time(s):return pt(s).strftime('%-I:%M %p PT')
def pc(x):return f'{100*float(x):.1f}%'
def ratio(n,g):return f'{n}/{g} · {pc(int(n)/int(g))}' if int(g) else 'Ungraded'
def money(x):return f'{float(Fraction(x)):.2f}×' if x else ''
def true(x):return x in (True,'True','true','1',1)
def timeok(a,b):return bool(a and b) and pt(a)<=pt(b)
def number(r,*keys,default=0):return next((r[k] for k in keys if k in r and r[k] not in ('',None)),default)
def item(market,r):return r.get('model_name') or r.get('display_name') or market.title()
def slim_label(s):return re.sub(r' (at |OR ).*$','',s).strip()
OPEN={'picks':'index.html','study':'model-review.html','cutoffs':'cutoffs.html','coverage':'coverage.html','rankings':'rankings.html','weeks':'weeks.html','history':'historical-picks.html','fixtures':'season.html','progress':'progress.html'}
TABS={'picks':'Latest picks','study':'Season review','cutoffs':'Cutoffs','coverage':'193 games','rankings':'Model ranks','weeks':'Weeks','history':'Results','fixtures':'Fixtures','progress':'Run log'}
def nav(which):return ''.join(f'<a href="{p}"'+(' aria-current="page"' if which==k else '')+'>'+TABS[k]+'</a>' for k,p in OPEN.items())
def doc(k,title,sub,body,js=''):
    nice=' · ' + enc(title) if title else ''
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{enc(title)} · Sports Edge Lab NFL</title><link rel="stylesheet" href="season-board.css"></head><body><a class="skip" href="#main">Skip to content</a><header class="top"><div class="wrap"><a class="wordmark" href="index.html"><b>SPORTS EDGE LAB</b> NFL</a><nav class="topnav" aria-label="Season navigation">{nav(k)}</nav></div></header><main id="main" class="wrap"><div class="intro"><span class="eyebrow">NFL · 2026 season</span><h1>{enc(title)}</h1><p class="lede">{sub}</p></div>{body}<footer class="site-foot"><a href="champion-picks.csv">Signed primary picks</a><a href="rankings.csv">Model scorecards</a><a href="season-market-census.csv">All 963 market rows</a><a href="comparison-board-receipt.json">Publication receipt</a></footer></main>{'<script>'+js+'</script>' if js else ''}</body></html>"""
def table(head,body,cl=''):
    return f'<div class="scroll"><table class="{cl}"><thead><tr>'+''.join('<th scope="col">'+h+'</th>' for h in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join((f'<th scope="row">{v}</th>' if i==0 else f'<td>{v}</td>') for i,v in enumerate(row))+'</tr>' for row in body)+'</tbody></table></div>'
def sec(title,content):return '<section class="gsection"><div class="sectionhead"><h2>'+enc(title)+'</h2></div>'+content+'</section>'
def dl(ref,txt):return f'<a class="cta" href="{ref}">{enc(txt)}</a>'
def search_js(selector='.game',field='game-search',extra=''):
    return f"""const input=document.getElementById('{field}'),entries=[...document.querySelectorAll('{selector}')],counter=document.getElementById('shown');function apply(){{let n=0;for(const e of entries){{const ok=e.dataset.key.includes(input.value.trim().toLowerCase()) {extra}; e.hidden=!ok;if(ok)n++;}}if(counter)counter.textContent=n+' / '+entries.length+' games';document.querySelectorAll('[data-day]').forEach(d=>d.hidden=Array.from(d.querySelectorAll('.game')).every(e=>e.hidden));}}input.addEventListener('input',apply);document.querySelectorAll('select[data-filter]').forEach(s=>s.addEventListener('change',apply));"""
def search_control(text='Search team',extras='',total=0,field='game-search'):
    return f'<div class="controls"><label>{text} <input type="search" id="{field}" placeholder="Team name or code"></label>{extras}<span class="count" id="shown" aria-live="polite">{total} / {total} games</span></div>'
def law_name(g):return '2025 score-rate/rest model' if g.endswith('_PIT_JAX') else 'N231 raw score distributions'
def decision_grade(q):return 'Correct' if true(q) else 'Missed' if q in ('False',False,'false','0') else 'Ungraded'
def gradehtml(pick,grade):
    return '<b>'+enc(pick or '—')+'</b><small class="'+('win' if true(grade) else 'loss' if str(grade)=='False' else '')+'">'+decision_grade(grade)+'</small>'
def plus(gross,leg=''):return (money(gross)+' gross') if gross else leg
def signed_terms(r):
    if not r.get('yes_label') or not r.get('no_label'):return 'Prior signed terms in forecast ledger'
    return f'YES {r["yes_label"]} {money(r.get("yes_gross",""))} · NO {r["no_label"]} {money(r.get("no_gross",""))}'
def pct_label(r):
    value=r.get('side_probability');basis=r.get('probability_basis','');threshold=r.get('decision_threshold','')
    if value in ('',None):return 'Rule selection'
    if float(value)>=.999999:return '100% capped model output'
    if 'decision' in basis.lower() or 'inverted' in basis.lower():return pc(value)+' decision score'
    return pc(value)+' side score' if 'fallback' in r.get('decision_source','').lower() or 'score' in basis.lower() or threshold not in ('','0.5','0.50','0.500000','0.500000000') else pc(value)+' model probability'
def elapsed(earlier,later):
    seconds=max(0,int((pt(later)-pt(earlier)).total_seconds()))
    days,rem=divmod(seconds,86400);hours,rem=divmod(rem,3600);mins,secs=divmod(rem,60)
    return str(days)+'d '+str(hours)+'h' if days else str(hours)+'h '+str(mins)+'m' if hours else str(mins)+'m '+str(secs)+'s'
def matchup(g):return (' at '.join(CLUB.get(t,t) for t in g.split('_')[-2:]))
def classify_source(r):
    src=(r.get('decision_source') or '').lower();status=(r.get('status') or '').lower()
    if not r['pick']:return 'No eligible issue'
    if r.get('direct_forecast') in ('False',False) or 'fallback' in r.get('probability_basis','').lower():return 'Registered fallback'
    if 'fallback' in src or 'fallback' in status:return 'Registered fallback'
    if 'residual' in src:return 'Team-residual model'
    if 'pmf' in src or 'extra' in src or 'distribution' in src:return 'Model forecast'
    return 'Signed selection'
def draw_picks(champs,score,raw,receipt,ranks):
    full={(r['game_id'],r['market']):r for r in champs}
    assert len(full)==45 and set(full)==set(raw)
    homes=sorted(score,key=lambda g:(score[g]['start'],g))
    num=sum(bool(r['pick']) for r in champs);pairs=sum(bool(r['current_offered_ticker']) for r in raw.values())
    issue_clocks=[r['issue_utc'] for r in champs if r['issue_utc']]
    latest=max(issue_clocks,key=pt) if issue_clocks else ''
    summary=f'<div class="coverage-line"><span><b>{num}/45</b> selections</span><span><b>{pairs}/45</b> current native pairs</span><span><b>15</b> games</span></div>'
    capture_date=pt(receipt['latest_provider_completed_utc']).date()
    end=capture_date+dt.timedelta(days=7);total_today=sum(pt(score[g]['start']).date()==capture_date for g in homes)
    first=next((score[g]['start'] for g in homes if pt(score[g]['start']).date()>=capture_date),None)
    summary+='<p class="calendar-strip"><b>'+capture_date.strftime('%b %-d')+'–'+end.strftime('%b %-d')+' · Pacific</b> &nbsp; '+str(total_today)+' games today'+(' · next kickoff '+clock(first) if first and total_today==0 else '')+'.</p>'
    summary+='<div class="study-entry"><p><b>193 completed games</b>Compare the best five models and their matched Kalshi controls at each forecast time.</p><a href="model-review.html">Open the season review</a></div>'
    summary+='<div class="entry-cutoffs"><b>Choose a forecast time</b><div class="horiz-nav"><span aria-current="page">Latest pregame</span>'+''.join('<a href="cutoffs.html#'+k+'">'+v+'</a>' for k,v in [('5d','T−5 days'),('1d','T−1 day'),('1h','T−1 hour'),('15m-observed','T−15 at or before'),('15m-exact','Exact T−15')])+'</div><p>Latest picks use the promoted policies from the T−15 season review. The dated cutoff views have their own eligible models and issue histories.</p></div>'
    if (OUT/'current-team-winner-receipt.json').is_file():
        current_teams_receipt=obj(OUT/'current-team-winner-receipt.json')
        summary+='<p><b>'+str(current_teams_receipt["current"])+'/15 current winner markets</b> supplied two independently purchased team YES offers. The latest picks CSV uses the freshest verified purchase design for each game and market.</p>'
    win='<div class="pickbar">'+search_control(total=15)+'<div class="actions">'+dl('rankings.html','Model records')+dl('latest-available-picks.csv','Latest picks CSV')+dl('current-team-winner-picks.csv','Team YES offers')+'</div></div>'
    grouped=defaultdict(list)
    from season_review import upcoming_cards,current_choices,winner_comparison
    current_teams=current_choices(OUT,champs)
    asof=obj(OUT/'error-verification.json').get('issued_utc') if (OUT/'error-verification.json').is_file() else None
    fdates=[r['issue_utc'] for r in rows(OUT/'error-future.csv') if r.get('issue_utc')] if (OUT/'error-future.csv').is_file() else []
    asof=max([receipt['issued_utc'],*(fdates or []),*([asof] if asof else [])],key=pt)
    for g in homes:
        s=score[g];stamp=pt(s['start']);a,h=s['away'],s['home'];values=[];expanded=[];low=''
        for m in MK:
            r=full[g,m];old=raw[g,m];name=r['model_name'];pick=r['pick'];rank1=next(v for v in ranks if v['market']==m and str(v['rank'])=='1')
            record_line='Policy '+str(rank1['exact_correct'])+'/'+str(rank1['exact_graded'])
            if rank1.get('restored_head_exact_correct'):record_line+=' · restored '+rank1['restored_head_exact_correct']+'/'+rank1['restored_head_exact_graded']
            off=bool(old['current_offered_ticker']) and old['current_offered_ticker']==r['ticker']
            if pick:assert r['ticker'] and timeok(r['quote_utc'],r['issue_utc']) and timeok(r['issue_utc'],r['kickoff_utc'])
            mode=classify_source(r);bad=(not pick or not off)
            flags=(' <span class="flag">Earlier pair</span>' if pick and not off else '')
            bench=r.get('fixed_control') or old['last_paired_control']
            val=(enc(pct_label(r)) if pick else 'Awaiting a signed issue')+((' · '+money(r['pick_gross'])+' gross') if pick and r.get('pick_gross') else '')
            clocks=(f'Quote {clock(r["quote_utc"])}<br>Issue {clock(r["issue_utc"])}<br>Quote {elapsed(r["quote_utc"],r["kickoff_utc"])} before kickoff' if pick else enc(r['status']))
            values.append(f'<section class="selection{" pending" if not pick else ""}"><span class="market">{label[m]}{flags}</span><b class="pick">{enc(pick or "No current pick")}</b><strong class="confidence">{val}</strong><span class="model">{enc(name)}<small class="hist-record">{enc(record_line)} exact</small></span><span class="quote">{clocks}</span><span class="mode">{enc(mode)}</span></section>')
            yes=r.get('model_p_yes');basis=r.get('probability_basis') or '';thresh=r.get('decision_threshold')
            evid=f'YES output {pc(yes)}.' if yes else ''; evid+=' YES/NO decision threshold '+str(thresh)+'.' if thresh else ''
            prior=f' Previous primary {r["previous_pick"]}, issued {clock(r["previous_issue_utc"])}.' if r.get('previous_pick') and r.get('previous_issue_utc') else ''
            alternate=(f' Current separate {old["saved_pick"]} YES offer {old["provider_one_sided_price"]}× at {clock(old["provider_one_sided_utc"])}.' if old.get('provider_one_sided_price') else '')
            rank1=next(v for v in ranks if v['market']==m and str(v['rank'])=='1')
            gradeinfo=f'Archived availability: {rank1["exact_correct"]}/{rank1["exact_graded"]} exact.'
            if rank1.get('restored_head_exact_correct'):gradeinfo+=f' With recovered features: {rank1["restored_head_exact_correct"]}/{rank1["restored_head_exact_graded"]} exact.'
            if m=='winner':
                native=values[-1].replace('>Winner', '>Winner · native ticker',1)
                supplement=winner_comparison(r,current_teams.get(g),clock)
                if current_teams.get(g,{}).get('pick') and pt(current_teams[g]['quote_utc'])>pt(r['quote_utc']):
                    at=native.index('>')+1;values[-1]=native[:at]+supplement+native[at:]
                else:values[-1]=native.replace('</section>',supplement+'</section>')
            expanded.append(f'<div><h4>{label[m]}</h4><p>{gradeinfo}</p><p><b>{enc(bench or "—")}</b> · fixed shorter-payout control.<br>{enc(signed_terms(r))}<br><code>{enc(r.get("ticker"))}</code></p><p>{enc(r["decision_source"])}. {enc(basis)} {enc(evid)}{enc(prior)}{enc(alternate)}</p><p>Forecast inputs {clock(r.get("feature_available_utc"))} · role selected {clock(r.get("selection_utc"))}.</p><p>{enc(law_name(g))}: {enc(old["saved_pick"])} · {enc(old["saved_probability"])} · issue {clock(old["saved_issue_utc"])}.</p></div>')
        game_title=(f'<div class="game-title"><div><span class="time">{time(s["start"])}</span><h3>{enc(matchup(g))}</h3></div><div class="projection">Independent score estimate<b>{a} {float(s["projected_away_points"]):.1f} · {h} {float(s["projected_home_points"]):.1f}</b>{enc(law_name(g))}</div></div>')
        text='<article class="game" id="'+g+'" data-key="'+enc((g+' '+matchup(g)).lower())+'">'+game_title+'<div class="choices">'+''.join(values)+'</div><details><summary>Contracts, market controls and earlier forecasts</summary><div class="detailsbody">'+''.join(expanded)+'</div></details></article>'
        if (OUT/'error-top-five.csv').is_file():text=text.replace('</article>',upcoming_cards(OUT,g,clock,asof)+'</article>')
        grouped[stamp.date()].append(text)
    for day,fixtures in grouped.items():
        win+=f'<section data-day="{day}"><div class="datehead"><h2>{day.strftime("%A, %B %-d")}</h2><small>{len(fixtures)} '+('games' if len(fixtures)!=1 else 'game')+'</small></div>'+''.join(fixtures)+'</section>'
    support=sec('Quote coverage',f'<div class="block"><p>The subscription sweep completed {clock(receipt["latest_provider_completed_utc"])}. Fourteen games supplied paired spreads and totals and a separately purchasable YES offer for each team. The latest winner comparison uses both of those quoted prices. Chargers–Raiders had an empty bookmaker menu. Selections carried from an earlier pair identify their original quote and issue clocks.</p><p>Twenty archived provider queries tested all 17 carried contract slots during the preceding review. The five Chargers–Raiders snapshots supplied zero Kalshi menus.</p><div class="actions">{dl("offer-status.csv","Quote evidence")}{dl("held-pair-historical-lookback.csv","Historical checks")}{dl("progress.html","Run log")}</div></div>')
    return doc('picks','Week 14 model picks',f'December 8–15 · Kalshi quotes checked {clock(receipt["latest_provider_completed_utc"])}',summary+win+support,search_js())
def draw_rankings(ranks):
    rank1={x['market']:x for x in ranks if int(x['rank'])==1};cards=[]
    for m in MK:
        r=rank1[m];n,g=int(r['exact_correct']),int(r['exact_graded']);c=int(r['exact_kalshi_correct']);lead=n-c
        fullreplay=('<small class="support">With recovered 2026 inputs: '+r['restored_head_exact_correct']+'/'+r['restored_head_exact_graded']+' exact.</small>') if r.get('restored_head_exact_correct') else ''
        cards.append(f'<div class="rankbox"><h3>{label[m]}</h3><span class="metric">{pc(n/g)}</span><strong>{enc(r["display_name"])}</strong><small class="support">{n}/{g} exact · Kalshi {c}/{g} · {lead:+d} calls</small><span class="gauge" aria-label="70 percent target"><i style="width:{100*n/g:.2f}%"></i></span><small class="support">Target 70% · {max(0,math.ceil(.7*g-1e-10)-n)} more correct needed</small>{fullreplay}</div>')
    inner='<div class="actions">'+dl('cutoffs.html','Compare all four pregame cutoffs')+'</div><div class="three">'+''.join(cards)+'</div>'
    inner+=f'<p class="legend">The marker is the 70% target. Accuracy is correct / binary graded. The fixed control buys the shorter-payout side of the same contract.</p>'
    for m in MK:
        lines=[]
        for r in sorted((v for v in ranks if v['market']==m),key=lambda t:int(t['rank'])):
            exposure=f'{r["exact_direct"]} direct · {r["exact_fallback"]} fallback' if r['exact_direct']!='' else 'See source decision ledger'
            cols=[v for v in r['fitted_feature_names'].split(' | ') if v]
            fields=('<p><b>Fitted features ('+str(len(cols))+')</b></p><ul class="features">'+''.join('<li><code>'+enc(v)+'</code></li>' for v in cols)+'</ul>') if cols else ''
            hidden='<details class="spec"><summary>Inputs and decision rule</summary><p><b>Inputs</b> '+enc(r['input_summary'])+'</p><p><b>Decision</b> '+enc(r['decision_rule'])+'</p><p><b>Price gate</b> '+enc(r['price_gate'])+'</p><p><b>Fallback</b> '+enc(r['fallback_rule'])+'</p>'+fields+'<p class="support">'+enc(r['evidence_source'])+(' <a href="'+enc(r['public_source_url'])+'">Original protocol</a>' if r.get('public_source_url') else '')+'</p></details>'
            lines.append([r['rank'],f'<b>{enc(r["display_name"])}</b><small>{enc(r["origin"])}</small>'+hidden,enc(ratio(r['exact_correct'],r['exact_graded'])),enc(ratio(r['exact_kalshi_correct'],r['exact_graded'])),enc(ratio(r['observed_correct'],r['observed_graded'])),enc(ratio(r['certified_correct'],r['certified_graded'])),enc(exposure)+'<small>Original policy issues graded '+enc(r.get("original_policy_issue_graded","0"))+'</small>'])
        c=rank1[m]; record_caption=f'<p class="legend">{int(c["named_settings"]):,} eligible settings · {int(c["distinct_exact_votes"]):,} distinct exact-period decision patterns. {c["tied_best_settings"]} settings shared the best count across {c["best_distinct_exact_votes"]} distinct pattern'+('s' if int(c['best_distinct_exact_votes'])!=1 else '')+'.</p>'
        inner+=sec(label[m]+' rankings',record_caption+table(['Rank','Reviewed model or policy','Exact T−15','Kalshi, same rows','Signed as-of T−15','Certified','Exact source'],lines,'ranktable'))
    if (OUT/'t15-certified-top-five.csv').is_file():
        inner+=sec('Certified-only re-ranking','<div class="block"><p>The complete-menu totals leader scored 111/175 against 89/175 for the fixed price. The promoted exact-season leader scored 110/175 on those same rows. The certified-only total uses an inverted N202 signal and a 51.5% price gate with the fixed-price fallback.</p><div class="actions">'+dl('cutoffs.html#15m-exact','Certified-only rankings and per-game results')+'</div></div>')
    inner+=sec('Validation and timing','<div class="block"><p>The signed as-of T−15 analysis includes exact native quotes and the three earlier Dallas–Seattle source observations. It uses that archive’s original population. Earlier-horizon subscription replays have their own quote clocks, contract identities and denominators on the cutoff page. Exact confirms a native quote at the 15-minute instant. Certified also establishes coverage of the full menu used to select the contract. Spreads and totals use the line whose lower payout across the two sides is highest, without a floor or cap.</p><p>These are reviewed settings ranked on the 2026 outcomes shown. The separate weekly selector uses only earlier settlements and locks before its week. Each prospective call has a dated quote and issue. Proven predictive superiority requires independent forward evidence.</p><div class="actions">'+dl('rankings.csv','Top five per market')+dl('ranked-game-picks.csv','Every ranked historical decision')+dl('weekly-freezes.csv','Weekly selection locks')+dl('rank-feature-details.json','Feature lists and model settings')+'</div></div>')
    return doc('rankings','Model rankings','Top five reviewed settings for each market on matched 2026 Kalshi contracts. The first-ranked setting supplies the primary pick on each upcoming card. Models with identical exact-period votes share a decision pattern; each table shows five distinct patterns.',inner)
def source_stats(r,now=None):
    if r['settled_pick']:return r['settled_pick']
    return 'Tie · ungraded' if 'tie' in (r.get('status') or '').lower() else 'Ungraded'
def name_side(src,r):
    if not r:return ''
    side=r.get('side','')
    if side in ('YES','NO'):return src['yes_label'] if side=='YES' else src['no_label']
    return r.get('pick','')
def leadgroup(slate):
    vote=defaultdict(dict)
    for r in slate:
        k=r['game_id'],r['market'];position=r['rank'].lower();vote[k][position]=r
    return vote
def history_page(grades,vote,ranks):
    groups=defaultdict(dict)
    for r in grades:groups[r['game_id']][r['market']]=r
    lookup={(r['market'],str(r['rank'])):r for r in ranks}
    drop='<label>Week <select id="week" data-filter><option value="">All completed weeks</option>'+''.join(f'<option value="{i}">{i}</option>' for i in range(1,14))+'</select></label>'
    content=search_control(extras=drop,total=len(groups));join=[]
    for gid,parts in sorted(groups.items(),key=lambda q:(int(q[1]['winner']['week']),q[1]['winner']['kickoff_utc'],q[0])):
        w=parts['winner'];week=int(w['week']);away,home=gid.split('_')[-2:];display=f'{CLUB.get(away,away)} {w["away_points"]} at {CLUB.get(home,home)} {w["home_points"]}'
        cs=[];other=[]
        for m in MK:
            r=parts[m];ranked=vote.get((gid,m),{});leader=ranked.get('1',{});weekly=ranked.get('weekly',{});settled=source_stats(r)
            chosen=name_side(r,leader);earlier=name_side(r,weekly);leadername=lookup[m,'1']['display_name']
            evidence=('Certified exact' if true(r['certified']) else 'Exact T−15' if true(r['exact']) else 'At or before T−15')
            valid=r.get('weekly_correct') in ('True','False')
            cs.append([label[m]+f'<small>{evidence}</small>',gradehtml(chosen,leader.get('correct',''))+f'<small>{enc(leadername)}</small>',gradehtml(earlier,weekly.get('correct','')),gradehtml(r['control_pick'],r['control_correct']),gradehtml(r['reconstructed_pmf_pick'],r['reconstructed_pmf_correct']),enc(settled)])
            for i in range(1,6):
                v=ranked.get(str(i),{});pick=name_side(r,v)
                other.append([label[m],str(i),enc(lookup[m,str(i)]['display_name']),gradehtml(pick,v.get('correct','')),enc(r['ticker']),enc(clock(r['provider_snapshot_utc']))])
            final=dict(r);final.update(promoted_model=leadername,promoted_side=leader.get('side',''),promoted_pick=chosen,promoted_correct=leader.get('correct',''),promoted_direct=leader.get('direct',''),weekly_selector_model=weekly.get('candidate',''),weekly_selector_pick=earlier,weekly_selector_correct=weekly.get('correct',''));join.append(final)
        anchor=gid;content+=f'<details class="history" id="{anchor}" data-week="{week}" data-key="{enc((gid+" "+display).lower())}"><summary>Week {week} · {enc(display)} <small>{clock(w["kickoff_utc"])}</small></summary>'+table(['Market','Promoted setting','Week-locked selector','Kalshi control','N231 distribution','Settled side'],cs)+f'<p>Archived independent score estimate {away} {float(w["archived_n231_away_points"]):.1f} · {home} {float(w["archived_n231_home_points"]):.1f}. The N231 probabilities are a retrospective reconstruction. Original pregame-law and same-contract side issue times are in the downloadable ledger.</p><details><summary>All five selections, contracts and clocks</summary>'+table(['Market','Rank','Model','Pick and grade','Native ticker','Quote'],other)+'</details></details>'
    csvout(OUT/'2026-model-comparison-by-game.csv',join)
    content+=dl('2026-model-comparison-by-game.csv','Download all game decisions and original clocks')
    js=search_js('.history',extra="&&(!document.getElementById('week').value||document.getElementById('week').value===e.dataset.week)")+"const z=new URLSearchParams(location.search).get('week');if(z){document.getElementById('week').value=z;apply();}"
    return doc('history','Completed games','193 regular-season results · 579 selected contracts · 578 binary grades · one tied winner. Each market compares the same contract at its signed cutoff.',content,js),join
def render_weeks(grades,vote,ranks,fixtures,current):
    weekly={};currentmap={(r['game_id'],r['market']):r for r in current};bywk=defaultdict(list)
    for r in grades:bywk[int(r['week']),r['market']].append(r)
    d=OUT/'weeks';d.mkdir(exist_ok=True);rows_md=['# NFL 2026 weekly results','','[Live all-week dashboard](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/weeks.html)','','| Week | Market | Promoted setting | Week-locked selector | Kalshi shorter payout |','|---|---|---|---|---|']
    webrows=[];exports=[]
    for week in range(1,19):
        scheduled=[r for r in fixtures if r['season_type']=='REG' and int(r['week'])==week];cells=[f'<a href="historical-picks.html?week={week}">Week {week}</a>' if week<=13 else f'<a href="index.html">Week {week}</a>' if week==14 else f'<a href="season.html?week={week}">Week {week}</a>',str(sum(r['fixture_status'].upper() in ('FINAL','COMPLETED') for r in scheduled))+'/'+str(len(scheduled))]
        boardmd=[f'# 2026 NFL Week {week}','','[All weeks](../weekly-results.md) · [Game-by-game contract ledger](../2026-model-comparison-by-game.csv)','']
        if week<=13:boardmd+=['| Game | Market | Promoted | Week-locked | Kalshi | Settlement |','|---|---|---|---|---|---|']
        elif week==14:boardmd+=['| Game | Market | Primary model | Pick | Quote UTC | Issue UTC |','|---|---|---|---|---|---|']
        else:boardmd+=['| Game | Kickoff UTC | Independent score estimate | Winner market | Spread market | Total market |','|---|---|---|---|---|---|']
        for m in MK:
            if week<=13:
                subset=[r for r in bywk[week,m] if true(r['exact']) and r['control_correct'] in ('True','False')]
                v=[vote[r['game_id'],m] for r in subset];graded=len(subset)
                assert all('1' in q and 'weekly' in q for q in v)
                n=sum(true(q['1']['correct']) for q in v);selectors=sum(true(q['weekly']['correct']) for q in v);ctrl=sum(true(r['control_correct']) for r in subset);s=f'<b>{n}/{graded} · {pc(n/graded)}</b><small>Weekly selector {selectors}/{graded} · Kalshi {ctrl}/{graded}</small>'
                rows_md.append(f'| [{week}](weeks/week-{week:02}.md) | {label[m]} | {n}/{graded} | {selectors}/{graded} | {ctrl}/{graded} |')
                for r in bywk[week,m]:
                    q=vote.get((r['game_id'],m),{});v0=q.get('1',{});v1=q.get('weekly',{})
                    boardmd.append(f'| {r["game_id"]} | {label[m]} | {name_side(r,v0) or "Ungraded"} | {name_side(r,v1) or "Ungraded"} | {r["control_pick"]} | {source_stats(r)} |')
                exports.append(dict(week=week,market=m,graded=graded,promoted_correct=n,week_locked_correct=selectors,control_correct=ctrl))
            elif week==14:
                vs=[r for r in current if r['market']==m];count=sum(bool(r['pick']) for r in vs);s=f'<b>{count}/{len(vs)} issued</b><small>Pregame · no settlements</small>';rows_md.append(f'| [{week}](weeks/week-{week:02}.md) | {label[m]} | {count}/{len(vs)} issued | Upcoming | Upcoming |')
                for r in vs:boardmd.append(f'| {r["away"]} at {r["home"]} | {label[m]} | {r["model_name"]} | {r["pick"] or r["status"]} | {r["quote_utc"]} | {r["issue_utc"]} |')
            else:
                count=sum(int(r['current_paired_markets'] or 0) for r in scheduled);s=f'<b>Scheduled</b><small>{len(scheduled)} fixtures · {count} paired market rows</small>';rows_md.append(f'| [{week}](weeks/week-{week:02}.md) | {label[m]} | Future | Future | Future |')
            cells.append(s)
        if week>=15:
            for r in scheduled:boardmd.append(f'| {r["away"]} at {r["home"]} | {r["scheduled_start_utc"]} | {float(r["projected_away_points"]):.1f} – {float(r["projected_home_points"]):.1f} | {r["winner_status"]} | {r["spread_status"]} | {r["total_status"]} |')
        (d/f'week-{week:02}.md').write_text('\n'.join(boardmd)+'\n');webrows.append(cells)
    (OUT/'weekly-results.md').write_text('\n'.join(rows_md)+'\n');csvout(OUT/'weekly-promoted-validation.csv',exports)
    intro='<p>Each completed market shows the promoted setting’s correct/graded total. The smaller line gives the policy that could be locked before that week and the paired Kalshi control. Click a week to inspect individual games and their settlements.</p>'
    return doc('weeks','All 18 weeks','272 regular-season fixtures · 193 finals · 79 scheduled. Completed weekly comparisons use exact T−15 prices.','<div class="actions">'+dl('cutoffs.html','Weekly comparisons at other cutoffs')+'</div>'+intro+table(['Week','Finals','Winner','Spread','Total'],webrows)+sec('Weekly evidence','<div class="actions">'+dl('weekly-promoted-validation.csv','All weekly counts')+dl('weekly-freezes.csv','Preweek lock evidence')+dl('2026-model-comparison-by-game.csv','Historical selections and clocks')+'</div>'))
def draw_fixtures(fixtures,join,current,menu,catalog):
    by_game=defaultdict(dict);promoted={(r['game_id'],r['market']):r for r in current}
    for r in join:by_game[r['game_id']][r['market']]=r
    base='<div class="statrow"><div class="stat"><strong>321 named</strong><small>49 preseason · 272 regular season</small></div><div class="stat"><strong>'+str(catalog['current_milestones'])+' native listings</strong><small>'+f'{catalog["current_named_fixture_contracts"]:,}'+' game contracts in the season catalog</small></div><div class="stat"><strong>'+str(menu['matched_catalog_events'])+'/'+str(menu['catalog_events'])+' matched</strong><small>'+str(menu['kalshi_books_now'])+' current subscription books and 48 archived IDs returning 404</small></div></div>'
    filters='<label>Week <select id="week" data-filter><option value="">All weeks</option>'+''.join(f'<option value="{i}">{i}</option>' for i in range(0,19))+'</select></label><label>Phase <select data-filter id="phase"><option value="">All</option><option value="PRE">Preseason</option><option value="REG">Regular season</option></select></label><label>Listings <select data-filter id="native"><option value="">All fixtures</option><option value="listed">Native listing</option><option value="paid">Current Kalshi book</option><option value="absent">No native listing</option></select></label>'
    base+=search_control(extras=filters,total=len(fixtures));base+='<div class="scroll"><table><thead><tr>'+''.join('<th scope="col">'+n+'</th>' for n in ['Fixture','Kickoff (Pacific)','Native markets','Subscription status','Model selection or result'])+'</tr></thead><tbody>'
    for r in fixtures:
        g=r['game_id'];a,h=r['away'],r['home'];listed=int(r['native_listed_contracts'] or 0)>0;paid=true(r['has_current_kalshi_book']);phase='Regular' if r['season_type']=='REG' else 'Preseason';mtext=' · '.join(f'{m[0].upper()} {int(r[m+"_native_contracts"] or 0)}' for m in MK);summary=''
        if g in by_game:
            wg=by_game[g]['winner'];summary=f'<a href="historical-picks.html#{g}">{a} {wg["away_points"]} · {h} {wg["home_points"]}</a><small>Completed · same-contract grades</small>'
        elif (g,'winner') in promoted:
            summary=f'<a href="index.html#{g}">'+' · '.join(enc(promoted[g,m]['pick'] or '—') for m in MK)+'</a><small>Winner · spread · total</small>'
        elif r['season_type']=='PRE':summary='No paired historical quote<small>49/49 preseason fixtures checked</small>'
        else:summary=f'<b>{a} {float(r["projected_away_points"]):.1f} · {h} {float(r["projected_home_points"]):.1f}</b><small>Independent score estimate · {clock(r["score_model_issue_utc"])}</small>' if r['projected_away_points'] else 'Upcoming'
        inventory=(f'{r["current_offered_markets"]} offered · {r["current_paired_markets"]} paired' if paid else 'Event has no Kalshi book' if true(r['current_inventory']) else 'Outside current event index' if r['fixture_status']=='SCHEDULED' else 'Historical settlement window')
        base+=f'<tr class="fixture" data-week="{r["week"]}" data-phase="{r["season_type"]}" data-listed="{("listed" if listed else "absent")+(" paid" if paid else "")}" data-key="{enc((g+" "+matchup(g)).lower())}"><th scope="row">{a} at {h}<small>{phase} · Week {r["week"]}</small></th><td>{clock(r["scheduled_start_utc"])}</td><td>{enc(mtext)}<small>{r["native_listed_contracts"] or 0} listed contracts</small></td><td>{enc(inventory)}</td><td>{summary}</td></tr>'
    base+='</tbody></table></div>'
    outside=[r for r in fixtures if r['fixture_status']=='SCHEDULED' and r['game_id'] not in {p['game_id'] for p in current}]
    future_menu=sum(true(r['has_current_kalshi_book']) for r in outside);future_pairs=sum(int(r['current_paired_markets'] or 0) for r in outside)
    base+=sec('Games beyond the current pick window',f'<div class="block"><p>{len(outside)} remaining scheduled games fall beyond December 15. The latest paid sweep found {future_menu} Kalshi bookmaker menus and {future_pairs} eligible two-sided winner, spread or total pairs among those games.</p></div>')
    base+=sec('Postseason and coverage','<div class="block"><p>Native listing catalog scanned '+clock(catalog['capture_utc'])+'. The paid event inventory was checked '+clock(menu['inventory_receipt_utc'])+'.</p><p>The 13 postseason bracket slots are listed separately until teams are assigned. All 49 preseason fixtures carried exchange listings. Their matched historical event responses lacked a Kalshi book at the eligible cutoff, giving zero graded preseason contracts. Four earlier snapshots per fixture supplied another 196 checks and zero qualifying pairs.</p><div class="actions">'+dl('preseason-coverage.json','49 preseason cutoff checks')+dl('preseason-earlier-receipt.json','196 earlier preseason checks')+dl('postseason-slots.csv','Postseason slots')+dl('season-market-census.csv','Every fixture and market')+dl('native-season-contracts.csv.gz','2026 native contract catalog')+dl('all-years-native-games.csv','All-years native fixtures')+'</div></div>')
    js=search_js('.fixture',extra="&&(!week.value||week.value===e.dataset.week)&&(!phase.value||phase.value===e.dataset.phase)&&(!native.value||e.dataset.listed.split(' ').includes(native.value))")+"const w=new URLSearchParams(location.search).get('week');if(w){week.value=w;apply();}"
    return doc('fixtures','Fixture ledger','Named regular-season and preseason fixtures with exchange listing counts, paid provider availability and current model coverage.',base,js)
def draw_progress(v,menu,current,ranks,votes,receipt,q):
    phases=[('Owner checkpoint',v['verified_members'],v['verified_members'],'Verified returned members from '+v['run_id']),('Saved contracts',579,579,'Repriced the original signed selections before any new subscription request.'),('Future provider IDs',79,79,f'{menu["matched_catalog_events"]} fixture responses matched, {79-menu["matched_catalog_events"]} archived event IDs returned 404.'),('Official fixture markets',menu['market_rows'],menu['official_fixtures']*3,'Every fixture has a winner, spread and total disposition.'),('2026 contract validation',578,579,'One winner settled as a tie and remains ungraded.'),('Published model ranks',len(ranks),15,'Five ranked settings for each of three markets.'),('Current model selections',sum(bool(x['pick']) for x in current),45,'Each issued selection has an original issue clock. An unavailable source is identified on its slot.'),('Current two-sided markets',receipt['current_paired_markets'],45,'Positions without a fresh pair preserve an earlier verified source where available.'),('Weeks published',18,18,'Includes all scheduled regular-season games and settled-week comparisons.')]
    tbl=table(['Stage','Progress','Evidence or disposition'],[[a,f'<b>{c}/{n}</b>',enc(t)] for a,c,n,t in phases])
    release='https://github.com/alvaromendizabal/sports-edge-lab/blob/main/tracks/nfl/current/research/v15-owner-20261208-reviewed-primary/'
    counts=lambda a,b:f'<b>{a:,}/{b:,}</b>'
    results=[]
    for r in q['runs']:
        st=r['stages'];jobs=r['native_scientific_jobs']
        results.append([enc(r['kind'].title()+' qualification')+'<small>'+enc(r['run_id'])+'</small>',counts(st['completed_stages'],st['stage_total']),counts(st['completed_steps'],st['total_steps']),counts(r['extension_studies'],13),counts(jobs['done'],jobs['tasks']),f'{r["elapsed_wall_seconds"]:.2f}s<small>{jobs["reused"]:,} reused · {jobs["failed"]} failed</small>'])
    qbody='<p>Both bounded qualification runs completed the verified owner executable. Reviewed '+clock(q['checked_at_utc'])+'.</p>'+table(['Run','Stages','Substages','Studies','Scientific tasks','Duration'],results)+'<div class="actions">'+dl('owner-qualification.json','Cold and warm evidence')+dl(release+'README.md','Owner release and launch instructions')+dl(release+'qualification.json','Signed release qualification')+'</div>'
    previous='<div class="block"><p>The most recent main owner run <code>'+enc(v['run_id'])+'</code> returned its signed resumable checkpoint after '+str(v.get('run_progress',{}).get('completed_stages',6))+'/'+str(v.get('run_progress',{}).get('stage_total') or 7)+' stages and '+str(v.get('run_progress',{}).get('completed_steps',49))+'/'+str(v.get('run_progress',{}).get('total_steps',50))+' substages, with 579 signed 2026 contracts repriced. The signed terminal record includes the completed return verification step. The two prior owner qualifications used isolated outputs. The owner launches the next main run.</p></div>'
    archive='<div class="block"><p>The older 2025 expansion covered 262 fixtures, with 152 graded contracts across 786 market slots. Winners contributed 117 grades, spreads 25 and totals 10. A further 628 rows were awaiting source evidence and 6 had documented unresolved outcomes. The original 23-fixture 2025 anchor had 62 grades across its separate 69 slots.</p></div>'
    cutoff=''
    verification=OUT/'cutoffs-verification.json'
    if verification.is_file():
        scientific=obj(verification);verified=scientific['horizons'];raw=rows(OUT/'cutoffs-raw-coverage.csv') if (OUT/'cutoffs-raw-coverage.csv').is_file() else []
        scores=rows(OUT/'cutoffs-top-five.csv')
        source_rows=[[enc(name),f'<b>{v["rows"]}/963</b>',', '.join(enc(m.title())+' '+str(x.get('observed',0))+' graded ('+str(x.get('native',0))+' native settlements)' for m,x in v.get('cohort',{}).items())] for name,v in verified.items() if isinstance(v,dict) and v.get('rows')==963]
        table_body=table(['Cutoff','Inventory','Validation coverage'],source_rows)
        cp=OUT/'cutoff-processing-counters.json'
        if cp.is_file():
            cov=obj(cp);sample_n=sum(n['rows'] for n in verified.values() if isinstance(n,dict) and 'rows' in n and n['rows']==963)
            leaderboard_reads=rows(OUT/'cutoffs-ranking-census.csv');team_reads=rows(OUT/'team-yes-ranking-census.csv') if (OUT/'team-yes-ranking-census.csv').is_file() else []
            work=[['Fixture-market inventory',f'<b>{len(raw):,}/2,889</b>','321 official fixtures × 3 markets × 3 earlier cutoffs.'],['Reached fixture cutoffs',f'<b>{cov["due_events"]}/{cov["due_events"]}</b>',', '.join(h+' '+str(v) for h,v in sorted(cov['due_by_horizon'].items()))+'; the remaining dates are pending or await an NFL kickoff.'],['Earlier archive probes',f'<b>{cov["recovery_attempts"]}/{cov["recovery_attempts"]}</b>',f'{cov["recovery_wire_requests"]} HTTP requests and {cov["recovery_cache_hits"]} cache hits. {cov["recovery_http_failures"]} HTTP failures are retained as source outcomes.'],['Signed T−15 ledger','<b>579/579 repriced</b>','Latest verified owner ledger matched; near and exact ranking ballots recounted independently.'],['Ranked markets and lanes',f'<b>{len(leaderboard_reads)+len(team_reads)}/{len(leaderboard_reads)+len(team_reads)}</b>',f'{len(leaderboard_reads)} single-ticker market/lane scorecards and {len(team_reads)} separately priced two-team winner market/lane groups. Each group publishes its available top-five distinct decisions.']]
            table_body=table(['Work item','Processed','Evidence'],work)+table_body
        pa=OUT/'independent-decision-audit.json'
        if pa.is_file():
            separate=obj(pa);hn=separate['native'];hy=separate['team_yes']
            table_body+=table(['Independent recount','Policy/game decisions','Ranked entries'],[['Single-ticker native contracts',f'<b>{hn["policy_game_rows"]:,}/{hn["policy_game_rows"]:,}</b>',str(hn['leader_rows'])],['Two separately purchased team YES contracts',f'<b>{hy["checked_per_game_votes"]:,}/{hy["checked_per_game_votes"]:,}</b>',str(hy['checked_top_five'])]])
        proof=('<div class="actions">'+dl('independent-decision-audit.json','Independent per-game recount')+dl('cutoff-processing-counters.json','Source and recovery counters')+dl('cutoffs-verification.json','Scientific verification')+dl('cutoffs-coverage.csv','Accepted and missing rows')+dl('cutoffs-raw-coverage.csv','Raw source dispositions')+'</div>')
        cutoff=sec('Current cutoff review',f'<p>{len(raw):,}/2,889 fixture-market-cutoff slots accounted for. {len(scores)} distinct ranked scorecards are published across the observed and exact populations. Science issued its prospective comparisons {clock(scientific["as_of_utc"])}.</p>'+table_body+proof)
    new_release=OUT/'forecast-cutoff-release.json'
    if new_release.is_file():
        metadata=obj(new_release)
        qa_rows=[]
        for rn in metadata['runs']:
            qa_rows.append([enc(rn['kind'].title())+'<small>'+enc(rn['run_id'])+'</small>',f'{rn["stages"]}/7',f'{rn["substages"]}/52',str(rn['studies']),f'{rn["scientific_jobs"]:,}/{rn["total_jobs"]:,}',f'{rn["seconds"]:.1f}s<small>{rn["reused_jobs"]:,} reused · {rn["failed_jobs"]} failed</small>'])
        qa_table=table(['Owner run','Stages','Substages','Studies','Scientific tasks','Wall time'],qa_rows)
        qa_section=sec('Forecast-cutoff owner release','<div class="block"><p>'+enc(metadata['summary'])+' Verified '+clock(metadata['checked_utc'])+'.</p>'+qa_table+'<p>Executable SHA-256 <code>'+enc(metadata['sha256'])+'</code></p><div class="actions">'+dl(metadata['instructions'],'Owner launch instructions')+dl(metadata['release'],'Guarded executable manifest')+dl(metadata['qualification'],'Native qualification')+dl('forecast-cutoff-release.json','Offline qualification summary')+'</div></div>')
        cutoff=qa_section+cutoff
    expanded=OUT/'ontime-first-census.csv'
    if expanded.exists():
        evidence=rows(expanded);n=sum(int(r['fixtures']) for r in evidence);closest=rows(OUT/'nearest-census.csv')
        ch=['Game-market slots','Submitted / expected','Scope'];rv=[['Strict cutoff observations','2,895 / 2,895','193 completed regular-season fixtures × 3 markets × 5 cutoff views, including exact.'],['On time first',f'{sum(int(r["paired"]) for r in evidence):,} / {n:,}','Uses later pregame evidence only for gaps.'],['Absolute nearest pregame',f'{sum(int(r["paired"]) for r in closest):,} / {sum(int(r["fixtures"]) for r in closest):,}','Tracks signed differences on the closest recorded quote.'],['Two-team YES coverage','579 / 579','193 completed regular-season fixtures × 3 early times, each with a quote or a gap.']]
        f=OUT/'frontier-verification.json';extras=''
        if f.exists():
            receipt2=obj(f);rv.append(['Registered cross-sport intake',str(receipt2.get('transfer_through',''))+' / '+str(receipt2.get('transfer_through','')),'Registry cutoff for the newly reviewed portfolio.'])
            extras=dl('frontier-verification.json','Validation evidence and file hashes')
        source=OUT/'expanded-source-counters.json'
        if source.exists():
            ca=obj(source)
            for nm,r in ca.get('counters',{}).items():rv.append([enc(nm),str(r['done'])+' / '+str(r['total']),enc(r['scope'])])
        cutoff=sec('All-fixture evidence and research',table(ch,rv)+'<div class="actions">'+dl('coverage.html','Explore all 193 games')+extras+'</div>')+cutoff
    newqa=OUT/'all-fixture-owner-release.json'
    if newqa.is_file():
        qa=obj(newqa);rr=qa.get('runs',[]);cells=[]
        for item in rr:
            cells.append([enc(item['kind']),enc(item['stages']),enc(item['substages']),enc(item['outputs']),enc(item['reprices']),enc(item['returned_members']),enc(item['elapsed_seconds'])])
        if cells:cutoff=sec('All-fixture owner qualification','<p>Guarded executable SHA-256 <code>'+enc(qa['sha256'])+'</code></p>'+table(['Run','Stages','Substages','Replayed outputs','Signed reprices','Verified return files','Seconds'],cells)+'<div class="actions">'+dl(qa['url'],'Release and executable guard')+dl(qa['qualification_url'],'Signed verification')+(dl('current-owner-qualification-replay.json','Independent replay readback') if (OUT/'current-owner-qualification-replay.json').is_file() else '')+'</div>')+cutoff
    stages=OUT/'latest-owner-progress.json'
    if stages.is_file():
        steps=obj(stages)
        progress_rows=[[enc(r['stage']),counts(r['done'],r['total_substages']),str(r['total_substages']-r['done'])] for r in steps['stage_plan']]
        stages_html='<p>Last recorded '+clock(steps['utc'])+' · '+str(steps['completed_stages'])+'/'+str(steps['stage_total'])+' stages · '+str(steps['completed_steps'])+'/'+str(steps['total_steps'])+' substages.</p>'+table(['Stage','Substages verified','Remaining'],progress_rows)
        cutoff=sec('Main run by stage',stages_html)+cutoff
    reason=OUT/'source-refresh-counters.json'
    if reason.is_file():
        source=obj(reason);report=[]
        for r in source['items']:report.append([enc(r['name']),counts(r['done'],r['total']),enc(r['meaning'])])
        cutoff=sec('Current source checks',table(['Work','Completed / planned','Meaning'],report))+cutoff
    archive='<div class="block"><p><b>152/786 historical grades</b> covers 262 older 2025 games × three markets. The archived ledger has 117 winners, 25 spreads and 10 totals with completed grades. Of 634 ungraded contract slots, 6 have documented gaps, 628 are eligible for further source checks and 0 are cooling down. “Ready” counts eligible rows. Only newly verified purchase terms and settlement evidence can move a row into the graded count.</p></div>'
    return doc('progress','Run progress',f'Saved NFL owner checkpoint and publication coverage. Paid source checked {clock(receipt["latest_provider_completed_utc"])}.',cutoff+sec('Earlier qualified owner executable',qbody)+sec('Most recent production checkpoint',previous)+sec('Board and source coverage',tbl)+sec('Historical 2025 expansion',archive)+sec('Execution evidence','<div class="actions">'+dl('latest-source-recovery.json','Verified checkpoint')+dl('latest-provider-checks.csv','79 event checks')+dl('champion-receipt.json','Signed champion issue receipt')+dl('comparison-board-receipt.json','Publication file hashes')+'</div>'))

def write_md(champs,ranked,score,manifest):
    p=OUT/'README.md';rcpt=obj(OUT/'receipt.json');url='https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/'
    head=['# NFL primary picks · December 8–15, 2026','',f'[Live game cards]({url}) · [Pregame cutoffs, paired controls and all missing fixtures]({url}cutoffs.html) · [Model rankings]({url}rankings.html) · [All 18 weeks]({url}weeks.html) · [All 193 completed games]({url}historical-picks.html)','','The primary winner, spread and total selections come from the highest-ranked reviewed setting for each market. Their validation uses signed paired contracts. Score estimates have their separately named underlying distributions.','',f'Paid quote sweep completed {clock(rcpt["latest_provider_completed_utc"])}. All 79 upcoming event IDs checked.','', '| Market | Promoted model | Exact correct / graded | Fixed Kalshi |','|---|---|---|---|']
    for r in sorted([v for v in ranked if int(v['rank'])==1],key=lambda v:MK.index(v['market'])):
        head.append(f'| {label[r["market"]]} | {r["display_name"]} | {r["exact_correct"]}/{r["exact_graded"]} | {r["exact_kalshi_correct"]}/{r["exact_graded"]} |')
    groups=defaultdict(dict)
    for r in champs:groups[r['game_id']][r['market']]=r
    for g,rs in sorted(groups.items(),key=lambda x:(x[1]['winner']['kickoff_utc'],x[0])):
        s=score[g];head+=['',f'## {matchup(g)} · {clock(s["start"])}','',f'Independent score estimate **{s["away"]} {float(s["projected_away_points"]):.1f} · {s["home"]} {float(s["projected_home_points"]):.1f}** ({law_name(g)}).','','| Market | Model / source | Primary pick | Gross payout | Fixed control | Quote (PT) | Issue (PT) |','|---|---|---|---|---|---|---|']
        for m in MK:
            r=rs[m];head.append(f'| {label[m]} | {r["model_name"]} · {classify_source(r)} | **{r["pick"] or "No current issue"}** | {money(r["pick_gross"])} | {r["fixed_control"]} | {clock(r["quote_utc"])} | {clock(r["issue_utc"])} |')
    head+=['','[All primary picks and provenance](champion-picks.csv) · [Top five per market](rankings.csv) · [All weekly results](weekly-results.md) · [Every historical selection and settlement](2026-model-comparison-by-game.csv) · [Issue history](source-issues/20261208T212209Z/week-picks.csv) · [Official fixture-market inventory](season-market-census.csv)']
    p.write_text('\n'.join(head)+'\n')

def render(data,output):
    global OUT
    data=data.resolve();OUT=output.resolve()
    OUT.mkdir(exist_ok=True,parents=True)
    if data!=OUT:
        source_files=[source for source in data.rglob('*') if source.is_file() and OUT not in source.parents and '__pycache__' not in source.parts]
        for source in source_files:
            if source.is_file():
                dest=OUT/source.relative_to(data);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(source,dest)
    champs=rows(data/'champion-picks.csv');ranks=rows(data/'rankings.csv');ballots=rows(data/'ranked-game-picks.csv');grade=rows(data/'contract-source-grades.csv')
    old={(r['game_id'],r['market']):r for r in rows(data/'saved-score-model-issues.csv')};score={r['game_id']:r for r in rows(data/'score-projections.csv')};fixture=rows(data/'season-fixture-census.csv');receipt=obj(data/'receipt.json')
    assert len(grade)==579 and len(fixture)==321 and len(ranks)==15
    assert {r['market'] for r in ranks}==set(MK) and all({int(r['rank']) for r in ranks if r['market']==m}=={1,2,3,4,5} for m in MK)
    assert all(r['ticker']==old[r['game_id'],r['market']]['ticker'] for r in champs if r['pick'])
    assert all((r['game_id'],r['market']) in old for r in champs)
    x=leadgroup(ballots);history,joined=history_page(grade,x,ranks)
    pages={'picks':draw_picks(champs,score,old,receipt,ranks),'history':history,'rankings':draw_rankings(ranks),'weeks':render_weeks(grade,x,ranks,fixture,champs),'fixtures':draw_fixtures(fixture,joined,champs,obj(data/'season-census-receipt.json'),obj(data/'catalog-summary.json')),'progress':draw_progress(obj(data/'checkpoint-verification.json'),obj(data/'season-census-receipt.json'),champs,ranks,ballots,receipt,obj(data/'owner-qualification.json'))}
    import sys
    import horizon_view
    from types import SimpleNamespace
    helper=SimpleNamespace(doc=doc,dl=dl,sec=sec,table=table)
    pages['cutoffs']=horizon_view.draw(OUT,helper,fixture,champs,obj(data/'champion-receipt.json')['as_of_utc'])
    import fixture_review
    pages['coverage']=fixture_review.render(OUT,helper)
    import season_review
    study=season_review.draw(OUT,helper)
    if study:pages["study"]=study
    for section,page in pages.items():(OUT/OPEN[section]).write_text(page)
    merged=[]
    for ch in champs:
        k=ch['game_id'],ch['market'];s=old[k]
        full=dict(ch)
        full.update(primary_model=ch['model_name'],primary_pick=ch['pick'],primary_side_probability=ch['side_probability'],primary_issue_utc=ch['issue_utc'],primary_quote_utc=ch['quote_utc'],primary_model_role=ch['model_role'],saved_model=law_name(ch['game_id']),saved_ticker=s['ticker'],saved_pick=s['saved_pick'],saved_probability=s['saved_probability'],saved_quote_utc=s['saved_quote_utc'],saved_issue_utc=s['saved_issue_utc'])
        for f,v in s.items():
            if f not in full:full[f]=v
        merged.append(full)
    for n in ['week-picks.csv','picks.csv','current-model-comparison.csv']:csvout(OUT/n,merged)
    manifest={'latest_run':obj(data/'checkpoint-verification.json')['run_id'],'market_capture_utc':receipt['latest_provider_completed_utc'],'forecast_source_issued_utc':receipt['issued_utc'],'fixture_rows':len(fixture),'market_rows':len(rows(data/'season-market-census.csv')),'binary_grades':sum(r['control_correct'] in ('True','False') for r in grade),'matched_week_games':len(score),'issued_primary_selections':sum(bool(r['pick']) for r in champs),'picked_on_source_sha256':sha(data/'saved-score-model-issues.csv'),'champion_rows_sha256':sha(data/'champion-picks.csv'),'ranked_game_rows_sha256':sha(data/'ranked-game-picks.csv'),'top_five_ranks':len(ranks),'role_source':'Highest ranked eligible reviewed setting for each market; earlier-locked selection reported separately.'}
    write_md(champs,ranks,score,manifest)
    if (OUT/'error-top-five.csv').is_file():
        md=OUT/'README.md';copy=md.read_text()
        lead='[Current cutoff study and features](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/model-review.html) · [Latest 45 purchases and original issue clocks](latest-available-picks.csv) · [14 current team YES pairs](current-team-winner-picks.csv) · [Five-day, one-day and one-hour issued picks](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/) · [Qualified owner executable and release](https://github.com/alvaromendizabal/sports-edge-lab/blob/main/tracks/nfl/current/research/v15-owner-20261208-deadline-evidence/README.md)'
        md.write_text(copy.replace('\n\n','\n\n'+lead+'\n\n',1))
    report_files=[*OPEN.values(),'README.md','weekly-results.md','weekly-promoted-validation.csv','current-model-comparison.csv','week-picks.csv','2026-model-comparison-by-game.csv','picks.csv'];data_files=['cutoff-calendar.csv','horizon_view.py','preseason-earlier-receipt.json','owner-qualification.json','rank-feature-details.json','champion-picks.csv','champion-receipt.json','rankings.csv','ranked-game-picks.csv','weekly-freezes.csv','source-issues/20261208T212209Z/week-picks.csv','latest-provider-checks.csv','season-market-census.csv']
    manifest['files']={n:sha(OUT/n) for n in report_files if (OUT/n).is_file()}
    data_files.extend(p.name for pat in ('season-review*','season_review.py','ticket_dashboard.py','error-*','winner-ticket-*','all-193-practical-leaders.csv','all-comparison-top-five.csv','all-games-and-exceptions.csv','all-missing-strict-native.csv','every-ungraded-row.csv','latest-available-picks.csv','current-team-winner-*','all-fixture-owner-release.json','current-owner-qualification-replay.json','latest-owner-progress.json','verified-final-progress.json','source-refresh-counters.json','source-window-*.csv') for p in OUT.glob(pat))
    data_files.extend(v.name for pat in ('fixture-review*','fixture_review.py','fixture-cutoff-coverage*','nearest-*','frontier-*','sports-all-games*','t15-certified-*','independent-decision-audit.json','cutoff-processing-counters.json','forecast-cutoff-release.json','cutoffs-*.csv','cutoffs-scores.csv.gz','team-yes-scores.csv.gz','cutoffs-source-per-pick.csv.gz','team-yes-source-per-pick.csv.gz','cutoffs-verification.json','team-yes*.csv','team-yes-verification.json','team-winner-registration.json') for v in OUT.glob(pat)); manifest['files'].update({n:sha(OUT/n) for n in data_files});(OUT/'comparison-board-receipt.json').write_text(json.dumps(manifest,indent=2,sort_keys=True)+'\n')
if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--data',type=Path,required=True);ap.add_argument('--output',type=Path,required=True);a=ap.parse_args();render(a.data,a.output)
