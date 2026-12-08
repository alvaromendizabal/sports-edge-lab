"""Join published provider target, issue and coverage evidence by stable fixture ID."""
import argparse,csv,gzip,io,json,hashlib,collections,datetime as dt
from pathlib import Path
def read(path):
 with (gzip.open(path,'rt') if path.suffix=='.gz' else path.open()) as h:return list(csv.DictReader(h))
def write(path,rows):
 out=io.StringIO(newline='');w=csv.DictWriter(out,list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows);path.write_bytes(gzip.compress(out.getvalue().encode(),mtime=0))
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--root',type=Path,default=Path.home()/'ncaa_v15_provider_board_20261208');args=parser.parse_args()
 for league in ('ncaam','ncaaw'):
  root=args.root/league/'public';fixture=root/'fixtures.csv.gz';rows=read(fixture);ledger={r['game_id']:r for r in rows};assert len(ledger)==len(rows)
  for fn,fields in [('provider-targets.csv',('provider_contract_id','ticker','source_market','line','yes_label','no_label','yes_gross','no_gross','provider_snapshot_utc','provider_quote_utc','request_receipt_utc','quote_age_at_cutoff_seconds','source_sha256','provider_control','official_score_side','original_score_issue_at','last_feature_at','native_identity_class','exact_t15_proven','full_native_menu_proven','issue_class')),('provider-gaps.csv.gz',('reason',))]:
   for r in read(root/fn):
    f=ledger[r['game_id']];pre='observed_provider_'+r['market']+'_'
    for k in fields:
     if k in r:f[pre+k]=r[k]
  for r in read(root/'provider-validation-rows.csv.gz'):
   if r.get('policy')!='issued_else_market':continue
   f=ledger[r['game_id']];pre='observed_provider_'+r['market']+'_default_'
   for k in ('pick','correct','control','control_correct','route','issue_classification','forecast_issued_at'):
    if k in r:f[pre+k]=r[k]
  write(fixture,rows)
  rm=root/'README.md';status=json.loads((root/'provider-board-summary.json').read_text())
  add='\n## Provider observations and native validation\n\nThe provider scorecard uses the most recent Kalshi observation returned at or before the scheduled T−15 cutoff. Its tables give the official fixture count, model and control on identical rows, missing market evidence, and uncertainty. Historical native validation remains anchored to the accepted owner return. The fixture ledger includes the provider targets, clock evidence, and missing-input reasons joined by game ID.\n\n[Provider scorecard](provider-scorecard.md) · [All observed lines and quote clocks](provider-targets.csv) · [Registered policies and controls](provider-validation.csv) · [Missing games and inputs](provider-gaps.csv.gz) · [Exact native scorecards](validation.csv)\n'
  txt=rm.read_text().split('\n## Provider observations and native validation')[0];rm.write_text(txt+add)
  wrows=read(root/'week.csv');now=dt.datetime.fromisoformat(status['as_of'].replace('Z','+00:00'))
  unavailable=[]
  for r in wrows:
   if r['status']!='upcoming':continue
   tip=dt.datetime.fromisoformat(r['scheduled_start'].replace('Z','+00:00')) if r.get('scheduled_start') else None
   if tip and tip<=now:unavailable.append(dict(game_id=r['game_id'],away=r['away'],home=r['home'],official_status='pregame',reason='scheduled start has passed; no new pregame issue',scheduled_start=r['scheduled_start']))
   elif not tip and r['date_pacific']<=status['as_of'][:10] and not any(r.get(m+'_basis') in ('unpriced winner forecast','latest pregame provider quote','last known pregame issue') for m in ('winner','spread','total')):unavailable.append(dict(game_id=r['game_id'],away=r['away'],home=r['home'],official_status='pregame',reason='official tip time and current pregame eligibility unconfirmed',scheduled_start=''))
  status['issuance_closed_or_time_unconfirmed']=unavailable
  status['strictly_pregame_count']=sum(r['status']=='upcoming' for r in wrows)-len(unavailable)
  status['strictly_pregame_picks']={m:dict(collections.Counter(r.get(m+'_basis') if r.get(m+'_pick') and r.get(m+'_basis') else 'missing' for r in wrows if r['status']=='upcoming' and r['game_id'] not in {v['game_id'] for v in unavailable})) for m in ('winner','spread','total')}
  (root/'provider-board-summary.json').write_text(json.dumps(status,indent=2)+'\n')
  if unavailable:
   rm.write_text(rm.read_text()+'\n## Schedule status at issuance\n\n'+'\n'.join('- '+u['away']+' at '+u['home']+' — '+u['reason']+'.' for u in unavailable)+'\n')
  src=json.loads((args.root/league/'owner-receipt.json').read_text())
  manifest=dict(competition=league,season='2026–27',owner_run=src['run_id'],owner_archive_sha256=src['archive_sha256'],owner_return_at=src['created_at'],provider_board_as_of=status['as_of'],native_snapshot_completed=src['identity']['completed_fixtures'],current_official_completed=status['census']['completed'],announced=len(ledger),market_sources={'new_quote_capture':'The Odds API with bookmakers=kalshi','provider_cutoff':'latest provider snapshot on or before exact scheduled T−15','native_certification':'previously verified native receipts only'},preparation_source={'board':'bedaf6859aeff8af777f4893d97fd52206d8c49f','provider_study':'69723e233042a565069b187f37e1b8c3261f88f1'},files={p.name:dict(bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(root.iterdir()) if p.is_file() and p.name!='publication.json'})
  (root/'publication.json').write_text(json.dumps(manifest,indent=2)+'\n')
  print(league,len(ledger),hashlib.sha256(fixture.read_bytes()).hexdigest(),status['strictly_pregame_picks'],unavailable)
