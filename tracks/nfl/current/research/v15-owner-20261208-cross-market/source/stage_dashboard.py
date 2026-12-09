"""Publish the checked scorecard, archived evidence, latest paid issues and owner progress."""
import ast
import csv
import json
import math
import shutil
import subprocess
import sys
from html import escape
from pathlib import Path
from zipfile import ZipFile
from season_book import read

W=Path('/mnt/data/nflwork'); work=W/'desk2'; public=work/'public'; prior=W/'prior'; baseline=prior/'dashboard'
site=W/'site/.sites-checkout/dist/upcoming-game-cards'; source=W/'next-source'; f=W/'frontier2/results'; owner=Path('/mnt/data/nflnext/owner')
def save_csv(path,rows):
    with open(path,'w',newline='') as file:
        writer=csv.DictWriter(file,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
def copy(p,name=None):
    dest=site/(name or p.name)
    if p.resolve()!=dest.resolve():shutil.copyfile(p,dest)
def stage():
    for p in (source/'issued').glob('*.csv'):copy(p)
    for n in ['champion-receipt.json','current-team-winner-receipt.json','issue-verification.json']:copy(source/'issued'/n)
    copy(source/'extended/further-out-winners.csv');copy(source/'signatures.json','latest-quote-refresh.json')
    for p in (source/'census').iterdir():
        if p.suffix in ['.csv','.json']:copy(p)
    for p in [work/'season-review.html',work/'season-review.css',work/'season-review.js',*public.iterdir()]:
        if p.is_file():copy(p)
    for original,target in [('combined-top-five.csv','cross-market-combined-top-five.csv'),('new-rank-placements.csv','cross-market-new-ranks.csv'),('leader-comparison.csv','cross-market-comparison.csv'),('verification.json','cross-market-verification.json'),('weekly-freezes.csv','cross-market-weekly-freezes.csv'),('registration.json','cross-market-registration.json'),('selected-fixture-picks.csv.gz','cross-market-selected-picks.csv.gz')]:
        copy(f/original,target)
    copy(f/'upcoming-nearest-one-day-spreads.csv')
    for n in ['historical-coverage-extension.json','strict-coverage-audit.csv','nearest-one-day-archive.json']:
        if (source/n).exists():copy(source/n)
    for ranked in ['top-five-with-features.csv','full-coverage-top-five.csv','all-193-practical-leaders.csv']:copy(f/ranked)
    copy(owner/'FINAL_PROGRESS.json','verified-production-progress.json')
    main=prior/'source/dashboard/build_board.py'
    subprocess.run([sys.executable,str(main),'--previous',str(site),'--current',str(source/'issued'),'--validation',str(site),'--baseline',str(baseline),'--capture',str(source/'status.json'),'--progress',str(owner/'FINAL_PROGRESS.json'),'--output',str(site),'--findings',str(prior/'source/dashboard/research-fragment.html'),'--extra',str(source/'extended/further-out-winners.csv'),'--milestones',str(prior/'validation')],check=True)
    raw=(site/'index.html').read_text()
    raw=raw.replace('Score projection &nbsp;','Point estimate · archived score model &nbsp;').replace('Market picks use the policies named above.','The named reviewed models produce the winner, spread and total sides. The point estimate comes from the archived score distribution.')
    raw=raw.replace('Pregame picks and validation across 193 completed games.</p>','Pregame picks and validation across 193 completed games.</p><a class="season-launch" href="season-review.html">Explore the 193-game scorecard</a>')
    raw=raw.replace('<link rel="stylesheet" href="field.css">','<link rel="stylesheet" href="field.css"><link rel="stylesheet" href="season-entry.css">')
    raw=raw.replace('<h2>Validation by deadline</h2>','<h2>Validation by deadline</h2>').replace('Season-to-date accuracy on signed Kalshi tickets.','<a href="season-review.html">Explore all 193 games and their payouts</a>. Season-to-date accuracy on signed Kalshi tickets.')
    evidence='<details class="week"><summary>Why some early deadlines have fewer than 193 prices</summary><p class="gapnote">Of 66 missing fixture, market and deadline combinations at five days, one day or one hour, 64 involve the Chargers. The other two are Chicago at Green Bay at five days, where Kalshi listed a winner but no paired spread or total. Another 346 archived windows, 30 event-index checks and 12 grouped price checks supplied no additional eligible pairs. The full-season fallback and nearest-price views retain all 193 fixtures.</p><p class="gapnote"><a href="strict-coverage-audit.csv">Every one of the 66 missing early pairs</a> · <a href="historical-coverage-extension.json">Paid lookup evidence</a></p></details>'
    raw=raw.replace('<h3>All 193 with the nearest available fallback</h3>',evidence+'<h3>All 193 with the nearest available fallback</h3>')
    raw=raw.replace('<h2>Models and evidence</h2>','<h2>Models and evidence</h2>').replace('<h3>Models making the current picks</h3>','<h3>Models making the current picks</h3>')
    early=read(f/'upcoming-nearest-one-day-spreads.csv')
    assert len(early)==15 and len({r['game_id'] for r in early})==15
    from datetime import datetime
    from zoneinfo import ZoneInfo
    def pac(s):return datetime.fromisoformat(s.replace('Z','+00:00')).astimezone(ZoneInfo('America/Los_Angeles')).strftime('%b %-d, %-I:%M:%S %p')
    summary='<h3>One-day spread model · latest available picks</h3><p class="note">The best reviewed spread model for the nearest-to-one-day price has issued an early pick for all 15 games. Seven agree with the main board. Each one-day deadline is still ahead. The actual nearest one-day price remains an open observation.</p><details class="week"><summary>View all 15 one-day spread calls</summary><div class="tablebox"><table><thead><tr><th>Fixture</th><th>One-day model</th><th>Main board</th><th>Quote · PT</th><th>Issued · PT</th></tr></thead><tbody>'
    for r in early:
        names=r['game_id'].split('_')[-2:]
        summary+='<tr>'+''.join('<td>'+escape(x)+'</td>' for x in [' at '.join(names),r['pick'],r['prior_main_pick'],pac(r['quote_utc']),pac(r['issue_utc'])])+'</tr>'
    summary+='</tbody></table></div></details><p class="actions"><a href="upcoming-nearest-one-day-spreads.csv">15 signed one-day issues</a></p>'
    raw=raw.replace('<h3>Five-day picks and upcoming deadlines</h3>',summary+'<h3>Five-day picks and upcoming deadlines</h3>')
    new='<section class="panel frontier-summary"><h3>Cross-market score research</h3><p>The new study repriced 7,989 held decisions and evaluated 144 fixed strategies plus weekly elections. Four settings entered the combined top fives. The closest-to-one-day spread leader improved from 109/193 to 110/193 against the 99/193 shorter-payout control. The weekly election earned 100/193.</p><p>Its inputs use the teams’ previous eight scores, points allowed and home advantage. The winning rule blends a reversed football estimate at 65% with the market at 35%. Adding the other markets and the earlier target price earned 109/193. The nearest price was after the deadline on 169 fixtures, by a median of 36 seconds among those 169.</p><div class="actions"><a href="season-review.html?basis=nearest&amp;deadline=T-1d&amp;market=spread">Inspect the 193 spread decisions</a><a href="cross-market-combined-top-five.csv">All 210 rankings and features</a><a href="cross-market-verification.json">Clock checks</a></div></section>'
    raw=raw.replace('<h3>Season review and weekly selection</h3>',new+'<h3>Season review and weekly selection</h3>')
    proof=json.loads((owner/'FINAL_PROGRESS.json').read_text())
    with ZipFile(owner/'parent.pyz') as package:
        module=ast.parse(package.read('owner_progress.py'))
        plan=next(ast.literal_eval(n.value) for n in module.body if isinstance(n,ast.Assign) and any(isinstance(x,ast.Name) and x.id=='PLAN' for x in n.targets))
    assert sum(len(steps) for _,steps in plan)==proof['completed_steps']
    detail='<h3>Substages in the completed production run</h3>'
    for i,(name,items) in enumerate(plan,1):
        detail+='<details class="week"><summary>'+escape(name)+' · '+str(len(items))+'/'+str(len(items))+'</summary><ol class="stage-list">'+''.join('<li>'+escape(label)+'</li>' for _,label in items)+'</ol></details>'
    detail+='<p class="note">30,014 of 30,689 task records completed, including 27,365 new and 2,649 reused. Zero failed. The remaining 675 record source dispositions include 631 deferred 2025 price tasks and 44 unavailable evidence tasks. Of the 675, 235 already have a grade from another verified source.</p>'
    raw=raw.replace('<h3>Qualified next execution</h3>',detail+'<h3>Qualified next execution</h3>')
    raw=raw.replace('v15-owner-20261208-evening-review/README.md','v15-owner-20261208-cross-market/README.md')
    (site/'index.html').write_text(raw)
    (site.parent/'index.html').write_text(raw.replace('<head>','<head><base href="/upcoming-game-cards/">',1))
    (site/'season-entry.css').write_text('.season-launch{display:inline-block;padding:9px 15px;margin:14px 0 1px;border:1px solid #77b9af;border-radius:5px;color:white!important;text-decoration:none;font-weight:650}.season-launch:hover{background:#24475b}.stage-list{padding:0 20px 8px 44px}.frontier-summary{margin:16px 0}.frontier-summary h3{margin-top:0}.gapnote{padding:0 16px}\n')
    print('Published build with',proof['completed_steps'],'completed substages and',len(read(f/'combined-top-five.csv')),'ranked policies.')
if __name__=='__main__':stage()

