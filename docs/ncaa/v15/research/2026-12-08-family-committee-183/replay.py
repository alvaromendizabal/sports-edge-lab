"""Recount held, separately elected NCAA committee policies from published bit ballots."""
import argparse
import csv
import gzip
import hashlib
import io
import json
import math
from collections import defaultdict
from datetime import datetime, time, timedelta, timezone
from pathlib import Path
from statistics import NormalDist
from zoneinfo import ZoneInfo
import numpy as np

def read(p):
    with (gzip.open(p,'rt',newline='') if p.suffix=='.gz' else p.open(newline='')) as stream:
        return list(csv.DictReader(stream))

def write(p,rows):
    buf=io.StringIO(newline=''); writer=csv.DictWriter(buf,list(rows[0]),lineterminator='\n')
    writer.writeheader();writer.writerows(rows);data=buf.getvalue().encode()
    p.write_bytes(gzip.compress(data,mtime=0) if p.suffix=='.gz' else data)

def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def ts(s): return datetime.fromisoformat(s.replace('Z','+00:00'))
def integer(a): return int.from_bytes(a.tobytes(),'big')
def pack(a): return integer(np.packbits(a))
def bit(a,i,n): return (a>>(((n+7)//8)*8-1-int(i)))&1
def stamp(t): return datetime.fromtimestamp(t,timezone.utc).isoformat()
def monday(t):
    pf=ZoneInfo('America/Los_Angeles');d=t.astimezone(pf).date()
    return datetime.combine(d-timedelta(days=d.weekday()),time.min,pf).timestamp()
def interval(c,n):
    z=NormalDist().inv_cdf(.975);v=c/n;den=1+z*z/n;center=(v+z*z/(2*n))/den
    half=z*math.sqrt(v*(1-v)/n+z*z/(4*n*n))/den
    return round(center-half,5),round(center+half,5)

def menu(d,inc):
    choices={}
    for family,key in [('team','team_all_picks'),('points','points_all_picks')]:
        if key in d:
            choices[family]={}
            for i,v in enumerate(d[key]):choices[family].setdefault(integer(v),i)
    choices['incumbent']={inc:0}
    archive=d['archive_direct']; positive=d['archive_positive']; conf=d['confidence'];gates=d['gates']
    family={};total=0
    for fi,fb in enumerate(('market','curve','stack16')):
        fallback=d['fallback_'+fb]
        for gi,gate in enumerate(gates):
            active=archive&np.packbits(conf<=gate)
            votes=(active&positive)|(~active&fallback)
            for j,v in enumerate(votes):family.setdefault(integer(v),(fi*len(gates)+gi)*len(archive)+j)
            total+=len(votes)
    choices['confidence']=family
    return choices,total+len(d['team_all_picks'])+1+(len(d['points_all_picks']) if 'points_all_picks' in d else 0)

def rank(family,history,truth):
    # Identical prior histories have identical rank. The smaller registration index wins.
    groups={}
    for votes,idx in family.items():
        h=votes&history
        if h not in groups or idx<groups[h][0]:groups[h]=(idx,votes)
    ordered=sorted((((h^truth)&history).bit_count(),idx,v) for h,(idx,v) in groups.items())
    return ordered[:3]

def majority(votes,control):
    n=len(votes);return int(sum(votes)>n/2) if sum(votes)*2!=n else control

POLICIES=('equal_family','three_distinct_per_family','three_best_families','two_thirds_incumbent')
def cards(rows):
    out=[];parts=defaultdict(list)
    for r in rows:parts[r['league'],r['market'],r['evidence']].append(r)
    for (lg,m,e),rs in sorted(parts.items()):
        n=len(rs);ctl=sum(x['kalshi']==x['actual'] for x in rs)
        for p in POLICIES:
            c=sum(x[p]==x['actual'] for x in rs);a=sum(x[p]==x['actual']!=x['kalshi'] for x in rs);b=sum(x[p]!=x['actual']==x['kalshi'] for x in rs)
            assert c-ctl==a-b
            lo,hi=interval(c,n)
            out.append(dict(league=lg,market=m,evidence=e,policy=p,correct=c,graded=n,kalshi_correct=ctl,incumbent_correct=sum(x['incumbent']==x['actual'] for x in rs),
                   model_only=a,kalshi_only=b,changed_from_incumbent=sum(x[p]!=x['incumbent'] for x in rs),
                   active_before_tip=sum(int(x['active_committee']) for x in rs),missing_completed=(2014 if lg=='ncaam' else 1963)-n,wilson95_low=lo,wilson95_high=hi,additional_correct_to_70=max(0,(7*n+9)//10-c)))
    return out

def run(root,out):
    out.mkdir(parents=True,exist_ok=True)
    study=root/'research/2026-12-07-nfl-market-residuals';source=study/'held-contracts.csv.gz'
    incumbent_file=root/'research/2026-12-08-nba-weekly-selector/held-comparison.csv.gz'
    rows=read(source);incumbents={(r['league'],r['market'],r['evidence'],r['game_id']):r for r in read(incumbent_file)}
    byscope=defaultdict(list)
    for r in rows:byscope[r['league'],r['market'],r['evidence']].append(r)
    decisions=[];freezes=[];sha={source.name:digest(source),incumbent_file.name:digest(incumbent_file)};bases={}
    for (lg,market,evidence),panel in sorted(byscope.items()):
        if evidence=='certified':continue
        n=len(panel);path=study/f'{lg}-{market}-{evidence}.npz';sha[path.name]=digest(path)
        incumbent=[]
        for i,r in enumerate(panel):
            alt=incumbents[lg,market,evidence,r['game_id']]
            assert int(r['row'])==i and (r['ticker'],r['actual'],r['kalshi'])==(alt['contract'],alt['settled'],alt['kalshi'])
            incumbent.append(alt['weekly_pick']==r['positive'])
        inc=pack(incumbent);weeks=np.array([monday(ts(r['cutoff_utc'])) for r in panel])
        with np.load(path,allow_pickle=False) as d:
            truth=pack(d['actual']);control=pack(d['kalshi']);st=d['settlement']
            assert len(weeks)==d['width']==len(incumbent) and all((r['actual']==r['positive'])==bool(bit(truth,i,n)) and (r['kalshi']==r['positive'])==bool(bit(control,i,n)) for i,r in enumerate(panel))
            assert np.all(np.isnan(st)|(st>d['cutoff']));choices,num=menu(d,inc)
            for w in np.unique(weeks):
                earlier=(weeks<w)&(st<w);prior=pack(earlier);held=pack(weeks==w);warm=earlier.sum()>=32
                ranks={};family_order=[]
                if warm:
                    for family,opts in choices.items():
                        ranks[family]=rank(opts,prior,truth)
                        assert ranks[family]==rank(opts,prior,truth^held)
                    family_order=sorted(choices,key=lambda fm:(ranks[fm][0][0],fm))
                freezes.append(dict(league=lg,market=market,evidence=evidence,freeze_utc=stamp(w),earlier_graded=int(earlier.sum()),
                   last_earlier_settlement=stamp(max(st[earlier])) if earlier.any() else '',held=int((weeks==w).sum()),fixed_settings=num,
                   families=','.join(sorted(choices)),distinct_current_families=len(choices),representatives=json.dumps({k:[x[1] for x in v] for k,v in ranks.items()},sort_keys=True,separators=(',',':'))))
                for i in np.flatnonzero(weeks==w):
                    r=panel[i];ctr=bit(control,i,n);inc_side=bit(inc,i,n);aq=bool(r['quote_utc'] and ts(r['quote_utc']).timestamp()>=w)
                    if not aq or not warm:
                        votes=[ctr if not aq else inc_side]*4
                    else:
                        heads={fm:bit(ls[0][2],i,n) for fm,ls in ranks.items()}
                        primary=list(heads.values()); strong=sum(x!=inc_side for x in primary)*3>=2*len(primary)
                        votes=[majority(primary,ctr),majority([majority([bit(s[2],i,n) for s in ls],ctr) for ls in ranks.values()],ctr),
                               majority([heads[fm] for fm in family_order[:3]],ctr),1-inc_side if strong else inc_side]
                    record=dict(league=lg,market=market,evidence=evidence,game_id=r['game_id'],ticker=r['ticker'],positive=r['positive'],negative=r['negative'],
                      cutoff_utc=r['cutoff_utc'],quote_utc=r['quote_utc'],original_points_issue_utc=r['original_points_issue_at'],component_original_side_utc=r['original_side_issue_at'],
                      settlement_epoch=r['settlement_epoch'],freeze_utc=stamp(w),active_committee=int(warm and aq),incumbent=r['positive'] if inc_side else r['negative'],kalshi=r['kalshi'],actual=r['actual'],new_original_issue_utc='')
                    record.update({p:r['positive'] if v else r['negative'] for p,v in zip(POLICIES,votes)});decisions.append(record)
                    if evidence=='observed':bases[lg,market,r['game_id']]=record
    misses=[]
    for (lg,m,e),panel in sorted(byscope.items()):
        if e!='certified':continue
        for r in panel:
            b=bases.get((lg,m,r['game_id']))
            if not b or any(b[k]!=r[k] for k in ('ticker','positive','negative','actual','kalshi','cutoff_utc')):
                misses.append(dict(league=lg,market=m,game_id=r['game_id'],reason='No identical broader native contract for inherited committee decision'));continue
            decisions.append(dict(b,evidence='certified'))
    summary=cards(decisions);assert len(decisions)+len(misses)==len(rows) and len(summary)==64
    write(out/'committee-scorecards.csv',summary);write(out/'weekly-elections.csv',freezes);write(out/'held-decisions.csv.gz',decisions)
    (out/'committee-verification.json').write_text(json.dumps(dict(registration='7f679277259141075f8105d2fe154e0b97c3d902',frozen_register=183,inputs_sha256=sha,
        eligible_rows=len(decisions),weekly_locks=len(freezes),policy_decisions=4*len(decisions),source_scorecards=len(summary),certified_projection_exclusions=misses,
        held_outcome_flip_unchanged=True,base_refits=0,independent_new_issues=0,canonical_promotions=0,outputs_sha256={p.name:digest(p) for p in [out/'committee-scorecards.csv',out/'weekly-elections.csv',out/'held-decisions.csv.gz']}),indent=2,sort_keys=True)+'\n')
    print(len(decisions),'held contracts,',len(summary),'cards,',len(freezes),'elections,',len(misses),'missing')
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('repo',type=Path);ap.add_argument('out',type=Path);a=ap.parse_args();run(a.repo/'docs/ncaa/v15',a.out)
