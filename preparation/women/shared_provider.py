"""Pure interpreter for dated The Odds API Kalshi rows. No network or future waiting."""
import datetime as dt
from collections import defaultdict
from fractions import Fraction
from urllib.parse import urlparse, parse_qs, unquote
from zoneinfo import ZoneInfo
import re, unicodedata

SPORT={'ncaam':'basketball_ncaab','ncaaw':'basketball_wncaab'}
KINDS={'winner':('h2h',),'spread':('spreads','alternate_spreads'),'total':('totals','alternate_totals')}
def moment(x):
    t=x if isinstance(x,dt.datetime) else dt.datetime.fromisoformat(str(x).replace('Z','+00:00'))
    if t.utcoffset() is None:raise ValueError('missing timezone')
    return t.astimezone(dt.timezone.utc)
def iso(t):return moment(t).isoformat().replace('+00:00','Z')
def name(x):
    return re.sub('[^a-z0-9]','',unicodedata.normalize('NFKD',str(x)).encode('ascii','ignore').decode().lower())
def team_names(f,side):
    return {name(x) for x in [f.get(side),*(f.get(side+'_aliases') or [])] if x}
def matches(fixture,event,*,clock=None):
    try:
        if event.get('sport_key')!=SPORT[fixture['league'].lower()]:return False
        official,provider=moment(fixture['scheduled_start']),moment(event['commence_time'])
        if official!=provider:
            zone=ZoneInfo('America/New_York')
            unique=event.get('id') in (fixture.get('provider_event_ids') or []) or fixture.get('verified_unique_pair_date') is True
            if not unique or official.astimezone(zone).date()!=provider.astimezone(zone).date():return False
        aw,hm=team_names(fixture,'away'),team_names(fixture,'home')
        a,h=name(event['away_team']),name(event['home_team'])
        return bool(a and h and a!=h and a in aw and h in hm and a not in hm and h not in aw)
    except (KeyError,ValueError,TypeError):return False
def payout(v,fmt):
    if isinstance(v,bool) or v is None:raise ValueError('missing price')
    p=Fraction(str(v))
    if fmt=='american':
        if abs(p)<100 or p.denominator!=1:raise ValueError('invalid US price')
        p=1+(p/100 if p>0 else -100/p)
    elif fmt!='decimal':raise ValueError('unknown odds format')
    if p<=1:raise ValueError('no positive-return price')
    return p
def binding(outcome,market):
    values=[]; sides=set()
    for obj in (outcome,market):
        values.extend(obj.get(k) for k in ('sid','ticker','market_ticker'))
        u=urlparse(unquote(str(obj.get('link') or '')))
        if u.hostname in ('kalshi.com','www.kalshi.com'):
            qs=parse_qs(u.query)
            for key in ('marketTicker','market_ticker','ticker'):values.extend(qs.get(key,[]))
            values.extend(u.path.split('/'))
            if obj is outcome:sides.update(s.lower() for s in qs.get('orderSide',[]) if s.lower() in ('yes','no'))
    ids=set()
    for x in values:
        if isinstance(x,str):
            ids.update(re.findall(r'(?<![A-Z0-9])(KX[A-Z0-9]+-\d{2}[A-Z]{3}\d{2}[A-Z0-9]+-[A-Z0-9.]+)(?![A-Z0-9])',x.upper()))
    if len(ids)>1 or len(sides)>1:raise ValueError('conflicting source contract or order side')
    return next(iter(ids),''),next(iter(sides),None)
def select(fixture,receipt,market,*,cutoff=None):
    out=dict(status='unavailable',selection=None,team_prices={},reason='',quote_time=None,observed_pairs=0,market_wide_proven=False,exact_t15=False,snapshot_time=None,received_at=receipt.get('received_at'),source_sha256=receipt.get('sha256'),claims='The Odds API reported Kalshi gross payout. Executability, native precision and full menu completeness are unverified.')
    def reject(msg):out['reason']=msg;return out
    try:
        params=receipt.get('params') or {};fmt=params.get('oddsFormat','decimal')
        if params.get('bookmakers')!='kalshi' or market not in KINDS:return reject('missing exclusive Kalshi query or unsupported market')
        if receipt.get('http_status',200)!=200 or not out['source_sha256']:return reject('failed provider source or missing receipt')
        body=receipt['data'];received=moment(receipt['received_at']);start=moment(fixture['scheduled_start'])
        is_history=isinstance(body,dict) and 'timestamp' in body and 'data' in body
        if cutoff is not None and 'historical' in receipt.get('route','') and not is_history:return reject('historical snapshot timestamp missing')
        snap=moment(body['timestamp']) if is_history else received;limit=moment(cutoff) if cutoff is not None else received;out['snapshot_time']=iso(snap)
        if snap>limit or snap>=start or cutoff is None and received>=start:return reject('snapshot outside eligible pregame clock')
        if cutoff is not None:
            if limit!=start-dt.timedelta(minutes=15):return reject('invalid T−15 cutoff')
            if not fixture.get('schedule_published_at') or moment(fixture['schedule_published_at'])>limit:return reject('as-of schedule witness missing')
        evs=body['data'] if is_history else body;es=[e for e in (evs if isinstance(evs,list) else [evs]) if isinstance(e,dict) and matches(fixture,e)]
        if len(es)!=1:return reject('no unique game identity and scheduled-time match')
        event=es[0];out.update(event_id=event.get('id'),home_team=event['home_team'],away_team=event['away_team'])
        books=[b for b in event.get('bookmakers',[]) if b.get('key')=='kalshi']
        if len(books)!=1:return reject('no unique Kalshi bookmaker')
        book=books[0];prefix='KX'+fixture['league'].upper()+'B'+dict(winner='GAME',spread='SPREAD',total='TOTAL')[market]+'-'
        warnings=set();offered=set();w=defaultdict(list);groups=defaultdict(list)
        for mk in book.get('markets',[]):
            if mk.get('key') not in KINDS[market]:continue
            offered.add(mk['key'])
            try:q=moment(mk.get('last_update') or book.get('last_update'))
            except (ValueError,TypeError):warnings.add('quote update clock missing');continue
            if q>snap or q>limit or q>=start:warnings.add('quote outside admitted source clock');continue
            sides=defaultdict(lambda:defaultdict(set))
            for leg in mk.get('outcomes',[]):
                try:
                    gross=payout(leg.get('price'),fmt);tid,side=binding(leg,mk)
                    if tid and not tid.startswith(prefix):raise ValueError('foreign native series')
                    n=name(leg['name'])
                    if market in ('spread','winner'):
                        if n==name(event['home_team']):role='home'
                        elif n==name(event['away_team']):role='away'
                        else:raise ValueError('unbound team outcome')
                        if market=='winner':w[fixture[role]].append((q,gross,tid));continue
                    if leg.get('point') is None:raise ValueError('line missing')
                    pt=Fraction(str(leg['point']))
                    if market=='spread':k=pt if role=='home' else -pt;key=role
                    elif n in ('over','under'):k=pt;key=n
                    else:raise ValueError('unbound total leg')
                    sides[k][key].add((gross,tid,side))
                except (KeyError,TypeError,ValueError,ZeroDivisionError) as e:warnings.add(str(e))
            for pt,legs in sides.items():
                l,r=('home','away') if market=='spread' else ('over','under')
                if len(legs[l])!=1 or len(legs[r])!=1:warnings.add('incomplete or conflicting opposing pair');continue
                a,t,s=next(iter(legs[l]));b,u,v=next(iter(legs[r]))
                if t and u and t!=u:warnings.add('opposing legs reference different tickers');continue
                if s and v and s==v:warnings.add('opposing legs share one order side');continue
                ticker=t if t==u else ''
                if market=='spread':
                    h=abs(pt);yes,no=(fixture['home'],fixture['away']) if pt<=0 else (fixture['away'],fixture['home'])
                    if pt>0:a,b,s,v=b,a,v,s
                    yl=yes+' '+format(-float(h),'+g');nl=no+' '+format(float(h),'+g')
                else:h=pt;yes,no='Over','Under';yl='Over '+format(float(h),'g');nl='Under '+format(float(h),'g')
                short='YES' if a<b else 'NO' if b<a else 'YES' if s=='no' else 'NO' if v=='no' else None
                ident=f"{event['id']}|{market}|{pt}"
                sel=dict(ticker=ticker or None,provider_contract_id=ident,threshold=str(h),yes_label=yl,no_label=nl,yes_team=yes,no_team=no,yes_gross=str(a),no_gross=str(b),shorter_side=short,native_order_for_yes_label=s,native_order_for_no_label=v,source_market=mk['key'],quote_time=iso(q),identity_class='same native ticker on both provider legs' if ticker else 'provider opposing terms on same line; native identity unverified')
                groups[ident].append((q,a,b,ticker,sel))
        out['offered_market_keys']=sorted(offered)
        if market=='winner':
            for team,quotes in w.items():
                newest=max(x[0] for x in quotes);vals={(g,t) for q,g,t in quotes if q==newest}
                if len(vals)==1:
                    g,t=next(iter(vals));out['team_prices'][team]=dict(gross=str(g),ticker=t or None,quote_time=iso(newest))
            prices=out['team_prices']
            if not prices:return reject('; '.join(sorted(warnings)) or 'winner market missing')
            out.update(status='provider_observed',observed_pairs=int(len(prices)==2),quote_time=max(x['quote_time'] for x in prices.values()))
            if len(prices)==2:
                h,a=fixture['home'],fixture['away'];y,n=(Fraction(prices[t]['gross']) for t in (h,a))
                out['selection']=dict(ticker=None,provider_contract_id=event['id']+'|winner',threshold=None,yes_label=h,no_label=a,yes_team=h,no_team=a,yes_gross=str(y),no_gross=str(n),shorter_side='YES' if y<n else 'NO' if n<y else None,quote_time=out['quote_time'],identity_class='named team-win provider prices; native tie orientation unverified')
            return out
        pairs=[]
        for vals in groups.values():
            best=max(r[0] for r in vals);same=[r for r in vals if r[0]==best]
            if len({(r[1],r[2],r[3]) for r in same})!=1:warnings.add('conflicting simultaneous prices for selected line');continue
            pairs.append(same[0])
        out.update(observed_pairs=len(pairs),exclusions=sorted(warnings))
        if not pairs:return reject('; '.join(sorted(warnings)) or 'paired market absent')
        def rank(r):return -min(r[1],r[2]),-max(r[1],r[2]),r[3] or r[4]['provider_contract_id']
        winner=min(pairs,key=rank);ties=[r for r in pairs if rank(r)[:2]==rank(winner)[:2]]
        if len(ties)>1 and any(not r[3] for r in ties):return reject('unresolved native-ticker tie')
        out.update(status='provider_observed',selection=winner[4],quote_time=iso(winner[0]));return out
    except (KeyError,ValueError,TypeError,ZeroDivisionError) as e:return reject('invalid provider data: '+str(e)[:100])
