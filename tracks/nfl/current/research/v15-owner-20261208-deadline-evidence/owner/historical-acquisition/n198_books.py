"""Admit original stored hourly endpoint buys and pool independent period-close rivals."""
from collections import Counter,defaultdict
from datetime import datetime,timezone
from fractions import Fraction
from zipfile import ZipFile
from urllib.parse import urlsplit,parse_qs
import gzip,json,hashlib,re
from cutoff_book import encode,native_side
from nfl_odds_source import dt
from season_paid_pairs import selected_pair,ALIASES,NAMES

def n198_frames(source,oldzip,fixtures,catalog,provenance):
    fs={r['game_id']:r for r in fixtures};display={v:k for k,v in NAMES.items()};sha=lambda b:hashlib.sha256(b).hexdigest()
    books=defaultdict(dict);old=defaultdict(list);split=set()
    with ZipFile(source) as archive:
        for row in json.loads(archive.read('receipts.json')):
            t=row['ticker'];c=catalog.get(t)
            if not c:continue
            g=c['official_2026_game_id'];m=c['market'];f=fs[g];rec=row['receipt'];d=rec['sha256'];raw=archive.read('bodies/'+d+'.json')
            url=urlsplit(rec['url']);parts=url.path.split('/');qs=parse_qs(url.query)
            if (sha(raw)!=d or rec['status']!=200 or url.scheme!='https' or url.hostname not in ('api.elections.kalshi.com','external-api.kalshi.com')
                or parts[-2:]!=[t,'candlesticks'] or qs.get('period_interval')!=['60']):raise ValueError('Unbound endpoint')
            obj=json.loads(raw);assert obj['ticker']==t
            sides={};suffix=t.rsplit('-',1)[-1]
            if m=='total':
                point=Fraction(int(suffix))-Fraction(1,2);outcomes=[dict(name=n,point=float(point),price=1) for n in ('Over','Under')]
            elif m=='spread':
                token=re.fullmatch(r'([A-Z]+)(\d+)',suffix);yes=next(team for team in (f['home'],f['away']) if token[1] in ALIASES.get(team,{team}))
                outcomes=[dict(name=display[k],point=float((Fraction(int(token[2]))-Fraction(1,2))*(-1 if k==yes else 1)),price=1) for k in (f['home'],f['away'])]
            else:continue
            for o in outcomes:
                side,(label,_)=native_side(f,m,t,c,o);sides[side]=label
            assert set(sides)=={'yes','no'}
            rh=row['receipt_sha256']
            for b in obj['candlesticks']:
                when=int(b['end_period_ts']);time=datetime.fromtimestamp(when,timezone.utc);clock=time.isoformat()
                if (not int(qs['start_ts'][0])<=when<=int(qs['end_ts'][0]) or time<dt(c['opened_utc'])
                    or time>=dt(f['scheduled_start_utc']) or time>=dt(c['closed_utc']) or time>dt(rec['fetched_utc'])):continue
                hkey='close' if '/historical/' in url.path else 'close_dollars'
                try:
                    ask,bid=[Fraction(b[k][hkey]) for k in ('yes_ask','yes_bid')]
                    if not 0<bid<=ask<1:continue
                except (KeyError,TypeError,ValueError):continue
                p=dict(ticker=t,yes_label=sides['yes'],no_label=sides['no'],yes_gross=str(1/ask),no_gross=str(1/(1-bid)),
                    clock=clock,available_utc=clock,raw_sha256=d,adapter_receipt_sha256=rh,receipt_received_utc=rec['fetched_utc'],
                    source_interval_minutes=60,source_type='Archived native historical hourly bid/ask close',
                    terms_sha256=sha(encode(c)),terms_origin='Verified native catalog and named sides at the authenticated period end')
                key=(g,m,when);existing=books[key].get(t)
                if existing and any(Fraction(existing[k])!=Fraction(p[k]) for k in ('yes_gross','no_gross')):raise ValueError('Conflicting N198 endpoint')
                if not existing:books[key][t]=p
                provenance[rh]=dict(receipt_sha256=rh,raw_sha256=d,received_utc=rec['fetched_utc'],url=rec['url'],provider_date=rec.get('response_date'),source_schema=hkey)
    with ZipFile(oldzip) as original:
        for name in original.namelist():
            if not name.startswith('native-endpoints/'):continue
            f=json.loads(gzip.decompress(original.read(name)));key=f['game_id'],f['native_market'],int(dt(f['snapshot_utc']).timestamp())
            if key not in books:continue
            for v in f.get('native_rivals') or [f['native_pair']]:
                if abs((dt(v['available_utc'])-dt(f['snapshot_utc'])).total_seconds())>.001:continue
                if v['ticker'] in books[key]:
                    oldp=books[key][v['ticker']];assert all(Fraction(v[k])==Fraction(oldp[k]) for k in ('yes_gross','no_gross'))
                # Prefer the already-signed, equivalent source for a duplicate.
                books[key][v['ticker']]=v
            split.add(name)
    frames=[]
    for (g,m,when),p in sorted(books.items()):
        rows=sorted(p.values(),key=lambda v:v['ticker']);parsed={v['ticker']:dict(v,yes_gross=Fraction(v['yes_gross']),no_gross=Fraction(v['no_gross'])) for v in rows}
        chosen=p[selected_pair(parsed,m)['ticker']];clock=datetime.fromtimestamp(when,timezone.utc).isoformat()
        frames.append(dict(game_id=g,horizon='stored hourly native bid/ask endpoints',target_utc=clock,snapshot_utc=clock,available_utc=clock,error='',native_endpoint=True,native_market=m,native_pair=chosen,native_rivals=rows,reported_tickers=len(rows),reported_pairs=len(rows),receipt=dict(raw_sha256=chosen['raw_sha256'],received_utc=chosen['receipt_received_utc'],provider='Kalshi archive'),source_lane_override='Previously stored native hourly bid/ask endpoints',source_certification_override='Highest lower payout over all matching archived native period-end pairs; complete strike menu unverified.'))
    return frames,split
