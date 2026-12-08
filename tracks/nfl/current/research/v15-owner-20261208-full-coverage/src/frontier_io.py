"""Assemble attributed native endpoints and the production selections for independent cutoff comparisons."""
from pathlib import Path
from fractions import Fraction
from datetime import timedelta
from collections import Counter
import json,gzip,csv,hashlib
from nfl_odds_source import dt,enc
from season_paid_pairs import selected_pair

def native_endpoints(group):
    rows=list(group['rows'].values())
    prices={r['ticker']:{**r,'yes_gross':Fraction(r['yes_gross']),'no_gross':Fraction(r['no_gross'])} for r in rows}
    q=selected_pair(prices,group['native_market'])
    raw=group['rows'][q['ticker']]
    return dict(game_id=group['game_id'],native_market=group['native_market'],snapshot_utc=group['snapshot_utc'],target_utc=group['snapshot_utc'],
                horizon='existing-native-endpoints',native_pair=raw,native_rivals=rows,available_utc=min((r['available_utc'] for r in rows),key=dt),
                receipt=dict(provider='Kalshi archive',raw_sha256=raw['raw_sha256'],received_utc=raw['receipt_received_utc']),
                reported_tickers=len(rows),native_endpoint=True,error='')

def ledger_frames(rows,catalog,fixtures):
    from season_paid_pairs import ALIASES
    import re
    by_id={f['game_id']:f for f in fixtures}
    for r in rows:
        if r.get('season')!='2026' or not all(r.get(k) for k in ('ticker','provider_snapshot_utc','yes_gross','no_gross','provider_raw_sha256')):continue
        if not r.get('yes_label') or not r.get('no_label'):
            c=catalog.get(r['ticker']);f=by_id.get(r['game_id']);suffix=r['ticker'].rsplit('-',1)[-1]
            if not f or not c or c['official_2026_game_id']!=r['game_id'] or c['market']!=r['market']:continue
            if r['market']=='total':
                strike=Fraction(int(suffix))-Fraction(1,2);v=format(float(strike),'g')
                if not c['yes_label'].startswith('Over '+v+' point'):continue
                yes,no='Over '+v,'Under '+v
            else:
                q=re.fullmatch(r'([A-Z]+)([0-9]*)',suffix);teams=[f['away'],f['home']]
                yes=next((k for k in teams if q and q[1] in ALIASES.get(k,{k})),None)
                if not yes:continue
                no=next(k for k in teams if k!=yes)
                if r['market']=='spread':
                    v=format(float(Fraction(int(q[2]))-Fraction(1,2)),'g')
                    if 'wins by over '+v+' point' not in c['yes_label']:continue
                    yes+=' -'+v;no+=' +'+v
                elif q[2]:continue
            r=dict(r,yes_label=yes,no_label=no,native_terms_sha256=hashlib.sha256(enc(c)).hexdigest())
        cut=r['provider_snapshot_utc']
        if dt(cut)>=dt(r['official_kickoff_utc']):continue
        # Authentication can arrive later for historic state; original issuance remains independent.
        q=dict(ticker=r['ticker'],yes_label=r['yes_label'],no_label=r['no_label'],yes_gross=r['yes_gross'],no_gross=r['no_gross'],clock=r.get('market_update_utc') or cut,terms_sha256=r.get('native_terms_sha256') or r['terms_sha256'],terms_origin='Signed graded production contract, original named terms and same-ticker native purchase pair')
        source=r['source_lane']
        yield dict(game_id=r['game_id'],native_market=r['market'],snapshot_utc=cut,target_utc=cut,horizon='signed-production-selection',native_pair=q,available_utc=cut,reported_tickers=int(r['reported_tickers'] or 1),reported_pairs=int(r['same_contract_pairs'] or 1),source_lane_override=source,source_certification_override='Production full native menu certified' if str(r.get('native_marketwide_certified')).lower()=='true' else 'Signed production observed selection; global menu proof unavailable',signed_production=True,receipt=dict(provider='Signed production proof',raw_sha256=r['provider_raw_sha256'],received_utc=r['receipt_received_utc']),error='')

def export_frames(records,dest):
    dest=Path(dest);dest.mkdir(exist_ok=True,parents=True)
    for r in records:
        dig=hashlib.sha256(enc(r)).hexdigest();p=dest/(r['game_id']+'__'+dig+'.json.gz')
        if not p.exists():p.write_bytes(gzip.compress(enc(r),mtime=0))
