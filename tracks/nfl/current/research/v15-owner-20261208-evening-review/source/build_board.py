"""Render NFL game cards, fixed-fixture validation and a weekly ledger."""
import argparse
import csv
import json
import math
import re
from collections import defaultdict
from datetime import datetime
from fractions import Fraction
from html import escape
from itertools import groupby
from pathlib import Path
from zoneinfo import ZoneInfo

PT=ZoneInfo('America/Los_Angeles')
MARKETS=('winner','spread','total')
NAMES=dict(x.split('|') for x in ('ARI|Arizona Cardinals;ATL|Atlanta Falcons;BAL|Baltimore Ravens;BUF|Buffalo Bills;CAR|Carolina Panthers;CHI|Chicago Bears;CIN|Cincinnati Bengals;CLE|Cleveland Browns;DAL|Dallas Cowboys;DEN|Denver Broncos;DET|Detroit Lions;GB|Green Bay Packers;HOU|Houston Texans;IND|Indianapolis Colts;JAX|Jacksonville Jaguars;KC|Kansas City Chiefs;LA|Los Angeles Rams;LAC|Los Angeles Chargers;LV|Las Vegas Raiders;MIA|Miami Dolphins;MIN|Minnesota Vikings;NE|New England Patriots;NO|New Orleans Saints;NYG|New York Giants;NYJ|New York Jets;PHI|Philadelphia Eagles;PIT|Pittsburgh Steelers;SEA|Seattle Seahawks;SF|San Francisco 49ers;TB|Tampa Bay Buccaneers;TEN|Tennessee Titans;WAS|Washington Commanders').split(';'))
DEAD={'T-5d':'At or before 5 days','T-1d':'At or before 1 day','T-1h':'At or before 1 hour','T-15m at/before':'Latest at or before 15 minutes','T-15m exact':'Exactly 15 minutes','T-15m certified':'Exact, certified menu'}
SHORT={'winner':'Team residuals','spread':'Confidence-gated Huber/Ridge','total':'Reversed Extra Trees'}
def esc(s):return escape(str(s),quote=True)
def tm(s,fmt='%b %-d, %-I:%M:%S %p'):
    return datetime.fromisoformat(s.replace('Z','+00:00')).astimezone(PT).strftime(fmt) if s else 'Time pending'
def rows(p):
    with p.open(newline='') as f:return list(csv.DictReader(f))
def pct(c,n):
    return f'{int(c)*100/int(n):.2f}%' if int(n) else 'Unavailable'
def pretty(s):
    def sub(m):
        value=Fraction(m.group(1))
        return (f'{float(value):+g}' if not s.startswith(('Over','Under')) else f'{float(value):g}')
    return re.sub(r'(?<= )([+-]?\d+/\d+)$',sub,s)
def tbl(head,body):
    return '<div class="tablebox"><table><thead><tr>'+''.join('<th scope="col">'+esc(k)+'</th>' for k in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(v)+'</td>' for v in r)+'</tr>' for r in body)+'</tbody></table></div>'
def link(target,label):
    return f'<a href="{esc(target)}">{esc(label)}</a>'
def opts(values,default=None):
    return ''.join(f'<option value="{esc(k)}"'+(' selected' if k==default else '')+'>'+esc(v)+'</option>' for k,v in values)
def h2(v,sec=''):
    return f'<div class="sectionhead"><h2>{esc(v)}</h2><div class="actions">{sec}</div></div>'
def countscore(v):return str(v).lower()=='true'

def build(args):
    site,cur,validation,out=args.previous,args.current,args.validation,args.output
    def get(n):return rows((validation/n) if (validation/n).is_file() else args.baseline/n)
    live=rows(cur/'latest-available-picks.csv')
    extra={r['game_id']:r for r in rows(args.extra)} if args.extra else {}
    winners=rows(cur/'champion-picks.csv')
    champion={(r['game_id'],r['market']):r for r in winners}
    liveby=defaultdict(dict)
    for r in live:liveby[r['game_id']][r['market']]=r
    scores={r['game_id']:r for r in rows(site/'all-upcoming-score-projections.csv')}
    final={r['game_id']:r for r in rows(site/'historical-picks.csv')}
    fx=[r for r in rows(site/'season-fixture-census.csv') if r['season_type']=='REG']
    assert len(fx)==272 and len(final)==193 and len(liveby)==15 and len(scores)==79
    allg=get('all-games-and-exceptions.csv'); ranks=get('top-five-with-features.csv')
    leaders=get('market-leaders.csv'); practical=get('all-193-practical-leaders.csv')
    groups=defaultdict(list); ranksby=defaultdict(list); lmap={}
    for r in allg:groups[r['deadline'],r['market']].append(r)
    for r in ranks:ranksby[r['reported_deadline'],r['market']].append(r)
    sets={};control_ledger=[]
    for r in leaders:
        key=r['deadline'],r['market']; g=groups[key]; assert len({s['game_id'] for s in g})==len(g)==193
        elig=[s for s in g if s['grade']=='Graded']
        assert (len(elig),sum(countscore(s['correct']) for s in elig),sum(countscore(s['control_correct']) for s in elig))==(int(r['graded']),int(r['correct']),int(r['kalshi_correct'])),key
        assert len(ranksby[key])==5 and ranksby[key][0]['correct']==r['correct'],key
        lmap[key]=r;sets[key]={x['game_id'] for x in elig}
    for d in DEAD:
        shared=set.intersection(*(sets[d,m] for m in MARKETS))
        exhaustive=set.intersection(*(sets[h,m] for h in DEAD if h!='T-15m certified' for m in MARKETS))
        for label,common in [('All three markets at this horizon',shared),('All three markets at each strict horizon',exhaustive)]:
            for m in MARKETS:
                elig=[r for r in groups[d,m] if r['game_id'] in common and r['grade']=='Graded']
                control_ledger.append(dict(cohort=label,deadline=d,market=m,graded=len(elig),correct=sum(countscore(x['correct']) for x in elig),control_correct=sum(countscore(x['control_correct']) for x in elig)))
    out.mkdir(parents=True,exist_ok=True)
    with (out/'common-fixture-check.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,control_ledger[0]);w.writeheader();w.writerows(control_ledger)
    pages=[]
    capture=json.loads(args.capture.read_text());receipt=json.loads((cur/'issue-verification.json').read_text())
    start=tm(capture['provider_window_end_utc'],'%b %-d, %-I:%M %p')
    days=defaultdict(list)
    for gid,mm in liveby.items():
        first=mm['winner'];days[tm(first['kickoff_utc'],'%A, %B %-d')].append((gid,mm))
    p=[h2('Week 14 picks',link('latest-available-picks.csv','Download the picks')),'<p class="note">December 8–15, 2026 · 15 fixtures · 45 market decisions. All times are Pacific.</p>',f'<div class="formrow"><label>Game day<select id="day">{opts([("all","All game days"),*[(d,d) for d in days]])}</select></label><div>Kalshi checked {start} PT<br><small>42 newer quotes · 3 earlier quotes retained for Chargers–Raiders</small></div></div>']
    for day,ls in days.items():
        p.append(f'<div data-day="{esc(day)}"><h3 class="datehead">{esc(day)}</h3><div class="games">')
        for gid,mm in ls:
            one=mm['winner'];s=scores[gid];away,home=one['away'],one['home']
            p.append(f'<article class="game"><div class="gametime">{tm(one["kickoff_utc"],"%-I:%M %p")} PT</div><h4 class="fixture">{esc(away)} <span class="at">at</span> {esc(home)}</h4><div class="score">{esc(NAMES[away])} · {esc(NAMES[home])}<br>Score projection &nbsp;<b>{away} {float(s["away_score"]):.1f} · {home} {float(s["home_score"]):.1f}</b></div>')
            for m in MARKETS:
                r=mm[m];p.append(f'<div class="pickrow"><span class="label">{m.title()}</span><strong>{esc(r["pick"])}</strong><span class="odds">{float(Fraction(r["gross"])):.2f}×</span></div>')
            quote_times={tm(z['quote_utc'],'%b %-d, %-I:%M %p') for z in mm.values()}; issue_times={tm(z['issue_utc'],'%b %-d, %-I:%M %p') for z in mm.values()}
            if len(quote_times)==len(issue_times)==1:
                p.append('<div class="closer">Quote '+esc(next(iter(quote_times)))+' PT · issued '+esc(next(iter(issue_times)))+' PT</div>')
            p.append('<details><summary>Prices, models and issue times</summary>')
            for m in MARKETS:
                r=mm[m];head=champion[gid,m];desc=r['source_status']
                if gid.endswith('_LAC_LV'):desc='Earlier issue retained · no Kalshi book on latest check'
                scorelabel='Decision score for picked side' if m=='total' and head.get('direct_forecast')=='True' else 'Estimated side probability'
                details=[f"{r['purchase_design']} · {r['purchased_side']} · {r['purchased_ticker']}",f"{scorelabel} {float(r['model_decision_score']):.1%} · shorter-payout side {r['fixed_control']}",f"Quote {tm(r['quote_utc'])} PT · issued {tm(r['issue_utc'])} PT",desc]
                p.append('<div class="ticket"><b>'+esc(m.title()+' · '+SHORT[m])+'</b>'+''.join('<span>'+esc(t)+'</span>' for t in details)+'</div>')
            p.append(f'<p class="closer">Score forecast issued {tm(s["forecast_issue_utc"])} PT. Market picks use the policies named above.</p></details></article>')
        p.append('</div></div>')
    if args.milestones:
        five=rows(args.milestones/'upcoming-five-day-totals.csv')+rows(args.milestones/'upcoming-five-day-winner-spread.csv')
        due={r['game_id']+r['market']:r for r in five}
        p.append('<h3>Five-day picks and upcoming deadlines</h3><p class="note">The five-day prices are available for 14 fixtures. These decisions were issued after their five-day deadline and before kickoff. The one-day, one-hour and 15-minute deadlines for these 15 games are still ahead. The latest-price cards above are already issued.</p><details class="week"><summary>View the five-day picks for each game</summary>')
        lines=[]
        for gid,mm in liveby.items():
            r=mm['winner']
            dt=tm(r['kickoff_utc'],'%a %b %-d')
            refund=[]
            for m in MARKETS:
                v=due.get(gid+m);refund.append(esc(v['pick'])+'<span class="label">Q '+tm(v['quote_utc'])+' PT<br>Issued '+tm(v['issue_utc'])+' PT</span>' if v else 'Deadline ahead')
            lines.append([esc(r['away']+' at '+r['home'])+'<span class="label">'+dt+'</span>',*refund])
        p.append(tbl(['Fixture','Winner','Spread','Total'],lines)+'</details>')
    p.append('<h3>Beyond December 15</h3><p class="note">The Week 15 feed returned two purchasable team winner offers for 15 of 16 fixtures. San Francisco at the Chargers had no Kalshi book. The feed returned no paired Week 15 spreads or totals. Each winner uses the promoted team-residual model and a new dated pregame issue.</p><p class="actions">'+link('#weeks/15','Week 15 picks')+' · '+link('further-out-winners.csv','All 16 listings and issue clocks')+'</p>')
    p.append('<p class="actions">'+link('cutoffs.html','Earlier cutoff issues and upcoming deadlines')+' · '+link('upcoming-five-day-totals.csv','New five-day totals issues')+'</p>')
    pages.append(('picks','Upcoming picks',''.join(p)))
    # Deadline selection also selects each market on an identical fixture/contract ledger.
    p=[h2('Validation by deadline',link('top-five-with-features.csv','Download all 90 ranked rows')), '<p class="note">Season-to-date accuracy on signed Kalshi tickets. Each control buys the shorter-payout side on the same game and contract. Full-season model rankings use 2026 results for selection.</p>',f'<div class="formrow"><label>Quote deadline<select id="dl">{opts(DEAD.items(),"T-15m exact")}</select></label><label>Rank models for<select id="mk">{opts([(m,m.title()) for m in MARKETS],"total")}</select></label></div>']
    for d,name in DEAD.items():
        p.append(f'<section class="sub" data-horizon="{esc(d)}"><h3>{esc(name)}</h3><div class="numbers">')
        for m in MARKETS:
            v=lmap[d,m];c,n=int(v['correct']),int(v['graded']);enough=c>=math.ceil(.70*n)
            p.append(f'<div class="metric {"goal" if enough else ""}"><span class="name">{m.title()}</span><strong>{pct(c,n)}</strong><span>{c}/{n} correct</span><small>Kalshi {v["kalshi_correct"]}/{n}</small></div>')
        p.append('</div><p class="note">193 completed fixtures. One official tie is excluded from binary winner accuracy. Missing prices and unproven menus remain in the exception ledger.</p>')
        for m in MARKETS:
            rank=ranksby[d,m]
            p.append(f'<div class="sub" data-horizon="{esc(d)}" data-market="{m}"><h3>Top five · {m.title()}</h3>')
            p.append(tbl(['Rank','Policy and inputs','Correct / graded','Kalshi','95% interval','Direct / fallback'],[[esc(r['rank']),'<b>'+esc(r['candidate'])+'</b><span class="feature">'+esc(r['feature_set'])+' · '+esc(r['family'])+'</span>',f'{r["correct"]}/{r["graded"]} · {pct(r["correct"],r["graded"])}',f'{r["control_correct"]}/{r["graded"]}',f'{float(r["wilson_lower"])*100:.1f}–{float(r["wilson_upper"])*100:.1f}%',f'{r["direct"]} / {r["fallback"]}'] for r in rank]))
            p.append('</div>')
        p.append('<details class="week"><summary>Same games across all three markets</summary>')
        common=[r for r in control_ledger if r['cohort']=='All three markets at this horizon' and r['deadline']==d]
        p.append(tbl(['Market','Model','Kalshi'],[[r['market'].title(),f'{r["correct"]}/{r["graded"]}',f'{r["control_correct"]}/{r["graded"]}'] for r in common])+'</details></section>')
    p.append('<h3>All 193 with the nearest available fallback</h3><p class="note">These rows use the latest on-time quote first and the first later pregame pair only when needed. The late counts are shown for winner, spread and total in that order.</p>')
    pr={(r['deadline'],r['market']):r for r in practical if r['selection']=='ontime-first'}
    p.append(tbl(['Deadline','Winner','Spread','Total','Later quotes (W / S / T)'],[[esc(d)]+[f'{pr[d,m]["correct"]}/{pr[d,m]["graded"]} · Kalshi {pr[d,m]["kalshi_correct"]}' for m in MARKETS]+[' / '.join(pr[d,m]['later_pregame'] for m in MARKETS)] for d in ['T-5d','T-1d','T-1h','T-15m']]))
    p.append('<p class="actions">'+link('full-coverage-top-five.csv','Top five on all 193 fixtures')+'</p>')
    p.append('<p class="actions">'+link('all-games-and-exceptions.csv','All games and clocks')+' · '+link('every-ungraded-row.csv','Every missing grade')+' · '+link('common-fixture-check.csv','Matched fixture counts')+'</p>')
    pages.append(('validation','Validation',''.join(p)))
    p=[h2('Weekly results and fixtures',link('season.html','Season and postseason inventory')),'<p class="note">All 272 regular-season fixtures. Completed games show the exact-T−15 reviewed pick and result. Future games carry their issued picks or their latest available score projections.</p>',f'<div class="formrow"><label>Week<select id="wk">{opts([(str(i),"Week "+str(i)) for i in range(1,19)],"14")}</select></label></div>']
    hist={r['game_id']+r['market']:r for m in MARKETS for r in groups['T-15m exact',m]}
    for week in range(1,19):
        group=sorted([r for r in fx if int(r['week'])==week],key=lambda r:(r['scheduled_start_utc'],r['game_id']))
        p.append(f'<div data-week="{week}"><h3>Week {week} · {len(group)} games</h3>');body=[]
        for f in group:
            gid=f['game_id'];a,h=f['away'],f['home']
            if gid in final:
                score=f"Final · {a} {final[gid]['away_points']} – {h} {final[gid]['home_points']}"
                rr=[hist[gid+m] for m in MARKETS]
                calls=[esc(pretty(r['model_pick']))+' · '+('<span class="okay">Correct</span>' if countscore(r['correct']) else 'Miss') if r['grade']=='Graded' else esc(r['grade']) for r in rr]
            else:
                s=scores[gid];score=f"Projection · {a} {float(s['away_score']):.1f} – {h} {float(s['home_score']):.1f}"
                calls=[esc(liveby[gid][m]['pick']) if gid in liveby else 'No issued ticket' for m in MARKETS]
            if gid in extra:
                ex=extra[gid]; calls=[(esc(ex['pick'])+'<span class="label">Quote '+tm(ex['quote_utc'])+' PT · issued '+tm(ex['issue_utc'])+' PT</span>') if ex['pick'] else 'No verified purchase pair',esc(ex['spread_status']),esc(ex['total_status'])]
            body.append([f'<b>{a} at {h}</b><span class="label">{tm(f["scheduled_start_utc"],"%b %-d · %-I:%M %p")}</span>',esc(score),*calls])
        p.append(tbl(['Fixture (PT)','Score','Winner','Spread','Total'],body)+'</div>')
    p.append('<p class="actions">'+link('coverage.html','Explore quotes and grades for each completed game')+' · '+link('cutoff-calendar.csv','Deadline calendar')+'</p>')
    pages.append(('weeks','All 18 weeks',''.join(p)))
    tags=rows(site/'rankings.csv')
    p=[h2('Models and evidence'),'<div class="panel"><h3>Models making the current picks</h3>']
    for m in MARKETS:
        v=next(r for r in tags if r['market']==m and r['rank']=='1')
        p.append(f'<section class="modelinfo"><h4>{esc(SHORT[m])} · {m.title()}</h4><p>{esc(v["input_summary"])}</p><p>{esc(v["decision_rule"])}</p><p class="subtle">{esc(v["fallback_rule"])}</p></section>')
    p.append('</div><h3>Season review and weekly selection</h3>')
    weekly=rows(site/'validation'/'weekly-selector.csv')
    p.append(tbl(['Market','Best observed · exact T−15','Earlier-week selector','Fixed Kalshi','Independent grades for promoted policy'],[[v['market'].title(),f'{lmap["T-15m exact",v["market"]]["correct"]}/{v["exact_graded"]}',f'{v["exact_correct"]}/{v["exact_graded"]}',f'{v["exact_control_correct"]}/{v["exact_graded"]}','0'] for v in weekly]))
    p.append('<p class="note">Week 1 totals had six correct for the frozen policy, six for the shorter-payout control and eleven for the reviewed 2025-calibrated T−120 score law. That ordinary model earned 118/192 on exact T−15. Reversed Extra Trees earned 122/192. The inverse direction was suggested by this season’s outcomes. Six earlier, independently issued decisions cover three settled game-markets for other policies. A proven-best predictive policy remains undetermined.</p>')
    p.append('<h3>What changed when missing model inputs were restored</h3>'+tbl(['Exact T−15 model','As reconstructed','When all archived forecast inputs are restored'],[['Huber/Ridge spread','115/192 · 85/144 direct + 30/48 fallback','111/192'],['Reversed Extra Trees total','122/192 · 114/180 direct + 8/12 fallback','120/192']])+'<p class="note">The registered fallback is part of the serving policy. Twelve missing Week 13 totals forecasts invoked the shorter-payout side in the reconstruction. Restoring those forecasts changed six picks, gaining two and losing four. The signed forward picks above preserve which input was available at each issue.</p>')
    if args.findings and args.findings.is_file():p.append(args.findings.read_text())
    p.append('<p class="actions">'+link('cutoffs-weekly-freezes.csv','Weekly selection clocks')+' · '+link('validation/independent-observed.csv','Independent issues')+' · '+link('rankings.html','Model features and archived rankings')+'</p>')
    pages.append(('models','Model research',''.join(p)))
    proof=json.loads(args.progress.read_text());st=proof['stage_plan'];p=[h2('Owner execution'),f'<p class="note">Last verified production return <b>{esc(proof["run_id"])}</b> · {proof["completed_steps"]}/{proof["total_steps"]} substages · {proof["completed_stages"]}/{proof["total_stages"]} stages.</p><div class="panel">']
    for r in st:p.append(f'<div class="stage"><span>{esc(r["stage"])}</span><progress value="{r["done"]}" max="{r["total_substages"]}"></progress><b>{r["done"]}/{r["total_substages"]}</b></div>')
    p.append('</div><p class="note">Historical availability is tracked independently of execution. A finished source check can return an empty Kalshi book. Exact prices and proof of the best strike across the entire menu require their own evidence.</p>')
    p.append('<p class="actions">'+link('verified-production-progress.json','Production receipt')+' · '+link('https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v15/nfl/owner.md','Current owner command and qualification')+'</p>')
    qual=out/'qualified-owner.json'
    if qual.is_file():
        result=json.loads(qual.read_text())
        p.append('<h3>Qualified next execution</h3><div class="panel"><p>'+esc(result['summary'])+'</p><p>'+link('https://github.com/alvaromendizabal/sports-edge-lab/blob/main/tracks/nfl/current/research/v15-owner-20261208-evening-review/README.md','Launch command, full SHA-256 and qualification evidence')+'</p></div>')
    pages.append(('execution','Run progress',''.join(p)))
    nav=''.join(f'<a href="#{i}" data-target="{i}">{esc(label)}</a>' for i,label,_ in pages)
    content=''.join(f'<section class="screen" id="{i}" aria-label="{esc(label)}">{body}</section>' for i,label,body in pages)
    html='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#111e31"><title>NFL forecast desk · Sports Edge Lab</title><link rel="stylesheet" href="field.css"><script src="board-controls.js" defer></script></head><body><a class="skip" href="#picks">Skip to picks</a><header class="mast"><div class="frame"><a class="brand" href="#picks"><i aria-hidden="true"></i>Sports Edge Lab</a><small>2026 NFL season</small></div></header><div class="hero"><div class="frame"><span class="eyebrow">NFL · Week 14</span><h1>Forecast desk</h1><p>Pregame picks and validation across 193 completed games.</p></div></div><div class="navrow"><nav class="frame" aria-label="Dashboard sections">'+nav+'</nav></div><main class="frame">'+content+'</main><footer class="footer"><div class="frame refs"><span>Sports Edge Lab · NFL</span>'+link('https://github.com/alvaromendizabal/sports-edge-lab/tree/main/tracks/nfl/current/upcoming-game-cards','Data on GitHub')+' · '+link('season.html','Full fixture inventory')+'</div></footer></body></html>'
    (out/'index.html').write_text(html)
    print('Wrote',len(html),'characters;',len(allg),'deadline records;',len(ranks),'ranked models;',len(control_ledger),'paired comparisons.')
if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('previous','current','validation','baseline','capture','progress','output','findings','extra','milestones'):
        p.add_argument('--'+k,type=Path,required=k not in ('findings','extra','milestones'))
    build(p.parse_args())

