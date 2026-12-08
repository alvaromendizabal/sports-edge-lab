"""Render verified cutoff evidence and the forecast calendar from self-contained CSVs."""
import csv,datetime as dt,json,re
from collections import Counter,defaultdict
from pathlib import Path
from html import escape
from zoneinfo import ZoneInfo
UTC=dt.timezone.utc
PT=ZoneInfo('America/Los_Angeles')
MARKETS=['winner','spread','total']
HORIZONS={'5d':('T−5 days',dt.timedelta(days=5)),'1d':('T−1 day',dt.timedelta(days=1)),'1h':('T−1 hour',dt.timedelta(hours=1)),'15m':('T−15 minutes',dt.timedelta(minutes=15))}
def utc(s):return dt.datetime.fromisoformat(s.replace('Z','+00:00')).astimezone(UTC)
def pt(s):return utc(s).astimezone(PT).strftime('%b %-d, %-I:%M:%S %p') if s else '—'
def de(v):return escape(str(v if v is not None else ''),quote=True)
def stamp(s):return s.isoformat().replace('+00:00','Z')
def rfile(path):
 if not path.is_file():return []
 with path.open(newline='') as f:return list(csv.DictReader(f))
def write(path,rows):
 with path.open('w',newline='') as f:
  w=csv.DictWriter(f,rows[0],lineterminator='\n');w.writeheader();w.writerows(rows)
def hz(s):
 s=re.sub('[^a-z0-9]','',str(s).lower())
 if '120h' in s or '5day' in s or '5d' in s:return '5d'
 if '24h' in s or '1day' in s or '1d' in s:return '1d'
 if '60m' in s or '1hour' in s or '1h' in s:return '1h'
 if '15' in s:return '15m'
 raise ValueError('Unrecognized registered horizon: '+s)
def milestone_calendar(data,fixtures,asof):
 now=utc(asof);result=[]
 for r in fixtures:
  if r['fixture_status']!='SCHEDULED' or r['season_type']!='REG':continue
  kickoff=utc(r['scheduled_start_utc']) if r['scheduled_start_utc'] else None
  for h,(label,delta) in HORIZONS.items():
   target=kickoff-delta if kickoff else None
   result.append(dict(game_id=r['game_id'],week=r['week'],away=r['away'],home=r['home'],kickoff_utc=stamp(kickoff) if kickoff else '',horizon=h,target_utc=stamp(target) if target else '',as_of_utc=asof,cutoff_reached=bool(target and now>=target)))
 assert len(result)==79*4
 write(data/'cutoff-calendar.csv',result);return result
def read_optional(data,name):return rfile(data/name)
def truth(v):return str(v).lower() in ('1','true','yes','correct')
def n(v):return int(v or 0)
def get(r,*keys):
 for k in keys:
  if r.get(k) not in ('',None):return r[k]
 return ''
def opts(items):return ''.join('<option value="'+de(k)+'">'+de(v)+'</option>' for k,v in items)
def named_game(game):return ' @ '.join(game.split('_')[-2:])
def compact_rank(data):
 prior=rfile(data/'rankings.csv');allrows=[]
 for r in prior:
  for population in ['observed','exact','certified']:
   correct=r[population+'_correct'];graded=r[population+'_graded']
   allrows.append(dict(horizon='15m',lane=population,market=r['market'],rank=r['rank'],candidate=r['display_name'],correct=correct,graded=graded,control_correct=r[population+'_control_correct'],direct=r.get(population+'_source',''),fallback=r.get(population+'_fallback',''),independent_graded=r.get('original_policy_issue_graded',''),feature_set=r['input_summary'],rule=r['decision_rule'],mode=r['fallback_rule'],provenance='Original signed NFL T−15 analysis'))
 return allrows
def draw(data,web,fixtures,champs,asof):
 cal=milestone_calendar(data,fixtures,asof);old=compact_rank(data)
 ranks=read_optional(data,'cutoffs-top-five.csv')
 by_h=defaultdict(list)
 for r in ranks:
  h=hz(r['horizon']);by_h[h].append(r)
 for r in old:
  if not any(l['market']==r['market'] and l['lane']==r['lane'] and str(l['rank'])==r['rank'] for l in by_h['15m']):by_h['15m'].append(r)
 future=read_optional(data,'cutoffs-future.csv')
 delayed=defaultdict(list)
 for r in future:delayed[hz(r['horizon']),r['game_id']].append(r)
 files=['cutoff-calendar.csv','cutoffs-top-five.csv','cutoffs-game-picks.csv','cutoffs-coverage.csv','cutoffs-future.csv','cutoffs-weekly.csv']
 existing=[v for v in files if (data/v).is_file()]
 all_downloads='<div class="actions">'+''.join(web.dl(p,p.replace('cutoffs-','').replace('cutoff-','').replace('.csv','').replace('-',' ').title()+' CSV') for p in existing)+'</div>'
 out='<div class="horiz-nav" aria-label="Forecast horizon">'+''.join('<a class="horiz-link" href="#'+h+'" data-href="'+h+'">'+de(label)+'</a>' for h,(label,_) in HORIZONS.items())+'</div>'
 hist=read_optional(data,'cutoffs-game-picks.csv')
 coverage=read_optional(data,'cutoffs-coverage.csv');source=read_optional(data,'cutoffs-raw-coverage.csv')
 for h,(label,delta) in HORIZONS.items():
  cells=[r for r in cal if r['horizon']==h];due=sum(r['cutoff_reached'] for r in cells);records=by_h[h]
  h_future=[v for (k,g),vs in delayed.items() if k==h for v in vs]
  issued=[r for r in h_future if get(r,'issue_utc','issued_utc') and get(r,'pick','side') and get(r,'ticker')]
  past_rows=[r for r in coverage if hz(r['horizon'])==h]
  cohort=defaultdict(list)
  for r in records:
   if str(r['rank']).isdigit() and 1<=int(r['rank'])<=5:cohort[(r['lane'],r['market'])].append(r)
  out+='<section class="horizon-panel" data-panel="'+h+'" id="'+h+'"><div class="cutoff-head"><div><span class="eyebrow">Kickoff minus</span><h2>'+de(label[2:])+'</h2></div><a href="index.html">Latest pregame picks ↗</a></div>'
  # The historical matched numerator below comes from gradeable paired contracts.
  counts={}
  for m in MARKETS:
   candidate=[r for r in records if r['market']==m and str(r['rank'])=='1']
   counts[m]=max((n(r['graded']) for r in candidate),default=0)
  out+='<div class="statrow"><div class="stat"><strong>'+str(due)+'/79</strong><small>Scheduled fixtures past this cutoff</small></div><div class="stat"><strong>'+str(len({(r['game_id'],r['market']) for r in issued}))+'</strong><small>Upcoming game-markets with a dated issue</small></div><div class="stat"><strong>'+' / '.join(str(counts[m]) for m in MARKETS)+'</strong><small>Largest verified graded population · winner / spread / total</small></div></div>'
  if cohort:
   for (lane,m),rr in sorted(cohort.items(),key=lambda x:(x[0][0],MARKETS.index(x[0][1]))):
    rr.sort(key=lambda r:int(r['rank']))
    mode=('Latest signed source at/before cutoff' if lane=='observed' else 'Exact native cutoff' if lane=='exact' else 'Full menu certified' if lane=='certified' else lane.replace('_',' '))
    rows=[]
    for r in rr:
     good=n(r['correct']);graded=n(r['graded']);control=n(r['control_correct']);cand=get(r,'candidate','model_name')
     explanation='<details class="spec"><summary>Inputs and eligibility</summary><p>'+de(get(r,'feature_set','features') or 'See the signed per-game decision ledger.')+'</p>'+('<p>'+de(r['rule'])+'</p>' if r.get('rule') else '')+('<p>'+de(r['mode'])+'</p>' if r.get('mode') else '')+'</details>'
     rows.append([de(r['rank']),'<b>'+de(cand)+'</b>'+explanation,f'{good}/{graded} · {100*good/graded:.1f}%' if graded else '0/0',f'{control}/{graded}',de(get(r,'direct'))+' / '+de(get(r,'fallback')),de(get(r,'independent_graded') or '0')])
    out+='<details class="cut-ranks" '+('open' if len(cohort)<=3 or lane in ['observed','matched','paid_observed'] else '')+'><summary>'+m.title()+' <span>'+de(mode)+'</span></summary>'+web.table(['Rank','Candidate','Correct / graded','Fixed Kalshi','Direct / fallback','Prior independent grades'],rows)+'</details>'
  else:
   out+='<div class="block"><p>Season scorecards require a dated pair, an attributable settlement and a registered forecast or fixed control on that same contract. Completed evidence for this cutoff appears in the downloadable ledger when available.</p></div>'
  extra=[]
  for r in sorted(cells,key=lambda a:(a['kickoff_utc'] or '9999',a['game_id'])):
   calls=delayed[h,r['game_id']];summary=[]
   for market in MARKETS:
    pool=[c for c in calls if c['market']==market];record=next((c for c in pool if str(c.get('rank','1'))=='1' and get(c,'pick','side') and get(c,'ticker')),None)
    if record:
     d=get(record,'pick','label','side');q=get(record,'quote_utc','source_utc');i=get(record,'issue_utc','issued_utc')
     summary.append('<b>'+de(d)+'</b><small>'+de(get(record,'candidate','model_name','model'))+'<br>Quote '+de(pt(q))+' · issue '+de(pt(i))+'<br>'+de(get(record,'source_mode','status','lane'))+'</small>')
    elif pool:
     summary.append(de(get(pool[0],'reason','status','source_mode','lane') or 'No issued selection'))
    elif r['cutoff_reached']:summary.append('No signed horizon issue')
    else: summary.append('Cutoff ahead' if r['target_utc'] else 'Kickoff to be set')
   extra.append([de(named_game(r['game_id']))+'<small>Week '+de(r['week'])+' · kickoff '+de(pt(r['kickoff_utc']))+'</small>',de(pt(r['target_utc']))+'<small>'+('Reached' if r['cutoff_reached'] else 'Upcoming' if r['target_utc'] else 'NFL kickoff TBD')+'</small>',*summary])
  out+=web.sec('Upcoming cutoff calendar',web.table(['Fixture','Cutoff (Pacific)','Winner','Spread','Total'],extra,'schedule'))
  had=[r for r in hist if hz(r['horizon'])==h and str(r['rank'])=='1']
  if had:
   for m in MARKETS:
    # Give the signed per-game file and a grouped per-week count without inflating games shared by multiple lanes.
    group=defaultdict(set)
    for r in had:
     if r['market']==m:group[r.get('week','')].add(r['game_id'])
    if group:out+='<p class="legend">'+m.title()+' · historical fixtures per week: '+de(' · '.join('W'+str(k)+' '+str(len(v)) for k,v in sorted(group.items(),key=lambda a:int(a[0] or 0))))+'</p>'
  out+='</section>'
 js="""const valid=['5d','1d','1h','15m'];function selectHorizon(){const id=valid.includes(location.hash.slice(1))?location.hash.slice(1):'15m';document.querySelectorAll('[data-panel]').forEach(x=>x.hidden=x.dataset.panel!==id);document.querySelectorAll('[data-href]').forEach(x=>x.setAttribute('aria-current',x.dataset.href===id?'page':'false'));}window.addEventListener('hashchange',selectHorizon);selectHorizon();"""
 return web.doc('cutoffs','Forecast cutoffs','Historical matched contracts and scheduled eligibility at four pregame times. All clocks below are Pacific. '+de('Snapshot '+pt(asof)+' PT.'),out+web.sec('Download the underlying rows',all_downloads),js)
