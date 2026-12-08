"""Join native event/market identities to dated official NFL fixtures. The official fixture defines the season."""
import argparse
import csv
import gzip
import hashlib
import io
import json
import re
from collections import Counter,defaultdict
from datetime import date,datetime,timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

MARKETS={"KXNFLGAME":"winner","KXNFLSPREAD":"spread","KXNFLTOTAL":"total"}
ALIASES={"LA":("LA","LAR"),"JAX":("JAC","JAX"),"WAS":("WAS","WSH"),"LV":("LV","LVR"),"GB":("GB","GNB"),"SF":("SF","SFO"),"TB":("TB","TAM"),"NE":("NE","NWE"),"NO":("NO","NOR"),"KC":("KC","KAN")}
def utc(s):return datetime.fromisoformat(s.replace("Z","+00:00"))
def day(s):return utc(s).astimezone(ZoneInfo("America/New_York")).date()
def read(path):
 with (gzip.open(path,'rt') if path.suffix=='.gz' else path.open()) as f:return list(csv.DictReader(f))
def write(path,rows,fields=None):
 if fields is None:fields=list(rows[0])
 buf=io.StringIO();writer=csv.DictWriter(buf,fieldnames=fields,lineterminator="\n");writer.writeheader();writer.writerows(rows)
 raw=buf.getvalue().encode()
 path.write_bytes(gzip.compress(raw,mtime=0) if path.suffix=='.gz' else raw)
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--capture',type=Path,required=True);p.add_argument('--fixtures',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
 fixtures=read(a.fixtures); byid={r['game_id']:r for r in fixtures}
 if len(byid)!=len(fixtures):raise ValueError('Duplicate official fixture')
 receipts=json.loads((a.capture/'fetch-receipt.json').read_bytes());dated={}
 for r in fixtures:
  if not r['scheduled_start_utc']:continue
  dt=day(r['scheduled_start_utc']).strftime('%y%b%d').upper()
  for away in ALIASES.get(r['away'],(r['away'],)):
   for home in ALIASES.get(r['home'],(r['home'],)):
    key=dt+away+home
    if key in dated and dated[key]!=r['game_id']:raise ValueError('Ambiguous game suffix '+key)
    dated[key]=r['game_id']
 events={};contracts={};tiers=defaultdict(set);counts=Counter();active=Counter()
 for series,mkt in MARKETS.items():
  for r in read(a.capture/(series+'-events.csv.gz')):events[r['event_ticker']]=r
  for tier in ('markets','historical-markets'):
   for r in read(a.capture/(series+'-'+tier+'.csv.gz')):
    ticker=r['ticker'];e=r['event_ticker']
    if ticker in contracts and contracts[ticker]['event_ticker']!=e:raise ValueError('Contradictory ticker')
    if ticker not in contracts:contracts[ticker]=r;counts[e]+=1;active[e]+=r['status']=='active'
    tiers[ticker].add(tier)
    if e not in events:events[e]=dict(event_ticker=e,series_ticker=series,title='',sub_title='')
 milestone_rows=json.loads((a.capture/'milestones.json').read_bytes())
 milestones={}; related=[]; phase_conflicts=[]; clock_differences=[]; extras=[]
 for r in milestone_rows:
  d=r['details'];e=d.get('main_game_event_ticker') or '';key=e.partition('-')[2];g=dated.get(key,'')
  if d.get('league')!='NFL':raise ValueError('Non-NFL milestone on NFL route')
  if not g:
   extras.append({'milestone_id':r['id'],'event_ticker':e,'title':r['title'],'start_utc':r['start_date']});continue
  if g in milestones:raise ValueError('Two exchange milestones refer to one fixture '+g)
  milestones[g]=r
  fx=byid[g]
  if str(d['season']['type'])!=fx['season_type']:
   phase_conflicts.append({'game_id':g,'exchange_phase':d['season']['type'],'official_phase':fx['season_type']})
  if utc(r['start_date'])!=utc(fx['scheduled_start_utc']):clock_differences.append({'game_id':g,'exchange':r['start_date'],'official':fx['scheduled_start_utc']})
  for t in sorted(set((r.get('primary_event_tickers') or [])+(r.get('related_event_tickers') or []))):
   related.append({'game_id':g,'milestone_id':r['id'],'event_ticker':t,'series_ticker':t.split('-')[0],'relationship':'primary' if t in (r.get('primary_event_tickers') or []) else 'related'})
 bygame=defaultdict(dict);hist_all=[];unmatched=[];current_events=[]
 for e,r in sorted(events.items()):
  suffix=e.partition('-')[2];gid=dated.get(suffix,'');s=r['series_ticker'];market=MARKETS[s]
  m=re.fullmatch(r'(\d{2}[A-Z]{3}\d{2})([A-Z]+)',suffix)
  event_date=datetime.strptime(m[1],'%y%b%d').date().isoformat() if m else ''
  fields=dict(game_id=gid,season_type=byid.get(gid,{}).get('season_type',''),event_date=event_date,market=market,event_ticker=e,title=r['title'],listed_contracts=counts[e],active_contracts=active[e])
  hist_all.append(fields)
  if gid:
   if market in bygame[gid]:raise ValueError('Multiple native events per fixture/market '+gid)
   bygame[gid][market]=fields;current_events.append(fields)
  elif not event_date or '2026-03-01'<=event_date<'2027-03-01' or active[e]>0:
   unmatched.append(fields)
 event_index={r['event_ticker']:r for r in hist_all}
 crows=[]
 for t,r in sorted(contracts.items()):
  m=event_index[r['event_ticker']]
  if not m['game_id']:continue
  crows.append(dict(game_id=m['game_id'],official_game_id=byid[m['game_id']]['official_game_id'],season_type=m['season_type'],market=m['market'],native_ticker=t,event_ticker=m['event_ticker'],status_at_scan=r['status'],native_open_time=r['open_time'],native_close_time=r['close_time'],settlement_time=r['settlement_ts'],native_yes_label=r['yes_sub_title'],native_no_label=r['no_sub_title'],source_tiers='|'.join(sorted(tiers[t]))))
 cover=[]
 for row in fixtures:
  g=row['game_id'];ms=milestones.get(g,{});board=bygame[g]
  item={k:row[k] for k in ('game_id','official_game_id','season_type','week','away','home','status','scheduled_start_utc')}
  item.update(milestone_id=ms.get('id',''),exchange_milestone_start=ms.get('start_date',''),distinct_full_game_markets=len(board),listing_coverage='Native contract listing' if board else ('Exchange milestone only' if ms else 'No NFL game event or contract returned in this scan'))
  for k in ('winner','spread','total'):
   x=board.get(k,{});item[k+'_event']=x.get('event_ticker','');item[k+'_contracts']=x.get('listed_contracts',0);item[k+'_active']=x.get('active_contracts',0)
  cover.append(item)
 write(a.output/'native-season-games.csv',cover);write(a.output/'native-season-events.csv',current_events);write(a.output/'native-season-contracts.csv.gz',crows);write(a.output/'all-years-native-events.csv.gz',hist_all)
 write(a.output/'milestone-linked-events.csv.gz',related,['game_id','milestone_id','event_ticker','series_ticker','relationship']);write(a.output/'unmatched-listings.csv',unmatched,list(hist_all[0]));write(a.output/'unmatched-milestones.csv',extras,['milestone_id','event_ticker','title','start_utc'])
 def summarize(phase):
  x=[r for r in cover if r['season_type']==phase]
  return {'official_games':len(x),'with_milestone':sum(bool(r['milestone_id']) for r in x),'with_any_full_game_listing':sum(bool(r['distinct_full_game_markets']) for r in x),'games_by_market':{k:sum(bool(r[k+'_event']) for r in x) for k in MARKETS.values()},'active_games_by_market':{k:sum(r[k+'_active']>0 for r in x) for k in MARKETS.values()},'contracts_by_market':{k:sum(r[k+'_contracts'] for r in x) for k in MARKETS.values()},'active_contracts_by_market':{k:sum(r[k+'_active'] for r in x) for k in MARKETS.values()}}
 summary={'capture_utc':receipts['completed_utc'],'catalog_complete_for_series':list(MARKETS),'separate_milestone_capture_utc':json.loads((a.capture/'milestone-receipt.json').read_bytes())['captured_utc'],'all_series_cursors_exhausted':all(x['cursor_exhausted'] for x in receipts['routes']),'regular':summarize('REG'),'preseason':summarize('PRE'),'current_named_fixture_contracts':len(crows),'all_season_ticker_keys':len(contracts),'all_years_series_event_ids':len(hist_all),'all_years_event_suffixes':len({r['event_ticker'].split('-',1)[1] for r in hist_all}),'current_milestones':len(milestones),'linked_events_across_market_types':len(related),'current_scope_unmatched':len(unmatched),'unmatched_milestones':len(extras),'official_phase_precedence':phase_conflicts,'kickoff_clock_differences':clock_differences,'api_requests_including_archive_cutoff_and_milestones':receipts['requests']+len(json.loads((a.capture/'milestone-receipt.json').read_bytes())['pages']),'prices_used_from_exchange':0}
 (a.output/'catalog-summary.json').write_text(json.dumps(summary,indent=2)+'\n')
 print(json.dumps({k:v for k,v in summary.items() if k not in ('kickoff_clock_differences','official_phase_precedence')}))
if __name__=='__main__':main()
