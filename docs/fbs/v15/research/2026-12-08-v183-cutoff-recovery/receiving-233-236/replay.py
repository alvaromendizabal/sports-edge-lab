"""Finite retrospective receiving experiment; execute from the recovery workspace root."""
import csv
import gzip
import hashlib
import json
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from fractions import Fraction
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np

HERE = Path(__file__).resolve().parent
REG = json.loads((HERE / 'registration.json').read_text())
HORIZONS = ('t5d', 't1d', 't1h')
MARKETS = ('winner', 'spread', 'total')
CANDIDATES = {
    '233': ['direct_et', 'reverse_et', 'weekly_et'],
    '234': ['median25', 'ungrouped_offset', 'grouped_offset'],
    '235': ['lattice', 'reverse_lattice', 'lattice25', 'weekly_lattice'],
    '236': ['no_anchor', 'other_market', 'earlier_identical', 'both_anchors'],
}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def instant(s):
    return datetime.fromisoformat(s.replace('Z', '+00:00'))


def iso(t):
    return t.astimezone(timezone.utc).isoformat().replace('+00:00', 'Z')


def freeze(s):
    t = instant(s).astimezone(ZoneInfo('America/Los_Angeles'))
    return iso((t - timedelta(days=t.weekday())).replace(hour=0, minute=0, second=0, microsecond=0))


def score_labels(scores, row):
    home, away = scores.T
    market = row['market']
    if market == 'total':
        sign = 1 if row['yes_label'].lower().startswith('over ') else -1
        amount = sign * (home + away - float(row['threshold']))
    else:
        assert row['yes_team'] in (row['home'], row['away'])
        sign = 1 if row['yes_team'] == row['home'] else -1
        amount = sign * (home - away) + float(row['yes_handicap'] or 0)
    return (amount > 0).astype(float) + (0.5 * (amount == 0) if market == 'winner' else 0)


def side(p, control):
    return control if abs(p - 0.5) < 1e-12 else p > 0.5


def prior_mass(yes, weights=None):
    m = yes.mean() if weights is None else np.average(yes, weights=weights)
    return float((0.5 + len(yes) * m) / (1 + len(yes)))


def price(row):
    a, b = Fraction(row['yes_gross_exact']), Fraction(row['no_gross_exact'])
    return float(b / (a + b))


def write_csv(path, items):
    with path.open('w', newline='') as stream:
        out = csv.DictWriter(stream, fieldnames=list(items[0]))
        out.writeheader()
        out.writerows(items)


def main():
    for file, signature in REG['inputs_sha256'].items():
        assert sha(file) == signature, file
    source, inputs, proof, settlement = REG['inputs_sha256']
    bundle = json.load(gzip.open(inputs))
    published = {h['id']: h['fixtures'] for h in json.load(open(proof))['horizons']}
    receipts = defaultdict(list)
    for r in json.load(gzip.open(settlement)):
        if r.get('settle'):
            receipts[str(r['g'])].append(instant(r['settle']))
    known = {g: iso(max(times)) for g, times in receipts.items()}
    models = REG['score_components']
    indices = [bundle['model_order'].index(m) for m in models]
    donors = [np.array(bundle['models'][m]['residuals'], float) for m in models]
    data = list(csv.DictReader(gzip.open(source, 'rt')))
    rows = {(r['lane'], r['game_id'], r['market']): r for r in data}
    assert len(rows) == len(data) == 6125
    native = {key: price(row) for key, row in rows.items()}
    ctl = {k: r['kalshi_side'] == 'YES' for k, r in rows.items()}
    forecasts, features, law_cache = {}, {}, {}
    for key, r in rows.items():
        lane, gid, market = key
        k2 = (lane, gid)
        assert r['quote_utc'] <= r['cutoff_utc'] and r['snapshot_utc'] <= r['cutoff_utc']
        if k2 not in law_cache:
            centers = bundle['centers'][lane].get(gid)
            stamp = bundle['center_clocks'][lane].get(gid)
            valid = centers and stamp and instant(stamp) <= instant(r['cutoff_utc']) and k2 != ('t1h','401856887')
            sims = []
            analogue = None
            if valid:
                for j, arr in zip(indices, donors):
                    center = np.array(centers[j], float)
                    d = arr[:, :2] - center
                    dist = ((d[:,0]-d[:,1])/12)**2 + ((d[:,0]+d[:,1])/14)**2
                    ix = np.argsort(dist, kind='stable')[:160]
                    sims.append(np.rint(np.maximum(0, center + arr[ix,2:] - arr[ix,:2])))
                    if analogue is None:
                        analogue = arr[ix[:64],2:]
                        assert (analogue == np.rint(analogue)).all()
            law_cache[k2] = (sims, analogue, stamp if valid else '')
        sims, analogue, stamp = law_cache[k2]
        base = native[key]
        if analogue is None:
            forecasts[key] = {candidate: base for methods in CANDIDATES.values() for candidate in methods}
            features[key] = (stamp, '', '')
            continue
        prob = [prior_mass(score_labels(sim, r)) for sim in sims]
        y = score_labels(analogue, r)
        p, median = prior_mass(y), float(np.median(prob))
        preds = {'direct_et': prob[0], 'reverse_et': 1-prob[0], 'median25': .75*base + .25*median,
                 'lattice': p, 'reverse_lattice': 1-p, 'lattice25': .75*base+.25*p, 'no_anchor': p}
        other = []
        for m in MARKETS:
            a = (lane,gid,m)
            if m != market and a in rows and max(rows[a]['quote_utc'], rows[a]['snapshot_utc']) <= r['snapshot_utc']:
                other.append(a)
        prior = []
        for h in HORIZONS[:HORIZONS.index(lane)]:
            a = (h,gid,market)
            if a not in rows:
                continue
            old = rows[a]
            if (all(old[c] == r[c] for c in ('ticker','opposing_ticker','yes_label')) and
                max(old['snapshot_utc'],old['quote_utc']) < r['snapshot_utc']):
                prior.append(a)
        prior = sorted(prior,key=lambda a:rows[a]['snapshot_utc'])[-1:]
        for dest, anchors in [('other_market',other),('earlier_identical',prior),('both_anchors',other+prior)]:
            weights = np.ones(len(y))
            for a in anchors:
                u = score_labels(analogue,rows[a])
                mu = prior_mass(u)
                q = native[a]
                positive = np.clip(q/mu,.25,4)
                negative = np.clip((1-q)/(1-mu),.25,4)
                weights *= np.sqrt(positive**u * negative**(1-u))
            preds[dest] = prior_mass(y,weights)
        forecasts[key] = preds
        features[key] = (stamp, '|'.join(rows[a]['ticker'] for a in other), '|'.join(rows[a]['snapshot_utc'] for a in prior))
    # Only fixed probabilities are produced above. Previous labels are opened here for as-of elections and offsets.
    truth = {k: r['result']=='YES' for k,r in rows.items()}
    for k,r in rows.items():
        f = bundle['fixtures'][k[1]]
        assert score_labels(np.array([[f['h'], f['a']]]),r)[0] == truth[k]
    by_market = {m:[k for k in rows if k[2]==m and k[1] in known] for m in MARKETS}
    histories = {}
    for k,r in rows.items():
        week = freeze(r['cutoff_utc'])
        lane, gid, m = k
        hkey=(week,lane,m)
        if hkey not in histories:
            priors=[i for i in by_market[m] if instant(known[i[1]]) < instant(week)]
            for i in priors:
                assert instant(rows[i]['kickoff_utc']) < instant(known[i[1]])
            weekly=[i for i in priors if i[0]==lane]
            def elect(choices):
                return max(choices,key=lambda c:sum(side(forecasts[i][c],ctl[i])==truth[i] for i in weekly))
            grouped=defaultdict(list)
            for i in priors:
                grouped[i[1]].append(truth[i]-forecasts[i]['median25'])
            un=sum(map(sum,grouped.values()))/(20+len(priors))
            group=sum(np.mean(v) for v in grouped.values())/(20+len(grouped))
            histories[hkey]=(elect(['direct_et','reverse_et']),elect(['lattice','reverse_lattice','lattice25']),
                             un,group,len(priors),len(grouped),max([known[i[1]] for i in priors],default=''),
                             {i[1] for i in priors})
        et,analogue,un,group,n,ng,last,prior_ids=histories[hkey]
        assert gid not in prior_ids
        pred=forecasts[k]
        if features[k][0]:
            pred.update(weekly_et=pred[et], weekly_lattice=pred[analogue],
                        ungrouped_offset=float(np.clip(pred['median25']+un,0,1)),
                        grouped_offset=float(np.clip(pred['median25']+group,0,1)))
    decisions=[]
    cards=[]
    for donor, candidates in CANDIDATES.items():
        for lane in HORIZONS:
            for m in MARKETS:
                keys=sorted(k for k in rows if k[0]==lane and k[2]==m)
                for rule in candidates:
                    cc=ck=ci=only_k=only_r=only_i=only_r_i=other_n=prior_n=fallback=0
                    errs=[]
                    for k in keys:
                        _,gid,_=k
                        r=rows[k]; p=forecasts[k][rule]; yes=side(p,ctl[k]); y=truth[k]
                        incumbent=published[lane][gid][m]
                        assert incumbent['ticker']==r['ticker'] and incumbent['kalshi_side']==r['kalshi_side']
                        old=incumbent['side']=='YES'
                        h=yes==y; kh=ctl[k]==y; ih=old==y
                        assert h in (True,False) and bool(incumbent['hit']) == ih
                        cc+=h; ck+=kh; ci+=ih; only_k+=kh and not h; only_r+=h and not kh
                        only_i+=ih and not h; only_r_i+=h and not ih
                        stamp,other,prior=features[k]; fallback+=not bool(stamp)
                        other_n+=bool(other); prior_n+=bool(prior); errs.append((p-y)**2)
                        wk=freeze(r['cutoff_utc']); et,analog,_,_,n,ng,last,_=histories[(wk,lane,m)]
                        decisions.append(dict(donor=donor,rule=rule,lane=lane,game_id=gid,market=m,ticker=r['ticker'],
                            result=r['result'],model_side='YES' if yes else 'NO',p_yes=f'{p:.9f}',kalshi=r['kalshi_side'],
                            incumbent=incumbent['side'],issue_type='retrospective',cutoff_utc=r['cutoff_utc'],feature_utc=stamp,
                            snapshot_utc=r['snapshot_utc'],quote_utc=r['quote_utc'],source_sha256=r['source_sha256'],
                            week_freeze_utc=wk,last_training_settlement_utc=last,prior_training_market_rows=n,
                            prior_training_games=ng,elected=et if rule=='weekly_et' else analog if rule=='weekly_lattice' else '',
                            other_anchor_tickers=other,previous_identical_snapshot=prior))
                    cards.append(dict(donor=donor,rule=rule,lane=lane,market=m,correct=cc,graded=len(keys),kalshi_correct=ck,
                        incumbent_correct=ci,model_only_vs_kalshi=only_r,kalshi_only=only_k,
                        model_only_vs_incumbent=only_r_i,incumbent_only=only_i,brier=round(np.mean(errs),7),
                        usable_other_anchor_rows=other_n,usable_previous_identical_rows=prior_n,missing_center_fallbacks=fallback))
    write_csv(HERE/'scorecards.csv', cards)
    import io
    with gzip.GzipFile(filename='',fileobj=(HERE/'decisions.csv.gz').open('wb'),mode='wb',mtime=0) as gs, io.TextIOWrapper(gs,newline='') as ds:
        w=csv.DictWriter(ds,fieldnames=list(decisions[0]));w.writeheader();w.writerows(decisions)
    print('scorecards',len(cards),'decisions',len(decisions),'games',len({k[1] for k in rows}))
    print('fallbacks',sum(not bool(x[0]) for x in features.values()))
    return cards


if __name__=='__main__':
    main()
