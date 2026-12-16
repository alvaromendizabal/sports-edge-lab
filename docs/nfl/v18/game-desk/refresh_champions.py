"""One accepted NFL event in, one immutable historical report out. No selections or issues."""
import argparse
import hashlib
import itertools
import json
import os
import re
import tempfile
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

from rebuild_records import audit, read_finals, require, rows

VENUES = ('kalshi', 'draftkings', 'fanduel', 'polymarket_us')
MARKETS = ('winner', 'spread', 'total')
CLOCKS = 'T5D T2D T1D T2H T1H T45M T30M T15M T10M T5M'.split()
PANELS = {'|'.join((v, 'native' if v == 'kalshi' else 'main', m, t, 'causal'))
          for v, m, t in itertools.product(VENUES, MARKETS, CLOCKS)}
BASE_DIGEST = '850279b1f33293d31ee30affad4c27e613229ce2061cb6066a6c6c02515c46d7'


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as src:
        for chunk in iter(lambda: src.read(1048576), b''):
            h.update(chunk)
    return h.hexdigest()


def registry_index(source):
    panels = defaultdict(dict)
    for r in source:
        v = r['replay_venue']
        selection = 'fanduel' if v == 'polymarket_us' else v
        require(r['selection_season'] == '2025' and r['selection_venue'] == selection
                and r['official'] == '285', 'Invalid validation cohort or selection venue')
        p = '|'.join((v, 'native' if v == 'kalshi' else 'main', r['market'], r['cutoff'], 'causal'))
        rank = int(r['configuration_rank'])
        require(1 <= rank <= 100 and rank not in panels[p] and r['model'].strip(), 'Invalid slot')
        panels[p][rank] = dict(panel=p, rank=rank, model=r['model'],
                                fixed=int(r['frozen_individual_slot'] or 0), selection=selection)
    require(set(panels) == PANELS, 'Expected all 120 panels')
    for configs in panels.values():
        require(set(configs) == set(range(1, len(configs)+1)), 'Missing configuration rank')
        require(len({r['model'] for r in configs.values()}) == len(configs), 'Duplicate model')
        slots = sorted(r['fixed'] for r in configs.values() if r['fixed'])
        require(len(slots) <= 5 and slots == list(range(1, len(slots)+1)), 'Invalid frozen five')
    return panels


def grade_panel(finals, configs, source):
    calls = list(source)
    # Audit even wholly unsupported candidates. Keep all missing reasons and unset grades.
    report, _ = audit(finals, configs.values(), calls)
    controls, excluded, market = {}, defaultdict(Counter), Counter()
    for row in calls:
        key = int(row['rank'])
        if row['graded'] == 'True':
            q = (row['control'], row['control_correct'], row['deadline'])
            require(q[2].strip() and controls.setdefault(row['game'], q) == q,
                    'Changed or missing control, line or clock on same fixture')
        for mode in ('strict', 'all'):
            if row['graded'] != 'True':
                excluded[mode, key][row['reason']] += 1
            elif mode == 'strict' and row['late'] == 'True':
                excluded[mode, key]['late'] += 1
            else:
                market[mode, key] += int(row['control_correct'] == 'True')
    # Missing reserves cannot erase the common panel for models with actual replay grades.
    result = {'selection_venue': configs[1]['selection'],
              'frozen_five': [r['model'] for r in sorted(configs.values(), key=lambda r: r['fixed'])
                              if r['fixed']]}
    for mode in ('strict', 'all'):
        scores = [dict(r) for r in report if r['mode'] == mode]
        eligible = {r['original_slot'] for r in scores if r['graded']}
        if 0 < len(eligible) < len(configs):
            shared, _ = audit(finals, [configs[i] for i in eligible],
                              (r for r in calls if int(r['rank']) in eligible))
            common = {r['original_slot']: r for r in shared if r['mode'] == mode}
        else:
            common = {}
        for r in scores:
            i = r['original_slot']
            if i in common:
                r.update(common[i])
            for k in ('panel', 'mode', 'replay_rank'):
                del r[k]
            r['fixed_slot'] = configs[i]['fixed'] or None
            r['graded_market_correct'] = market[mode, i]
            r['exclusions'] = dict(excluded[mode, i])
            require(sum(r['exclusions'].values()) == r['excluded'], 'Bad exclusion census')
        scores.sort(key=lambda r: (not r['graded'], -r['correct'],
                                   -Fraction(r['correct'], r['graded'] or 1), r['original_slot']))
        for n, r in enumerate(scores, 1):
            r['descriptive_rank'] = n if r['graded'] else None
        result[mode] = {'descriptive_five': [r['model'] for r in scores[:5] if r['graded']],
                        'compared_models': len(eligible), 'records': scores}
    return result


def summarize(finals, panels, ledger):
    out = {}
    for p, group in itertools.groupby(ledger, lambda r: r['panel']):
        require(p in panels and p not in out, 'Unknown or split ledger panel')
        out[p] = grade_panel(finals, panels[p], group)
    require(set(out) == PANELS, 'Incomplete ledger panels')
    return out


def refresh(registry, finals, ledger, target, registry_sha256, event_id, previous=None):
    require(event_id.strip(), 'Missing accepted event ID and revision')
    paths = dict(registry=registry, finals=finals, ledger=ledger)
    hashes = {name: digest(path) for name, path in paths.items()}
    require(hashes['registry'] == registry_sha256, 'Frozen registry hash mismatch')
    if target.exists():
        old = json.loads(target.read_text())
        require(old['event_id'] == event_id and old['inputs'] == hashes,
                'Output exists for different inputs. Use a new event revision')
        return digest(target)
    ids = read_finals(finals)
    require(all(re.fullmatch(r'2026_\d{2}_[A-Z]{2,3}_[A-Z]{2,3}', g) for g in ids), 'Bad game ID')
    baseline = sorted(g for g in ids if int(g.split('_')[1]) <= 14)
    require(hashlib.sha256('\n'.join(baseline).encode()).hexdigest() == BASE_DIGEST,
            'Original 207 finals plus PIT–JAX must match by ID')
    if previous:
        prior = json.loads(previous.read_text())
        require(set(prior['final_ids']) <= ids and prior['event_id'] != event_id,
                'Dropped previous final or recycled event')
    panels = registry_index(rows(registry))
    output = dict(event_id=event_id, inputs=hashes, final_ids=sorted(ids),
                  scope='2026 historical replay only', previous_sha256=digest(previous) if previous else None,
                  panels=summarize(ids, panels, rows(ledger)))
    require(all(digest(p) == hashes[n] for n, p in paths.items()), 'Inputs changed during audit')
    with tempfile.TemporaryDirectory(dir=target.parent) as directory:
        tmp = Path(directory) / 'report.json'
        tmp.write_text(json.dumps(output, sort_keys=True, separators=(',', ':'))+'\n')
        os.link(tmp, target)  # Atomic creation. Never overwrite an accepted report.
    return digest(target)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    for key in ('registry', 'finals', 'ledger', 'target'):
        ap.add_argument(key, type=Path)
    ap.add_argument('--registry-sha256', required=True)
    ap.add_argument('--event-id', required=True)
    ap.add_argument('--previous', type=Path)
    print(refresh(**vars(ap.parse_args())))
