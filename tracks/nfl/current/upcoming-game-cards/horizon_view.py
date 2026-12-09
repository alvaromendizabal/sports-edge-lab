"""Render verified cutoff evidence and the forecast calendar from self-contained CSVs."""
import csv,datetime as dt,json,re,gzip
from collections import Counter,defaultdict
from pathlib import Path
from html import escape
from zoneinfo import ZoneInfo
UTC=dt.timezone.utc
PT=ZoneInfo('America/Los_Angeles')
NAV=[('5d','T−5 days'),('1d','T−1 day'),('1h','T−1 hour'),('15m-observed','T−15 nearest'),('15m-exact','Exact T−15')]
MARKETS=['winner','spread','total']
HORIZONS={'5d':('T−5 days',dt.timedelta(days=5)),'1d':('T−1 day',dt.timedelta(days=1)),'1h':('T−1 hour',dt.timedelta(hours=1)),'15m':('T−15 minutes',dt.timedelta(minutes=15))}
def utc(s):return dt.datetime.fromisoformat(s.replace('Z','+00:00')).astimezone(UTC)
def pt(s):return utc(s).astimezone(PT).strftime('%b %-d, %-I:%M:%S %p') if s else '—'
def de(v):return escape(str(v if v is not None else ''),quote=True)
def stamp(s):return s.isoformat().replace('+00:00','Z')
def rfile(path):
 if not path.is_file():return []
 with (gzip.open(path,'rt',newline='') if path.suffix=='.gz' else path.open(newline='')) as f:return list(csv.DictReader(f))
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
def read_optional(data,name):
 original=rfile(data/name)
 mapping={'cutoffs-top-five.csv':('frontier-top-five.csv',('horizon','lane','market','rank')),'cutoffs-game-picks.csv':('frontier-game-picks.csv.gz',('horizon','lane','market','rank','game_id')),'cutoffs-future.csv':('frontier-future.csv',('horizon','lane','market','rank','game_id')),'cutoffs-weekly.csv':('frontier-weekly.csv',('horizon','lane','market','rank','week')),'cutoffs-weekly-freezes.csv':('frontier-weekly-freezes.csv',('horizon','market','week')),'cutoffs-weekly-selector.csv':('frontier-weekly-selector.csv',('horizon','lane','market')),'team-yes-top-five.csv':('frontier-team-yes-top-five.csv',('horizon','lane','market','rank')),'team-yes-game-picks.csv':('frontier-team-yes-game-picks.csv.gz',('horizon','lane','market','rank','game_id')),'team-yes-future.csv':('frontier-team-yes-future.csv',('horizon','lane','market','rank','game_id'))}
 if name not in mapping:return original
 replacement,fields=mapping[name]
 if not (data/replacement).exists():return original
 updated={tuple(r.get(k,'') for k in fields):r for r in original}
 for row in rfile(data/replacement):
  if row.get('roster','combined')!='combined' or row.get('design') not in ('native' if name.startswith('cutoffs') else 'two-team YES',None):continue
  key=tuple(row.get(k,'') for k in fields);old=updated.get(key,{})
  compatible=(not old.get('ticker') or not row.get('ticker') or old['ticker']==row['ticker'])
  row={**(old if compatible else {}),**row}
  if name.startswith('team-yes') and row.get('yes_label'):
   for side,call in [('control_side','shorter_payout_team'),('settled_native_side','result_winner')]:
    if row.get(side) in ('YES','NO'):row[call]=row[row[side].lower()+'_label']
  updated[key]=row
 return list(updated.values())
def truth(v):return str(v).lower() in ('1','true','yes','correct')
def n(v):return int(v or 0)
def get(r,*keys):
 for k in keys:
  if r.get(k) not in ('',None):return r[k]
 return ''
def opts(items):return ''.join('<option value="'+de(k)+'">'+de(v)+'</option>' for k,v in items)
def model_title(raw,market):
    head,separator,tail=raw.partition(' / ')
    names={'F':'Prior-season score and rest','R':'Recent team scoring, eight games','O':'Opponent-adjusted scoring, eight games','N202':'N202 '+('calibrated Huber/Ridge margin' if market=='spread' else 'raw Extra Trees total' if market=='total' else 'fitted game distribution'),'N202selected':'Previously selected N202 distribution','N231issued':'Issued N231 score distribution','Xraw':'N205 empirical XGBoost margin','Xbeta':'N205 beta-CDF XGBoost margin'}
    if head not in names:return raw
    return names[head]+(' · '+tail.replace(' / ',' · ') if separator else '')
def named_game(game):return ' @ '.join(game.split('_')[-2:])
def compact_rank(data):
 prior=rfile(data/'rankings.csv');allrows=[]
 for r in prior:
  for population in ['observed','exact','certified']:
   correct=r[population+'_correct'];graded=r[population+'_graded']
   allrows.append(dict(horizon='15m',lane=population,market=r['market'],rank=r['rank'],candidate=r['display_name'],correct=correct,graded=graded,control_correct=r[population+'_control_correct'],direct=r.get(population+'_source',''),fallback=r.get(population+'_fallback',''),independent_graded=r.get('original_policy_issue_graded',''),feature_set=r['input_summary'],rule=r['decision_rule'],mode=r['fallback_rule'],provenance='Original signed NFL T−15 analysis'))
 return allrows
def summary_table(web,by_h,team_top):
 rr=[]
 for short,(nice,_) in HORIZONS.items():
  lanes=sorted({v['lane'] for v in by_h[short] if v['lane']!='certified'},key=lambda k:0 if k=='observed' else 1)
  for lane in lanes or ['observed']:
   cells=[]
   for m in MARKETS:
    top=next((v for v in by_h[short] if v['market']==m and v['lane']==lane and str(v['rank'])=='1'),None)
    if top:
     good,graded,baseline=map(int,(top['correct'],top['graded'],top['control_correct']))
     cells.append('<b>'+str(good)+'/'+str(graded)+' · '+f'{100*good/graded:.1f}%'+'</b><small>Kalshi '+str(baseline)+'/'+str(graded)+'</small>')
    else:cells.append('No graded pair')
   slug=short+'-'+lane if short=='15m' and lane in ('observed','exact') else short
   t=next((r for r in team_top if hz(r['horizon'])==short and r['lane']==lane and str(r['rank'])=='1'),None)
   separate='—'
   if t:
    c,den,control=n(t['correct']),n(t['graded']),n(t['control_correct'])
    separate=f'<b>{c}/{den} · {100*c/den:.1f}%</b><small>Shorter team price {control}/{den}</small>' if den else '0/0'
   rr.append(['<a href="#'+slug+'">'+de(nice)+'</a><small>'+de(lane)+'</small>',cells[0],separate,*cells[1:]])
 return web.sec('Accuracy by cutoff',web.table(['Price time','Winner · single ticker','Straight-up · two team YES offers','Spread','Total'],rr)+'<p class="legend">Each figure compares the highest observed retrospective policy with the fixed shorter-payout control on the same contracts. Games and strikes can change across cutoffs. Independent forward grades count originally issued calls after the policy selection. The 70% target applies separately to each market.</p>')

def comparison_view(data,web):
 records=read_optional(data,'cutoffs-matched-horizons.csv')
 if not records:return ''
 blocks=[]
 for m in MARKETS:
  subset=[r for r in records if r['market']==m]
  if not subset:continue
  rr=[]
  for r in subset:
   k=n(r['both_graded']);rr.append([de(r['first_horizon']+' '+r['first_lane'])+' vs '+de(r['second_horizon']+' '+r['second_lane']),de(r['match'].replace('_',' ')),str(k),str(r['first_correct'])+'/'+str(k)+'<small>Kalshi '+str(r['first_kalshi_correct'])+'/'+str(k)+'</small>',str(r['second_correct'])+'/'+str(k)+'<small>Kalshi '+str(r['second_kalshi_correct'])+'/'+str(k)+'</small>'])
  blocks.append('<details class="cut-ranks"><summary>'+m.title()+' <span>Matched across forecast times</span></summary>'+web.table(['Cutoff comparison','Required match','Shared','First policy','Second policy'],rr)+'</details>')
 return web.sec('Compare the same games across cutoffs',''.join(blocks))
def raw_ledger(rows,web):
 if not rows:return ''
 grouped=defaultdict(dict);statuses=Counter();pairs=Counter()
 for r in rows:
  grouped[(r['season_type'],r['game_id'])][r['market']]=r
  statuses[r['coverage_status']]+=1
  if r.get('ticker'):pairs[r['season_type'],r['market'],r['fixture_status'].lower()]+=1
 by_phase=[]
 for phase,name,status in [('REG','Regular-season finals','completed'),('PRE','Preseason finals','completed'),('REG','Scheduled regular season','scheduled')]:
  total=sum(1 for (p,g),markets in grouped.items() if p==phase and next(iter(markets.values()))['fixture_status'].lower()==status)
  by_phase.append([name,*[str(pairs[phase,m,status])+'/'+str(total) for m in MARKETS]])
 out=web.table(['Paired signed contracts','Winner','Spread','Total'],by_phase)
 inventory=[]
 for (phase,g),values in sorted(grouped.items()):
  items=[de(named_game(g))+'<small>'+de(phase)+' · '+de(g)+'</small>']
  for m in MARKETS:
   r=values.get(m,{})
   if r.get('ticker'):
    cell=de(r['yes_label'])+' / '+de(r['no_label'])+'<small>'+de(r.get('coverage_status',''))+'<br>Quote '+de(pt(r.get('bookmaker_update_utc','')))+'</small>'
   else:cell=de(r.get('coverage_status','Missing market row').replace('_',' '))
   items.append(cell)
  inventory.append(items)
 filt='<label class="history-filter">Find a team or game ID <input type="search" placeholder="Team, week or game ID" aria-label="Filter contract coverage"></label>'
 return '<details class="cut-ranks archive-matches"><summary>Contract coverage and every missing game <span>'+str(len(grouped))+' fixtures · '+str(len(rows))+' market slots</span></summary>'+out+filt+web.table(['Fixture','Winner','Spread','Total'],inventory)+'</details>'
def team_section(data,h,web):
 source=[r for r in read_optional(data,'team-yes.csv') if hz(r['horizon'])==h]
 top=[r for r in read_optional(data,'team-yes-top-five.csv') if hz(r['horizon'])==h and str(r['rank']).isdigit() and int(r['rank'])<=5]
 if not source and not top:return ''
 intro='<p class="legend">Each option purchases YES on its own team’s native winner ticker. The control takes the shorter gross payout. The official final score grades the team that won, with tied games excluded. This comparison has its own denominators. The single-ticker winner market above requires a matched YES and NO on one contract.</p>'
 completed=[r for r in source if r.get('season_type')=='REG' and r.get('fixture_status','').lower()=='completed' and r.get('team_a_ticker') and r.get('team_b_ticker')]
 future=[r for r in source if r.get('fixture_status','').lower()=='scheduled' and r.get('team_a_ticker') and r.get('team_b_ticker')]
 intro+=f'<div class="coverage-line"><span><b>{len(completed)}/193</b> finals with both team offers</span><span><b>{len(future)}</b> scheduled fixtures with both offers</span></div>'
 if top:
  data_rows=[]
  for r in top:
   c,den=n(r['correct']),n(r['graded']);k=n(r['control_correct']);data_rows.append([de(r['rank']),de(model_title(get(r,'candidate','model_name'),'winner'))+'<details class="spec"><summary>Inputs and eligibility</summary><p>'+de(r.get('feature_set',''))+'</p></details>',f'{c}/{den} · {100*c/den:.1f}%' if den else '0/0',f'{k}/{den}',de(r.get('direct',''))+' / '+de(r.get('fallback','')),de(r.get('independent_graded','0'))])
  intro+=web.table(['Rank','Straight-up model','Correct / graded','Shorter team price','Direct / fallback','Independent grades'],data_rows)
 weekly=[r for r in read_optional(data,'team-yes-weekly-selector.csv') if hz(r['horizon'])==h and n(r['graded'])>0]
 if weekly:
  intro+=web.table(['Weekly selection','Held correct','Shorter team price','Direct decisions'],[[de(r['lane']),de(r['correct'])+'/'+de(r['graded']),de(r['control_correct'])+'/'+de(r['graded']),de(r['direct'])] for r in weekly])
 if source:
  intro+='<div class="actions">'+web.dl('team-yes.csv','Both original team tickers and prices')+'</div>'
 forth=[r for r in read_optional(data,'team-yes-future.csv') if hz(r['horizon'])==h and str(r['rank'])=='1' and r.get('lane')=='observed']
 if forth:
  rows=[]
  for r in forth:
   target=r.get('target_utc');issued=r.get('issue_utc')
   if not issued or not r.get('selected_team'):continue
   title=model_title(r['candidate'],'winner')
   rows.append([de(named_game(r['game_id'])),'<b>'+de(r['selected_team'])+'</b><small>'+de(title)+'</small>',de(r.get('shorter_payout_team','')),de(pt(target))+'<small>Quote '+de(pt(r.get('quote_utc','')))+'</small>',de(pt(issued))+'<small>'+('After cutoff, before kickoff' if target and utc(issued)>utc(target) else 'By cutoff')+' · '+de(r.get('source_mode',''))+'</small>'])
  if rows:intro+='<details class="cut-ranks" open><summary>Upcoming straight-up selections <span>'+str(len(rows))+' fixtures</span></summary>'+web.table(['Fixture','Model pick','Shorter team price','Target (Pacific)','Actual issue (Pacific)'],rows)+'</details>'
 history=[r for r in read_optional(data,'team-yes-game-picks.csv') if hz(r['horizon'])==h and str(r['rank'])=='1' and r.get('lane')=='observed']
 if history:
  rr=[]
  for r in history:
   rr.append([de(named_game(r['game_id']))+'<small>Week '+de(r['week'])+'</small>','<b>'+de(r.get('selected_team'))+'</b><small>'+('Correct' if truth(r['correct']) else 'Incorrect')+'</small>',de(r.get('shorter_payout_team')),de(r.get('result_winner')),de(pt(r.get('quote_utc','')))])
  field='<label class="history-filter">Find a fixture <input type="search" aria-label="Filter straight-up games"></label>'
  intro+='<details class="cut-ranks archive-matches"><summary>Historical straight-up selections <span>'+str(len(rr))+' graded fixtures</span></summary>'+field+web.table(['Fixture','Straight-up pick','Shorter team price','Winner','Quote (Pacific)'],rr)+'</details>'
 return web.sec('Straight-up winner · two team YES offers',intro)
def draw(data,web,fixtures,champs,asof):
 dates=[asof]
 for filename in ['cutoffs-future.csv','team-yes-future.csv']:
  dates.extend(r['issue_utc'] for r in read_optional(data,filename) if r.get('issue_utc'))
 asof=max(dates,key=utc)
 cal=milestone_calendar(data,fixtures,asof);old=compact_rank(data)
 ranks=list({(r['horizon'],r['lane'],r['market'],r['rank']):r for r in (read_optional(data,'t15-certified-top-five.csv')+read_optional(data,'cutoffs-top-five.csv'))}.values())
 new_rank=[r for r in read_optional(data,'error-top-five.csv') if r.get('roster')=='combined' and r['design']=='strict']
 if new_rank:ranks=list({(r['horizon'],r['lane'],r['market'],r['rank']):r for r in ranks+new_rank}.values())
 by_h=defaultdict(list)
 for r in ranks:
  h=hz(r['horizon']);by_h[h].append(r)
 for r in old:
  if r['lane']=='certified' and not any(l['market']==r['market'] and l['lane']==r['lane'] and str(l['rank'])==r['rank'] for l in by_h['15m']):by_h['15m'].append(r)
 future=read_optional(data,'cutoffs-future.csv')
 delayed=defaultdict(list)
 for r in future:delayed[hz(r['horizon']),r['game_id']].append(r)
 files=['frontier-top-five.csv','frontier-future.csv','frontier-weekly-selector.csv','frontier-game-picks.csv.gz','sports-all-games.csv','ontime-first-census.csv','nearest-census.csv','t15-certified-top-five.csv','t15-certified-ranking-census.csv','t15-certified-game-picks.csv.gz','cutoffs-source-per-pick.csv.gz','team-yes-source-per-pick.csv.gz','cutoffs-scores.csv.gz','team-yes-scores.csv.gz','team-yes-weekly-selector.csv','team-yes-weekly-freezes.csv','cutoffs-weekly-selector.csv','cutoffs-feature-coverage.csv','cutoffs-grade-census.csv','team-yes.csv','team-yes-top-five.csv','team-yes-game-picks.csv','team-yes-future.csv','cutoffs-fit-folds.csv','cutoffs-weekly-freezes.csv','cutoffs-raw-coverage.csv','cutoffs-quote-distances.csv','cutoffs-ranking-census.csv','cutoffs-matched-horizons.csv','cutoff-calendar.csv','cutoffs-top-five.csv','cutoffs-game-picks.csv','cutoffs-coverage.csv','cutoffs-future.csv','cutoffs-weekly.csv']
 distances=read_optional(data,'cutoffs-quote-distances.csv')
 weekly=read_optional(data,'cutoffs-weekly.csv')
 locks=read_optional(data,'cutoffs-weekly-freezes.csv');locked_scores=read_optional(data,'cutoffs-weekly-selector.csv')
 existing=[v for v in files if (data/v).is_file()]
 all_downloads='<div class="actions">'+''.join(web.dl(p,p.replace('cutoffs-','').replace('cutoff-','').replace('.csv.gz','').replace('.csv','').replace('-',' ').title()+(' · Gzip CSV' if p.endswith('.gz') else ' CSV')) for p in existing)+'</div>'
 team_rank=[r for r in read_optional(data,'error-top-five.csv') if r.get('roster')=='combined' and r['design']=='strict team YES'] or read_optional(data,'team-yes-top-five.csv')
 out='<div class="study-entry"><p><b>Ranked across purchase designs</b>Compare season leaders, the weekly selection and matched controls.</p><a href="model-review.html">Open the season review</a></div>'+summary_table(web,by_h,team_rank)+comparison_view(data,web)+'<div class="horiz-nav" aria-label="Forecast horizon">'+''.join('<a class="horiz-link" href="#'+h+'" data-href="'+h+'">'+de(label)+'</a>' for h,label in NAV)+'</div>'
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
  if h=='15m' and (data/'t15-certified-top-five.csv').is_file():
   out+='<div class="block" data-pop="certified"><p><b>Certified totals leader · 111/175 (63.4%).</b> A separate search ranked all 36,228 reviewed settings within their certified market populations. The inverted N202 total with a 51.5% price gate and fixed-price fallback scored 111/175 against the same-contract Kalshi control at 89/175. The promoted exact-season totals leader scored 110/175 on the identical certified cohort. Current picks keep the promoted exact-season policy.</p><div class="actions">'+web.dl('t15-certified-top-five.csv','Certified-only top five')+web.dl('t15-certified-game-picks.csv.gz','Certified per-game decisions')+'</div></div>'
  if h!='15m' and 0<counts['winner']<=5:
   wins=[r for r in hist if hz(r['horizon'])==h and r['lane']=='observed' and r['market']=='winner' and str(r['rank'])=='1']
   small=[]
   for w in wins:
    settled=w.get('settled_native_side','').lower()
    small.append(de(named_game(w['game_id']))+' · '+de(w['ticker'])+' · quote '+de(pt(w['quote_utc']))+' PT · target '+de(pt(w['target_utc']))+' PT · settled '+de(w.get(settled+'_label','')))
   out+='<div class="block"><p><b>Single-ticker winner evidence covers '+str(counts['winner'])+' of 193 finals.</b> The correct/graded count here describes only those fixtures. The larger two-team YES sample below uses two different purchase contracts.</p><p>'+(' / '.join(small))+'</p></div>'
  if cohort:
   for (lane,m),rr in sorted(cohort.items(),key=lambda x:(x[0][0],MARKETS.index(x[0][1]))):
    rr.sort(key=lambda r:int(r['rank']))
    mode=('Latest signed source at/before cutoff' if lane=='observed' else 'Exact native cutoff' if lane=='exact' else 'Marketwide-certified · separate ranking' if lane=='certified' else lane.replace('_',' '))
    rows=[]
    for r in rr:
     good=n(r['correct']);graded=n(r['graded']);control=n(r['control_correct']);cand=get(r,'candidate','model_name')
     certainty=('Lower 95% Wilson bound '+f"{100*float(r['wilson_low']):.1f}%"+'; '+str(r.get('additional_correct_to_70',''))+' more correct to reach 70% on this cohort.' if r.get('wilson_low') and r.get('additional_correct_to_70') not in ('',None) else '')
     explanation='<details class="spec"><summary>Inputs and eligibility</summary><p>'+de(get(r,'feature_set','features') or 'See the signed per-game decision ledger.')+'</p>'+('<p>'+de(certainty)+'</p>' if certainty else '')+('<p>'+de(r['rule'])+'</p>' if r.get('rule') else '')+('<p>'+de(r['mode'])+'</p>' if r.get('mode') else '')+'</details>'
     rows.append([de(r['rank']),'<b>'+de(model_title(cand,m))+'</b>'+explanation,f'{good}/{graded} · {100*good/graded:.1f}%' if graded else '0/0',f'{control}/{graded}',de(get(r,'direct'))+' / '+de(get(r,'fallback')),de(get(r,'independent_graded') or '0')])
    lead=rr[0];patterns=lead.get('distinct_decisions','');named=lead.get('named_settings','');tied=lead.get('tied_correct_count','')
    audit=(f'{int(named):,} settings; {int(patterns):,} distinct decisions on this population; {int(tied):,} settings share the lead.' if named and patterns and tied else '')
    if len(rr)<5:audit+=f' {len(rr)} distinct candidates had verified decisions; the table reports all eligible distinct records.'
    grade_mix=Counter(str(z.get('grade_evidence') or 'Signed contract grade') for z in hist if hz(z['horizon'])==h and z['lane']==lane and z['market']==m and str(z['rank'])=='1')
    if grade_mix:audit+=' Settlement evidence: '+', '.join(str(v)+' '+k.replace('_',' ') for k,v in grade_mix.items())+'.'
    audit=('<p class="legend">'+de(audit)+'</p>') if audit else ''
    out+='<details class="cut-ranks" data-pop="'+de(lane)+'" '+('open' if len(cohort)<=3 or lane in ['observed','matched','paid_observed'] else '')+'><summary>'+m.title()+' <span>'+de(mode)+'</span></summary>'+audit+web.table(['Rank','Candidate','Correct / graded','Fixed Kalshi','Direct / fallback','Prior independent grades'],rows)+'</details>'
  else:
   out+='<div class="block"><p>Season scorecards require a dated pair, an attributable settlement and a registered forecast or fixed control on that same contract. Completed evidence for this cutoff appears in the downloadable ledger when available.</p></div>'
  old_locks=[r for r in locks if hz(r['horizon'])==h]
  if old_locks:
   locked=[r for r in locked_scores if hz(r['horizon'])==h and n(r['graded'])>0]
   a=web.table(['Market','Lane','Weekly selection','Fixed Kalshi','Direct decisions'],[[de(r['market'].title()),de(r['lane']),de(r['correct'])+'/'+de(r['graded']),de(r['control_correct'])+'/'+de(r['graded']),de(r['direct'])] for r in locked])
   timeline=web.table(['Week','Market','Frozen candidate','Actual freeze (Pacific)','Earlier settled','Last settlement (Pacific)'],[[de(r['week']),de(r['market'].title()),de(model_title(r['candidate'],r['market'])),de(pt(r['freeze_utc'])),de(r['earlier_settled']),de(pt(r.get('last_training_settlement_utc','')))] for r in sorted(old_locks,key=lambda v:(int(v['week']),v['market']))])
   out+='<details class="cut-ranks"><summary>Earlier-settled weekly policies <span>Freeze evidence and held accuracy</span></summary>'+a+timeline+'</details>'
  split=defaultdict(lambda:defaultdict(dict))
  for w in weekly:
   if hz(w['horizon'])==h and str(w['rank'])=='1':split[w['lane']][int(w['week'])][w['market']]=w
  for lane,periods in sorted(split.items()):
   wtable=[]
   for week,markets in sorted(periods.items()):
    rs=[]
    for m in MARKETS:
     v=markets.get(m,{})
     rs.append(('<b>'+de(v['correct'])+'/'+de(v['graded'])+'</b><small>Kalshi '+de(v['control_correct'])+'/'+de(v['graded'])+'</small>') if v.get('graded') else '—')
    wtable.append([str(week),*rs])
   out+='<details class="cut-ranks" data-pop="'+de(lane)+'"><summary>Weekly scorecards <span>'+de(lane)+' · model and control on identical rows</span></summary>'+web.table(['Week','Winner','Spread','Total'],wtable)+'</details>'
  out+=team_section(data,h,web)
  raw_rows=[v for v in source if hz(v['horizon'])==h]
  if raw_rows:out+=raw_ledger(raw_rows,web)
  raw_lookup={(r['game_id'],r['market']):r for r in raw_rows}
  times=[]
  for rr in distances:
   if hz(rr['horizon'])!=h or n(rr['graded'])==0:continue
   def dur(v):
    if v=='':return '—'
    secs=float(v)
    if secs==0:return 'At cutoff'
    if secs<60:return f'{secs:g}s'
    if secs<3600:return f'{secs/60:.1f} min'
    return f'{secs/3600:.2f} hr'
   times.append([de(rr['market'].title())+'<small>'+de(rr['lane'])+'</small>',de(rr['at_target'])+'/'+de(rr['graded']),dur(rr['median_seconds_before_target']),dur(rr['p95_seconds_before_target']),dur(rr['max_seconds_before_target'])+'<small>'+de(named_game(rr['most_distant_game']))+'</small>'])
  if times:out+='<details class="cut-ranks"><summary>How close were the prices? <span>Time before the cutoff</span></summary>'+web.table(['Market','Exactly at target','Median','95th percentile','Furthest'],times)+'</details>'
  extra=[]
  for r in sorted(cells,key=lambda a:(a['kickoff_utc'] or '9999',a['game_id'])):
   calls=delayed[h,r['game_id']];summary=[]
   for market in MARKETS:
    pool=[c for c in calls if c['market']==market];record=next((c for c in pool if str(c.get('rank','1'))=='1' and get(c,'pick','side') and get(c,'ticker')),None)
    if not record:record=next((c for c in pool if str(c.get('rank',''))=='0' and c.get('side') and c.get('ticker')),None)
    if record:
     side=record.get('side','').upper();d=get(record,'pick','label') or record.get(side.lower()+'_label') or side;q=get(record,'quote_utc','source_utc');i=get(record,'issue_utc','issued_utc')
     audit=raw_lookup.get((r['game_id'],market),{});matching=audit if audit.get('ticker')==record.get('ticker') else {}
     state=('Issued after the cutoff on its archived terms' if i and r['target_utc'] and utc(i)>utc(r['target_utc']) else 'Issued before the cutoff' if i and r['target_utc'] else 'Verified issue')
     controls=matching.get('control_side','').lower()
     details=('<br>Fixed Kalshi '+de(matching.get(controls+'_label',''))+' · '+de(matching.get(side.lower()+'_gross',''))+'× gross' if matching else '')
     summary.append('<b>'+de(d)+'</b><small>'+de(model_title(get(record,'candidate','model_name','model'),market))+'<br>Quote '+de(pt(q))+' · issue '+de(pt(i))+'<br>'+de(state)+' · '+de(get(record,'source_mode','lane'))+details+'</small>')

    elif pool:
     summary.append(de(get(pool[0],'reason','status','source_mode','lane') or 'No issued selection'))
    elif r['cutoff_reached']:
     evidence=raw_lookup.get((r['game_id'],market),{})
     if evidence.get('ticker'):
      offer=' / '.join(de(evidence.get(k+'_label',''))+' '+de(evidence.get(k+'_gross',''))+'×' for k in ('yes','no'))
      summary.append(offer+'<small>Quoted '+de(pt(evidence.get('bookmaker_update_utc','')))+' · no own-horizon ranked issue</small>')
     else:summary.append(de(evidence.get('coverage_status','No signed horizon issue').replace('_',' ')))
    else: summary.append('Cutoff ahead' if r['target_utc'] else 'Kickoff to be set')
   extra.append([de(named_game(r['game_id']))+'<small>Week '+de(r['week'])+' · kickoff '+de(pt(r['kickoff_utc']))+'</small>',de(pt(r['target_utc']))+'<small>'+('Reached' if r['cutoff_reached'] else 'Upcoming' if r['target_utc'] else 'NFL kickoff TBD')+'</small>',*summary])
  lane_rows=defaultdict(list)
  for row in hist:
   if hz(row['horizon'])==h and str(row['rank'])=='1':lane_rows[row['lane']].append(row)
  # Collapse each game to a single multi-market row so the same result remains easy to compare.
  for lane,all_rows in sorted(lane_rows.items()):
   lookup=defaultdict(dict)
   for r in all_rows:lookup[(int(r['week']),r['game_id'])][r['market']]=r
   if lookup:
    assembled=[]
    for (w,g),mr in sorted(lookup.items()):
     cells=[]
     for m in MARKETS:
      rec=mr.get(m)
      if not rec:cells.append('—');continue
      side=rec['side'].lower();cs=rec['control_side'].lower();settled=rec.get('settled_native_side','').lower();name=rec.get(side+'_label') or side.upper()
      rtext=('<b>'+de(name)+'</b> <small>'+('Correct' if truth(rec['correct']) else 'Incorrect')+' · '+('Direct' if truth(rec.get('direct')) else 'Fallback')+'</small><small>Market '+de(rec.get(cs+'_label') or cs.upper())+' · settled '+de(rec.get(settled+'_label') or settled.upper())+'</small><small>Quote '+de(pt(rec.get('quote_utc','')))+'</small>')
      cells.append(rtext)
     assembled.append([de(named_game(g))+'<small>Week '+str(w)+'</small>',*cells])
    field='<label class="history-filter">Find a fixture <input type="search" placeholder="Team or week" aria-label="Filter '+de(lane)+' historical selections"></label>'
    out+='<details class="cut-ranks archive-matches" data-pop="'+de(lane)+'"><summary>Historical game decisions <span>'+de(lane.replace('_',' '))+' · '+str(len(lookup))+' fixtures</span></summary>'+field+web.table(['Fixture','Winner','Spread','Total'],assembled)+'</details>'
  out+=web.sec('Upcoming cutoff calendar',web.table(['Fixture','Cutoff (Pacific)','Winner','Spread','Total'],extra,'schedule'))
  out+='</section>'
 js="""const valid=['5d','1d','1h','15m-observed','15m-exact'];function selectHorizon(){const route=valid.includes(location.hash.slice(1))?location.hash.slice(1):'15m-exact';const id=route.startsWith('15m')?'15m':route;const lane=route.endsWith('observed')?'observed':'exact';document.querySelectorAll('[data-panel]').forEach(x=>{x.hidden=x.dataset.panel!==id;if(x.hidden)return;x.querySelectorAll('[data-pop]').forEach(y=>{y.hidden=id==='15m'&&y.dataset.pop!==lane&&!(lane==='exact'&&y.dataset.pop==='certified');});});document.querySelectorAll('[data-href]').forEach(x=>x.setAttribute('aria-current',x.dataset.href===route?'page':'false'));}window.addEventListener('hashchange',selectHorizon);selectHorizon();document.querySelectorAll('.archive-matches input').forEach(input=>input.addEventListener('input',()=>{const term=input.value.trim().toLowerCase();input.closest('details').querySelector('.history-filter').nextElementSibling.querySelectorAll('tbody tr').forEach(row=>row.hidden=!row.cells[0].textContent.toLowerCase().includes(term));}));"""
 return web.doc('cutoffs','Forecast cutoffs','Historical matched contracts and scheduled eligibility at four pregame times. All clocks below are Pacific. '+de('Snapshot '+pt(asof)+' PT.'),'<div class="entry-cutoffs"><a href="coverage.html"><b>All 193 games · on-time, nearest and strict evidence ↗</b></a></div>'+out+web.sec('Download the underlying rows',all_downloads),js)
