"""Regrade the verified owner's saved targets offline against a refreshed official census, preserving the authoritative return."""
from pathlib import Path
from types import SimpleNamespace
import argparse,collections,csv,datetime as dt,hashlib,json,shutil,sys,tempfile,zipfile

def read(p):return json.loads(p.read_bytes())
def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def main(a):
    root=Path(a.out).resolve();root.mkdir(exist_ok=True,parents=True)
    own=Path(a.owner_zip).resolve();pyz=Path(a.owner_pyz).resolve();fx=Path(a.fixtures).resolve()
    sys.path.insert(0,str(pyz));import owner_run,validation,native_adapter as api,markets,delivery
    z=zipfile.ZipFile(own);package=zipfile.ZipFile(pyz)
    baseline=json.loads(z.read('public/coverage.json'));seed='seeds/'+a.league+'/'
    with tempfile.TemporaryDirectory(prefix='ncaa-offline-exact-') as td:
        temp=Path(td).resolve();o=owner_run.Owner.__new__(owner_run.Owner);o.root=temp;o.state=temp/'state';o.out=temp/'science';o.league=a.league;o.out.mkdir();(o.state/'issues').mkdir(parents=True);o.pregame_board={};o.args=SimpleNamespace(qualify=False)
        o.fixtures={x['game_id']:x for x in json.loads(z.read('state/fixtures.json'))}
        o.targets={m:{x['game_id']:x for x in json.loads(package.read(seed+m+'.json'))} for m in ('spread','total')}
        o.assets=json.loads(package.read(seed+'validation_assets.json'));o.register=json.loads(z.read('state/original_projection_issues.json'))
        if 'state/official_score_clocks.json' in z.namelist():o.assets['score_clocks'].update(json.loads(z.read('state/official_score_clocks.json')))
        for k,v in json.loads(z.read('state/asset_updates.json')).items():o.assets.setdefault(k,{}).update(v)
        for n in z.namelist():
            if n.startswith('state/tasks/') and n.endswith('.json'):o.apply(json.loads(z.read(n)))
            if n.startswith('state/issues/') and n.endswith('.json'):
                (o.state/'issues'/Path(n).name).write_bytes(z.read(n))
        o.as_of=baseline['as_of_utc'];o.grade();rebuilt=read(o.out/'validation.json');checked=0
        for market,pols in baseline['policy_scorecards'].items():
            for pol,stats in pols.items():
                for k in ('correct','graded','matched_control','matched_model_correct','matched_control_correct'):
                    if rebuilt['policy_scorecards'][market][pol][k]!=stats[k]:raise ValueError('prior score reconstruction mismatch '+market+' '+pol+' '+k)
                checked+=1
        prior=dict(o.fixtures);updates=read(fx);updates=updates if isinstance(updates,list) else list(updates.get('fixtures',updates).values());o.fixtures={f['game_id']:f for f in updates}
        if not set(prior).issubset(o.fixtures):raise ValueError('refreshed census omitted historical fixture')
        retained=[];capture_digests=[]
        for optional in a.capture or []:
            capture=Path(optional).resolve();pin=digest(capture);capture_digests.append(pin);c=zipfile.ZipFile(capture)
            sources=c.namelist()
            def member(p):return json.loads(c.read(p))
            for n in sources:
                if not n.endswith('-sealed.json'):continue
                rec=member(n);m=rec.get('market')
                if m in ('spread','total'):
                    gid=rec.get('game_id');f=o.fixtures.get(gid);ticker=((rec.get('observed') or {}).get('ticker') or '')
                    if not f or not ticker or not rec.get('target_seal') or not f.get('schedule_published_at') or not f.get('schedule_sha256') or f['schedule_sha256']!=rec.get('schedule_sha256'):continue
                    if not f.get('scheduled_start') or api.stamp(f['scheduled_start'])-dt.timedelta(minutes=15)!=api.stamp(rec['cutoff']) or api.stamp(f['schedule_published_at'])>api.stamp(rec['cutoff']):continue
                    catalog=n[:-len('-sealed.json')]+'-markets.json'
                    if catalog not in sources:continue
                    cat=member(catalog);mp={t['ticker']:t for t in cat['data']['markets']}
                    if f['status']!='completed':continue
                    for grade in ('observed','certified'):
                        offer=rec.get(grade)
                        if not offer:continue
                        raw=mp.get(offer['ticker'])
                        if not raw:offer['native_result']=None;continue
                        y,st=markets.settle(f,offer,raw)
                        offer.update(native_result=y,native_settlement_status=st,settlement_ts=raw.get('settlement_ts'),settlement_sha256=cat['sha256'])
                    o.targets[m][gid]=owner_run.merge(o.targets[m].get(gid),rec);retained.append(dict(game_id=gid,market=m,ticker=ticker,seal=rec['target_seal']))
                elif rec.get('home_ticker') and rec.get('away_ticker'):
                    event=rec.get('event_ticker');cand=[g for g,x in o.assets.get('winners',{}).items() if x.get('event_ticker')==event]
                    if len(cand)!=1:continue
                    gid=cand[0];f=o.fixtures.get(gid);catalog=n[:-len('-sealed.json')]+'-markets.json'
                    if not f or f['status']!='completed' or None in (f.get('home_points'),f.get('away_points')) or f['home_points']==f['away_points'] or catalog not in sources:continue
                    if not f.get('scheduled_start') or f.get('schedule_published_at') and api.stamp(f['schedule_published_at'])>api.stamp(f['scheduled_start'])-dt.timedelta(minutes=15):continue
                    cat=member(catalog);mp={t['ticker']:t for t in cat['data']['markets']};winner='home' if f['home_points']>f['away_points'] else 'away'
                    if not all((t:=mp.get(rec.get(s+'_ticker'),{})).get('status') in ('settled','finalized') and t.get('result')==('yes' if s==winner else 'no') and float(t.get('settlement_value_dollars',-1))==int(s==winner) for s in ('away','home')):continue
                    pair=rec.get('t15')
                    if pair and api.stamp(pair['cutoff'])!=api.stamp(f['scheduled_start'])-dt.timedelta(minutes=15):continue
                    o.assets['winners'][gid]=dict(o.assets['winners'].get(gid,{}),**dict(rec,settled_winner=f[winner]));retained.append(dict(game_id=gid,market='winner',ticker=event))
        o.as_of=dt.datetime.now(dt.timezone.utc).isoformat();o.grade();rep=read(o.out/'validation.json');src=delivery.public_dir(o)
        for file in ('coverage.json','matched.csv','target_examples.json','validation.csv','validation_rows.csv.gz','fixtures.csv.gz'):
            shutil.copyfile(src/file,root/file)
        proof=dict(league=a.league,prior_as_of=baseline['as_of_utc'],baseline_complete_fixtures=baseline['completed_fixtures'],baseline_verified_policy_scorecards=checked,prior_return_sha256=digest(own),owner_pyz_sha256=digest(pyz),refreshed_fixture_input_sha256=digest(fx),refreshed_score_as_of=rep['as_of_utc'],fixtures=rep['official_fixtures'],finals=rep['completed_fixtures'],prior_capture_archive_sha256=capture_digests,previously_captured_market_records_reconciled=retained,new_quote_requests=0)
        (root/'regrade-receipt.json').write_text(json.dumps(proof,indent=2)+'\n')
        md=['# '+('Women’s' if a.league=='ncaaw' else 'Men’s')+' exact-cutoff validation','',f"{rep['completed_fixtures']:,} completed fixtures. This replay verified {checked} prior policy scorecards before joining the official results to existing exchange targets. No new native quotes were requested.",'','| Market | Verified grades | Saved model | Model vs market on identical rows | Extra correct needed for 70% |','|---|---:|---:|---:|---:|']
        for k,p in rep['policy_scorecards'].items():
            v=p['timely_saved_points'];n=rep['coverage'][k]['native_graded_target'];md.append(f"| {k.replace('_',' ')} | {n} | {v['correct']}/{v['graded']} | {v['matched_model_correct']} vs {v['matched_control_correct']} / {v['matched_control']} | {v['additional_correct_for_70_fixed_denominator']} |")
        md+=['','[All registered policies and uncertainty](validation.csv) · [Matched three-market rows](matched.csv) · [Every fixture and source gap](fixtures.csv.gz) · [Original issues, controls and coverage](coverage.json) · [Regrade receipt](regrade-receipt.json)']
        (root/'README.md').write_text('\n'.join(md)+'\n')
        print(json.dumps(proof,default=str),flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('league','out','owner-zip','owner-pyz','fixtures'):p.add_argument('--'+k,required=True)
    p.add_argument('--capture',action='append',default=[])
    main(p.parse_args())
