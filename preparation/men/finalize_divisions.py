"""Join published provider target, issue and coverage evidence by stable fixture ID."""
import argparse,csv,gzip,io,json,hashlib,collections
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
  print(league,len(ledger),hashlib.sha256(fixture.read_bytes()).hexdigest())
