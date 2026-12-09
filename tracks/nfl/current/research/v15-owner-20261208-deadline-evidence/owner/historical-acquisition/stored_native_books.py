"""Normalize previously captured, fully hashed Kalshi market lists with simultaneous open asks."""
from collections import Counter, defaultdict
from email.utils import parsedate_to_datetime
from fractions import Fraction
from pathlib import Path
from zipfile import ZipFile
import hashlib,json,re
from nfl_odds_source import dt
from cutoff_book import load_catalog,encode,native_side
from season_paid_pairs import selected_pair,NAMES,ALIASES

def archived_frames(source,fixtures,catalog,provenance):
    official={f['game_id']:f for f in fixtures}
    display={v:k for k,v in NAMES.items()}
    sha=lambda b:hashlib.sha256(b).hexdigest()
    with ZipFile(source) as archive:
        receipts=json.loads(archive.read('receipts.json'))
        for r in receipts:
            reference=r['receipt'];d=r['raw_sha256'];raw=archive.read('bodies/'+d+'.json')
            if sha(raw)!=d or reference.get('sha256',reference.get('body_sha256'))!=d:raise ValueError('Archived native body mismatch')
            headers={k.lower():v for k,v in reference.get('provider_headers',{}).items()}
            server=reference.get('server_date') or headers.get('date'); received=dt(r['observed_utc'])
            if not server:continue
            observed=parsedate_to_datetime(server)
            if abs((observed-received).total_seconds())>180:continue
            available=max(received,observed).isoformat(); clock=observed.isoformat()
            body=json.loads(raw);grouped=defaultdict(dict);counts=Counter();rh=sha(encode(reference))
            for market in body['markets']:
                t=market.get('ticker');c=catalog.get(t)
                if not c:continue
                g=c['official_2026_game_id'];f=official[g];m=c['market'];counts[g,m]+=1
                if (dt(available)>=dt(f['scheduled_start_utc']) or market.get('status') not in ('open','active') or
                    market.get('market_type')!='binary' or market.get('event_ticker')!=c['event_ticker'] or
                    market.get('yes_sub_title')!=c['yes_label'] or
                    dt(market['open_time'])>observed or dt(market['close_time'])<=observed):continue
                try:
                    a,b=Fraction(str(market['yes_ask_dollars'])),Fraction(str(market['no_ask_dollars']))
                    if not (0<a<1 and 0<b<1 and a+b>=1):continue
                    suffix=t.rsplit('-',1)[-1]; sides={}
                    if m=='total':
                        point=Fraction(int(suffix))-Fraction(1,2)
                        outcomes=[dict(name=n,point=float(point),price=1) for n in ('Over','Under')]
                    else:
                        code=re.fullmatch(r'([A-Z]+)(\d*)',suffix)
                        if not code:continue
                        yes=next(team for team in (f['away'],f['home']) if code[1] in ALIASES.get(team,{team}))
                        outcomes=[]
                        for team in (f['away'],f['home']):
                            e=dict(name=display[team],price=1)
                            if m=='spread':e['point']=float((Fraction(int(code[2]))-Fraction(1,2))*(-1 if yes==team else 1))
                            outcomes.append(e)
                    for o in outcomes:
                        side,(label,_)=native_side(f,m,t,c,o);sides[side]=label
                    if set(sides)!={'yes','no'}:continue
                except (ValueError,KeyError,TypeError,StopIteration):continue
                grouped[g,m][t]=dict(ticker=t,yes_label=sides['yes'],no_label=sides['no'],yes_gross=1/a,no_gross=1/b,
                    clock=clock,available_utc=available,raw_sha256=d,adapter_receipt_sha256=rh,receipt_received_utc=r['observed_utc'],
                    source_interval_minutes=0,source_type='Previously stored native market-list paired asks',
                    terms_sha256=sha(encode(c)),terms_origin='Fixture-matched authenticated native catalog and original same-ticker ask book')
            for (g,m),p in grouped.items():
                chosen=selected_pair(p,m)
                for o in p.values():o.update(yes_gross=str(o['yes_gross']),no_gross=str(o['no_gross']))
                provenance[rh]=dict(receipt_sha256=rh,raw_sha256=d,received_utc=r['observed_utc'],archive_member=r['archived_path'],provider_date=server,source_url=r['url'])
                yield dict(game_id=g,horizon='archived native market list',target_utc=available,snapshot_utc=available,available_utc=available,error='',
                    native_endpoint=True,native_market=m,native_pair=chosen,native_rivals=[p[t] for t in sorted(p)],reported_tickers=counts[g,m],reported_pairs=len(p),
                    source_lane_override='Previously stored native market-list paired asks',source_certification_override='Observed simultaneous asks on original native list; maximum lower payout over executable pairs in this response.',
                    receipt=dict(raw_sha256=d,received_utc=r['observed_utc'],provider='Kalshi archive'))
