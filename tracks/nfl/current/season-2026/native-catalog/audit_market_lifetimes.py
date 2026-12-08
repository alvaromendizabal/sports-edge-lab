"""Check later-listed current NFL contracts and unresolved T−15 rivals against historical event menus."""
import argparse,csv,gzip,hashlib,json,zipfile
from collections import defaultdict,Counter
from datetime import datetime,timedelta
from pathlib import Path
def clock(s):return datetime.fromisoformat(s.replace('Z','+00:00'))
def dump(path,rows):
 with path.open('w',newline='') as f:
  writer=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n');writer.writeheader();writer.writerows(rows)
def main():
 p=argparse.ArgumentParser(description=__doc__)
 for x in ('native-owner','catalog','rivals','output'):p.add_argument('--'+x,type=Path,required=True)
 a=p.parse_args()
 if hashlib.sha256(a.native_owner.read_bytes()).hexdigest()!='7178b26c80e7513a392934e4bc98b0b1730d8681b2f70a1a4a73dd0655c55699':raise ValueError('Unknown native owner')
 with zipfile.ZipFile(a.native_owner) as z:source=z.read('data/markets.json')
 with gzip.open(a.catalog,'rt') as f:terms={r['native_ticker']:r for r in csv.DictReader(f)}
 bygame=defaultdict(set)
 for t,v in terms.items():bygame[v['game_id'],v['market']].add(t)
 added=[];gaps=[];notes=[];count=0;old_count=0
 def compare(t,cutoff,kind):
  v=terms[t];start=clock(v['native_open_time']) if v['native_open_time'] else None;end=clock(v['native_close_time']) if v['native_close_time'] else None
  state='opened_after_reference' if start and start>cutoff else 'closed_before_reference' if end and end<cutoff else 'listed_at_reference' if start and end else 'incomplete_lifetime'
  return dict(game_id=v['game_id'],market=v['market'],native_ticker=t,cohort=kind,reference_utc=cutoff.isoformat(),opened_utc=v['native_open_time'],closed_utc=v['native_close_time'],finding=state)
 for m in json.loads(source):
  key=(m['fixture']['game_id'],m['market'])
  cutoff=clock(m['fixture']['scheduled_start_utc'])-timedelta(minutes=15);old=set(m['terms']);old_count+=len(old)
  for t in sorted(bygame[key]-old):added.append(compare(t,cutoff,'listed outside prior menu'))
  gaps.extend(sorted(old-bygame[key]));count+=1
 with a.rivals.open() as f:
  for r in csv.DictReader(f):notes.append(compare(r['unresolved_competitor'],clock(r['cutoff_utc']),'unresolved price rival'))
 a.output.mkdir(parents=True,exist_ok=True)
 dump(a.output/'additional-tickers.csv',added);dump(a.output/'unresolved-rival-lifetimes.csv',notes)
 outcome=dict(archived_game_menus=count,earlier_terms=old_count,earlier_terms_missing_from_new_list=gaps,additional_status=dict(Counter(r['finding'] for r in added)),unresolved_status=dict(Counter(r['finding'] for r in notes)),source_sha256=hashlib.sha256(source).hexdigest(),catalog_sha256=hashlib.sha256(a.catalog.read_bytes()).hexdigest(),scope='191 saved exact NFL fixtures with archived event-wide terms; no price inferred from a listing')
 (a.output/'lifetime-receipt.json').write_text(json.dumps(outcome,indent=2)+'\n')
 print(outcome)
if __name__=='__main__':main()
