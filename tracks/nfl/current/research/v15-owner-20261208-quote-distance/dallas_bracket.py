"""Inspect authenticated Dallas–Seattle observations on both sides of the official cutoff."""
import argparse,csv,gzip,hashlib,json,sys
from collections import Counter
from datetime import timedelta
from pathlib import Path
from zipfile import ZipFile

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ('owner-code','quotes','return-zip','output'):ap.add_argument('--'+key,required=True,type=Path)
    a=ap.parse_args()
    sys.path.insert(0,str(a.owner_code))
    from cutoff_book import load_catalog,book
    from season_paid_pairs import selected_pair
    from nfl_odds_source import dt
    from team_yes_quotes import two_offers
    game='2026_13_DAL_SEA'
    f=next(r for r in json.loads((a.quotes/'fixtures.json').read_bytes()) if r['game_id']==game)
    start=dt(f['scheduled_start_utc']);target=start-timedelta(minutes=15)
    catalog=load_catalog(a.quotes/'native-contracts.csv.gz')
    seen=set();observations=[];examined=0
    with ZipFile(a.quotes/'frames.zip') as z:
        for p in z.namelist():
            if game+'__' not in p:continue
            examined+=1
            frame=json.loads(gzip.decompress(z.read(p)));s=frame.get('snapshot_utc');rec=frame.get('receipt') or {};digest=rec.get('raw_sha256')
            if not s or not digest or dt(s)>=start:continue
            marker=(s,digest,frame.get('native_market','event'))
            if marker in seen:continue
            seen.add(marker)
            if frame.get('native_pair'):
                pair=frame['native_pair']
                observations.append(dict(market=frame['native_market'],snapshot_utc=s,market_update_utc=pair['clock'],
                    signed_seconds=(dt(s)-target).total_seconds(),native_pair_candidates=frame.get('reported_pairs',1),
                    ticker=pair['ticker'],gross_payouts=[str(pair['yes_gross']),str(pair['no_gross'])],
                    source_sha256=digest, evidence='Signed returned selection'))
                continue
            for m in ('winner','spread','total','winner-two-YES'):
                if m=='winner-two-YES':
                    row=dict(f,target_utc=s,official_kickoff_utc=f['scheduled_start_utc'])
                    pair=two_offers(frame,row,catalog)
                    if not pair:continue
                    ticker=pair['team_a_ticker']+' & '+pair['team_b_ticker']
                    update=pair['bookmaker_update_utc'];payouts=[pair['team_a_yes_gross'],pair['team_b_yes_gross']];n=1
                else:
                    pairs,_=book(f,m,frame,catalog);pair=selected_pair(pairs,m)
                    if not pair:continue
                    n=len(pairs);ticker=pair['ticker'];update=pair['clock'];payouts=[str(pair['yes_gross']),str(pair['no_gross'])]
                observations.append(dict(market=m,snapshot_utc=s,market_update_utc=update,signed_seconds=(dt(s)-target).total_seconds(),
                    native_pair_candidates=n,ticker=ticker,gross_payouts=payouts,source_sha256=digest))
    with ZipFile(a.return_zip) as z:
        native=[r for r in csv.DictReader(z.read('public/asof-t15-ledger.csv').decode().splitlines()) if r['game_id']==game]
        source_queue=[r for r in json.loads(z.read('native-source-queue.json'))['rows'] if r.get('game_id')==game]
    report=dict(game_id=game,official_kickoff_utc=start.isoformat(),target_utc=target.isoformat(),source_frames_examined=examined,
                unique_time_body_market_records=len(seen),native_menu_candidates_checked=len(observations),paired_provider_brackets={},
                signed_ledger=[{k:r[k] for k in ('market','provider_snapshot_utc','ticker','yes_gross','no_gross','native_exact_eligible','native_marketwide_certified','settled_native_side','status')} for r in native],
                returned_source_queue=[{k:r.get(k) for k in ('market','status','reason') if r.get(k)} for r in source_queue])
    for m in ('winner','winner-two-YES','spread','total'):
        rr=[r for r in observations if r['market']==m]; slots={}
        for side,pop in [('before',[r for r in rr if r['signed_seconds']<0]),('exact',[r for r in rr if r['signed_seconds']==0]),('after',[r for r in rr if r['signed_seconds']>0])]:
            if not pop:slots[side]=[];continue
            dmin=min(abs(r['signed_seconds']) for r in pop)
            slots[side]=sorted((r for r in pop if abs(r['signed_seconds'])==dmin),key=lambda x:x['source_sha256'])
        report['paired_provider_brackets'][m]=slots
    a.output.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print('Source frames',examined,'unique',len(seen))
    for m,d in report['paired_provider_brackets'].items():print(m,{k:sorted({r['signed_seconds'] for r in v}) for k,v in d.items()})
if __name__=='__main__':main()
