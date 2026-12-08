"""Reproduce the two registered NFL-to-NCAA receiving studies from published inputs."""
import csv
import gzip
import hashlib
import io
import itertools
import json
import math
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, time, timedelta, timezone
from pathlib import Path
from statistics import NormalDist
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
PT = ZoneInfo('America/Los_Angeles')
GRID = list(itertools.product((0, 28, 84), (2, 8, 24), (.5, 1., 2.)))
PRIMARY = GRID.index((84, 8, 1.))
PRIORITY = [PRIMARY, *(i for i in range(27) if i != PRIMARY)]
LEAGUES = ('ncaam', 'ncaaw')


def read(path):
    with (gzip.open(path, 'rt', newline='') if path.suffix == '.gz' else path.open(newline='')) as source:
        return list(csv.DictReader(source))


def write(path, rows):
    text = io.StringIO(newline='')
    writer = csv.DictWriter(text, fieldnames=list(rows[0]), lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    raw = text.getvalue().encode()
    path.write_bytes(gzip.compress(raw, mtime=0) if path.suffix == '.gz' else raw)


def ts(value):
    return datetime.fromisoformat(value.replace('Z', '+00:00'))


def monday(tip):
    local = tip.astimezone(PT)
    return datetime.combine(local.date() - timedelta(days=local.weekday()), time.min, PT).astimezone(timezone.utc)


def team(value):
    return re.sub('[^a-z0-9]', '', re.sub(r'\bSt\.(?=$|\s|\))', 'State', value).lower())


def digest(value):
    return hashlib.sha256(value).hexdigest()


def hashed(value):
    return bool(re.fullmatch('[a-f0-9]{64}',value))


def key(r):
    return r['game_id'], r['market'], r['evidence']


def setup(folder, league, references):
    held = read(folder / (league+'-neighbors.csv.gz'))
    held_by = {key(r): r for r in held}
    idx = {key(r): r for r in read(folder/'held-contracts.csv.gz') if r['league'] == league}
    assert len(held_by) == len(held) == len(idx) and held_by.keys() == idx.keys() == references.keys()
    for k,r in held_by.items():
        meta = idx[k]
        ref = references[k]
        assert (r['actual'], r['kalshi'], r['ticker']) == (meta['actual'], meta['kalshi'], meta['ticker']) 
        assert (r['actual'], r['kalshi']) == (ref['actual'], ref['kalshi']) and r['ticker'] in (ref['contract'], ref['native_ticker'])
        assert ts(r['cutoff_utc']) == ts(meta['cutoff_utc']) == ts(ref['cutoff_utc'])
        assert r['actual'] in (r['positive'], r['negative']) and r['kalshi'] in (r['positive'], r['negative'])
        y = meta['positive_team']
        home, away = team(r['home']), team(r['away'])
        assert y in (home, away) and home != away
        r.update(x=y, z=away if y==home else home, p=float(r['selected_p']) if r['selected_p'] else None,
                 lock=monday(ts(r['cutoff_utc']) + timedelta(minutes=15)), quote=ts(r['selected_quote_utc']) if r['selected_quote_utc'] else None)
        assert r['quote'] is None or r['quote'] <= ts(r['cutoff_utc'])
        assert r['p'] is None or 0 < r['p'] < 1
        if r['p'] is not None and r['p'] != .5:
            assert (r['p']>.5) == (r['kalshi']==r['positive'])
    witnessed = {}
    for w in read(folder/'nba149-native-settlement-witnesses.csv'):
        if w['league'] != league:
            continue
        r = held_by[w['game'], 'winner', 'verified']
        assert hashed(w['source_sha256']) and hashed(w['quote_sha256'])
        assert w['ticker'].startswith(r['ticker']+'-') and (w['home'],w['away'])==(r['home'],r['away'])
        assert w['actual']==r['actual'] and w['control']==r['kalshi'] and ts(w['cutoff'])==ts(r['cutoff_utc'])
        p=float(w['p'])
        assert w['home']==r['positive'] and (p==.5 or (p>.5)==(r['positive']==r['kalshi']))
        assert r['p'] is None or abs(r['p']-p)<1e-12
        r.update(p=p)
        witnessed[w['game'],'winner']=(datetime.fromtimestamp(float(w['settled_epoch']),timezone.utc),w['source_sha256'])
    line_witnesses={w['game_id']:w for w in read(folder/(league+'-candidate-witnesses.csv.gz'))}
    priors=[]
    gaps=[]
    for r in held:
        m,g=r['market'],r['game_id']
        if r['evidence']!=('verified' if m=='winner' else 'observed'):
            continue
        w=line_witnesses.get(g,{})
        if m!='winner' and w.get(m+'_ticker')==r['ticker']:
            assert hashed(w[m+'_raw_sha256']) and hashed(r['original_frozen_menu_seal'])
            assert w[m+'_result'].upper()==r['actual'] and {w['home'],w['away']}=={r['home'],r['away']}
            assert m!='spread' or team(w['spread_yes_team'])==r['x']
            witnessed[g,m]=(ts(w[m+'_settled_at']),w[m+'_raw_sha256'])
        if (g,m) in witnessed and r['p'] is not None:
            settled,proof=witnessed[g,m]
            assert ts(r['cutoff_utc']) < settled
            priors.append(dict(row=r,settled=settled,proof=proof))
        else:
            reason='missing same-contract dated native settlement digest' if (g,m) not in witnessed else 'missing numeric two-sided implied probability'
            gaps.append(dict(league=league,market=m,game_id=g,selected_contract=r['ticker'],prior_gap=reason))
    for study in json.loads((folder/'semifinals.json').read_text())['studies']:
        if study['league']!=league: continue
        for row in study['rows']:
            # The public semifinal export has a clock and a quote hash but no settlement-response digest.
            assert not row.get('settlement_sha256') and row['native_settlement_utc'] and hashed(row['target']['quote_sha256'])
            gaps.append(dict(league=league,market=row['market'],game_id=study['game_id'],selected_contract=row['target']['ticker'],prior_gap='2025–26 semifinal has a settlement clock but no native settlement response hash in supplied extract'))
    return held,priors,gaps


def score(held, priors, league, perturb=None):
    decisions=[]
    freezes=[]
    for market in ('winner','spread','total'):
        market_rows=[r for r in held if r['market']==market]
        history=[p for p in priors if p['row']['market']==market]
        decided={}
        sign=1 if market=='total' else -1
        presets=range(27) if market=='winner' else (PRIMARY,)
        for lock in sorted({r['lock'] for r in market_rows}):
            eligible=[h for h in history if h['settled']<lock and h['row']['lock']<lock]
            def value(r):
                return int(r['actual']==r['positive']) ^ int(r['lock']==perturb)
            def evaluate_earlier(i):
                return sum(decided[h['row']['game_id'],i]==value(h['row']) for h in eligible)
            chosen=max(PRIORITY,key=evaluate_earlier) if market=='winner' and len(eligible)>=32 else PRIMARY
            freeze=lock.isoformat()
            freezes.append(dict(league=league,market=market,freeze=freeze,earlier_same_contract_settlements=len(eligible),
                latest_eligible_settlement=max((h['settled'].isoformat() for h in eligible),default=''),
                source_sha256=digest(json.dumps(sorted((h['row']['game_id'],h['row']['ticker'],h['proof']) for h in eligible)).encode()),selected_preset=chosen))
            group=[r for r in market_rows if r['lock']==lock]
            outcomes={key(r):[] for r in group}
            for i in presets:
                half,shrink,mult=GRID[i]
                weight=defaultdict(float); residual=defaultdict(float)
                for h in eligible:
                    r=h['row']; mass=2**(-(lock-h['settled']).total_seconds()/86400/half) if half else 1.
                    change=mass*(value(r)-r['p'])
                    for t,d in ((r['x'],1),(r['z'],sign)):
                        weight[t]+=mass;residual[t]+=d*change
                for r in group:
                    ctl=r['positive']==r['kalshi']
                    p=r['p']
                    direct=bool(p is not None and p!=.5 and r['quote'] is not None and r['quote']>=lock and (weight[r['x']] or weight[r['z']]))
                    if direct:
                        p+=mult*(residual[r['x']]/(shrink+weight[r['x']])+sign*residual[r['z']]/(shrink+weight[r['z']]))/2
                    pick=(p>.5) if direct and abs(p-.5)>1e-12 else ctl
                    outcomes[key(r)].append((pick,direct))
                    if market=='winner' and r['evidence']=='verified':decided[r['game_id'],i]=pick
            for r in group:
                values=outcomes[key(r)]
                if market=='winner':values=values+[values[chosen]]
                decisions.append(dict(league=league,market=market,evidence=r['evidence'],game_id=r['game_id'],contract=r['ticker'],freeze=freeze,
                    quote_utc=r['selected_quote_utc'],cutoff_utc=r['cutoff_utc'],positive=r['positive'],negative=r['negative'],
                    actual=value(r),control=int(r['positive']==r['kalshi']),choices=''.join(str(int(c)) for c,_ in values),
                    direct=''.join(str(int(d)) for _,d in values),original_policy_issue_utc=''))
    return decisions, freezes


def summary(decisions):
    panels=defaultdict(list)
    for d in decisions: panels[d['league'],d['market'],d['evidence']].append(d)
    cards=[]
    for (league,market,level),rows in sorted(panels.items()):
        for i in range(len(rows[0]['choices'])):
            n=len(rows);correct=sum(int(r['choices'][i])==r['actual'] for r in rows)
            ctl=sum(r['control']==r['actual'] for r in rows)
            direct=sum(r['direct'][i]=='1' for r in rows)
            a=sum(int(r['choices'][i])==r['actual']!=r['control'] for r in rows)
            b=sum(int(r['choices'][i])!=r['actual']==r['control'] for r in rows)
            assert correct-ctl==a-b
            z=NormalDist().inv_cdf(.975);rate=correct/n;den=1+z*z/n
            center=(rate+z*z/(2*n))/den; radius=z*math.sqrt(rate*(1-rate)/n+z*z/(4*n*n))/den
            policy='weekly native winner selector' if i==27 else ('winner preset '+str(i) if market=='winner' else 'fixed native line residual')
            cards.append(dict(league=league,market=market,evidence=level,policy=policy,correct=correct,graded=n,kalshi_correct=ctl,
                direct=direct,fallback=n-direct,model_only=a,kalshi_only=b,both_correct=correct-a,both_wrong=n-ctl-a,
                wilson_low=round(center-radius,5),wilson_high=round(center+radius,5),extra_correct_for_70=max(0,(7*n+9)//10-correct)))
    return cards


def run(folder,cohorts,out):
    out.mkdir(exist_ok=True,parents=True)
    prior_gaps=[];all_calls=[];all_freezes=[];checked={}
    reference=read(cohorts)
    for l in LEAGUES:
        rows,history,gaps=setup(folder,l,{key(r):r for r in reference if r['division']==l})
        prior_gaps.extend(gaps)
        calls,freezes=score(rows,history,l)
        test_lock=sorted({r['lock'] for r in rows})[-1]
        changed,changed_freezes=score(rows,history,l,perturb=test_lock)
        def selected(data):
            return [(d['game_id'],d['market'],d['evidence'],d['choices'],d['direct']) for d in data if d['freeze']==test_lock.isoformat()]
        assert selected(changed)==selected(calls) and changed_freezes==freezes
        all_calls.extend(calls);all_freezes.extend(freezes)
        checked[l]=dict(held=len(calls),prior_settlements=dict(Counter(h['row']['market'] for h in history)),
            last_held_week_perturbed=test_lock.isoformat(),unchanged_held_week_decisions=len(selected(calls)))
    cards=summary(all_calls)
    write(out/'scorecards.csv',cards);write(out/'weekly-freezes.csv',all_freezes)
    write(out/'source-gaps.csv.gz',prior_gaps);write(out/'held-replay.csv.gz',all_calls)
    receipt=dict(registration_commit='4dfb7e43636b9b6eec5fe7114efcbb3957213a88',baseline='shorter payout on same game and contract',
        independent_original_issues=0,canonical_promotions=0,divisions=checked,matched_contract_rows=len(all_calls),
        full_cohort_policy_records=sum(r['graded'] for r in cards),scorecards=len(cards),
        input_sha256={p.name:digest(p.read_bytes()) for p in [cohorts,*sorted(folder.glob('*-neighbors.csv.gz')),*sorted(folder.glob('*-candidate-witnesses.csv.gz')), folder/'held-contracts.csv.gz',folder/'nba149-native-settlement-witnesses.csv',folder/'semifinals.json']},
        output_sha256={name:digest((out/name).read_bytes()) for name in ('held-replay.csv.gz','scorecards.csv','source-gaps.csv.gz','weekly-freezes.csv')})
    (out/'verification.json').write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n')
    print(json.dumps(receipt['divisions']));print(receipt['scorecards'],receipt['full_cohort_policy_records'])

if __name__=='__main__':
    run(*(Path(x) for x in sys.argv[1:]))
