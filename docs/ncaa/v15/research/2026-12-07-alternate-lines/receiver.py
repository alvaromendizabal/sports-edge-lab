"""Recompute the frozen NCAA alternate-menu study from original caches and ledgers."""
import argparse
import csv
import gzip
import hashlib
import io
import itertools
import json
import math
import re
import statistics
import zipfile
from collections import Counter, defaultdict
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

def utc(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00")) if value else None

def digest(data):
    return hashlib.sha256(data).hexdigest()

def zipped_csv(archive, name):
    data = archive.read(name)
    if name.endswith(".gz"):
        data = gzip.decompress(data)
    return list(csv.DictReader(io.StringIO(data.decode())))

def read_csv(path):
    opener = gzip.open if str(path).endswith(".gz") else open
    with opener(path, 'rt') as stream:
        return list(csv.DictReader(stream))

def save_csv(path, records):
    buf = io.StringIO(newline='')
    writer = csv.DictWriter(buf, fieldnames=list(records[0]))
    writer.writeheader()
    writer.writerows(records)
    data = buf.getvalue().encode()
    path.write_bytes(gzip.compress(data, mtime=0) if path.suffix == '.gz' else data)

def scales(league, history):
    sport = ('mens' if league == 'ncaam' else 'womens') + '-college-basketball'
    scores = {}
    for name in history.namelist():
        if not name.startswith('recaps/' + sport + '/'):
            continue
        rec = json.loads(history.read(name))
        release = utc(rec.get('score_available_at'))
        if not (rec.get('kind') == 'Recap' and rec.get('numeric_score_in_source') and
                rec.get('sha256') and release and release < utc('2026-11-01T00:00:00Z')):
            continue
        teams = rec['teams']
        if len(teams) != 2 or len({t['team_id'] for t in teams}) != 2:
            continue
        pair = tuple(int(t['score']) for t in teams)
        scores[rec['espn_id']] = pair
    margins = [m for a,b in scores.values() for m in (a-b,b-a)]
    totals = [a+b for a,b in scores.values()]
    def scale(values):
        mid = statistics.median(values)
        return statistics.median(abs(v-mid) for v in values)/math.log(3)
    return scale(margins), scale(totals), len(scores)

def cache_sources(league, packs, ids):
    relevant = defaultdict(list)
    for (cut, eid), gid in ids.items():
        relevant[cut].append((eid, gid))
    seen = set()
    snapshots = defaultdict(list)
    receipts = Counter()
    for path in packs:
        with zipfile.ZipFile(path) as z:
            main = any(n.startswith('receipts/') for n in z.namelist())
            names = [n for n in z.namelist() if n.startswith('receipts/')] if main else [
                n for n in z.namelist() if n.startswith(league+'-odds/') and n.count('/')==1 and n.endswith('.json')]
            for name in names:
                r = json.loads(z.read(name))
                params, route = r.get('params',{}), r.get('route','')
                cut = utc(params.get('date'))
                if (cut not in relevant or r.get('http_status',r.get('status'))!=200 or
                        params.get('bookmakers')!='kalshi' or params.get('oddsFormat')!='decimal' or
                        not route.startswith('historical/') or 'odds' not in route):
                    continue
                sha = r['sha256']
                if (cut,sha,route) in seen:
                    continue
                seen.add((cut,sha,route))
                data = z.read(('objects/' if main else (league+'-odds/bodies/'))+sha+'.json')
                assert digest(data)==sha
                obj = json.loads(data)
                snap = utc(obj['timestamp'])
                if snap>cut:
                    continue
                receipts['verified_receipts']+=1
                events = obj['data'] if isinstance(obj['data'],list) else [obj['data']]
                by_id = {e['id']:e for e in events if e and e.get('sport_key')==('basketball_ncaab' if league=='ncaam' else 'basketball_wncaab')}
                for eid, gid in relevant[cut]:
                    if eid not in by_id or ('/events/' in route and '/events/'+eid+'/' not in route):
                        continue
                    e = by_id[eid]
                    if utc(e['commence_time']) <= cut:
                        continue
                    snapshots[gid].append((snap,sha,r['received_at'],e))
    return snapshots, dict(receipts)

def curve_menu(sources, market):
    if not sources:
        return None, {}, '', '', '', 'no attributable historical Odds API snapshot'
    snap = max(x[0] for x in sources)
    src = [x for x in sources if x[0]==snap]
    identity = {(e['id'],e['home_team'],e['away_team'],e['commence_time']) for _,_,_,e in src}
    if len(identity)!=1:
        return snap,{},'','','','ambiguous same-clock event identity'
    offered = defaultdict(list)
    source_ids = ' '.join(sorted({x[1] for x in src}))
    received = max((x[2] for x in src),key=utc)
    for _,_,_,e in src:
        for book in e.get('bookmakers',[]):
            if book.get('key')!='kalshi':
                continue
            for mk in book.get('markets',[]):
                category = mk['key']
                allowable = ('totals','alternate_totals') if market=='total' else ('spreads','alternate_spreads')
                if category not in allowable:
                    continue
                q = utc(mk.get('last_update') or book.get('last_update'))
                if not q or q>snap:
                    continue
                by_strike=defaultdict(lambda:defaultdict(set))
                roles=('Over','Under') if market=='total' else (e['home_team'],e['away_team'])
                for o in mk.get('outcomes',[]):
                    if o.get('name') not in roles or o.get('point') is None or not o.get('sid') or not o.get('price'):
                        continue
                    i=roles.index(o['name'])
                    x=Fraction(str(o['point']))
                    if market!='total' and i==0:
                        x=-x
                    price=Fraction(str(o['price']))
                    if price>1:
                        by_strike[x][i].add((o['sid'],price))
                for x,legs in by_strike.items():
                    if len(legs[0])!=1 or len(legs[1])!=1:
                        continue
                    (t0,p0),(t1,p1)=next(iter(legs[0])),next(iter(legs[1]))
                    if t0!=t1:
                        continue
                    offered[x].append((q,t0,p0,p1))
    ladder={}
    for x, pair_rows in offered.items():
        latest=max(r[0] for r in pair_rows)
        one={r for r in pair_rows if r[0]==latest}
        if len(one)==1:
            ladder[x]=one.pop()
    return snap,ladder,source_ids,received,next(iter(identity))[0],'' if ladder else 'no unambiguous two-sided native sibling strikes'

def receiver(ladder,kind,contract,x,scale,cutoff,snap):
    if not ladder:
        return None,None,None,0,'no eligible sibling pairs'
    if kind=='winner':
        groups=Counter(z[0] for z in ladder.values())
        qualifying=[q for q,n in groups.items() if n>=2]
        if not qualifying:
            return None,None,None,0,'fewer than two same-update winner spread siblings'
        q=max(qualifying)
    else:
        held=ladder.get(x)
        if not held or held[1]!=contract:
            return None,None,None,0,'held native ticker and signed terms absent from latest snapshot'
        q=held[0]
    assert q<=snap<=cutoff
    points=[]
    for strike,(quote,ticker,pos,neg) in ladder.items():
        if quote==q and strike!=x:
            points.append((float(strike),math.log(float(neg/pos))))
    if len(points)<2:
        return None,None,q,len(points),'fewer than two distinct leave-out siblings at the held quote update'
    points.sort()
    slopes=[(a[1]-b[1])/(b[0]-a[0]) for a,b in itertools.combinations(points,2) if a[1]>b[1]]
    event_scale=scale
    if len(points)>=3 and len(slopes)>=2:
        fitted=max(scale/2,min(2*scale,1/statistics.median(slopes)))
        event_scale=(fitted+scale)/2
    def predict(s):
        center=statistics.median(strike+s*logit for strike,logit in points)
        u=(center-float(x))/s
        return 1/(1+math.exp(-max(-700,min(700,u))))
    return predict(scale),predict(event_scale),q,len(points),''

def select(p,positive,negative,control):
    if p is None or p == 0.5:
        return control
    return positive if p>0.5 else negative

def interval(correct,n):
    z=1.959963984540054
    p=correct/n
    center=(p+z*z/(2*n))/(1+z*z/n)
    delta=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
    return round(center-delta,6),round(center+delta,6)

OPINIONS=['deployed_mix_calibrated','deployed_mix_point','equal_mix_calibrated','component_1_calibrated',
          'component_1_point','component_2_calibrated','component_2_point','agree_with_score5_else_market',
          'two_point_gate_else_market','prior_four_paired']
NAMES=['fixed_curve','adaptive_curve','half_fixed_market','half_adaptive_market']
NAMES += [o+'__'+s for o in OPINIONS for s in ('else_curve','else_half_curve','curve_confirms')]
def as_gross(a,b):
    if not a or not b:
        return None
    a,b=Fraction(a),Fraction(b)
    return float(b/(a+b)) if a>1 and b>1 else None

def target_inputs(args,l,z):
    native={r['game_id']:r for r in read_csv(args.intake/(l+'-native.csv.gz'))}
    production={r['game_id']:r for r in zipped_csv(z,l+'/science/fixtures.csv')}
    for g,f in production.items():
        if g not in native or (native[g]['status']!='completed' and f['status']=='completed'):
            native[g]=f
    providers={(r['game_id'],r['market']):r for r in read_csv(args.intake/(l+'-provider.csv'))}
    new_provider=args.extra_targets/(l+'-provider.csv') if args.extra_targets else None
    if new_provider and new_provider.exists():
        for r in read_csv(new_provider):
            providers[r['game_id'],r['market']]=r
    priors={(r['game_id'],r['market'],r['evidence']):r for r in read_csv(args.intake/(l+'-rows.csv.gz')) if r['method']=='prior_four_paired'}
    history=json.loads(z.read(l+'/state/provider_history.json'))
    ids={}
    for g, markets in history.items():
        for m,r in markets.items():
            if r.get('event_id') and r.get('cutoff'):
                k=utc(r['cutoff']),r['event_id']
                assert ids.get(k,g)==g
                ids[k]=g
    for (g,m),r in providers.items():
        k=utc(r['cutoff_utc']),r['event_id']
        assert ids.get(k,g)==g
        ids[k]=g
    winners=json.load(open(args.seeds/l/'validation_assets.json'))['winners']
    component_rows=zipped_csv(z,l+'/science/model_history_rows.csv.gz')
    opinions={}
    for v in component_rows:
        if v['route']!='direct' or v['policy'] not in OPINIONS:
            continue
        saved=utc(v['saved_points_at'])
        cut=utc(v['cutoff'])
        # The stored owner accepted every component only after the law and features existed.
        law=utc(v['distribution_available_at'])
        clock_inputs=[saved,law]
        if v['policy']=='agree_with_score5_else_market':
            clock_inputs.append(utc(native[v['game_id']].get('latest_replay_score_release')))
        if any(t is None or t>cut for t in clock_inputs):
            continue
        clock=max(clock_inputs)
        opinions[(v['game_id'],v['market'],v['evidence'],v['ticker'],cut,v['policy'])]=(v['pick'],clock,v['saved_points_at'])
    for (g,m,pop),v in priors.items():
        clock=utc(v['direct_latest_input']);cut=utc(v['cutoff'])
        if v['route']=='direct' and clock and clock<=cut:
            opinions[g,m,pop,v['contract'],cut,'prior_four_paired']=(v['pick'],clock,'')
    gap_file=args.intake/(l+'-provider-gaps.csv.gz')
    missing={(v['game_id'],v['market']):v['reason'] for v in read_csv(gap_file)}
    return native,providers,winners,opinions,ids,missing

def build_targets(native,provider,winners,missing):
    rows=[];gaps=[]
    for g,f in native.items():
        if f['status']!='completed':
            continue
        for m in ('winner','spread','total'):
            scopes=(['verified'] if m=='winner' else ['certified','observed'])+['provider_observed']
            for pop in scopes:
                why='';p=None;contract='';flip=False;x=Fraction(0);src_clock=''
                if pop=='provider_observed':
                    r=provider.get((g,m),{})
                    act=r.get('official_score_side');ctl=r.get('provider_control');contract=r.get('ticker') or r.get('provider_contract_id')
                    if not (contract and act and ctl):
                        why=r.get('control_missing_reason') or missing.get((g,m)) or 'missing eligible paired historical provider contract, control or settlement'
                    else:
                        cut=utc(r['cutoff_utc']);p=as_gross(r['yes_gross'],r['no_gross']);src_clock=r['provider_quote_utc']
                        if m=='spread':
                            club,h=r['yes_label'].rsplit(' ',1);other,opp=r['no_label'].rsplit(' ',1)
                            assert {club,other}=={f['home'],f['away']} and Fraction(h)==-Fraction(opp)
                            flip=club==f['away'];x=Fraction(h) if flip else -Fraction(h)
                        elif m=='total':
                            x=Fraction(r['line'])
                            assert r['yes_label'].split(' ')[0]=='Over' and r['no_label'].split(' ')[0]=='Under'
                        elif r['yes_label']!=f['home']:
                            assert r['no_label']==f['home']
                            p=1-p
                else:
                    act=f.get(m+'_settlement');ctl=f.get(m+'_control');contract=f.get(m+'_ticker')
                    if pop=='certified' and f.get(m+'_is_certified')!='True':
                        why=f.get(m+'_certified_missing_reason') or 'full native T-15 maximin menu unproved'
                    if not why and not(contract and ctl and act):
                        why=f.get(m+'_verified_missing_reason') or f.get(m+'_observed_missing_reason') or 'missing target, control or official settlement'
                    if not why:
                        cut=utc(f['cutoff_utc']);src_clock=(f.get('winner_validation_quote_utc') if m=='winner' else None) or f.get(m+'_quote_as_of')
                        assert src_clock and utc(src_clock)==cut,(g,m,src_clock,cut)
                        if m=='winner':
                            t=winners.get(g,{}).get('t15') or {}
                            a,b=t.get('yes_ask'),t.get('no_ask')
                            if a and b and t.get('yes_team') in (f['home'],f['away']) and utc(t.get('cutoff'))==cut:
                                p=float(Fraction(a)/(Fraction(a)+Fraction(b)))
                                if t['yes_team']==f['away']:
                                    p=1-p
                        else:
                            p=as_gross(f[m+'_yes_payout'],f[m+'_no_payout'])
                            if m=='total':
                                x=Fraction(f['total_threshold'])
                            else:
                                flip=f['spread_yes_team']==f['away']
                                h=Fraction(f['spread_yes_handicap'])
                                assert h==-Fraction(f['spread_no_handicap']) and {f['spread_yes_team'],f['spread_no_team']}=={f['home'],f['away']}
                                x=h if flip else -h
                if why:
                    gaps.append(dict(game_id=g,away=f['away'],home=f['home'],market=m,evidence=pop,reason=why))
                else:
                    rows.append((g,f,m,pop,act,ctl,contract,cut,p,src_clock,flip,x))
    return rows,gaps

def validation(args,l):
    with zipfile.ZipFile(args.signed) as signed, zipfile.ZipFile(args.tournament) as past:
        native,providers,winners,opinions,ids,missing=target_inputs(args,l,signed)
        margin_scale,total_scale,n_prior=scales(l,past)
    srcs,counts=cache_sources(l,[args.raw/l/'whole-source-pack.zip',*args.supplement],ids)
    cache={};decisions=[];stats=defaultdict(Counter)
    targets,gaps=build_targets(native,providers,winners,missing)
    for g,f,m,pop,act,ctl,ticker,cut,market_p,target_quote,flip,x in targets:
        menu_type='total' if m=='total' else 'spread'
        key=g,menu_type
        if key not in cache:
            cache[key]=curve_menu(srcs[g],menu_type)
        snap,ladder,hashes,received,event_id,cause=cache[key]
        fixed,adaptive,quote,n_sib,gap=receiver(ladder,m,ticker,x,total_scale if m=='total' else margin_scale,cut,snap)
        if flip and fixed is not None:
            fixed,adaptive=1-fixed,1-adaptive
        positive,negative=(f['home'],f['away']) if m=='winner' else ('YES','NO')
        assert act in (positive,negative) and ctl in (positive,negative),(g,m,pop,act,ctl)
        pred=[fixed,adaptive,(fixed+market_p)/2 if fixed is not None and market_p is not None else None,
                            (adaptive+market_p)/2 if adaptive is not None and market_p is not None else None]
        outputs=[(select(p,positive,negative,ctl),'curve' if p is not None and p!=0.5 else 'control')for p in pred]
        pure,half=outputs[1],outputs[3]
        votes={};original_issue={}
        for o in OPINIONS:
            ar=opinions.get((g,m,pop,ticker,cut,o))
            if ar:
                vote,clock,issue=ar
                assert vote in (positive,negative) and clock<=cut
                votes[o]=[vote,clock.isoformat()]
                if issue:
                    original_issue[o]=issue
                outputs.extend([(vote,'archive'),(vote,'archive'),
                                (vote,'archive') if adaptive is None or pure[0]==vote else (ctl,'control')])
            else:
                outputs.extend([pure,half,pure])
        for cand,(pick,route) in zip(NAMES,outputs):
            c=stats[(m,pop,cand)]
            c['graded']+=1;c['correct']+=pick==act;c['control_correct']+=ctl==act;c[route]+=1
            c['model_only']+=pick==act and ctl!=act;c['control_only']+=pick!=act and ctl==act
            c['direct_correct']+=route!='control' and pick==act;c['direct_control_correct']+=route!='control' and ctl==act
            c['native_price_missing']+=market_p is None
        decisions.append(dict(game_id=g,away=f['away'],home=f['home'],market=m,evidence=pop,ticker=ticker,
                    cutoff=cut.isoformat(),original_points_issue_at=f.get('original_points_issue_at',''),
                    selected_quote_utc=target_quote,original_side_issue_at=f.get(m+'_original_native_issued_at','') if pop!='provider_observed' else '',
                    curve_snapshot_utc=snap.isoformat() if snap else '',curve_quote_utc=quote.isoformat() if quote else '',
                    provider_receipt_utc=received,provider_source_digests=hashes,provider_event_id=event_id,
                    home_margin_or_total_threshold=str(x),siblings=n_sib,positive=positive,negative=negative,control=ctl,actual=act,
                    selected_market_probability=market_p,fixed_leave_out=fixed,adaptive_leave_out=adaptive,
                    curve_missing=cause or gap,archive_vote_and_last_input=json.dumps(votes,separators=(',',':')),
                    archived_points_issue_times=json.dumps(original_issue,separators=(',',':')),
                    positive_picks_bitmap=''.join('1' if v[0]==positive else '0' for v in outputs),
                    source_bitmap=''.join({'curve':'C','archive':'A','control':'F'}[v[1]] for v in outputs)))
    result=[]
    for (m,pop,name),c in sorted(stats.items()):
        n=c['graded'];lo,hi=interval(c['correct'],n)
        assert c['correct']-c['control_correct']==c['model_only']-c['control_only']
        result.append(dict(league=l,market=m,evidence=pop,candidate=name,correct=c['correct'],graded=n,accuracy=round(c['correct']/n,6),kalshi=c['control_correct'],net=c['correct']-c['control_correct'],model_only=c['model_only'],kalshi_only=c['control_only'],curve=c['curve'],archived_vote=c['archive'],fallback=c['control'],direct_correct=c['direct_correct'],direct_matched_kalshi=c['direct_control_correct'],wilson95_lo=lo,wilson95_hi=hi,additional_correct_for_70=max(0,math.ceil(7*n/10)-c['correct'])))
    save_csv(args.out/(l+'-decisions.csv.gz'),decisions)
    save_csv(args.out/(l+'-gaps.csv.gz'),gaps)
    save_csv(args.out/(l+'-scorecards.csv'),result)
    return dict(prior_recaps=n_prior,margin_scale=margin_scale,total_scale=total_scale,targets=len(targets),ungraded=len(gaps),
                cards=len(result),decisions=len(targets)*len(NAMES),**counts)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ['intake','raw','signed','seeds','tournament','out']:
        p.add_argument('--'+arg,type=Path,required=True)
    p.add_argument('--supplement',type=Path,action='append',default=[])
    p.add_argument('--extra-targets',type=Path)
    args=p.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    results={l:validation(args,l) for l in ('ncaam','ncaaw')}
    (args.out/'study.json').write_text(json.dumps(dict(candidate_order=NAMES,leagues=results),indent=2)+'\n')
    print(results)
if __name__=='__main__':
    main()
