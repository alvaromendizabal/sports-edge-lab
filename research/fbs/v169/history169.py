"""Audit retained exact-T-15 menus and reprice earlier archived Kalshi observations."""
import collections
import csv
import gzip
import hashlib
import io
import json
from datetime import datetime, timezone
from fractions import Fraction
from functools import lru_cache

YEAR = '2026'
RANK_RULE = 'FBS_V169_NATIVE_GRID_AND_LIFECYCLE_R1'
MARKETS = ('spread', 'total')
RULE_BUNDLE_SHA = '4c84000672a4c08cbf6e2e41f49c60c5f727bfc84bdf3c96dedb02950020e56c'
TARGET_COLUMNS = ('game_id','kind','home','away','cutoff_utc','menu_sha256','target_sha256')

def canonical(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=False, separators=(',', ':'), allow_nan=False).encode()

def sha(b):
    return hashlib.sha256(b).hexdigest()

def timestamp(x):
    t=datetime.fromisoformat(x.replace('Z','+00:00'))
    if t.utcoffset() is None:
        raise ValueError('Time must include timezone')
    return t.astimezone(timezone.utc)

def csv_rows(b):
    return csv.DictReader(io.StringIO(gzip.decompress(b).decode()))

def makecsv(rows):
    out=io.StringIO()
    fields=list(dict.fromkeys(k for r in rows for k in r))
    if fields:
        w=csv.DictWriter(out,fieldnames=fields,lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    return gzip.compress(out.getvalue().encode(),mtime=0)

def triples(raw):
    return (Fraction(raw[0]), Fraction(raw[1]), raw[2])

@lru_cache(None)
def best_tick(yl,yh,nl,nh):
    # A resting, uncrossed binary book on a cent grid has a positive bid/ask spread.
    # Bounds are conditional on BOTH opposing orders being present.
    best=None
    for ic in range(max(1,-(-100*yl//1)),min(100,100*yh//1)+1):
        jc=max(1,-(-100*nl//1),101-ic)
        if jc>min(100,100*nh//1):
            continue
        p=(Fraction(max(ic,jc),100),Fraction(min(ic,jc),100))
        if best is None or p<best:
            best=p
    return best

def rowrank(c):
    if c['state']=='exact':
        a,b=Fraction(c['yes_ask']),Fraction(c['no_ask'])
        r=(max(a,b),min(a,b),c['ticker'])
        if r!=triples(c['ranking_tuple']):
            raise ValueError('Incorrect retained ranking')
        return r
    return triples(c['possible_rank'])


def valid_clock(t,m):
    return (sha(canonical(m))==t['menu_sha256'] and m.get('complete') and
        m['cutoff_utc']==t['cutoff_utc'] and m['game_id']==t['game_id'] and
        m['event_ticker']==t['event_ticker'] and m['schedule_sha256']==t['schedule_sha256'] and
        timestamp(t['schedule_known_at_utc'])<=timestamp(t['cutoff_utc']) and
        (timestamp(t['scheduled_start_utc'])-timestamp(t['cutoff_utc'])).total_seconds()==900)

def audit_exact(m,meta,exclusions,progress=None):
    targets=[t for t in map(json.loads,m['targets.jsonl'].splitlines()) if str(t['season'])==YEAR and t['evidence_level']=='certified' and t['kind'] in MARKETS and t['fixture_status']=='completed']
    menus={(x['game_id'],x['kind']):x for x in map(json.loads,gzip.decompress(m['menus.jsonl.gz']).splitlines()) if str(x['season'])==YEAR and x['kind'] in MARKETS}
    choices=collections.defaultdict(list)
    for x in csv_rows(m['V167_POSSIBLE_NATIVE_CONTRACTS.csv.gz']):
        choices[x['game_id'],x['kind']].append(x)
    facts=collections.Counter()
    rows=[]
    proof=[]
    cards=collections.defaultdict(collections.Counter)
    if progress:
        progress.start_stage(3,'Verify every native market and narrow exact-cutoff rivals',len(targets))
    for t in targets:
        k=t['kind'];key=t['game_id'],k
        if sha(canonical({a:b for a,b in t.items() if a!='target_sha256'}))!=t['target_sha256']:
            raise ValueError('Retained target seal discrepancy')
        market=menus.get(key,{})
        if t['status']=='selected':
            facts[k+'/previously certified']+=1
            if progress:progress.step(True)
            continue
        valid=bool(market and valid_clock(t,market))
        labels=[c['ticker'] for c in market.get('members',[])]
        if (len(labels)!=len(set(labels)) or market.get('catalog_count',0)<len(labels) or
                market.get('open_count',0)!=sum(c['state']!='no_offer' for c in market.get('members',[]))):
            valid=False
        inc=min((rowrank(c) for c in market.get('members',[]) if c['state']=='exact'),default=None)
        if inc:
            selected=next(c for c in market['members'] if c['ticker']==inc[2])
            cut=t['cutoff_utc']
            if timestamp(selected['quote_utc'])!=timestamp(cut) or len(selected.get('terms_sha256',''))!=64 or len(selected.get('quote_source_sha256',''))!=64:
                raise ValueError('Incumbent lacks same-cutoff positive quote and terms')
        kept=[];before=0;excluded=[]
        for c in market.get('members',[]):
            if c['state']!='missing':
                continue
            old=rowrank(c)
            if inc and old>=inc:
                continue
            before+=1
            tick=c['ticker'];source=meta.get(tick);reason='';bounds='';newrank=old
            if valid and source and source['event_ticker']==market['event_ticker'] and source['market_type']=='binary' and len(c.get('terms_sha256') or '')==64 and source.get('source_sha256'):
                cut=timestamp(t['cutoff_utc'])
                if source.get('open_time') and timestamp(source['open_time'])>cut:
                    reason='native market opens after cutoff'
                elif source.get('close_time') and timestamp(source['close_time'])<=cut:
                    reason='native market closed by cutoff'
                elif source.get('has_cent_grid') and source.get('open_time') and source.get('close_time') and timestamp(source['open_time'])<=cut<timestamp(source['close_time']):
                    vals=[list(map(Fraction,x)) for x in (c.get('ask_intervals') or [[0,1],[0,1]])]
                    for i,s in enumerate(('yes_ask','no_ask')):
                        if c.get(s) is not None and c.get('quote_utc') and timestamp(c['quote_utc'])==cut and ((c.get('side_source_sha256') or {}).get(s) or c.get('quote_source_sha256')):
                            v=Fraction(c[s])
                            if not vals[i][0]<=v<=vals[i][1]:
                                raise ValueError('Member quote falls outside retained interval')
                            vals[i]=[v,v]
                    rr=best_tick(*vals[0],*vals[1])
                    bounds=str([[str(v) for v in side] for side in vals])
                    if rr is None:
                        reason='no valid two-sided price in native tick intervals'
                    else:
                        newrank=max(old,rr+(tick,))
                        if inc and newrank>=inc:
                            reason='cent-grid price bound cannot beat incumbent including both tie breaks'
                    facts[k+'/authenticated rival grids']+=1
            x=exclusions.get(tick)
            if not reason and valid and inc and x and x['game_id']==t['game_id'] and x['kind']==k and x['cutoff_utc']==t['cutoff_utc'] and x['menu_sha256']==t['menu_sha256'] and x['observed_ticker']==inc[2] and x['before']==c['possible_rank'] and triples(x['after'])>=inc:
                reason='retained authenticated native rival exclusion, bound to the unchanged menu'
                newrank=triples(x['after'])
            if reason:
                excluded.append(tick)
            else:
                kept.append(tick)
            proof.append(dict(game_id=t['game_id'],kind=k,market_ticker=tick,incumbent=inc[2] if inc else '',disposition=reason or 'rival remains possible',source_sha256=source['source_sha256'] if source else '',cutoff_utc=t['cutoff_utc'],bounds=bounds,conditional_best_rank=str([str(x) for x in newrank]),prior_best_rank=str([str(x) for x in old])))
        if valid and inc and len(kept)==0 and before:
            state='newly proven by authenticated rival exclusions'
        elif not valid:
            state='missing complete authenticated market enumeration'
        elif not inc:
            state='no authenticated purchasable pair at exact cutoff'
        else:
            state='at least one competing ticker can still outrank the observed selection'
        facts[k+'/'+state]+=1;facts[k+'/rivals eliminated']+=len(excluded);facts[k+'/rivals remaining']+=len(kept)
        rows.append(dict(**{f:t.get(f,'') for f in TARGET_COLUMNS},complete_native_menu=valid,listed_members=len(labels),incumbent_ticker=inc[2] if inc else '',prior_possible_missing_rivals=before,rivals_eliminated=len(excluded),remaining_competing_tickers='|'.join(kept),remaining_competitors=len(kept),result=state))
        if inc and valid:
            allowed=set(kept)|{inc[2]}
            archive={r['ticker']:r for r in choices[key]}
            if allowed<=set(archive):
                for p in ('ridge2020_local160','ridge2016_local160','trees2020_local160','shorter_gross_ask_payout'):
                    by=[]
                    for ticker in allowed:
                        row=archive[ticker]
                        sset=row[p].split(',') if p in row else row['possible_market_sides'].split(',')
                        if row['native_result'] not in ('YES','NO') or not all(s in ('YES','NO') for s in sset):
                            by.extend([0,1])
                        else:
                            by.extend(int(s==row['native_result']) for s in sset)
                    if by:
                        cards[k,p]['covered']+=1
                        cards[k,p]['certain correct']+=min(by)
                        cards[k,p]['certain wrong']+=1-max(by)
                        cards[k,p]['ambiguous']+=max(by)-min(by)
        if progress:progress.step(False)
    original=json.loads(m['V167_NATIVE_OUTCOME_BOUNDS.json'])['scorecards']
    season=[]
    for entry in original:
        k,p=entry['kind'],entry['policy'];v=cards[k,p]
        # Missing an incumbent leaves both outcomes possible even for a settled contract.
        agnostic=entry['unresolved']-v['covered']+v['ambiguous']
        lo=entry['certified_correct']+v['certain correct']
        hi=lo+agnostic
        if lo<entry['minimum_correct'] or hi>entry['maximum_correct']:
            raise ValueError('Narrowed identified set expanded policy outcome bounds')
        season.append(dict(kind=k,policy=p,completed=entry['completed'],certified=entry['certified'],certified_correct=entry['certified_correct'],unresolved=entry['unresolved'],certain_correct_without_identified_strike=v['certain correct'],certain_wrong_without_identified_strike=v['certain wrong'],ambiguous=agnostic,prior_minimum_correct=entry['minimum_correct'],prior_maximum_correct=entry['maximum_correct'],minimum_correct=lo,maximum_correct=hi,resolved_additional_policy_outcomes=entry['ambiguous']-agnostic))
    return dict(rule=RANK_RULE,empirical_decision='No observed provider quote can certify an exact native market without a verified source clock and exhaustive competing ticker bounds.',input_sha256={n:sha(m[n]) for n in ('targets.jsonl','menus.jsonl.gz','V167_POSSIBLE_NATIVE_CONTRACTS.csv.gz')},facts=dict(sorted(facts.items())),whole_season_score_bounds=season,probability_free_pregrade_seal=sha(canonical(rows)),outcome_bounds_on_unresolved=[dict(kind=k,policy=p,**dict(v)) for (k,p),v in sorted(cards.items())]),rows,proof

def provider_audit(m,loaded_witnesses,progress=None):
    import observed168 as o
    # Recompute every primary selection from the V168 receipts and the bound native menus.
    audit=json.loads(m['V168_HISTORICAL_SOURCE.json'])
    official,newrows,discarded=o.choose(m,m['V168_FEATURED.csv.gz'],m['V168_ALTERNATES.csv.gz'],audit)
    prior={(r['game_id'],r['kind']):r for r in csv_rows(m['V168_PROVIDER_TARGETS.csv.gz'])}
    full_counts=collections.Counter()
    fixtures_by_cut=collections.defaultdict(list)
    for gid,g in official.items():
        fixtures_by_cut[timestamp(g['cutoff_utc'])].append(gid)
    scope_dates=collections.defaultdict(lambda:collections.defaultdict(set))
    for r in audit['source_requests']:
        off=timestamp(r['snapshot_utc'])
        if off>timestamp(r['cutoff_utc']):
            raise ValueError('Snapshot after registered cutoff')
        if r['scope']=='featured':
            for gid in fixtures_by_cut[timestamp(r['cutoff_utc'])]:
                for k in ('winner','spread','total'):
                    scope_dates[gid,k]['featured'].add(off)
        else:
            for k in r['kinds']:
                scope_dates[r['game_id'],k]['alternate'].add(off)
    for r in newrows:
        key=r['game_id'],r['kind'];old=prior[key];kind=r['kind']
        for col in ('ticker','opposite_ticker','yes_label','no_label','cutoff_utc','control_side','quote_utc','snapshot_utc','yes_gross','no_gross','status'):
            if str(r.get(col,'') or '')!=str(old.get(col,'') or ''):
                raise ValueError('Provider target replay differs '+str((key,col)))
        full_counts[kind+'/rows replayed']+=1
        dates=set.union(set(),*scope_dates[key].values())
        if len(dates)>1:full_counts[kind+'/separate snapshot groups']+=1
        if r['status']!='selected':
            continue
        full_counts[kind+'/selected']+=1
        assert timestamp(r['quote_utc'])<=timestamp(r['snapshot_utc'])<=timestamp(r['cutoff_utc'])
        a,b=Fraction(r['yes_gross']),Fraction(r['no_gross'])
        if (1/a+1/b)<1:
            full_counts[kind+'/observed reciprocal sum below one']+=1
            if kind in MARKETS:
                raise ValueError('Crossed price on selected single binary')
        if r['quote_utc']==r['cutoff_utc'] or timestamp(r['snapshot_utc'])==timestamp(r['cutoff_utc']):
            full_counts[kind+'/snapshot or quote clock at cutoff']+=1
        if kind in MARKETS:
            assert r['ticker']==r['opposite_ticker'] and r['pair_type']=='single_native_binary'
    fixed='ridge2020_local160'
    og,ix,identity,pre,law=o.load_laws()
    native={}
    for line in m['settlements.jsonl'].splitlines():
        d=json.loads(line)
        if d.get('settlement_status')=='verified':
            native[d['ticker']]=(d['result'],d['settlement_source_sha256'])
    for t,v in loaded_witnesses['outcomes'].items():
        if t in native and native[t][0]!=v[0]:
            raise ValueError('Conflicting native final')
        native[t]=tuple(v)
    menus={(g['game_id'],g['kind']):g for g in map(json.loads,gzip.decompress(m['menus.jsonl.gz']).splitlines()) if str(g['season'])==YEAR and g['kind'] in MARKETS}
    rows=[];picks=[];stats=collections.Counter()
    for target in loaded_witnesses['earlier']:
        gid,k=target['game_id'],target['kind'];old=prior.get((gid,k),{});g=official.get(gid)
        if not g or not old or old['status']=='selected' or not menus.get((gid,k)):
            continue
        if target['schedule_sha256']!=g['schedule_source_sha256'] or timestamp(g['cutoff_utc'])!=timestamp(target['cutoff_utc']) or (g['home'],g['away'])!=(target['home'],target['away']):
            continue
        selected=None
        for edition in target['editions']:
            clock=edition['snapshot_utc']
            if timestamp(clock)>=timestamp(old['provider_snapshot_utc']) or any(not o.correct_clock(r,g) for r in edition['offers']):
                continue
            x=o.target_one(g,k,edition['offers'],menus[gid,k],clock,stats)
            if x['status']=='selected' and x.get('terms_source')=='matched native catalog':
                selected=x
                break
        if selected is None:
            continue
        x=selected
        frame=dict(game_id=gid,kind=k,home=g['home'],away=g['away'],scheduled_start_utc=g['scheduled_start_utc'],cutoff_utc=g['cutoff_utc'],selected_ticker=x['ticker'],exact_t15_certified=False,selection_scope='latest earlier paid featured price found among retained cutoff snapshots for other games',latest_provider_snapshot_utc=old['provider_snapshot_utc'],quote_utc=x['quote_utc'],earlier_snapshot_utc=x['snapshot_utc'],lag_seconds=int((timestamp(g['cutoff_utc'])-timestamp(x['snapshot_utc'])).total_seconds()),source_sha256=x['source_sha256'],terms_sha256=x['terms_sha256'],yes_label=x['yes_label'],no_label=x['no_label'],control_side=x['control_side'])
        fold=og.forecast_rows(x,identity,ix,pre,timestamp(x['snapshot_utc']).timestamp())
        decisions=o.decisions(x,fold,og)
        for c in decisions:
            if c.get('forecast_utc') and timestamp(c['forecast_utc'])>timestamp(x['snapshot_utc']):
                raise ValueError('Forecast arrived later than archived observation')
        rows.append((frame,x,g,decisions))
    sealed=sha(canonical([[r['game_id'],r['kind'],r['selected_ticker'],r['source_sha256'],[[d['policy_id'],d['side']] for d in dec]] for r,x,g,dec in rows]))
    outputs=[];cards=collections.defaultdict(collections.Counter)
    for r,x,g,dec in rows:
        val,status,src=o.result(x,g,native)
        ok=bool(val and status=='native settlement and official final agree')
        r=dict(r,result=val if ok else '',settlement_status=status,settlement_source_sha256=src)
        for d in dec:
            c=cards[x['kind'],d['policy_id']]
            c['observations']+=1
            if ok:
                c['graded']+=1;c['model_correct']+=d['side']==val;c['control_correct']+=x['control_side']==val;c['direct']+=d['direct'];c['fallback']+=d['fallback']
            if d['policy_id']==fixed:
                r.update(fixed_side=d['side'],fixed_direct=d['direct'],forecast_utc=d['forecast_utc'])
            picks.append(dict(game_id=r['game_id'],kind=r['kind'],ticker=x['ticker'],policy=d['policy_id'],direct=d['direct'],side=d['side'],control=x['control_side'],result=val if ok else '',forecast_utc=d['forecast_utc']))
        outputs.append(r)
    # Include the no-offer search denominator for each named missing market.
    coverage=[v for v in loaded_witnesses.get('searched',[]) if (v['game_id'],v['kind']) in prior and prior[v['game_id'],v['kind']]['status']!='selected' and timestamp(v['cutoff_utc'])==timestamp(prior[v['game_id'],v['kind']]['cutoff_utc'])]
    earlier_coverage={}
    for k in MARKETS:
        rr=[v for v in coverage if v['kind']==k]
        earlier_coverage[k]=dict(missing_fixtures_checked=len(rr),with_earlier_event=sum(x['earlier_event_snapshots']>0 for x in rr),earlier_event_snapshots=sum(x['earlier_event_snapshots'] for x in rr),with_answered_book=sum(x['with_any_kalshi_market'] for x in rr),archived_requested_market_snapshots=sum(x['with_requested_market'] for x in rr),eligible_outcomes=sum(x['eligible_outcomes'] for x in rr))
    summary=dict(earlier_coverage=earlier_coverage,primary_counts=dict(sorted(full_counts.items())),source_requests=len(audit['source_requests']),verified_paid_featured_snapshots=loaded_witnesses['earlier_source_counts'],original_primary_missing=dict(collections.Counter(r['kind'] for r in prior.values() if r['status']!='selected')),earlier_additional=dict(collections.Counter(r['kind'] for r in outputs)),pregrade_sha256=sealed,settlement_coverage=dict(collections.Counter(r['settlement_status'] for r in outputs)),scorecards=[dict(market=k,policy=p,**dict(v)) for (k,p),v in sorted(cards.items())],frozen_score_law_sha256=law,source_scope='Earlier supplemental rows use featured availability only and annotate their older timestamps. The nearest native and provider primary studies retain their original contracts.',validation_only=True,base_refits=0)
    return summary,outputs,picks,coverage

def audit(m,witnesses,progress=None):
    w=json.loads(gzip.decompress(witnesses))
    if w.get('rule_bundle_sha256')!=RULE_BUNDLE_SHA:
        raise ValueError('Wrong native tick semantics witness')
    exact,gaps,competitors=audit_exact(m,w['metadata'],w.get('exclusions',{}),progress=progress)
    provider,earlier,picks,coverage=provider_audit(m,w)
    return {'V169_T15_GAP_AUDIT.json':canonical(exact),'V169_T15_GAPS.csv.gz':makecsv(gaps),
        'V169_T15_POSSIBLE_COMPETITORS.csv.gz':makecsv(competitors),
        'V169_PROVIDER_RANK_AUDIT.json':canonical(provider),'V169_PROVIDER_EARLIER.csv.gz':makecsv(earlier),
        'V169_PROVIDER_EARLIER_DECISIONS.csv.gz':makecsv(picks),'V169_PROVIDER_EARLIER_COVERAGE.csv.gz':makecsv(coverage)}
