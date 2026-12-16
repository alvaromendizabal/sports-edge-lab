"""One accepted NFL final census and immutable election in, replay records out."""
import argparse
import csv
import datetime as dt
import fcntl
import hashlib
import io
import itertools
import json
import math
import os
import re
import tempfile
from collections import Counter
from contextlib import ExitStack
from pathlib import Path

MINUTES = dict(T5D=7200, T2D=2880, T1D=1440, T2H=120, T1H=60, T45M=45, T30M=30,
               T15M=15, T10M=10, T5M=5)
ROUTES = dict(kalshi='kalshi', draftkings='draftkings', fanduel='fanduel', polymarket_us='fanduel')
PANELS = set(itertools.product(ROUTES, ('winner', 'spread', 'total'), MINUTES))
ORIGINAL = '29c55aab5addd0146fbe22985b354bcc18848407680b83fe61322fd14c94e40f'
APPEND = '2026_14_PIT_JAX'
PANEL = ['venue', 'market', 'cutoff', 'validation_venue']
RECORD = ['official', 'graded', 'held', 'correct', 'correct_per_official', 'matched_accuracy',
          'market_correct', 'market_gains', 'market_losses', 'direct', 'direct_correct',
          'fallback', 'fallback_correct']
FILES = ('individuals.csv', 'all-pro.csv', 'games.csv')


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def unique(pairs):
    obj = dict(pairs)
    need(len(obj) == len(pairs), 'Duplicate JSON key')
    return obj


def sha(data):
    return hashlib.sha256(data).hexdigest()


def encode(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()


def verified(path, digest):
    data = path.read_bytes()
    need(sha(data) == digest, f'Checksum mismatch for {path.name}')
    return data


def utc(text):
    t = dt.datetime.fromisoformat(text.replace('Z', '+00:00'))
    need(t.utcoffset() == dt.timedelta(), 'UTC timestamp required')
    return t


def census(data, now):
    finals = json.loads(data, object_pairs_hook=unique)
    base = sorted(g for g in finals if g != APPEND and int(g.split('_')[1]) <= 14)
    need(sha('\n'.join(base).encode()) == ORIGINAL, 'Original 207 game IDs changed')
    need(len(finals) == 207 or APPEND in finals, 'Missing PIT–JAX')
    for game, row in finals.items():
        need(re.fullmatch(r'2026_\d{2}_[A-Z]{2,3}_[A-Z]{2,3}', game), 'Bad game ID')
        _, week, away, home = game.split('_')
        need(1 <= int(week) <= 22 and away != home and row.get('home', home) == home
             and row.get('away', away) == away, 'Bad season or team')
        need(row.get('status', 'final').lower() == 'final', 'Unconfirmed final')
        for key in ('home_score', 'away_score'):
            need(type(row[key]) is int and row[key] >= 0, 'Invalid score')
        if int(week) > 14:
            need(row.get('status') == 'final' and row.get('kickoff_utc') and row.get('final_utc'),
                 'New games require a final receipt with both clocks')
        if 'kickoff_utc' in row:
            need(utc(row['kickoff_utc']) < utc(row.get('final_utc', now)) <= utc(now),
                 'Future or invalid final')
    return finals


def settle(game, row, venue, market, cutoff, q, control):
    pair = q['pair']
    need(len(pair) == 13 and pair[:3] == [game, market, cutoff], 'Wrong question')
    due, seen = map(utc, pair[3:5])
    need(seen <= due and q['mode'] == ('exact' if seen == due else 'earlier'), 'Late price')
    kickoff = due + dt.timedelta(minutes=MINUTES[cutoff])
    need(kickoff < dt.datetime.now(dt.timezone.utc), 'Future forecast')
    if 'kickoff_utc' in row:
        need(utc(row['kickoff_utc']) == kickoff,
             'Clock changed. Reconcile schedule revision before regrading')
    a, b = map(float, pair[8:10])
    need(math.isfinite(a+b) and min(a, b) > 1 and pair[6] and pair[7] and pair[6] != pair[7],
         'Invalid paired sides')
    need(control == (b > a or (a == b and q['tie'])), 'Control changed')
    line = q['line']
    if market == 'winner':
        need(line == 0 and (venue != 'kalshi' or pair[5] == 'native' and pair[10]),
             'Winner predicate missing')
    else:
        need(math.isfinite(line) and line == float(pair[11]), 'Strike changed')
    h, v = row['home_score'], row['away_score']
    diff = h + v - line if market == 'total' else h - v + line
    return None if diff == 0 else int(diff > 0)


def choices(archive, election, digest):
    raw = verified(archive / 'manifest.json', digest)
    meta = json.loads(raw, object_pairs_hook=unique)
    need(meta['training_through'] == 2024 and meta['validation_season'] == 2025
         and meta['validation_games'] == 285 and meta['validation_by_target'] == ROUTES
         and meta['test_access'] is False and meta['selection_sha256'], 'Invalid selection basis')
    files = meta['files']
    registry = {}
    rows = verified(archive / 'public/top100.csv', files['public/top100.csv'])
    for r in csv.DictReader(io.StringIO(rows.decode())):
        key = (r['venue'], r['market'], r['cutoff'], int(r['position']))
        need(key not in registry and int(r['official']) == 285, 'Duplicate or invalid selection')
        registry[key] = r['id']
    need(len(registry) == 9000, 'Incomplete validation registry')
    seen = set()
    for rel, seal in meta['registered_test_panels']:
        need(re.fullmatch(r'private/[a-z0-9_A-Z-]+/ungraded-[a-z_]+\.json', rel)
             and seal == files[rel], 'Invalid panel seal')
        a = json.loads(verified(archive / rel, seal), object_pairs_hook=unique)
        v, m, c = k = a['venue'], a['market'], a['cutoff']
        need(k in PANELS - seen and rel == f'private/{m}-{c}-{v}/ungraded-{v}.json', 'Panel mismatch')
        seen.add(k)
        src = ROUTES[v]
        need((a['test_venue'], a['validation_venue'], a['test_season'], a['validation_season'])
             == (v, src, 2026, 2025), 'Invalid route')
        need(a['target_policy_sha256'] == files[f'private/routes/{v}/{m}/{c}/policy.json']
             and a['validation_election_sha256'] == files[f'private/{m}-{c}-{src}/election.json'],
             'Invalid frozen policy')
        ids = a['ids']
        need(ids == meta['evaluation_ids'] and len(set(ids)) == len(ids) == len(a['status'])
             and len(set(a['games'])) == len(a['games']) == len(a['questions']) == len(a['ctrl'])
             and [g for g, s in zip(ids, a['status']) if s == 'priced'] == a['games']
             and sha(encode([q['pair'] for q in a['questions']])) == a['question_sha256'],
             'Unsupported or altered panel')
        models = [registry[src, m, c, rank] for rank in range(1, 101)]
        need(len(set(models)) == 100 and set(models) == set(a['top100']), 'Roster mismatch')
        for rank, model in enumerate(models, 1):
            b = a['top100'][model]
            need(b['rank'] == rank, 'Validation order changed')
            if rank <= 5:
                fixed = a['calls'][model]
                need(fixed['kind'] == f'leader{rank}' and all(b[i] == fixed[i] for i in ('side','fallback')),
                     'Fixed picks differ from roster')
        teams = sorted(set(a['calls']) - set(models[:5]))
        need({'family','popular','weighted','oof_mean','oof_weighted','oof_ridge','oof_complement',
              'oof_team_mean','oof_team_logit','oof_team_convex'} <= set(teams), 'Missing All-Pro method')
        need(all(n in ('family','popular','weighted') or re.fullmatch('oof_[a-z0-9_]+', n)
                 for n in teams), 'Unsupported combination')
        election.add(tuple(teams))
        yield [v, m, c, src], a, models, teams
    need(seen == PANELS and len(election) == 1, 'Incomplete or inconsistent panel coverage')


def materialize(archive, digest, finals, target):
    methods = set()
    labels = Counter()
    with ExitStack() as ctx:
        individuals, blends, games = [csv.writer(ctx.enter_context((target / name).open('x', newline='')))
                                     for name in FILES]
        individuals.writerow(PANEL + ['id','validation_rank','historical_rank'] + RECORD)
        blends.writerow(PANEL + ['model', 'families', 'delegates'] + RECORD)
        games.writerow(PANEL + ['game','status','deadline_utc','price_observed_utc','pair_sha256',
                               'outcome','control','individual_codes','all_pro_codes','cast','eligible'])
        for panel, a, models, teams in choices(archive, methods, digest):
            indexes = {g: i for i,g in enumerate(a['games'])}
            holds = dict(zip(a['ids'], a['status']))
            sources = [a['top100'][x] for x in models] + [a['calls'][x] for x in teams]
            picks = []
            for src in sources:
                sides, fallback = src['side'], src['fallback']
                need(len(sides) == len(fallback) == len(indexes) and
                     set(sides + fallback) <= {0, 1}, 'Incomplete frozen pick')
                picks.append(bytes(s + 2*f for s,f in zip(sides, fallback)))
            used = []
            for g, row in sorted(finals.items()):
                record = [holds.get(g, 'no_frozen_forecast')] + [''] * 9
                if g in indexes:
                    i = indexes[g]
                    q, ctrl = a['questions'][i], a['ctrl'][i]
                    truth = settle(g, row, *panel[:3], q, ctrl)
                    if truth is not None:
                        used.append((i, truth, ctrl))
                    codes = bytes(48 + x[i] for x in picks).decode()
                    pair = q['pair']
                    record = ['tie_or_push' if truth is None else 'graded', *pair[3:5], sha(encode(pair)),
                              truth, ctrl, 'P'+codes[:100], 'P'+codes[100:],
                              a['turnout']['cast'][i], a['turnout']['eligible'][i]]
                labels[record[0]] += 1
                games.writerow(panel + [g] + record)
            n, total = len(used), len(finals)
            market = sum(ctrl == y for _,y,ctrl in used)
            rows = []
            for j, codes in enumerate(picks):
                good = gains = fb = fb_good = 0
                for i,y,ctrl in used:
                    code = codes[i]
                    hit = (code & 1) == y
                    good += hit
                    gains += hit and ctrl != y
                    fb += code >> 1
                    fb_good += hit and code >= 2
                result = [total,n,total-n,good,good/total,good/n if n else '',market,
                          gains,market-good+gains,n-fb,good-fb_good,fb,fb_good]
                if j < 100:
                    rows.append(result)
                else:
                    blends.writerow(panel + [teams[j-100],a['roster']['families'],a['roster']['delegates']] + result)
            for rank,j in enumerate(sorted(range(100), key=lambda i: -rows[i][3]), 1):
                individuals.writerow(panel + [models[j], j+1, rank if n else ''] + rows[j])
    need(sum(labels.values()) == 120*len(finals), 'Incomplete census')
    return dict(all_pro_order=list(next(iter(methods))), official=len(finals), panel_games=dict(labels),
                rankings=12000, scope='historical replay only', forward_issues=0)


def refresh(archive, finals, dest, election_sha256, finals_sha256, event_id, previous=None, correct=()):
    need(re.fullmatch(r'[A-Za-z0-9_-][A-Za-z0-9_.-]{0,95}', event_id), 'Invalid event ID')
    dest.mkdir(parents=True, exist_ok=True)
    fd = os.open(dest, os.O_RDONLY | os.O_DIRECTORY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        current = dest / event_id
        request = dict(event=event_id, election_sha256=election_sha256, finals_sha256=finals_sha256,
                       previous=previous, correction_ids=sorted(correct))
        now = dt.datetime.now(dt.timezone.utc).isoformat()
        data = census(verified(finals, finals_sha256), now)
        hashes = {g:sha(encode(row)) for g,row in data.items()}
        if current.exists():
            manifest = (current/'receipt.json').read_bytes()
            old = json.loads(manifest)
            need(old['request'] == request, 'Event collision. Supply a new revision')
            for name in FILES:
                verified(current/name, old['outputs'][name])
            return sha(manifest)
        chain = [(p, p.read_bytes()) for p in dest.glob('*/receipt.json') if not p.parent.name.startswith('.')]
        roots = {sha(b):json.loads(b) for p,b in chain}
        parents = [h['request']['previous'] for h in roots.values()]
        need(not chain or (len(roots) == len(chain) == len(set(parents)) and None in parents
                           and set(parents) - {None} <= roots.keys()), 'Broken receipt chain')
        heads = set(roots) - set(parents)
        need(heads == ({previous} if previous else set()), 'Stale or missing previous receipt')
        prior = roots[previous] if previous else None
        before = prior['game_hashes'] if prior else {}
        need(not prior or prior['request']['election_sha256'] == election_sha256,
             'Different election requires a separate output history')
        need(before.keys() <= hashes.keys(), 'Removed final')
        changed = sorted(g for g in before if before[g] != hashes[g])
        need(changed == sorted(correct) and before != hashes, 'Missing correction authorization or no changes')
        with tempfile.TemporaryDirectory(dir=dest, prefix='.stage-') as staging:
            target = Path(staging)/'edition'
            target.mkdir(mode=0o700)
            report = materialize(archive, election_sha256, data, target)
            report.update(request=request, game_hashes=hashes, received_utc=now,
                          graded_utc=dt.datetime.now(dt.timezone.utc).isoformat(),
                          outputs={name:sha((target/name).read_bytes()) for name in FILES})
            receipt = encode(report)+b'\n'
            (target/'receipt.json').write_bytes(receipt)
            target.rename(current)
            return sha(receipt)
    finally:
        os.close(fd)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('archive', 'finals', 'dest'):
        parser.add_argument(key, type=Path)
    for key in ('election-sha256', 'finals-sha256', 'event-id'):
        parser.add_argument('--'+key, required=True)
    parser.add_argument('--previous')
    parser.add_argument('--correct', action='append', default=[])
    print(refresh(**vars(parser.parse_args())))
