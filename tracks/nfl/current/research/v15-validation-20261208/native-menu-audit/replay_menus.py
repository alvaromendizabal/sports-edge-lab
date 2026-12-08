"""Audit previously sourced exact native NFL menus against the signed validation targets."""
import argparse
import csv
import gzip
import hashlib
import io
import json
from collections import Counter
from datetime import datetime
from fractions import Fraction
from pathlib import Path
import sys
import tempfile
import zipfile

def write(path,records):
    with path.open('w',newline='') as f:
        writer=csv.DictWriter(f,records[0],lineterminator='\n')
        writer.writeheader()
        writer.writerows(records)

def run(owner_bundle, ledger, out):
    with zipfile.ZipFile(owner_bundle) as z:
        owner_bytes=z.read('NFL_V15_T15_THREE_MARKET_d1b2d62f902f.pyz')
    package_digest=hashlib.sha256(owner_bytes).hexdigest()
    assert package_digest=='d1b2d62f902f3160792f1b634c63067511ef3695ba2fcb0e244e9f01296e024f'
    with zipfile.ZipFile(io.BytesIO(owner_bytes)) as z:
        src=z.read('data/markets.json')
        rows=json.loads(src)
    with gzip.open(ledger,'rt') as f:
        ref={(r['game_id'],r['market']):r for r in csv.DictReader(f) if r['season']=='2026'}
    menus=[];rivals=[]
    with tempfile.TemporaryDirectory() as folder:
        executable=Path(folder)/'archive.pyz'
        executable.write_bytes(owner_bytes)
        sys.path.insert(0,str(executable))
        import selector
        for row in rows:
            market=row['market'];fixture=row['fixture'];game=fixture['game_id'];key=(game,market)
            held=ref[key]
            parse=lambda x:datetime.fromisoformat(x.replace('Z','+00:00'))
            scope=selector.Scope('NFL',game,market,parse(fixture['scheduled_start_utc']),parse(fixture['schedule_known_at_utc']),fixture['schedule_source_sha256'])
            cutoff=scope.cutoff()
            assert cutoff==parse(held['provider_snapshot_utc'])==parse(held['cutoff_utc'])
            offers=[];independent=[]
            for ticker,term in row['terms'].items():
                if market=='spread':
                    assert Fraction(term['yes_handicap'])==-Fraction(term['no_handicap']) and {term['yes_team'],term['no_team']}==set(fixture['teams'])
                    labels=(term['yes_team']+' '+term['yes_handicap'],term['no_team']+' '+term['no_handicap'])
                else:
                    assert term['yes_side']=='OVER' and term['no_side']=='UNDER'
                    labels=('Over '+term['total_threshold'],'Under '+term['total_threshold'])
                evidence={}
                if ticker in row['pairs']:
                    q=row['pairs'][ticker]
                    y,n=(Fraction(q[k]) for k in ('yes','no'))
                    assert 0<y<1 and 0<n<1 and y+n>=1
                    independent.append((max(y,n),min(y,n),ticker))
                    evidence={'asks':(q['yes'],q['no']),'book_sha256':q['source']}
                elif ticker in row['bounds'] and row['bounds'][ticker]['sources']:
                    bound=row['bounds'][ticker]
                    evidence={'bounds':tuple(bound['intervals']),'book_sha256':bound['sources'][0]}
                offers.append(selector.Observation(scope,cutoff,ticker,labels,term['terms_sha256'],**evidence))
            menu=selector.Menu(scope,cutoff,tuple(row['terms']),row['catalog_complete'],tuple(row['catalog_sources']))
            decision=selector.select(menu,offers)
            best=decision.observed.choice
            assert best.ticker==min(independent)[2]==held['ticker']
            assert best.shorter_payout_side==held['control_side'] and 1/best.yes==Fraction(held['yes_gross']) and 1/best.no==Fraction(held['no_gross'])
            certified=decision.certified.choice is not None
            assert certified==(held['native_marketwide_certified']=='True')
            open_rivals=decision.certified.blockers
            assert sorted(open_rivals)==sorted(row['expected']['rivals'])
            menus.append(dict(game_id=game,market=market,cutoff_utc=cutoff.isoformat(),catalog_tickers=len(row['terms']),verified_pairs=len(independent),
                              selected_ticker=best.ticker,marketwide_certified=certified,unresolved_rivals=len(open_rivals),quote_sha256=best.quote_evidence,terms_sha256=best.terms_evidence))
            for ticker in open_rivals:
                rivals.append(dict(game_id=game,market=market,cutoff_utc=cutoff.isoformat(),selected_ticker=best.ticker,
                                   unresolved_competitor=ticker,
                                   interval_evidence_sha256='|'.join(row['bounds'].get(ticker,{}).get('sources',[])),
                                   terms_sha256=row['terms'][ticker]['terms_sha256']))
    out.mkdir(parents=True,exist_ok=True)
    write(out/'checked-menus.csv',menus)
    write(out/'unresolved-rivals.csv',rivals)
    receipt=dict(seed_qualified_executable_sha256=package_digest,private_menu_projection_sha256=hashlib.sha256(src).hexdigest(),
                 current_selected_tickers_agree=len(menus),catalog_terms=sum(x['catalog_tickers'] for x in menus),
                 independently_ranked_paired_strikes=sum(x['verified_pairs'] for x in menus),exact_fixture_count=len({x['game_id'] for x in menus}),
                 certified_spreads=sum(x['market']=='spread' and x['marketwide_certified'] for x in menus),
                 certified_totals=sum(x['market']=='total' and x['marketwide_certified'] for x in menus),
                 unresolved_rival_tickers=len(rivals),normalized_selection_complete=True,
                 scope='The recovered 191-game menu checkpoint. Current 193-game grading additionally includes Houston–Pittsburgh exact source evidence and earlier Dallas–Seattle observations; those two menus are outside this specific independently reranked seed.')
    (out/'verification.json').write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('owner_bundle',type=Path)
    p.add_argument('ledger',type=Path)
    p.add_argument('out',type=Path)
    a=p.parse_args();run(a.owner_bundle,a.ledger,a.out)
