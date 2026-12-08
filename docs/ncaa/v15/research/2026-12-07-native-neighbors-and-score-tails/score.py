"""Grade the preregistered NCAA neighboring-contract and empirical-tail transfers."""
import argparse,csv,gzip,hashlib,io,json,math,re,zipfile
from collections import Counter,defaultdict
from datetime import datetime,timedelta
from fractions import Fraction
from pathlib import Path
from zoneinfo import ZoneInfo
Q=Fraction
POLICIES=['neighbors_only','half_neighbors','tail_only','half_tail','archived_vote_else_half_neighbors','archived_vote_else_half_tail']
ARCHIVE='deployed_mix_calibrated'
def utc(x):return datetime.fromisoformat(x.replace('Z','+00:00')) if x else None
def read(path):
 with (gzip.open if str(path).endswith('.gz') else open)(path,'rt') as f:return list(csv.DictReader(f))
def write(path,rows):
 out=io.StringIO();w=csv.DictWriter(out,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows);b=out.getvalue().encode();path.write_bytes(gzip.compress(b,mtime=0) if path.suffix=='.gz' else b)
def week(dt):return tuple(dt.astimezone(ZoneInfo('America/Los_Angeles')).isocalendar()[:2])
def priors(archive,l):
 sport='mens' if l=='ncaam' else 'womens';scores={};last=None;hashes={}
 with zipfile.ZipFile(archive) as z:
  for n in z.namelist():
   if not n.startswith('recaps/'+sport+'-college-basketball/'):continue
   d=json.loads(z.read(n));t=utc(d.get('score_available_at'))
   if not(d.get('kind')=='Recap' and d.get('numeric_score_in_source') and t and t<utc('2026-11-01T00:00:00Z') and re.fullmatch('[0-9a-f]{64}',d.get('sha256',''))):continue
   teams=d['teams']
   if len(teams)!=2 or len({i['team_id'] for i in teams})!=2:continue
   pair=tuple(int(i['score']) for i in teams);gid=d['espn_id'];assert scores.get(gid,pair)==pair
   scores[gid]=pair;last=max(t,last or t);hashes[gid]=d['sha256']
 return {'spread':Counter(v for a,b in scores.values() for v in [a-b,b-a]),'total':Counter(a+b for a,b in scores.values())},dict(prior_games=len(scores),latest_prior_score=last.isoformat(),sha256=hashlib.sha256(json.dumps(hashes,sort_keys=True).encode()).hexdigest())

# Imported unchanged from the NFL empirical-tail donor.
def signal(history, t):
    if "line" not in t or len(history)<24:
        return None
    m, line = t["market"], Fraction(t["line"])
    home, away = t["home"], t["away"]
    yes_team = t["team"]
    def example(row, focal=None):
        _,_,ar,a,hr,h,_ = row
        if m=="total":
            return int(a+h>line)
        if m=="winner" and a==h:
            return None
        if focal is None:
            margin=h-a if yes_team==home else a-h
        else:
            margin=a-h if ar==focal else h-a
            if focal!=yes_team:
                margin=-margin
        return int(margin>line)
    def valid(vals):
        return [v for v in vals if v is not None]
    pool=valid(example(r) for r in history[-272:])
    if len(pool)<24:
        return None
    samples=[]
    for team in (home,away):
        team_history=[r for r in history if team in (r[2],r[4])][-8:]
        group=valid(example(r,team) for r in team_history)
        if not group:
            return None
        samples.extend(group)
    return float((sum(samples)+5*Fraction(sum(pool),len(pool)))/(len(samples)+5))
def frozen_history(fixtures,clocks,held):
 freezes={}
 for f in fixtures.values():
  start=utc(f.get('scheduled_start'))
  if start:
   cut=start-timedelta(minutes=15);wk=week(cut);freezes[wk]=min(cut,freezes.get(wk,cut))
 out={};report=[]
 for wk,freeze in sorted(freezes.items()):
  if wk not in held:continue
  history=[];witness=[]
  for gid,rec in clocks.items():
   f=fixtures.get(gid)
   if not f or f['status']!='completed' or rec.get('source')!='native_final_margin_and_total':continue
   t=utc(rec.get('available_at'));start=utc(f.get('scheduled_start'));hs=rec.get('source_hashes',[])
   if not start or start+timedelta(hours=48)>freeze or not t or not start<t<freeze or len(set(hs))<2 or not all(re.fullmatch('[0-9a-f]{64}',h) for h in hs):continue
   if not all(f.get(k)==rec.get(k) for k in ('home','away','home_points','away_points')):continue
   history.append([start.isoformat(),gid,rec['away'],int(rec['away_points']),rec['home'],int(rec['home_points']),2026]);witness.append((gid,t.isoformat(),sorted(hs)))
  history.sort();latest=max((t for g,t,h in witness),key=utc,default='');out[wk]=(freeze,history,latest)
  report.append(dict(week=str(wk),freeze=freeze.isoformat(),native_score_games=len(history),latest_score_available_at=latest,source_set_sha256=hashlib.sha256(json.dumps(sorted(witness)).encode()).hexdigest()))
 return out,report
def axis(m,line,yes_home):
 k=math.floor(line)+1
 return k if m=='total' or yes_home else 1-k
def estimator(r,prov,book,m,menu_market,x,home_yes,target_line,prior):
 rows=defaultdict(list);cut=utc(r['cutoff']);source='';last='';gap='';held=None
 if r['evidence']=='provider_observed':
  if not book:return None,'provider menu unavailable','','',''
  snap,source,received,eid,ladder=book
  if not snap or utc(snap)!=utc(prov['provider_snapshot_utc']) or eid!=prov['event_id'] or utc(snap)>cut:return None,'matched provider snapshot unavailable','','',''
  source=hashlib.sha256(source.encode()).hexdigest()
  clocks=[]
  for raw_strike,qt,ticker,p0,p1 in ladder:
   a,b=Q(p0),Q(p1);s=Q(raw_strike)
   # Whole-number provider handicaps do not identify the equality outcome.
   if s.denominator!=2:continue
   strike=math.floor(s)+1;p=b/(a+b)
   if m!='winner' and ticker==r['ticker'] and strike==x and utc(qt)==utc(r['selected_quote_utc']):
    held=p
   rows[strike].append(p);clocks.append(utc(qt))
  last=max(clocks).isoformat() if clocks else ''
  if m!='winner' and (held is None or abs(float(held if home_yes else 1-held)-float(r['selected_market_probability']))>1.e-10):
   return None,'held pair absent from identical provider snapshot',source,last,''
 else:
  if not book:return None,'authenticated native menu or held price unavailable','','',''
  qt,source,term_digest,selected,ladder=book
  if utc(qt)!=cut:return None,'mismatched native menu cutoff',source,qt,''
  if m!='winner' and selected!=r['ticker']:return None,'selected contract does not match native seal',source,qt,''
  for ticker,k,p,sha in ladder:
   rows[k].append(Q(p))
   if ticker==r['ticker'] and k==x:held=Q(p)
  if m!='winner' and (held is None or abs(float(held if home_yes else 1-held)-float(r['selected_market_probability']))>1.e-10):return None,'held price or terms disagree with frozen target',source,qt,''
  last=qt
 left=max((k for k in rows if k<x),default=None);right=min((k for k in rows if k>x),default=None)
 if left is None or right is None:return None,'no two-sided bracket around held economic threshold',source,last,''
 a=sum(rows[left])/len(rows[left]);b=sum(rows[right])/len(rows[right]);v=sum(1+prior[k] for k in range(left,x));w=sum(1+prior[k] for k in range(left,right))
 p=a+(b-a)*Q(v,w)
 return p if home_yes else 1-p,'',source,last,f'{left}|{right}'
def choose(p,r):
 if p is None or abs(float(p)-0.5)<1.e-12:return r['control']
 return r['positive'] if p>0.5 else r['negative']
def main(a,l):
 root=a.archive/l;fixtures={r['game_id']:r for r in json.loads((root/'state/fixtures.json').read_bytes())};clocks=json.loads((root/'state/official_score_clocks.json').read_bytes());nat={r['game_id']:r for r in read(a.public/l/'exact-regrade/fixtures.csv.gz')};prov={(r['game_id'],r['market']):r for r in read(a.archive/'outputs'/l/'provider-targets.csv')}
 previous=read(a.baseline/(l+'-decisions.csv.gz'));gaps=read(a.baseline/(l+'-gaps.csv.gz'));book=json.loads(gzip.open(a.menus/(l+'-menus.json.gz'),'rt').read())
 incidence={(r['game_id'],r['market'],r['evidence']) for r in previous+gaps}
 for g,f in nat.items():
  if f['status']!='completed':continue
  for m in ('winner','spread','total'):
   for e in (('verified','provider_observed') if m=='winner' else ('certified','observed','provider_observed')):
    if (g,m,e) in incidence:continue
    assert not f.get(m+'_settlement') and not prov.get((g,m),{}).get('official_score_side'),'new graded contract needs reconstruction'
    why='historical Kalshi provider event absent from both catalog and bulk at or before cutoff' if e=='provider_observed' else f.get(m+'_'+e+'_missing_reason') or 'native exact cutoff unavailable'
    gaps.append(dict(game_id=g,away=f['away'],home=f['home'],market=m,evidence=e,reason=why))
 freq,prior=priors(a.archive/'prior-tournament-inputs.zip',l)
 freezes,history_report=frozen_history(fixtures,clocks,{week(utc(r['cutoff'])) for r in previous})
 counts=defaultdict(Counter);decisions=[];contracts=set()
 for r in previous:
  g,m,pop=r['game_id'],r['market'],r['evidence'];key=g,m,pop;assert key not in contracts;contracts.add(key)
  f=fixtures[g];n=nat[g];v=prov.get((g,m),{});cut=utc(r['cutoff']);home=r['home'];away=r['away'];assert (home,away)==(f['home'],f['away'])
  provider=pop=='provider_observed'
  if m=='winner':team=home;line=Q(0)
  elif m=='total':team='Over';line=Q(r['home_margin_or_total_threshold'])
  elif provider:
   team,hd=v['yes_label'].rsplit(' ',1);line=-Q(hd)
  else:team=n['spread_yes_team'];line=-Q(n['spread_yes_handicap'])
  assert m=='total' or team in (home,away)
  direct_positive=m=='total' or team==home;strike=axis(m,line,direct_positive);mm='total' if m=='total' else 'spread'
  source=book['provider' if provider else 'native'].get(g,{}).get(mm)
  pn,ng,hashes,quote,bracket=estimator(r,v,source,m,mm,strike,direct_positive,line,freq[mm])
  freeze,history,latest=freezes[week(cut)];assert freeze<=cut
  pt=signal(history,dict(market=m,line=str(line),home=home,away=away,team=team))
  tg='' if pt is not None else ('fewer than 24 witnessed league games before weekly freeze' if len(history)<24 else 'one or both teams lack earlier eligible final score')
  mp=float(r['selected_market_probability']) if r.get('selected_market_probability') else None
  def average(p):return (float(p)+mp)/2 if p is not None and mp is not None else None
  ar=json.loads(r['archive_vote_and_last_input']).get(ARCHIVE);original=json.loads(r['archived_points_issue_times']).get(ARCHIVE,'')
  if ar:assert utc(ar[1])<=cut and (not original or utc(original)<=cut)
  archive=ar[0] if ar else r['control'];assert archive in (r['positive'],r['negative'])
  results=[]
  for i,p in enumerate([pn,average(pn),pt,average(pt),average(pn),average(pt)]):
   vote=choose(p,r);route='direct' if p is not None and abs(float(p)-.5)>=1.e-12 else 'market_fallback'
   if i>=4 and ar:vote=archive;route='archived'
   c=counts[m,pop,POLICIES[i]]; c['graded']+=1;c['correct']+=vote==r['actual'];c['kalshi_correct']+=r['control']==r['actual'];c['archived_control_correct']+=archive==r['actual']
   c[route]+=1;c[route+'_correct']+=vote==r['actual'];c[route+'_kalshi_correct']+=r['control']==r['actual'];c['model_only']+=vote==r['actual'] and r['control']!=r['actual'];c['kalshi_only']+=vote!=r['actual'] and r['control']==r['actual']
   c['model_only_vs_archive']+=vote==r['actual'] and archive!=r['actual'];c['archive_only_vs_model']+=vote!=r['actual'] and archive==r['actual']; c['selected_price_missing']+=mp is None
   results.append(('1' if vote==r['positive'] else '0',{'direct':'D','archived':'A','market_fallback':'F'}[route]))
  decisions.append(dict(game_id=g,home=home,away=away,market=m,evidence=pop,ticker=r['ticker'],cutoff_utc=r['cutoff'],selected_quote_utc=r['selected_quote_utc'],original_points_issue_at=r['original_points_issue_at'],original_side_issue_at=(n.get(m+'_original_native_issued_at') or r['original_side_issue_at']) if not provider else r['original_side_issue_at'],saved_deployed_points_issue_at=original,saved_deployed_last_input=ar[1] if ar else '',saved_deployed_pick=ar[0] if ar else '',selected_p=r['selected_market_probability'],weekly_freeze=freeze.isoformat(),tail_latest_score_utc=latest,tail_history_count=len(history),positive=r['positive'],negative=r['negative'],actual=r['actual'],kalshi=r['control'],archive_baseline=archive,threshold_axis=strike,bracket=bracket,original_frozen_menu_seal=(n.get(mm+'_target_seal') or '') if not provider else '',menu_proof_sha256=hashes,menu_quote_utc=quote,p_neighbors=round(float(pn),9) if pn is not None else '',neighbors_gap=ng,p_tail=round(pt,9) if pt is not None else '',tail_gap=tg,picks=''.join(x for x,_ in results),routes=''.join(x for _,x in results)))
 completed=sum(f['status']=='completed' for f in nat.values());gs=Counter((r['market'],r['evidence']) for r in gaps)
 score=[]
 for (m,pop,pol),c in sorted(counts.items()):
  assert c['graded']+gs[m,pop]==completed,(l,m,pop,completed,c['graded'],gs[m,pop])
  assert c['correct']-c['kalshi_correct']==c['model_only']-c['kalshi_only']
  score.append(dict(market=m,evidence=pop,policy=pol,graded=c['graded'],completed_fixtures=completed,missing=gs[m,pop],correct=c['correct'],accuracy_pct=round(100*c['correct']/c['graded'],3),kalshi_correct=c['kalshi_correct'],archive_correct=c['archived_control_correct'],direct=c['direct'],direct_correct=c['direct_correct'],direct_kalshi_correct=c['direct_kalshi_correct'],archive_direct=c['archived'],archive_direct_correct=c['archived_correct'],fallback=c['market_fallback'],fallback_correct=c['market_fallback_correct'],model_only=c['model_only'],kalshi_only=c['kalshi_only'],model_only_vs_archive=c['model_only_vs_archive'],archive_only_vs_model=c['archive_only_vs_model'],selected_price_missing=c['selected_price_missing']))
 write(a.out/(l+'-decisions.csv.gz'),decisions);write(a.out/(l+'-scorecards.csv'),score);write(a.out/(l+'-missing.csv.gz'),gaps);write(a.out/(l+'-training-clocks.csv'),history_report)
 print(l,'decisions',len(previous),'scorecards',len(score),'missing',len(gaps),'prior',prior,'archive_receipts',book['checks'],flush=True)
 return dict(prior=prior,training_sources=history_report,verified_provider_receipts=book['provider_receipts'],native_lookup_counts=book['checks'],completed_fixtures=completed,graded_contract_cohorts=len(previous),coverage_gap_rows=len(gaps),fixture_rows=len(nat))
if __name__=='__main__':
 p=argparse.ArgumentParser()
 for k in ('public','archive','baseline','menus','out'):p.add_argument('--'+k,type=Path,required=True)
 a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True);summary={l:main(a,l) for l in ['ncaam','ncaaw']};(a.out/'receipt.json').write_text(json.dumps(summary,indent=2)+'\n')
