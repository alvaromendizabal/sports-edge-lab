"""Validate and serve the NFL registered horizon-specific frontier on owner-supplied evidence."""
import argparse,csv,gc,gzip,hashlib,json,os,sys,tempfile
from collections import Counter,defaultdict
from datetime import datetime,timezone
from pathlib import Path
import numpy as np
p=argparse.ArgumentParser(description=__doc__)
def cli():
    for n in ('base-code','previous','assets','ranking','ledger','quotes-dir','output'):p.add_argument('--'+n,type=Path,required=True)
    for n in ('nearest','fixtures','live','ontime-first'):p.add_argument('--'+n,type=Path)
    p.add_argument('--issued-at');p.add_argument('--as-of');p.add_argument('--sports-only',action='store_true');return p.parse_args()
def main(a):
    sys.path.insert(0,str(a.base_code.resolve()))
    from cutoff_rank import Panel,read_csv,save,clock,iso
    from multicutoff import effective_weekly
    from frontier_inputs import H,M,read_data,panel_rows,steps,add_legacy,menu_load
    from frontier_models import numerical,designs
    from sports_full import full,bridge
    a.output.mkdir(parents=True,exist_ok=True);a.as_of=a.as_of or iso(datetime.now(timezone.utc).timestamp())
    out=defaultdict(list);laws,fixtures=read_data(a);steps('Validate all-fixture cutoff sports predictions',0,2)
    full(a,laws,fixtures,out);steps('Validate all-fixture cutoff sports predictions',1,2)
    bridge(a,laws,out);steps('Validate all-fixture cutoff sports predictions',2,2)
    for n,rs in out.items():save(a.output/n,rs)
    if a.sports_only:return
    cap=json.loads(gzip.decompress(a.ranking.read_bytes()));data,locks,live=panel_rows(a,laws,fixtures,cap);numerical(data,laws,out)
    for (design,h,m),rs in data.items():
        entries={r['game_id']:r for r in rs}
        for g,fixture in fixtures.items():
            status=fixture.get('status') or fixture.get('fixture_status')
            r=entries.get(g,{});sig=r.get('settled_native_side','')
            out['frontier-coverage.csv'].append(dict(design=design,horizon=h,market=m,game_id=g,week=fixture['week'],fixture_status=status,available_native_price=bool(r),graded=sig in ('YES','NO'),official_tie=sig=='TIE',quote_utc=r.get('quote_utc',''),target_utc=r.get('target_utc',''),ticker=r.get('ticker',''),exact=r.get('exact',False),certified=r.get('certified',False),source_sha256=r.get('source_sha256',''),status='Binary settlement' if sig in ('YES','NO') else 'Official tie' if sig=='TIE' else 'Available pregame pair' if r else 'No authenticated eligible quote in this market population'))
    # A zero-quote horizon/market still owns a coverage row for every official fixture.
    for h in H:
        for m in M:
            if ('native',h,m) in data:continue
            for g,f in fixtures.items():
                out['frontier-coverage.csv'].append(dict(design='native',horizon=h,market=m,game_id=g,week=f['week'],fixture_status=f.get('status') or f.get('fixture_status'),available_native_price=False,graded=False,official_tie=False,quote_utc='',target_utc='',ticker='',exact=False,certified=False,source_sha256='',status='No authenticated eligible paired contract'))
    # No regular-season source or fitted policy is borrowed into the preseason.
    for h in H[:-1]:
        for r in read_csv(a.quotes_dir/(h+'.csv')):
            if r.get('season_type')!='PRE':continue
            valid=bool(r['ticker'] and r['provider_snapshot_utc'] and r.get('terms_sha256') and r['control_side'] in ('YES','NO'))
            out['frontier-preseason-coverage.csv'].append(dict(horizon=h,game_id=r['game_id'],week=r['week'],market=r['market'],kickoff_utc=r['official_kickoff_utc'],target_utc=r.get('target_utc',''),quote_utc=r.get('provider_snapshot_utc',''),ticker=r['ticker'],authenticated_pair=valid,graded_control=valid and r['settled_native_side'] in ('YES','NO'),control_side=r['control_side'],settled_native_side=r['settled_native_side'],status=r.get('coverage_status','')))
    source_summary=defaultdict(Counter)
    for r in out['frontier-feature-evidence.csv.gz']:
        key=(r['design'],r['horizon'],r['market']);src=set(r['source_features'].split('|'))
        for k in ('F','R','O','N202','N202selected','N205 raw','N205 beta','N231issued','N231sealed','earlier comparable quote','identical earlier ticker'):
            k0={'N205 raw':'Xraw','N205 beta':'Xbeta'}.get(k,k)
            support=bool(r['earlier_prices']) if k=='earlier comparable quote' else r['same_ticker'] if k=='identical earlier ticker' else k0 in src
            record=source_summary[key+(k,)];record['present']+=int(support);record['rows']+=1
    for (design,h,m,k),ct in source_summary.items():
        out['frontier-source-summary.csv'].append(dict(design=design,horizon=h,market=m,source=k,direct_with_quote=ct['present'],without=ct['rows']-ct['present'],all_quote_rows_including_pending=ct['rows']))
    checks=Counter();index=0
    inputs=[a.assets,a.ranking,a.ledger]+[a.quotes_dir/f for f in ('T-5d.csv','T-1d.csv','T-1h.csv','team-yes.csv','all-pairs.csv.gz')];inputs.extend([path for path in (a.nearest,a.fixtures,a.live,a.ontime_first) if path])
    hashfile=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
    menus={h:menu_load(a.quotes_dir,h) for h in H[:3]}
    spooled=set();oldnames={};prior_receipt=a.previous/'cutoffs-verification.json'
    if prior_receipt.is_file():oldnames['last_replay_receipt']=hashfile(prior_receipt)
    for (design,h,m),rs in data.items():
        if not rs:continue
        pool=[r for (d,h2,m2),xs in data.items() if d==design and m2==m for r in xs];panel=Panel(h,m,rs);panel.locks=locks[design,h];stash=defaultdict(list)
        old_n,old_match=add_legacy(panel,a,cap,live,menus.get(h,{}),laws,stash)
        if h!='T-15m':effective_weekly(panel,stash);old_n=len(panel.config)
        cut=len(panel.config);designs(panel,pool,out,checks);new_n=len(panel.config)-cut
        chrono=defaultdict(list);original_nominee='Earlier-settled complete-roster weekly nomination'
        if original_nominee in panel.slots:
            keep_name='Retained / '+original_nominee;idx=panel.slots.pop(original_nominee);panel.slots[keep_name]=idx
            panel.config[idx]['candidate']=keep_name
            if original_nominee in panel.details:panel.details[keep_name]=panel.details.pop(original_nominee)
        effective_weekly(panel,chrono);new_name='Frontier + retained / previously settled weekly nomination'
        panel.config[-1]['candidate']=new_name;panel.slots[new_name]=panel.slots.pop(original_nominee);panel.details[new_name]=panel.details.pop(original_nominee)
        # The legacy helper also produced a nominee on earlier panels; retain its original previously published identity separate from expansion.
        for rr in chrono.get('cutoffs-weekly-selector.csv',[]):
            out['frontier-weekly-selector.csv'].append(dict(design=design,**rr))
        for rr in chrono.get('cutoffs-weekly-freezes.csv',[]):
            out['frontier-weekly-freezes.csv'].append(dict(design=design,**rr))
        study=Panel(h,m,rs);study.locks=panel.locks
        for i in range(cut,len(panel.config)-1):
            c=panel.config[i];nm=c['candidate'];study.add(nm,panel.v[i],panel.d[i],c['source'],c['feature_set'],panel.details.get(nm))
        # Record actual current inference for every new recipe, including those which later win
        # the strict T-15 comparison. The original saved forecast keeps its own issue clock.
        if h=='T-15m':
            for j,r in enumerate(rs):
                if not r.get('can_issue'):continue
                for i in range(cut,len(panel.config)):
                    c=panel.config[i];nm=c['candidate'];handler=panel.details.get(nm)
                    if not handler:continue
                    fresh=handler() if callable(handler) else handler;det=fresh[j];side='YES' if panel.v[i][j] else 'NO'
                    out['frontier-live-inference.csv.gz'].append(dict(game_id=r['game_id'],week=r['week'],market=m,candidate=nm,ticker=r['ticker'],yes_label=r['yes_label'],no_label=r['no_label'],side=side,pick=r['yes_label'] if side=='YES' else r['no_label'],source_p_yes=det.get('p_yes',''),quote_utc=r['quote_utc'],source_utc=det.get('source_utc',''),target_utc=r['target_utc'],issue_utc=a.as_of,yes_gross=r['yes_gross'],no_gross=r['no_gross'],effective_source=det.get('source_mode',''),direct=bool(panel.d[i][j]),prior_policy_id=r.get('existing_live_id',''),prior_side=r.get('existing_side',''),prior_issue_utc=r.get('existing_issue_utc',''),independently_graded=False))
        for mask_name,mask in [('observed',panel.graded),('exact',panel.graded&panel.exact),('certified',panel.graded&panel.cert)]:
            if not mask.any():continue
            vals=np.asarray(panel.v);n=int(mask.sum());cor=(vals[:,mask]==panel.truth[mask]).sum(axis=1)
            ix=max(range(cut),key=lambda i:(cor[i],-panel.config[i]['priority'])) if cut else None
            ix2=max(range(cut,len(panel.config)-1),key=lambda i:(cor[i],-panel.config[i]['priority']))
            out['frontier-improvement.csv'].append(dict(design=design,horizon=h,lane=mask_name,market=m,graded=n,control_correct=int((panel.ctrl[mask]==panel.truth[mask]).sum()),retained_best_correct=int(cor[ix]) if ix is not None else '',new_best_correct=int(cor[ix2]),gain_over_retained=int(cor[ix2]-cor[ix]) if ix is not None else '',new_wins_vs_old=int(((vals[ix2]==panel.truth)&(vals[ix]!=panel.truth)&mask).sum()) if ix is not None else '',old_wins_vs_new=int(((vals[ix]==panel.truth)&(vals[ix2]!=panel.truth)&mask).sum()) if ix is not None else '',expanding_selector_correct=int(cor[-1]),selection_exposure='2026 previously exposed. Same-fixture comparison on actual signed prices.'))
        for variant,pg in [('combined',panel),('new frontier',study)]:
            for lane in (('observed','exact','certified') if h=='T-15m' else ('observed','exact')):
                keep=pg.graded
                if lane=='certified':pg.graded=keep&pg.cert
                temp=defaultdict(list);pg.summarize(lane,temp);pg.graded=keep
                def transform(row):
                    r=dict(design=design,roster=variant,**row)
                    if r.get('game_id'):
                        observed=lookup[r['game_id']];r['market_update_utc']=observed.get('bookmaker_update_utc','');r['settlement_utc']=observed.get('settlement_utc','');r['original_underlying_capture_issue_utc']=observed.get('source_capture_issue_utc','');r['source_receipt_sha256']=observed.get('source_sha256','')
                    if r.get('game_id') and design=='two-team YES':
                        src=lookup[r['game_id']]
                        r.update(team_a_ticker=src['team_a_ticker'],team_b_ticker=src['team_b_ticker'],team_a_yes_gross=src['team_a_yes_gross'],team_b_yes_gross=src['team_b_yes_gross'],selected_team=src['yes_label'] if r['side']=='YES' else src['no_label'],selected_ticker=src['team_a_ticker'] if r['side']=='YES' else src['team_b_ticker'])
                    return r
                lookup={r['game_id']:r for r in rs};stem='frontier-team-yes-' if design=='two-team YES' else 'frontier-'
                for key,vals in temp.items():
                    dest=stem+key.removeprefix('cutoffs-')
                    if key.endswith('scores.csv.gz') and variant=='new frontier':continue
                    if variant=='new frontier' and key not in ('cutoffs-top-five.csv','cutoffs-ranking-census.csv'):continue
                    if key=='cutoffs-game-picks.csv':dest=dest.replace('.csv','.csv.gz')
                    if h=='T-15m' and key=='cutoffs-future.csv':
                        vals=[r for r in vals if r['candidate'].startswith('Frontier')]
                    if dest.endswith('-scores.csv.gz') and vals:
                        plain=a.output/(dest+'.tmp')
                        with plain.open('a',newline='') as sink:
                            first=transform(vals[0]);writer=csv.DictWriter(sink,fieldnames=first,lineterminator='\n')
                            if dest not in spooled:writer.writeheader();spooled.add(dest)
                            writer.writerow(first);writer.writerows(transform(r) for r in vals[1:])
                    else:out[dest].extend(transform(r) for r in vals)
        out['frontier-candidate-scope.csv'].append(dict(design=design,horizon=h,market=m,verified_price_rows=len(rs),graded=int(panel.graded.sum()),legacy_recipes=old_n,legacy_source_rows=old_match,new_fixed_recipes=new_n,additional_chronological_nominee=1,unique_train_games_available=len({r['game_id'] for r in pool if r['settled_native_side'] in ('YES','NO')})))
        index+=1;steps('Rerank genuine signed market panels and weekly policies',index,len(data),horizon=h,market=m,design=design,legacy=old_n,challengers=new_n)
        # The chronological nominee stores callbacks to its parent panel. Release the
        # derived probability matrices now that their scored rows have been captured.
        panel.details.clear();study.details.clear();del panel,study,stash,chrono,temp
        gc.collect()
    for name in sorted(spooled):
        path=a.output/(name+'.tmp');(a.output/name).write_bytes(gzip.compress(path.read_bytes(),mtime=0));path.unlink()
    from actual_clock import study
    study(a,laws,out,checks)
    def issue_identity(r,design):
        if design=='two-team YES':
            ticker=(r.get('team_a_ticker',''),r.get('team_b_ticker',''));side=r.get('selected_team','');prob=r.get('p_away',r.get('p_yes',''))
        else:
            ticker=r.get('ticker','');side=r.get('side','');prob=r.get('p_yes',r.get('source_p_yes',''))
        pkey=round(float(prob),8) if prob not in ('',None) else None
        return (design,r.get('game_id'),r.get('market'),r.get('horizon','T-15m'),r.get('candidate'),ticker,side,clock(r.get('quote_utc')),pkey,r.get('source_utc',''),r.get('source_sha256',''),r.get('source_receipt_sha256',''),str(r.get('direct','')),r.get('yes_gross',''),r.get('no_gross',''))
    for design,cur,prior in [('native','frontier-future.csv','cutoffs-future.csv'),('two-team YES','frontier-team-yes-future.csv','team-yes-future.csv'),('native','frontier-live-inference.csv.gz','')]:
        stamps={}
        for name in (cur,prior):
            if not name or not (a.previous/name).is_file():continue
            for r in read_csv(a.previous/name):
                key=issue_identity(r,design);tm=clock(r.get('issue_utc'))
                if tm and tm<=clock(a.as_of):stamps[key]=min(stamps.get(key,tm),tm)
        kept=0
        for r in out.get(cur,[]):
            key=issue_identity(r,design);saved=stamps.get(key)
            if saved is not None:r['issue_utc']=iso(saved);kept+=1
            r['evaluation_utc']=a.as_of
            if 'issued_by_target' in r:r['issued_by_target']=clock(r['issue_utc'])<=clock(r['target_utc'])
        out['frontier-issue-custody.csv'].append(dict(design=design,table=cur,issued_rows=len(out.get(cur,[])),original_clocks_preserved=kept,new_issues=len(out.get(cur,[]))-kept,as_of_utc=a.as_of))
    # Preserve an unchanged numeric prediction at its first genuine issue.
    numeric=a.previous/'sports-all-games.csv'
    if numeric.is_file():
        cols=('horizon','game_id','candidate','target_utc','latest_source_utc','original_forecast_issue_utc',
              'source','direct','p_away','winner_pick','away_points','home_points','points_source','points_source_utc')
        def numeric_key(row):return tuple(str(row.get(c,'')) for c in cols)
        prior={numeric_key(q):q['issue_utc'] for q in read_csv(numeric) if q.get('issue_utc')}
        for q in out['sports-all-games.csv']:
            old=prior.get(numeric_key(q))
            if old and q.get('issue_utc') and clock(old)<=clock(q['issue_utc']):
                q['issue_utc']=old
    for name,rs in out.items():save(a.output/name,rs)
    checks['cross_horizon_event_source_witnesses']=sum(r['earlier_prices'] for r in out['frontier-feature-evidence.csv.gz']);receipt=dict(registration='fe48f0d46614a26731ca413a3c0a20a8eb169aea',supplemental_registration='aedffab8462cda405c937715fea14c98eb93af88',transfer_through=233,as_of_utc=a.as_of,inputs={f.name:hashfile(f) for f in inputs},previous=oldnames,checks=dict(checks),outputs={n:hashfile(a.output/n) for n in sorted(spooled|{name for name,v in out.items() if v})},independent_graded=0)
    (a.output/'frontier-verification.json').write_text(json.dumps(receipt,indent=2)+'\n')
def bind_issues(output,as_of,issued_at):
    """Keep contemporaneous source issues and stamp this generation's new decisions once."""
    from cutoff_rank import clock,iso,read_csv,save
    analysis_time=clock(as_of);published_time=clock(issued_at)
    if published_time<analysis_time:raise ValueError('First complete publication precedes evaluation freeze')
    stamp=iso(published_time);recpath=output/'frontier-verification.json'
    receipt=json.loads(recpath.read_text()) if recpath.is_file() else {}
    for name in ('frontier-future.csv','frontier-team-yes-future.csv','frontier-live-inference.csv.gz','sports-all-games.csv','frontier-issue-custody.csv'):
        path=output/name
        if not path.is_file():continue
        rows=read_csv(path)
        for r in rows:
            field=r.get('issue_utc','')
            if field and clock(field)==analysis_time:
                r['issue_utc']=stamp
                if 'issued_by_target' in r:
                    early=published_time<=clock(r['target_utc']);r['issued_by_target']=early
                    r['qualification']='Issued before milestone; early preview on current quote' if early else 'First published after milestone on historical quote; game still upcoming'
            if name=='frontier-issue-custody.csv':
                r['new_decision_issue_utc']=stamp
        save(path,rows)
        if receipt:receipt['outputs'][name]=hashlib.sha256(path.read_bytes()).hexdigest()
    if receipt:
        receipt['issued_at_utc']=stamp
        recpath.write_text(json.dumps(receipt,indent=2)+'\n')
def run(a):
    # Signed data tables may update between runs. Publish one complete captured generation.
    if not a.ontime_first and a.nearest:
        other=a.nearest.with_name('ontime-first-coverage.csv')
        if other.is_file():a.ontime_first=other
    output=a.output;output.mkdir(parents=True,exist_ok=True)
    relevant=[a.assets,a.ranking,a.ledger]+[a.quotes_dir/n for n in ('T-5d.csv','T-1d.csv','T-1h.csv','all-pairs.csv.gz','team-yes.csv')]+[v for v in (a.fixtures,a.nearest,a.live,a.ontime_first) if v]
    hashfile=lambda q:hashlib.sha256(q.read_bytes()).digest()
    snapshot={q:hashfile(q) for q in relevant if q.is_file()}
    with tempfile.TemporaryDirectory(dir=output) as tmp:
        a.output=Path(tmp);main(a)
        bind_issues(a.output,a.as_of,a.issued_at or datetime.now(timezone.utc).isoformat())
        for q,v in snapshot.items():
            if hashfile(q)!=v:raise RuntimeError('Evidence changed during evaluation: '+q.name)
        files=list(a.output.iterdir())
        for f in sorted(files,key=lambda f:f.name.endswith('verification.json')):os.replace(f,output/f.name)
    a.output=output
if __name__=='__main__':run(cli())
