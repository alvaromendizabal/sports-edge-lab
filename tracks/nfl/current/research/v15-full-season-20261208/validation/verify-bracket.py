#!/usr/bin/env python3
"""Authenticate the stricter NCAA native bracket eligibility on the current signed NFL panel."""
import argparse,csv,gzip,hashlib,json,re,zipfile
from collections import Counter
from datetime import datetime,timedelta
from fractions import Fraction as Q
from pathlib import Path
import bracket_replay_base as base
sha=lambda b:hashlib.sha256(b).hexdigest()
canon=lambda v:json.dumps(v,sort_keys=True,separators=(',',':')).encode()
dt=lambda s:datetime.fromisoformat(s.replace('Z','+00:00'))
def write(p,rows):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def run(first,second,prior,ledger,out):
 out.mkdir(exist_ok=True,parents=True);menus=[];proofs=[];counts=Counter()
 for owner,pin in [(first,'d1b2d62f902f3160792f1b634c63067511ef3695ba2fcb0e244e9f01296e024f'),(second,'7178b26c80e7513a392934e4bc98b0b1730d8681b2f70a1a4a73dd0655c55699')]:
  assert sha(owner.read_bytes())==pin
  with zipfile.ZipFile(owner) as z:menus.append(z.read('data/markets.json'))
 assert menus[0]==menus[1];menu_hash=sha(menus[0]);catalog={(r['fixture']['game_id'],r['market']):r for r in json.loads(menus[0])}
 with ledger.open() as f:src={(r['game_id'],r['market']):r for r in csv.DictReader(f)}
 data=json.loads(gzip.decompress(prior.read_bytes()));assert sha(prior.read_bytes())=='d6ef6b94d33c741745d76123636545cbdca9f9b53ee2c5273b5380939b7d3d5e'
 for r in data['rows']:
  key=r['game'],r['market'];m=catalog.get(key);s=src[key];t=r['ticker']
  assert (t,r['settled'],r['kalshi'],dt(r['quote_utc']),dt(r['cutoff_utc']),dt(r['settlement_utc']))==(s['ticker'],s['settled_native_side'],s['control_side'],dt(s['provider_snapshot_utc']),dt(s['cutoff_utc']),dt(s['settlement_utc']))
  reason='no original archived native menu';ok=False;seal=''
  if m is not None:
   seal=sha(canon(m));k=m['expected']['incumbent'];q=m['pairs'][t];co=m['terms'][t]
   source_set=set(s['provider_raw_sha256'].split('|'));term_set=set(s['native_terms_sha256'].split('|'))
   clk=dt(m['fixture']['scheduled_start_utc'])-timedelta(minutes=15)
   ok=(r['native_exact'] and clk==dt(r['quote_utc'])==dt(r['cutoff_utc']) and k['ticker']==t and q['source']==k['quote_sha256'] and q['source'] in source_set
       and co['terms_sha256']==k['terms_sha256'] and co['terms_sha256'] in term_set and Q(q['yes'])==1/Q(s['yes_gross']) and Q(q['no'])==1/Q(s['no_gross'])
       and all(re.fullmatch('[0-9a-f]{64}',p['source']) and re.fullmatch('[0-9a-f]{64}',m['terms'][t]['terms_sha256']) for t,p in m['pairs'].items()))
   reason='same signed menu, target price witness and clock' if ok else 'menu/target evidence mismatch'
  before=r['bracket'] is not None
  if not ok:r['bracket']=None
  counts['changed_bracket_inputs']+=int(before and not ok);counts['authenticated_menus']+=int(ok);counts['eligible_retained_bracket']+=int(before and ok)
  proofs.append(dict(game_id=key[0],market=key[1],ticker=t,quote_utc=r['quote_utc'],native_exact=r['native_exact'],certified=r['certified'],menu_sha256=seal,qualified_source=bool(ok),direct_bracket_input=before and ok,reason=reason))
 wit,gaps=base.witness_registry(data);held,freezes=base.price(data,wit);score=base.score(held)
 write(out/'bracket-proofs.csv',proofs);write(out/'bracket-scores.csv',score);write(out/'bracket-locks.csv',freezes)
 meta=dict(checked_contracts=len(proofs),decisions=len(held),scorecards=len(score),same_native_menu_file_sha256=menu_hash,weekly_locks=len(freezes),independent_issues=0,**counts)
 (out/'bracket-verification.json').write_text(json.dumps(meta,indent=2)+'\n');print(meta)
if __name__=='__main__':
 p=argparse.ArgumentParser()
 for name in ['old_owner','current_owner','archived_brackets','live_ledger','out']:p.add_argument(name,type=Path)
 a=p.parse_args();run(a.old_owner,a.current_owner,a.archived_brackets,a.live_ledger,a.out)
