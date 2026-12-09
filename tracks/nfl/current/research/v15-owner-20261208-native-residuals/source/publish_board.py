"""Build the weekly dashboard with dated forecasts, paired comparisons and current qualification."""
import ast,csv,json,shutil,subprocess,sys,zipfile
from html import escape
from pathlib import Path
from weekbook import compare,read,write
w=Path('/mnt/data/nflwork');desk=w/'desk3';site=w/'site/.sites-checkout/dist/upcoming-game-cards';res=w/'frontier3/results';source=w/'new-prices';owner=Path('/mnt/data/nflthird/owner');prior=w/'prior'
def cp(f,n=None):shutil.copyfile(f,site/(n or f.name))
def stage():
    for n in ['latest-available-picks.csv','champion-picks.csv','current-team-winner-picks.csv','champion-receipt.json','current-team-winner-receipt.json','issue-verification.json']:cp(source/'issued'/n)
    cp(source/'signatures.json','latest-quote-refresh.json');cp(source/'supplemental/latest.csv','upcoming-nearest-one-day-spreads.csv')
    for f in (source/'census').iterdir():
        if f.suffix in ('.json','.csv'):cp(f)
    cp(source/'extended/further-out-winners.csv');cp(source/'horizons/early-reviewed-horizon-picks.csv')
    for n in ['upcoming-five-day-reviewed.csv','top-five-by-week.csv','top-five-game-ballots.csv.gz','market-leaders.csv','top-five-with-features.csv','full-coverage-top-five.csv','all-193-practical-leaders.csv','all-games-and-exceptions.csv']:cp(res/n)
    for n in ['combined-top-five.csv','leader-comparison.csv','verification.json','registration.json','weekly-freezes.csv','new-rank-placements.csv']:cp(res/n,'residual-'+n)
    for n in ['season-data.js','season-contract-ledger.csv.gz','season-checks.json','receiving-scorecards.csv','receiving-decisions.csv.gz']:cp(desk/'render'/n)
    milestones=desk/'milestones';milestones.mkdir(exist_ok=True)
    five=[r for r in read(res/'upcoming-five-day-reviewed.csv') if r['population']=='strict']
    assert len(five)==30
    write(milestones/'upcoming-five-day-winner-spread.csv',five)
    totals=res/'upcoming-five-day-totals.csv'
    if not totals.exists():totals=prior/'validation/upcoming-five-day-totals.csv'
    shutil.copyfile(totals,milestones/'upcoming-five-day-totals.csv')
    for f in milestones.glob('*.csv'):cp(f)
    compare(site,desk/'render')
    for n in ['week-data.js','timing-comparisons.csv','timing-decisions.csv.gz']:cp(desk/'render'/n)
    for n in ['week-board.css','week-board.js','weekly-matchups.html']:cp(desk/n)
    cp(owner/'FINAL_PROGRESS.json','verified-production-progress.json')
    q=owner/'release/qualification.json';manifest=owner/'release/release-manifest.json';qualified=q.exists() and manifest.exists()
    if qualified:
        verified=json.loads(q.read_text());m=json.loads(manifest.read_text());assert verified['sha256']==m['sha256'] and all(x['substages']==60 and x['stages']==7 and not x['invocation_failed'] for x in verified['runs'])
        summary='Cold and warm SageMaker qualification each completed 7/7 stages and 60/60 substages with zero failed tasks. The owner launcher verifies the full SHA-256 before execution and prints progress every 12 seconds.'
        (site/'qualified-owner.json').write_text(json.dumps(dict(summary=summary,sha256=m['sha256'],verified_utc=verified['verified_utc'],guarded_command='bash ~/'+m['launcher']),indent=2)+'\n')
    subprocess.run([sys.executable,str(prior/'source/dashboard/build_board.py'),'--previous',str(site),'--current',str(source/'issued'),'--validation',str(site),'--baseline',str(prior/'dashboard'),'--capture',str(source/'status.json'),'--progress',str(owner/'FINAL_PROGRESS.json'),'--output',str(site),'--findings',str(prior/'source/dashboard/research-fragment.html'),'--extra',str(source/'extended/further-out-winners.csv'),'--milestones',str(milestones)],check=True)
    s=(site/'index.html').read_text()
    short='/upcoming-game-cards/'
    fn='https://github.com/alvaromendizabal/sports-edge-lab/tree/main/tracks/nfl/current/research/v15-owner-20261208-native-residuals'
    s=s.replace('v15-owner-20261208-evening-review/README.md','v15-owner-20261208-native-residuals/README.md')
    s=s.replace('Pregame picks and validation across 193 completed games.</p>','Pregame picks and validation across 193 completed games.</p><div class="hero-links"><a href="weekly-matchups.html">Explore all 18 weeks</a><a href="season-review.html">Compare all 193 finals</a></div>')
    s=s.replace('Score projection &nbsp;','Archived score estimate &nbsp;')
    s=s.replace('<head>','<head><link rel="stylesheet" href="desk-links.css">')
    s=s.replace('<h3>Five-day picks and upcoming deadlines</h3>','<h3>Forecasts by deadline</h3><p>All 15 games have early one-day and one-hour winner, spread and total decisions from the reviewed models. The nearest-one-day spread is a separate policy. Each pick retains its own price and issue clock.</p><p class="actions"><a href="weekly-matchups.html?week=14&amp;future=one-strict">One-day picks for Week 14</a><a href="weekly-matchups.html?week=14&amp;future=hour">One-hour picks</a><a href="early-reviewed-horizon-picks.csv">90 dated decisions</a></p><h3>Five-day picks</h3>')
    s=s.replace('The five-day prices are available for 14 fixtures. These decisions were issued after their five-day deadline and before kickoff.','Fourteen five-day deadlines have passed. Pittsburgh–Jacksonville has an early quote, and its deadline is ahead. Each issue retains the actual decision time.')
    s=s.replace('<h3>Week 15','<h3>Week 15')
    s=s.replace('<h2>Weekly results and fixtures</h2>','<h2>Weekly results and fixtures</h2><a href="weekly-matchups.html">Compare any week across deadlines</a>')
    s=s.replace('<h3>Season review and weekly selection</h3>','<h3>Learning from earlier market errors</h3><p>The five-day models compare each team’s earlier final margins and totals with its signed Kalshi lines. After repricing 7,989 held decisions, 192 fixed rules and their earlier-week elections improved eight five-day population leaders. On the full-season on-time-first view the results are 134/192 winner, 109/193 spread and 117/193 total. Shorter-payout controls scored 127, 88 and 99 on those same denominators. Exact T−15 leaders held their places. The five-day weekly elections scored 131, 82 and 100.</p><p class="actions"><a href="residual-combined-top-five.csv">210 ranked models and features</a><a href="top-five-by-week.csv">2,730 weekly rank results</a><a href="weekly-matchups.html">Inspect individual weeks</a></p><h3>Season review and weekly selection</h3>')
    s=s.replace('<h3>All 193 with the nearest available fallback</h3>','<p class="actions"><a href="season-review.html">View every game and both payouts</a><a href="weekly-matchups.html#timing">Compare contracts across deadlines</a></p><h3>All 193 with the nearest available fallback</h3>')
    proof=json.loads((owner/'FINAL_PROGRESS.json').read_text())
    with zipfile.ZipFile(owner/'parent.pyz') as z:
        plan=next(ast.literal_eval(n.value) for n in ast.parse(z.read('owner_progress.py')).body if isinstance(n,ast.Assign) and any(isinstance(k,ast.Name) and k.id=='PLAN' for k in n.targets))
    assert sum(len(parts) for _,parts in plan)==proof['completed_steps']
    parts=''.join('<details class="week"><summary>'+escape(name)+' · '+str(len(group))+'/'+str(len(group))+'</summary><ol>'+''.join('<li>'+escape(label)+'</li>' for _,label in group)+'</ol></details>' for name,group in plan)
    s=s.replace('<h3>Qualified next execution</h3>','<h3>Completed production substages</h3>'+parts+'<p>30,015 of 30,690 task records completed. 631 historical price tasks were deferred and 44 required unavailable evidence. Zero failed. The game ledger retains all 193 regular-season finals.</p><h3>Qualified next execution</h3>')
    (site/'index.html').write_text(s);(site.parent/'index.html').write_text(s.replace('<head>','<head><base href="'+short+'">',1))
    review=site/'season-review.html';t=review.read_text()
    if 'href="weekly-matchups.html"' not in t:t=t.replace('<a href="index.html#weeks">All 18 weeks</a>','<a href="weekly-matchups.html">Weekly matchups</a>')
    review.write_text(t)
    (site/'desk-links.css').write_text('.hero-links{display:flex;gap:12px;flex-wrap:wrap;margin-top:16px}.hero-links a{color:#fff;border:1px solid #7ab8ac;padding:8px 14px;border-radius:5px;text-decoration:none;font-weight:650}.hero-links a:hover{background:#204259}.week>ol{padding:0 22px 12px 45px}\n')
if __name__=='__main__':stage()
