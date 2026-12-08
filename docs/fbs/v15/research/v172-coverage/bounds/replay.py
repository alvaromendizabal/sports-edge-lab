"""Audit the maximum correct grades on extensions of the frozen 2026 policy tape."""
from pathlib import Path
import io,json,gzip,csv,hashlib,zipfile,math,sys
from collections import defaultdict,Counter
from datetime import datetime
from fractions import Fraction
import numpy as np
import os
sys.path.insert(0,os.environ['FBS_OBSERVED_PACKAGE'])
from observed168 import load_laws
assert hashlib.sha256(Path('source.zip').read_bytes()).hexdigest()=='27cc028d63427921cf2af280daa55d6e160d7730a2e926f659b1dcd5a99baae5'
z=zipfile.ZipFile('source.zip'); out=Path('out'); out.mkdir(exist_ok=True)
def rows(n):return list(csv.DictReader(io.TextIOWrapper(gzip.GzipFile(fileobj=z.open(n)))))
def jlines(n):return [json.loads(x) for x in (gzip.decompress(z.read(n)) if n.endswith('.gz') else z.read(n)).splitlines()]
def pack_csv(path,rows):
 b=io.StringIO();w=csv.DictWriter(b,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows);path.write_bytes(gzip.compress(b.getvalue().encode(),mtime=0))
def digest(b):return hashlib.sha256(b).hexdigest()
ts={(x['game_id'],x['kind']):x for x in jlines('targets.jsonl') if str(x['season'])=='2026' and x['fixture_status']=='completed' and x['kind'] in ('total','spread') and x['evidence_level']=='certified'}
settles={x['target_sha256']:x for x in jlines('settlements.jsonl')}
menus={(x['game_id'],x['kind']):x for x in jlines('menus.jsonl.gz') if str(x['season'])=='2026' and x['kind']=='total'}
grids=defaultdict(list)
for r in rows('v170-joint-contract-grids.csv.gz'):
 if r['kind']=='total':grids[r['game_id']].append(r)
gaps={(r['game_id'],r['kind']):r for r in rows('v169-t15-gaps.csv.gz')}
reg=json.loads(z.read('FBS_V166_FAMILY_ROUTING_REGISTRATION.json')); families=sorted(reg['sources']); model='earlier_season/pooled_opponents/ridge_2016'
zz=zipfile.ZipFile(io.BytesIO(zipfile.ZipFile(io.BytesIO(z.read('FBS_V166_FAMILY_ROUTING_DECISIONS.zip'))).read('total/certified.zip')))
folds=[r for r in json.loads(zz.read('folds.json')) if r['clock']=='earlier_season' and r['season']==2026]
def weights(f):return {family: Fraction(2*k-n,n+2*reg['prior_pseudocount_each_side']) for family,k,n in zip(families,f['earlier_challenger_wins'],f['earlier_direct_disagreements']) if n>=reg['minimum_pairs'] and family!='ridge_2016'}
w=weights(folds[0]); assert all(weights(f)==w for f in folds)
assert {k for k,v in w.items() if v>0}=={'native_control','native_blends','nfl_total_transfer','trees_2020'}
order=json.loads(zz.read('order.json'));vs=np.frombuffer(zz.read('family-votes.i1'),dtype='int8').reshape(len(order),len(families)); real=np.frombuffer(zz.read(model+'.u1'),dtype='uint8')%2
tape={r[0]:(vs[i],real[i]) for i,r in enumerate(order) if r[2]==2026}
fit=next(r for r in json.loads(z.read('V15_EARLIER_FIT_RECEIPTS.json')) if r['policy_id']=='fbs_nfl_tree_total_calibrated_q45' and r['season']==2026 and r['evidence_level']=='certified')
(c,),(scale,),(inter,slope)=fit['transform_and_coefficients']
grade,index,ident,pre,lawsha=load_laws(Path('v158.pyz').resolve())
def when(s):return datetime.fromisoformat(s.replace('Z','+00:00')).timestamp()
def maj(a):return 2*sum(a)>len(a) if a else None
def project(t,laws,control,price=None):
 ridge=laws.get('ridge2020');tree=laws.get('trees2020')
 fixed,anchor=grade.probability(t,ridge,'local') if ridge else (None,control)
 yes=int(anchor=='YES');votes={'native_control':int(control=='YES'),'native_blends':None,'trees_2020':None,'nfl_total_transfer':None}
 if ridge:
  if price is not None:votes['native_blends']=int(maj([(w*fixed+(100-w)*price)/100>.5 for w in (25,50,75)]))
  elif control==anchor:votes['native_blends']=yes
  else:votes['native_blends']='either'
 if tree:
  p,_=grade.probability(t,tree,'global');pcl=max(1e-6,min(1-1e-6,p));lp=math.log(pcl/(1-pcl))
  cal=1/(1+math.exp(-max(-35,min(35,inter+slope*(lp-c)/scale))))
  votes['nfl_total_transfer']=int(maj([p>.45,(1-p)>.45,cal>.45]))
  votes['trees_2020']=int(maj([grade.probability(t,tree,m)[1]=='YES' for m in ('global','local','point')]))
 return yes,votes
allr=[];contracts=[];check=Counter()
for (gid,kind),t in sorted(ts.items()):
 h=t['target_sha256']; settled=settles.get(h,{});native=settled.get('result')
 rec={k:t[k] for k in ('game_id','away','home','kind','cutoff_utc','target_sha256','menu_sha256')}
 rec.update(certified_grade=int(native in ('YES','NO')),contract_options='',leader_min='',leader_max='',reason='')
 if kind=='spread':
  rec['reason']='Counted in certified cohort' if rec['certified_grade'] else 'One potential additional success for each open game'
  allr.append(rec);continue
 start=when(t['scheduled_start_utc']);cut=when(t['cutoff_utc']);assert start-cut==900
 laws={r['model']:r for r in grade.forecast_rows(t,ident,index,pre,cut)}
 if native in ('YES','NO'):
  saved_v,saved=tape[h]; ctrl=t['control_side']; a,votes=project(t,laws,ctrl,float(t['yes_ask'])/(float(t['no_ask'])+float(t['yes_ask'])))
  for f,v in votes.items():
   assert (-1 if v is None else v)==saved_v[families.index(f)],(gid,f,v,saved_v[families.index(f)])
  dissent=sum((val for f,val in w.items() if saved_v[families.index(f)]>=0 and saved_v[families.index(f)]!=a),Fraction())
  assert saved==(1-a if dissent>0 else a),(gid,saved,dissent)
  good=int(saved==int(native=='YES'));rec.update(leader_min=good,leader_max=good,reason='Replayed sealed decision and four positive-weight family votes');check['certified']+=1;check['correct']+=good
 else:
  g=gaps.get((gid,kind),{}); option=grids.get(gid,[]);rec.update(leader_min=0,leader_max=1,reason='Both grades possible')
  if g.get('complete_native_menu')=='True' and g.get('incumbent_ticker') and option:
   expected={g['incumbent_ticker'],*filter(None,g['remaining_competing_tickers'].split('|'))}; assert {x['ticker'] for x in option}==expected
   possible=set();members={m['ticker']:m for m in menus[gid,kind]['members']}
   for r in option:
    tick=r['ticker'];m=members[tick];controlset=set(r['feasible_control_sides'].replace(',', '|').split('|'));assert controlset<={'YES','NO'}
    truth=r['settlement'];assert truth in ('YES','NO') and len(r['settlement_source_sha256'])==64
    known=r['observed_incumbent']=='True'
    price=float(m['yes_ask'])/(float(m['yes_ask'])+float(m['no_ask'])) if known else None
    for ctrl in sorted(controlset):
     anchor,vs_=project(dict(t,**m),laws,ctrl,price); forced=all(v in (anchor,None) for v in vs_.values())
     grades={int(anchor==int(truth=='YES'))} if forced else {0,1}
     possible.update(grades)
     contracts.append(dict(game_id=gid,ticker=tick,control_side=ctrl,anchor=anchor,**vs_,settlement=truth,forced_anchor=int(forced),possible_grades='|'.join(map(str,sorted(grades))),terms_sha256=m['terms_sha256'],settlement_sha256=r['settlement_source_sha256']))
   rec.update(contract_options=len(option),leader_min=min(possible),leader_max=max(possible),reason='All admissible contracts force the same grade' if len(possible)==1 else 'Both grades allowed by conservative bounds')
   check['exhaustive_games']+=1
  check['open_max']+=rec['leader_max'];check['open_min']+=rec['leader_min']
 allr.append(rec)
assert (len(allr),check['certified'],check['correct'])==(1802,606,336)
pack_csv(out/'portfolio-fixture-bounds.csv.gz',allr);pack_csv(out/'portfolio-contract-witnesses.csv.gz',contracts)
d=dict(scope='Frozen V171 validation decision tapes for 901 completed 2026 FBS fixtures, conditional on extension with one grade per missing game. Re-training or new policies form a different portfolio.',source_manifest_sha256='80136227c5735c46492afb60a61249c637faa897494f272b4849ab1d4f54cf69',registration_commit='f8a78a2b5c223bf3f216f022d312177d058dfa75',required_for_70=631,spread=dict(highest_certified_correct=355,graded=658,open_games=243,optimistic_full_season_max=598),total=dict(unique_leader='family disagreement / earlier_season / pooled_opponents / ridge_2016',highest_certified_correct=336,graded=606,open_games=295,leader_full_season_min=336+check['open_min'],leader_full_season_max=336+check['open_max'],other_portfolio_maximum_certified_correct=335,others_optimistic_full_season_max=630,portfolio_full_season_max=max(630,336+check['open_max'])),witness=dict(check,forced_open_losses=295-check['open_max'],forced_open_wins=check['open_min'],positive_weight_groups=[k for k,x in w.items() if x>0],signed_weights={k:str(v) for k,v in w.items()},held_families_replayed=4,held_family_decisions_checked=4*check['certified'],held_leader_decisions_checked=check['certified'],open_contract_control_combinations=len(contracts),test='A registered router can flip only for a strictly positive sum of earlier-season dissent weights. Where all positive-weight families agree with the anchor or abstain on every feasible contract and control side, every feasible selection keeps the original side. Other uncertainty is counted optimistically.',fixture_bounds_sha256=digest((out/'portfolio-fixture-bounds.csv.gz').read_bytes()),contract_witness_sha256=digest((out/'portfolio-contract-witnesses.csv.gz').read_bytes())))
(out/'portfolio-bound-summary.json').write_text(json.dumps(d,indent=2)+'\n')
print(d,flush=True)
