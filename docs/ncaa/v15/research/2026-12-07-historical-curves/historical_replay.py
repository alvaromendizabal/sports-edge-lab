"""Reprice registered alternate-line curves on the sealed pre-2026–27 comparison cohorts."""
import argparse
import collections
import csv
import datetime
from fractions import Fraction
import gzip
import hashlib
import importlib.util
import io
import json
import math
from pathlib import Path
import statistics
from urllib.parse import urlsplit, parse_qs
import zipfile

LEAGUES = ('ncaam', 'ncaaw')
SEASONS = ('2024-25', '2025-26')
MARKETS = ('winner', 'spread', 'total')
POLICIES = ('fixed_curve', 'adaptive_curve', 'half_fixed_market', 'half_adaptive_market')
def read(path):
    with (gzip.open if path.suffix == '.gz' else open)(path, 'rt') as stream:
        return list(csv.DictReader(stream))
def save(path, records):
    out = io.StringIO(newline='')
    writer = csv.DictWriter(out, fieldnames=list(dict.fromkeys(k for r in records for k in r)))
    writer.writeheader()
    writer.writerows(records)
    raw = out.getvalue().encode()
    path.write_bytes(gzip.compress(raw, mtime=0) if path.suffix == '.gz' else raw)
def sha(data):
    return hashlib.sha256(data).hexdigest()
def utc(stamp):
    return datetime.datetime.fromisoformat(stamp.replace('Z', '+00:00'))
def historical_scales(archive, league, season):
    start = utc(season[:4] + '-10-01T00:00:00Z')
    name = 'mens' if league == 'ncaam' else 'womens'
    scores = {}
    with zipfile.ZipFile(archive) as z:
        for path in z.namelist():
            if not path.startswith('recaps/' + name + '-college-basketball/'):
                continue
            r = json.loads(z.read(path))
            if r.get('kind') != 'Recap' or not r.get('numeric_score_in_source') or not r.get('score_available_at') or len(r.get('sha256','')) != 64:
                continue
            if utc(r['score_available_at']) >= start or len(r['teams']) != 2 or len(set(t['team_id'] for t in r['teams'])) != 2:
                continue
            scores[r['espn_id']] = (int(r['teams'][0]['score']), int(r['teams'][1]['score']), r['score_available_at'])
    if len(scores) < 20:
        return {'games':len(scores),'spread':None,'total':None,'last_source':''}
    def scale(xs):
        center = statistics.median(xs)
        return statistics.median(abs(x-center) for x in xs)/math.log(3)
    return {'games':len(scores),'spread':scale([v for h,a,_ in scores.values() for v in (h-a,a-h)]),
            'total':scale([h+a for h,a,_ in scores.values()]),'last_source':max(q for _,_,q in scores.values())}

def index_quotes(z):
    receipts=collections.defaultdict(list)
    for name in z.namelist():
        if '/observations/' not in name:
            continue
        r=json.loads(z.read(name)); url=urlsplit(r['url_without_credentials']); p=parse_qs(url.query)
        if p.get('bookmakers')!=['kalshi'] or p.get('oddsFormat')!=['decimal'] or not url.path.endswith('/odds'):
            continue
        assert url.hostname=='api.the-odds-api.com'
        assert p['markets'][0]=='h2h' or {'h2h','spreads','alternate_spreads','totals','alternate_totals'}<=set(p['markets'][0].split(','))
        source=r['sha256']; name=name.split('/observations/')[0]+'/objects/'+source+'.json'
        data=z.read(name);assert len(data)==r['bytes'] and sha(data)==source
        body=json.loads(data);sn=utc(body['timestamp']);event=body['data']; cut=utc(p['date'][0])
        assert sn<=cut and url.path.endswith('/events/'+event['id']+'/odds')
        receipts[event['id'],cut].append((sn,source,r['observed_at'],event))
    return receipts

def compute(model, records, target, source, scales):
    game,market=target['game_id'],target['market']
    cutoff=utc(target['cutoff_utc']); control=target['control']; actual=target['actual']
    selected_quote=target['quote_time']
    assert utc(selected_quote)<=cutoff and actual in (target['positive'],target['negative']) and control in (target['positive'],target['negative'])
    category='total' if market=='total' else 'spread'
    sn,ladder,hashes,received,eventid,gap=model.curve_menu(source,category)
    p=q=None;quote=None;siblings=0
    if scales[category] is None:gap='fewer than 20 verified pre-season tournament recaps'
    elif not gap:
        p,q,quote,siblings,gap=model.receiver(ladder,market,target['native_ticker'],target['home_threshold'],scales[category],cutoff,sn)
    if p is not None and target['flip']:p,q=1-p,1-q
    selected=target['selected_probability']; probabilities=[p,q,None if p is None else (p+selected)/2,None if q is None else (q+selected)/2]
    for policy,v in zip(POLICIES,probabilities):
        pick=model.select(v,target['positive'],target['negative'],control)
        direct=v is not None and v!=.5
        records.append({k:target[k] for k in ('league','season','cohort','game_id','away','home','market','native_ticker','evidence','cutoff_utc','quote_time','actual','control')} |
                       dict(policy=policy,pick=pick,route='direct' if direct else 'fallback',correct=int(pick==actual),
                            control_correct=int(control==actual),siblings=siblings,curve_quote_utc=quote.isoformat() if quote else '',
                            provider_snapshot_utc=sn.isoformat() if sn else '',selected_source=target['selected_source'],
                            curve_sources=hashes,prior_recaps=scales['games'],latest_prior_input=scales['last_source'],
                            fallback_reason='' if direct else gap or 'exactly tied probabilities',original_side_issue_utc='',
                            classification='retrospective receiving validation'))

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--inputs',type=Path,required=True);parser.add_argument('--recaps',type=Path,required=True)
    parser.add_argument('--receiver',type=Path,required=True);parser.add_argument('--out',type=Path,required=True);args=parser.parse_args()
    model_spec=importlib.util.spec_from_file_location('frozen',args.receiver);model=importlib.util.module_from_spec(model_spec);model_spec.loader.exec_module(model)
    out=args.out;out.mkdir(parents=True,exist_ok=True)
    scales={(l,s):historical_scales(args.recaps,l,s) for l in LEAGUES for s in SEASONS}
    cards=[];decisions=[];gaps=[];cohorts={};source_digests={};fixtures={};native_sources={}
    native=json.loads((args.inputs/'native-historical.json').read_bytes())['studies']
    for cohort,zname in [('regular','regular-receipts.zip'),('tournament','historical_tournament_private.zip')]:
        d=args.inputs/cohort
        fixtures[cohort]=read(d/'fixtures.csv.gz');rows={(r['game_id'],r['market'],r['league']):r for r in read(d/'decisions.csv.gz')}
        blob=(args.inputs/zname).read_bytes();seal=json.loads((d/('seal.json' if cohort=='regular' else 'evidence.json')).read_bytes())
        if cohort=='tournament':seal=seal['private_raw_receipt']
        assert len(blob)==seal['bytes'] and sha(blob)==seal['sha256']
        source_digests[cohort]=sha(blob)
        with zipfile.ZipFile(io.BytesIO(blob)) as archive:quotes=index_quotes(archive)
        for f in fixtures[cohort]:
            lg,season,g=f['league'],f['season'],f['game_id']; key=(lg,season,cohort)
            cohorts[key]=cohorts.get(key,0)+1
            cut=utc(f['cutoff_utc']) if f['cutoff_utc'] else None
            sources=[s for s in quotes.get((f['provider_event_id'],cut),[]) if f['official_tip'] and utc(s[3]['commence_time'])==utc(f['official_tip']) and f.get('early_schedule_snapshot') and utc(f['early_schedule_snapshot'])<=cut]
            if sources:
                assert cut==utc(f['official_tip'])-datetime.timedelta(minutes=15)
                assert utc(f['early_schedule_snapshot'])<=cut
                assert all(utc(e['commence_time'])==utc(f['official_tip']) for _,_,_,e in sources)
            if cohort=='tournament':native_sources[lg,f['espn_id']]=(f,sources)
            for m in MARKETS:
                r=rows.get((g,m,lg))
                if not r or not r['actual'] or not r['control']:
                    reason=f.get('reason') or ('no verified two-sided '+m+' quotation in the eligible response' if not r else 'tied offers without a verified native tie orientation')
                    gaps.append(dict(league=lg,season=season,cohort=cohort,game_id=g,teams=f['teams'],market=m,evidence='provider_observed',cutoff=f['cutoff_utc'],reason=reason));continue
                if not sources:
                    earlier=quotes.get((f['provider_event_id'],cut),[])
                    reason='provider tip on the eligible price response differs from the independently clocked official tip' if earlier else 'historical event or pre-cutoff schedule receipt unavailable'
                    gaps.append(dict(league=lg,season=season,cohort=cohort,game_id=g,teams=f['teams'],market=m,evidence='provider_observed',cutoff=f['cutoff_utc'],reason=reason,previously_matched=True,source=r['quote_source_sha256'],official_tip=f['official_tip'],provider_tip=r['provider_reported_start']))
                    continue
                assert utc(r['provider_snapshot'])==max(t[0] for t in sources)
                assert any(t[1]==r['quote_source_sha256'] for t in sources) and utc(r['quote_time'])<=utc(r['provider_snapshot'])
                yg,ng=Fraction(r['yes_gross']),Fraction(r['no_gross'])
                if yg!=ng:
                    shorter='YES' if yg<ng else 'NO'
                    expected_control=r[shorter.lower()+'_team'] if m=='winner' else shorter
                    assert r['control']==expected_control
                prob=model.as_gross(r['yes_gross'],r['no_gross']);flip=False;x=Fraction(0)
                if m=='winner':
                    pos,neg=r['home'],r['away']
                    if r['yes_team']!=pos:
                        assert r['no_team']==pos;prob=1-prob
                    assert r['actual']==(r['home'] if int(r['home_points'])>int(r['away_points']) else r['away'])
                else:
                    pos,neg='YES','NO'
                    if m=='total':
                        x=Fraction(r['line']);assert r['terms_yes'].startswith('Over') and r['terms_no'].startswith('Under')
                    else:
                        cy,hy=r['terms_yes'].rsplit(' ',1);cn,hn=r['terms_no'].rsplit(' ',1);assert {cy,cn}=={r['home'],r['away']} and Fraction(hy)==-Fraction(hn)
                        flip=cy==r['away'];x=Fraction(hy) if flip else -Fraction(hy)
                    home,away=int(r['home_points']),int(r['away_points'])
                    margin=home+away-x if m=='total' else (away-home+Fraction(hy) if flip else home-away+Fraction(hy))
                    if margin:
                        assert r['actual']==('YES' if margin>0 else 'NO')
                t=dict(r,cohort=cohort,positive=pos,negative=neg,selected_probability=prob,selected_source=r['quote_source_sha256'],flip=flip,home_threshold=x,evidence='provider_observed')
                compute(model,decisions,t,sources,scales[lg,season])
    for s in native:
        l,season=s['league'],s['season'];f,sources=native_sources[l,s['game_id']];fx=s['fixture'];cohort='native-semifinal';cohorts[l,season,cohort]=1
        for nr in s['rows']:
            assert (nr['market']=='winner' or nr['certified']) and nr['eligible_observed'] and nr['graded']==1
            m=nr['market'];t=nr['target'];cut=utc(nr['native_asof']);same=(cut==utc(f['cutoff_utc']) if f['cutoff_utc'] else False)
            assert cut==utc(fx['scheduled_start'])-datetime.timedelta(minutes=15) and utc(fx['schedule_published_at'])<=cut
            flip=(t['yes_name']==fx['away']) if m!='total' else False
            if m!='total':assert {t['yes_name'],t['no_name']}=={fx['home'],fx['away']}
            x=Fraction(0)
            if m=='total':x=Fraction(t['yes_line'])
            elif m=='spread':x=Fraction(t['yes_line']) if flip else -Fraction(t['yes_line'])
            row=dict(league=l,season=season,cohort=cohort,game_id=f['game_id'],market=m,home=fx['home'],away=fx['away'],evidence='verified_winner' if m=='winner' else 'certified_native',cutoff_utc=nr['native_asof'],quote_time=nr['native_asof'],positive='YES',negative='NO',actual=nr['native_settlement'],control=nr['control_pick'],selected_source=t['quote_sha256'],native_ticker=t['ticker'],home_threshold=x,flip=flip,selected_probability=model.as_gross(t['yes_payout'],t['no_payout']))
            eligible=sources if same else []
            if m=='winner' and eligible:
                latest=max(sn for sn,_,_,_ in eligible)
                tickers={o.get('sid') for sn,_,_,e in eligible if sn==latest for b in e.get('bookmakers',[]) if b.get('key')=='kalshi' for mk in b.get('markets',[]) if mk.get('key')=='h2h' and utc(mk.get('last_update') or b.get('last_update'))<=sn for o in mk['outcomes'] if o.get('price') and Fraction(str(o['price']))>1}
                if t['ticker'] not in tickers:
                    eligible=[]
            assert nr['control_pick']==t['control']
            compute(model,decisions,row,eligible,scales[l,season])
    for (l,season,cohort),num in sorted(cohorts.items()):
        for m in MARKETS:
            for p in POLICIES:
                rs=[x for x in decisions if (x['league'],x['season'],x['cohort'],x['market'],x['policy'])==(l,season,cohort,m,p)]
                n=len(rs);cc=sum(r['correct'] for r in rs);mc=sum(r['control_correct'] for r in rs);dc=[r for r in rs if r['route']=='direct']
                a=sum(r['correct'] and not r['control_correct'] for r in rs);b=sum(r['control_correct'] and not r['correct'] for r in rs);assert cc-mc==a-b
                missing=sum((r['league'],r['season'],r['cohort'],r['market'])==(l,season,cohort,m) for r in gaps);assert n+missing==num
                lo,hi=model.interval(cc,n) if n else ('','')
                cards.append(dict(league=l,season=season,cohort=cohort,market=m,policy=p,fixtures=num,correct=cc,matched=n,kalshi_correct=mc,missing=missing,direct=len(dc),fallback=n-len(dc),direct_correct=sum(r['correct'] for r in dc),kalshi_correct_on_direct=sum(r['control_correct'] for r in dc),model_only=a,kalshi_only=b,wilson95_lo=lo,wilson95_hi=hi,more_for_70=max(0,(7*n+9)//10-cc) if n else ''))
    save(out/'scorecards.csv',cards);save(out/'decisions.csv.gz',decisions);save(out/'missing-games.csv.gz',gaps)
    receipt=dict(source_archives=source_digests,prior_recap_archive_sha256=sha(args.recaps.read_bytes()),receiver_sha256=sha(args.receiver.read_bytes()),scores_by_scope=[dict(league=l,season=s,games=v['games'],latest_prior_source=v['last_source']) for (l,s),v in scales.items()],policy_decisions=len(decisions),cards=len(cards),missing_games_and_markets=len(gaps),new_api_requests=0)
    (out/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(receipt)
if __name__=='__main__': main()
