"""Replay the registered weekly policy against a verified V15 owner's frozen targets."""
import argparse
import csv
import datetime as dt
import gzip
import hashlib
import io
import json
import math
import zipfile
from collections import Counter, defaultdict
from pathlib import Path
from zoneinfo import ZoneInfo

POLICIES = ("T15_shorter_native", "issued_else_market", "frozen_residual_else_market", "score5_else_market")
PT = ZoneInfo("America/Los_Angeles")


def moment(text):
    return dt.datetime.fromisoformat(text.replace("Z", "+00:00"))


def interval(correct, total):
    if not total:
        return None
    z = 1.959963984540054
    p = correct / total
    denominator = 1 + z*z/total
    middle = (p + z*z/(2*total))/denominator
    radius = z*math.sqrt(p*(1-p)/total + z*z/(4*total**2))/denominator
    return [round(middle-radius, 6), round(middle+radius, 6)]


def calendar_week(cutoff):
    local_date = cutoff.astimezone(PT).date()
    return dt.datetime.combine(local_date-dt.timedelta(days=local_date.weekday()), dt.time(), PT)


def run(owner_archive, seed_folder, settlement_file):
    sources = []
    with zipfile.ZipFile(owner_archive) as archive:
        validation = list(csv.DictReader(io.TextIOWrapper(archive.open("science/validation_rows.csv"))))
        for name in archive.namelist():
            if name.startswith("state/tasks/") and name.endswith(".json"):
                value = json.loads(archive.read(name)).get("value")
                if value:
                    sources.append(value)
    for market in ("spread", "total"):
        sources.extend(json.loads((seed_folder/(market+".json")).read_text()))
    times = defaultdict(set)
    for record in sources:
        for level in ("observed", "certified"):
            c = record.get(level) or {}
            if c.get("settlement_ts") and c.get("settlement_sha256") and c.get("native_result") in ("YES","NO"):
                key = (record["game_id"], c["ticker"], moment(record["cutoff"]), c["native_result"])
                times[key].add(moment(c["settlement_ts"]))
    catalog_times=defaultdict(set)
    with gzip.open(settlement_file, 'rt') as f:
        for row in csv.DictReader(f):
            if row['native_result'] in ('YES','NO') and len(row['response_sha256'])==64:
                catalog_times[row['ticker'],row['native_result']].add(moment(row['settled_at']))
    cohorts = defaultdict(dict)
    for r in validation:
        if r['market'] not in ("spread", "total") or r['policy'] not in POLICIES:
            continue
        key = (r['game_id'], r['ticker'], moment(r['cutoff']), r['actual'])
        group = cohorts[r['market'],r['coverage']].setdefault(key, {})
        assert r['policy'] not in group
        group[r['policy']] = r
    summaries, weekly = [], []
    for (market, level), cohort in sorted(cohorts.items()):
        games=[]
        for key, g in cohort.items():
            assert set(g) == set(POLICIES)
            actual = key[-1]
            control = g[POLICIES[0]]['pick']
            assert actual in ('YES','NO') and control in ('YES','NO')
            assert all(r['control']==control for r in g.values())
            picks = [(g[p]['pick'] or control) for p in POLICIES]
            assert all(side in ('YES','NO') for side in picks)
            clocks = times[key] | catalog_times[key[1],actual]
            settled = next(iter(clocks)) if len(clocks) == 1 else None
            if settled:
                assert settled>key[2]
            routes = [g[p]['route'] if g[p]['pick'] else 'fallback' for p in POLICIES]
            games.append((key[2], settled, actual, picks, routes))
        weeks = sorted({calendar_week(g[0]) for g in games})
        counts=Counter()
        for freeze in weeks:
            past = [g for g in games if g[0]<freeze and g[1] and g[1]<freeze]
            scores=[sum(g[3][i]==g[2] for g in past) for i in range(len(POLICIES))]
            chosen=scores.index(max(scores)) if len(past)>=20 else 0
            held=[g for g in games if calendar_week(g[0])==freeze]
            assert all(g[0]>=freeze for g in held)
            wc=Counter()
            for cutoff, settled, actual, picks, routes in held:
                hit, base=picks[chosen]==actual, picks[0]==actual
                wc['both_correct' if hit and base else 'model_only' if hit else 'control_only' if base else 'both_wrong']+=1
                wc['graded']+=1
                wc['correct']+=hit
                wc['control_correct']+=base
                wc[routes[chosen]]+=1
                wc['clocked_settlements']+=settled is not None
            counts.update(wc)
            weekly.append(dict(market=market, population=level, freeze=freeze.isoformat(),
                               prior_settled=len(past), prior_correct=dict(zip(POLICIES,scores)), selected=POLICIES[chosen], **wc))
        for k in ('direct','fallback','model_only','control_only','both_correct','both_wrong'):
            counts.setdefault(k,0)
        assert counts['graded']==len(cohort)==counts['direct']+counts['fallback']
        summaries.append(dict(market=market,population=level,**counts,missing=0,
                              wilson95=interval(counts['correct'],len(cohort)),
                              more_for_70=max(0,(7*len(cohort)+9)//10-counts['correct'])))
    return dict(sha256=hashlib.file_digest(owner_archive.open('rb'),'sha256').hexdigest(),summaries=summaries,weeks=weekly)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive",type=Path)
    parser.add_argument("seed_folder",type=Path)
    parser.add_argument("settlement_file",type=Path)
    parser.add_argument("output",type=Path)
    args=parser.parse_args()
    args.output.write_text(json.dumps(run(args.archive,args.seed_folder,args.settlement_file),indent=2)+'\n')
