"""Score the registered NBA weekly policy on unchanged NCAA signed component ballots."""
import argparse
import csv
import gzip
import hashlib
import io
import json
import math
from collections import defaultdict
from datetime import datetime,time,timedelta,timezone
from pathlib import Path
from statistics import NormalDist
from zoneinfo import ZoneInfo
import numpy as np

PT=ZoneInfo('America/Los_Angeles')

def ts(value): return datetime.fromisoformat(value.replace('Z','+00:00'))
def lock(stamp):
    t=stamp.astimezone(PT)
    return datetime.combine(t.date()-timedelta(days=t.weekday()),time.min,PT).timestamp()
def read(p):
    with (gzip.open(p,'rt',newline='') if p.suffix=='.gz' else p.open(newline='')) as file:return list(csv.DictReader(file))
def write(p,rows):
    f=io.StringIO(newline='');w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
    w.writeheader();w.writerows(rows);raw=f.getvalue().encode();p.write_bytes(gzip.compress(raw,mtime=0) if p.suffix=='.gz' else raw)
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def integer(packed): return int.from_bytes(packed.tobytes(),'big')
def mask(values): return integer(np.packbits(values))
def bit(vector,i,width): return (vector >> (((width+7)//8)*8-1-i))&1

def candidates(d):
    # Equal vote vectors have identical earlier scores. Keep the first original label and route.
    data={};trials=0
    for j,(pick,direct) in enumerate(zip(d['team_all_picks'],d['team_all_direct'])):
        data.setdefault(integer(pick),('team',j,integer(direct)));trials+=1
    archive=d['archive_direct'];side=d['archive_positive']
    confidence=d['confidence'];count=len(archive);gates=d['gates']
    for fi,fb in enumerate(('market','curve','stack16')):
        fallback=d['fallback_'+fb];support=d['support_'+fb]
        for gi,gate in enumerate(gates):
            active=np.bitwise_and(archive,np.packbits(confidence<=gate))
            choice=(active&side)|(~active&fallback)
            direct=active|support
            for j,(pred,route) in enumerate(zip(choice,direct)):
                data.setdefault(integer(pred),('confidence',(fi*len(gates)+gi)*count+j,integer(route)))
            trials+=count
    if 'points_all_picks' in d:
        for j,(pick,direct) in enumerate(zip(d['points_all_picks'],d['points_all_direct'])):
            data.setdefault(integer(pick),('points',j,integer(direct)));trials+=1
    return data,trials

def run(inputs,oldpath,out):
    out.mkdir(parents=True,exist_ok=True)
    common=read(inputs/'held-contracts.csv.gz')
    old={(x['league'],x['market'],x['evidence'],x['game_id']):x for x in read(inputs/'fbs-decisions.csv.gz')}
    refs={(x['division'],x['market'],x['evidence'],x['game_id']):x for x in read(oldpath)}
    decisions=[];summaries=[];freezes=[];input_hashes={}
    for path in sorted(inputs.glob('*.npz')):
        league,market,evidence=path.stem.split('-');scope=(league,market,evidence)
        rows=[r for r in common if (r['league'],r['market'],r['evidence'])==scope]
        input_hashes[path.name]=digest(path)
        with np.load(path,allow_pickle=False) as d:
            n=int(d['width']);assert n==len(rows) and {int(r['row']) for r in rows}==set(range(n))
            assert [int(r['row']) for r in rows]==list(range(n))
            truth=mask(d['actual']);control=mask(d['kalshi']);settles=d['settlement']
            weeks=np.array([lock(ts(r['cutoff_utc'])) for r in rows])
            dates=np.array([ts(r['quote_utc']).timestamp() if r['quote_utc'] else -np.inf for r in rows])
            for i,r in enumerate(rows):
                ref=refs[scope+(r['game_id'],)];current=old[scope+(r['game_id'],)]
                assert r['ticker']==current['ticker'] and r['ticker'] in (ref['contract'],ref['native_ticker'])
                assert (r['actual'],r['kalshi'])==(ref['actual'],ref['kalshi'])==(current['actual'],current['kalshi_and_preseason'])
                assert ts(r['cutoff_utc']).timestamp()==d['cutoff'][i] and ts(r['cutoff_utc'])==ts(ref['cutoff_utc'])
                assert bit(truth,i,n)==int(r['actual']==r['positive']) and bit(control,i,n)==int(r['kalshi']==r['positive'])
                assert not np.isfinite(settles[i]) or settles[i]>d['cutoff'][i]
            options,trials=candidates(d);calls=0;routes=0
            for w in np.unique(weeks):
                earlier=(weeks<w)&(settles<w);history=mask(earlier);held=mask(weeks==w)
                has_quote=mask((weeks==w)&(dates>=w)); fam,label,direct='market','',0;sel=control
                if history.bit_count()>=32:
                    sel=min(options,key=lambda v:((v^truth)&history).bit_count())
                    fam,label,direct=options[sel]
                    assert sel==min(options,key=lambda v:((v^(truth^held))&history).bit_count())
                calls |= (sel&has_quote)|(control&(held^has_quote))
                routes |= direct&has_quote
                freezes.append(dict(league=league,market=market,evidence=evidence,freeze_utc=datetime.fromtimestamp(w,timezone.utc).isoformat(),
                    earlier_settled=int(earlier.sum()),latest_eligible_utc=datetime.fromtimestamp(max(settles[earlier]),timezone.utc).isoformat() if earlier.any() else '',
                    held=held.bit_count(),quotes_predating_freeze_or_missing=(held^has_quote).bit_count(),selected_family=fam,registered_family_position=label,
                    fixed_settings=trials,distinct_vectors=len(options)))
            panel=[]
            for i,r in enumerate(rows):
                pred=r['positive'] if bit(calls,i,n) else r['negative']; previous=old[scope+(r['game_id'],)]['weekly']
                panel.append(dict(league=league,market=market,evidence=evidence,game_id=r['game_id'],contract=r['ticker'],weekly_pick=pred,
                    local_portfolio_pick=previous,kalshi=r['kalshi'],settled=r['actual'],direct=bit(routes,i,n),
                    freeze_utc=datetime.fromtimestamp(weeks[i],timezone.utc).isoformat(),quote_utc=r['quote_utc'],cutoff_utc=r['cutoff_utc'],new_policy_original_issue_utc=''))
            c=sum(r['weekly_pick']==r['settled'] for r in panel);ctl=sum(r['kalshi']==r['settled'] for r in panel)
            prev=sum(r['local_portfolio_pick']==r['settled'] for r in panel)
            a=sum(r['weekly_pick']==r['settled']!=r['kalshi'] for r in panel); b=sum(r['kalshi']==r['settled']!=r['weekly_pick'] for r in panel)
            assert c-ctl==a-b
            z=NormalDist().inv_cdf(.975);v=c/n;den=1+z*z/n;mid=(v+z*z/(2*n))/den;rad=z*math.sqrt(v*(1-v)/n+z*z/(4*n*n))/den
            summaries.append(dict(league=league,market=market,evidence=evidence,correct=c,graded=n,kalshi_correct=ctl,earlier_ncaa_portfolio_correct=prev,
                changed_from_earlier_ncaa=sum(r['weekly_pick']!=r['local_portfolio_pick'] for r in panel),
                direct=routes.bit_count(),fallback=n-routes.bit_count(),model_only=a,kalshi_only=b,wilson_low=round(mid-rad,5),wilson_high=round(mid+rad,5),
                extra_correct_for_70=max(0,(7*n+9)//10-c)))
            decisions.extend(panel)
    assert len(summaries)==16 and len(decisions)==len(refs)==9054
    write(out/'scorecards.csv',summaries);write(out/'freezes.csv',freezes);write(out/'held-comparison.csv.gz',decisions)
    for basename in ['held-contracts.csv.gz','fbs-decisions.csv.gz']:input_hashes[basename]=digest(inputs/basename)
    input_hashes[oldpath.name]=digest(oldpath)
    (out/'verification.json').write_text(json.dumps(dict(registration='e7e0bbdead4ec94d95b6b058ae0bfac388201b47',intake_cutoff=168,
        verified_matched_rows=len(decisions),independent_policy_issues=0,base_refits=0,canonical_promotions=0,
        previous_components='Signed NCAA family ballots were reused. Held-week outcomes flipped with no effect on any weekly choice.',
        sources=input_hashes,output_sha256={name:digest(out/name) for name in ('scorecards.csv','freezes.csv','held-comparison.csv.gz')}),sort_keys=True,indent=2)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('checkout',type=Path);p.add_argument('out',type=Path);a=p.parse_args()
    root=a.checkout/'docs/ncaa/v15';run(root/'research/2026-12-07-nfl-market-residuals',root/'current/paired-validation-dec07/cohorts.csv.gz',a.out)
