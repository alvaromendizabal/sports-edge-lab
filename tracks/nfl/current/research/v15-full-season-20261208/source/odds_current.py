"""Observed NFL pregame terms and prices from an attributable Kalshi bookmaker response."""
from collections import Counter, defaultdict
from datetime import timedelta
from fractions import Fraction
from hashlib import sha256
import json
import re
from urllib.parse import urlparse, parse_qs

from t15_current_preview import _contract
from t15_forward_board import instant
from t15_issued_reprice import price
from t15_source import _bind_team
from v15_weekly_live import MARKETS, PT, _guide, _label

ORIGIN = 'The Odds API / Kalshi'
PRECISION = 'Reciprocal of displayed decimal payout; native precision unverified'
KEYS = {'winner': {'h2h'}, 'spread': {'spreads', 'alternate_spreads'},
        'total': {'totals', 'alternate_totals'}}


def _receipt(obs):
    r = obs.get('receipt') or {}
    return r, r.get('source_body_sha256') or r.get('raw_sha256') or r.get('raw_response_sha256')


def _markets(meta):
    if isinstance(meta, list):
        return {v['ticker']:v for v in meta if isinstance(v,dict) and v.get('ticker')}
    if not isinstance(meta,dict):
        return {}
    for k in ('event','markets','data'):
        if k in meta:
            return _markets(meta[k])
    return {k:v for k,v in meta.items() if isinstance(v,dict) and v.get('ticker')==k}


def _terms(f,m,t,meta,raws):
    expected = (meta.get('event_ticker') if isinstance(meta,dict) else None) or (f.get('native_events') or {}).get(m)
    raw = raws.get(t)
    if raw:
        ev = raw['event_ticker']
        digest = sha256(json.dumps(raw,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        try:
            c = _contract(raw,f,m,ev,False)
        except (KeyError,TypeError,ValueError,AssertionError):
            from odds_native_terms import historical_paid_terms
            c = historical_paid_terms(f,m,raw,digest)
    else:
        c = meta['terms'][t]
        ev = expected
        if c.get('ticker',t)!=t or not re.fullmatch('[a-f0-9]{64}',str(c.get('terms_sha256',''))):
            raise ValueError('Missing bound private native terms evidence')
    if not ev or not t.startswith(ev+'-') or (expected and expected!=ev):
        raise ValueError('Native contract outside this fixture event')
    if m=='total':
        if c.get('yes_side')!='OVER' or c.get('no_side')!='UNDER' or Fraction(c['total_threshold']).denominator!=2:
            raise ValueError('Unverified over/under threshold')
    elif {c['yes_team'],c['no_team']}!=set(f['teams']):
        raise ValueError('Native teams outside fixture')
    elif m=='spread' and (Fraction(c['yes_handicap']).denominator!=2 or Fraction(c['yes_handicap'])!=-Fraction(c['no_handicap'])):
        raise ValueError('Unverified signed spread')
    return c,ev


def _side(o,f,m,t,c,ev,market_sid):
    if market_sid and market_sid!=ev:
        raise ValueError('Provider and native event differ')
    if o.get('link'):
        u = urlparse(o['link']); q = parse_qs(u.query)
        if (u.scheme!='https' or u.hostname not in {'kalshi.com','www.kalshi.com'}
                or q.get('marketTicker')!=[t] or len(q.get('orderSide',[]))!=1
                or u.path.rstrip('/').rsplit('/',1)[-1].upper()!=ev):
            raise ValueError('Invalid provider-native contract link')
        side = q['orderSide'][0].lower()
    elif m=='total':
        side = {'over':'yes','under':'no'}[o['name'].lower()]
    else:
        side = {c['yes_team']:'yes',c['no_team']:'no'}[_bind_team(o['name'],f['teams'])]
    if side not in ('yes','no'):
        raise ValueError('Invalid buy side')
    if m=='total':
        if o['name'].lower()!=('over' if side=='yes' else 'under') or Fraction(str(o['point']))!=Fraction(c['total_threshold']):
            raise ValueError('Provider total or side differs from native terms')
    elif _bind_team(o['name'],f['teams'])!=c[side+'_team'] or (m=='spread' and Fraction(str(o['point']))!=Fraction(c[side+'_handicap'])):
        raise ValueError('Provider team or handicap differs from native terms')
    val = Fraction(str(o['price']))
    if val<1:
        raise ValueError('Expected decimal gross payout of at least one')
    return side,val


def normalized_pairs(fixture,market,observation):
    """Never combine opposing team YES, different market clocks, or partial offers from different blocks."""
    result=dict(pairs={},origin=ORIGIN,reason='No same-ticker provider YES/NO offer',price_precision=PRECISION,
        native_price_exact=False,complete_native_menu=False,listed_tickers=0,one_sided=0,rejected_outcomes=0,crossed_tickers=0,provider_keys=[],indicative_sides={})
    try:
        if observation.get('error'):
            raise ValueError(str(observation['error']))
        r,h=_receipt(observation)
        if not re.fullmatch('[0-9a-f]{64}',str(h)) or int(r.get('status') or r.get('http_status') or 200)!=200:
            raise ValueError('Missing authentic provider response receipt')
        received=instant(r['received_utc'])
        w=observation.get('event') or {}; e=w.get('data',w)
        f=fixture
        if (not f.get('official_fixture_membership_verified') or e.get('sport_key')!='americanfootball_nfl' or not e.get('id')
                or instant(e['commence_time'])!=instant(f['scheduled_start_utc'])
                or [_bind_team(e[k],f['teams']) for k in ('away_team','home_team')]!=[f['away'],f['home']]):
            raise ValueError('Provider event does not match verified fixture and kickoff')
        books=[b for b in e.get('bookmakers',[]) if b.get('key')=='kalshi']
        if len(books)!=1:
            raise ValueError('Kalshi bookmaker absent or ambiguous for this event')
        book=books[0];meta=(observation.get('metadata') or {}).get(market,{})
        raws=_markets(meta); supported=[m for m in book.get('markets',[]) if m.get('key') in KEYS[market]]
        result['provider_keys']=sorted({m['key'] for m in supported})
        if not supported:
            raise ValueError('No '+market+' market for Kalshi in this provider response')
        offers=defaultdict(list);listed=set(); verified={}
        for m in supported:
            clock=m.get('last_update') or book.get('last_update')
            if not clock or instant(clock)>received:
                result['rejected_outcomes']+=len(m.get('outcomes',[]));continue
            groups=defaultdict(dict);conflict=set()
            for o in m.get('outcomes',[]):
                t=o.get('sid')
                if t:listed.add(t)
                try:
                    if not t:raise ValueError('Missing native market ID on outcome')
                    if t not in verified:verified[t]=_terms(f,market,t,meta,raws)
                    c,ev=verified[t]
                    s,p=_side(o,f,market,t,c,ev,m.get('sid'))
                    if s in groups[t] and groups[t][s]!=p:conflict.add(t)
                    groups[t][s]=p
                except (KeyError,ValueError,TypeError,AssertionError,ZeroDivisionError):
                    result['rejected_outcomes']+=1
            for t,legs in groups.items():
                if t in conflict:continue
                for s,p in legs.items():
                    k=t+'|'+s
                    old=result['indicative_sides'].get(k)
                    if not old or instant(clock)>=instant(old['quote_utc']):
                        result['indicative_sides'][k]=dict(ticker=t,side=s,label=_label(market,s,verified[t][0]),gross_payout=str(p),quote_utc=clock,source=h)
                if set(legs)=={'yes','no'}:
                    offers[t].append((instant(clock),legs['yes'],legs['no'],clock))
        for t,choices in offers.items():
            latest=max(v[0] for v in choices);both=[v for v in choices if v[0]==latest]
            if len({(v[1],v[2]) for v in both})!=1:continue
            _,y,n,clock=both[0]
            if 1/y+1/n<1:
                result['crossed_tickers']+=1
                continue
            result['pairs'][t]=dict(yes=str(1/y),no=str(1/n),yes_gross=str(y),no_gross=str(n),quote_utc=clock,
                received_utc=r['received_utc'],source=h,terms=verified[t][0],exact_native_asks=False)
        result['listed_tickers']=len(listed);result['one_sided']=len(listed-set(result['pairs']))
        if result['pairs']:result['reason']=''
        elif market=='winner' and result['indicative_sides']:
            result['reason']='Provider listed team YES orders on separate winner tickers; same-ticker NO leg absent'
    except (KeyError,TypeError,ValueError,AssertionError) as exc:
        result['reason']=str(exc) or 'Invalid provider event or terms'
    return result


def render(fixtures,laws,observations,issued_utc,horizon_days=7):
    now=instant(issued_utc);day=now.astimezone(PT).date();rows=[];due=[]
    for f in fixtures:
        if not f.get('scheduled_start_utc') or str(f.get('status','SCHEDULED')).upper() not in ('SCHEDULED','PRE','UPCOMING','NOT_STARTED'):continue
        start=instant(f['scheduled_start_utc']);cut=start-timedelta(minutes=15)
        if start<=now or (horizon_days is not None and start.astimezone(PT).date()>day+timedelta(days=horizon_days)):continue
        gid=f['game_id'];obs=observations.get(gid) or {'error':'Provider event not acquired'};r,h=_receipt(obs)
        due.append(dict(game_id=gid,cutoff_utc=cut.isoformat(),cutoff_pt=cut.astimezone(PT).isoformat(),capture_status='Historical reference; pregame card only'))
        for market in MARKETS:
            row=dict(game_id=gid,away=f['away'],home=f['home'],market=market,cutoff_utc=cut.isoformat(),
                target_id='V14_T15_WINNER_ALL_VERIFIED_R1' if market=='winner' else 'V15_T15_'+market.upper()+'_MAXIMIN_OBSERVED_R1',
                board_target='LATEST_AVAILABLE_PREGAME',issued_utc=issued_utc,exact_T15=False,graded_accuracy_eligible=False,forecast_issued_utc=None,
                issue_class='LATEST_PREGAME_PREVIEW',status='line pending',pick=None,probability=None,quote_source=ORIGIN,price_precision=PRECISION)
            rows.append(row)
            law=laws.get((gid,'total' if market=='total' else 'margin'))
            try:
                if not law or instant(law['forecast_issued_utc'])>now or [law['away'],law['home']]!=[f['away'],f['home']] or instant(law['kickoff_utc'])!=start:law=None
                if law:row['conditional_direction'],row['conditional_probability']=_guide(law,market);row['forecast_issued_utc']=law['forecast_issued_utc']
            except (ValueError,KeyError,TypeError):law=None
            book=normalized_pairs(f,market,obs);pairs=book['pairs']
            row.update(menu_contracts=book['listed_tickers'],verified_pairs=len(pairs),competing_unresolved=book['one_sided'],provider_markets=book['provider_keys'],
                       native_price_exact=False,complete_native_menu=False,provider_response_utc=r.get('received_utc'),provider_response_sha256=h)
            if not pairs or not r.get('received_utc') or instant(r['received_utc'])>now:
                row['reason']=row['source_failure']=book['reason'] or 'Provider receipt later than issuance';continue
            rank=lambda t:(-min(Fraction(pairs[t][k]) for k in ('yes_gross','no_gross')),-max(Fraction(pairs[t][k]) for k in ('yes_gross','no_gross')),t)
            t=min(pairs) if market=='winner' else min(pairs,key=rank)
            q=pairs[t]; c=q['terms']; y,n=Fraction(q['yes']),Fraction(q['no'])
            ys,ns=(_label(market,side,c) for side in ('yes','no'))
            row.update(ticker=t,yes_label=ys,no_label=ns,yes_ask_usd=str(y),no_ask_usd=str(n),yes_gross_payout=q['yes_gross'],no_gross_payout=q['no_gross'],
                       lower_gross_payout=str(1/max(y,n)),market_control_pick=ys if y>n else ns,quote_observed_utc=q['quote_utc'],catalog_sha256=[q['source']],
                       status='Best observed paired provider pregame offer')
            if law:
                result=price(law,market,c)
                row.update(pick=ys if result['chosen_side']=='YES' else ns,probability=round(result['chosen_probability'],4),issue_class='LATEST_PREGAME_MODEL')
            else:
                row.update(pick=row['market_control_pick'],issue_class='LATEST_PREGAME_MARKET_CONTROL',model_blocker='Saved forecast unavailable')
    due.sort(key=lambda v:(v['cutoff_utc'],v['game_id']))
    starts=[(v.get('receipt') or {}).get('request_started_utc') for v in observations.values()]
    return dict(_private_forward_slate=None,issued_utc=issued_utc,attempted_utc=min((v for v in starts if v),default=issued_utc),http_requests=0,
                local_admission_retries=0,upcoming_capture_deadlines=due,first_capture_utc=due[0]['cutoff_utc'] if due else None,
                source_blockers={},status_counts=dict(Counter(r['status'] for r in rows)),rows=rows)
