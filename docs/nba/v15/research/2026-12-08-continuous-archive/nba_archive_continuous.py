"""Validate registered T−120 NBA archived score ensembles on selected Kalshi contracts."""
import gzip
import hashlib
import io
import json
import zipfile
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

from nba_b101_replay import ARCHIVE, EARLY, VECTORS, clock, member
from nba_closest_validation import MARKETS, output, prior_donor, selected
from nba_registry194 import binary_card, digest
from nba_receiver_checkpoint import restore
from v15_models import predicate
from v15_science import write

REGISTRATION = 'NBA_V15_CONTINUOUS_120_PRIOR_RECEIVER_V1'
FAMILIES = ('catboost', 'lightgbm', 'pytorch_mlp', 'sklearn_extra_trees',
            'sklearn_hist_gb', 'sklearn_linear', 'tensorflow_mlp', 'xgboost')
VARIANTS = ('raw', 'calibrated')
LANES = ('chronological_archive', 'recorded_by_t120')
INPUTS = ('fixture_census.jsonl.gz', 'target_manifest.jsonl.gz', 'settlement_ledger.jsonl.gz',
          'odds_snapshot_fixtures.csv', 'v15_policy_game_rows.csv.gz')
FILES = ('summary.json', 'scorecards.csv', 'decisions.csv.gz', 'prior-fits.json', 'families.csv')
DIRECT = 'eight_family_median_vote'
DESIGNS = ('preseason_eight_family_offset', 'preseason_team_residual_offset', 'preseason_eight_family_and_residual_offset')


def read_archive(path):
    records = {}
    with zipfile.ZipFile(path) as archive:
        models = json.loads(archive.read('index.json'))['models']
        by_rows, by_clocks = {}, {}
        for m in models:
            family, variant, target = m['family'], m['calibration_policy'], m['target']
            if family not in FAMILIES or variant not in VARIANTS or m['horizon_minutes'] != 120:
                continue
            if m['variant'] != f'{family}:BASKETBALL_ONLY:{variant}' or m['negative_control']:
                continue
            eligibility = m['eligibility']
            if (eligibility['chronology_status'] != 'CHRONOLOGICAL_FROZEN_PREVALIDATION_ARCHIVE_REPLAY'
                    or not eligibility['qualified_for_available_cohort_replay']
                    or not eligibility['selection_inputs_test_free'] or eligibility['forbidden_lineage']):
                raise ValueError('Registered canonical archive member failed chronology criteria')
            row_hash, clock_hash = m['rows_sha256'], m['clocks_sha256']
            if row_hash not in by_rows:
                raw = json.loads(gzip.decompress(member(archive, 'rows', row_hash, 'json.gz')))
                rows = {(season, game): (i, clock(tip), clock(source)) for i, (game, season, tip, source) in enumerate(raw)}
                if len(rows) != len(raw):
                    raise ValueError('Duplicate archive row')
                by_rows[row_hash] = rows
            if clock_hash not in by_clocks:
                runs = json.loads(gzip.decompress(member(archive, 'clocks', clock_hash, 'json.gz')))
                ends = np.array([r[0] for r in runs])
                if not len(ends) or ends[-1] != m['rows'] or ends[0] <= 0 or np.any(np.diff(ends) <= 0):
                    raise ValueError('Broken archive issue mask')
                by_clocks[clock_hash] = (ends, np.array([max(clock(r[1]), clock(r[2])) for r in runs]),
                    np.array([r[3] == EARLY for r in runs]),
                    np.array([r[3] == ARCHIVE and r[4] in ('VALIDATION', 'EXPOSED_TEST_AFTER_SELECTION_LOCK') for r in runs]))
            values = np.frombuffer(member(archive, 'points', m['points_sha256'], 'f64'), dtype='<f8')
            flags = np.frombuffer(member(archive, 'flags', m['flags_sha256'], 'u8'), dtype='u1')
            if len(values) != m['rows'] or len(flags) != m['rows'] or len(by_rows[row_hash]) != m['rows']:
                raise ValueError('Archive vector dimensions changed')
            key = target, family, variant
            if key in records:
                raise ValueError('Ambiguous canonical archive member')
            records[key] = (m, by_rows[row_hash], by_clocks[clock_hash], values, flags)
    if len(records) != 3 * len(FAMILIES) * len(VARIANTS):
        raise ValueError('Incomplete registered family roster')
    return records


def features(records, market, variant, data):
    operators = [predicate(row, row) for row in data]
    sign = np.array([1 if op in ('gt', 'ge') else -1 for op, level in operators])
    boundary = .5 if market == 'winner' else np.array([float(level) for op, level in operators])
    tip = np.array([clock(r['scheduled_start_utc']) for r in data])
    gate = tip - 7200
    target = 'margin' if market == 'spread' else market
    matrices = {lane: np.full((len(data), len(FAMILIES)), np.nan) for lane in LANES}
    for j, family in enumerate(FAMILIES):
        model, rows, clocks, val, flags = records[target, family, variant]
        pos = [rows.get((r['season'], r['game_id']), (-1, np.inf, np.inf)) for r in data]
        ids = np.array([i for i, _, _ in pos])
        bound = (ids >= 0) & (np.array([t for _, t, _ in pos]) == tip) & (np.array([s for _, _, s in pos]) <= gate)
        ids = np.maximum(ids, 0)
        ends, actual, original, replay = clocks
        segment = np.searchsorted(ends, ids, side='right')
        bound &= np.isfinite(val[ids]) & ((flags[ids] & 4) != 0)
        if market == 'winner':
            bound &= (val[ids] >= 0) & (val[ids] <= 1)
        recorded = original[segment] & (actual[segment] <= gate)
        delta = (val[ids] - boundary) * sign
        for lane, eligible in zip(LANES, (recorded | replay[segment], recorded)):
            good = bound & eligible
            matrices[lane][good, j] = delta[good]
    return matrices


def run(folder, assets, progress=None, check=None, *, root=None, code_sha=None):
    folder, assets = Path(folder), Path(assets)
    pub = folder / 'archive-continuous'
    pub.mkdir(exist_ok=True, parents=True)
    paths = ['archive-continuous/' + name for name in FILES]
    source = assets / 'b101-vectors.zip'
    if digest(source) != VECTORS:
        raise ValueError('Continuous forecast archive digest mismatch')
    cache = None
    if root and code_sha:
        seals = {name: digest(folder / name) for name in INPUTS}
        seals['earlier_targets'] = digest(assets / 'validation/targets.jsonl.gz')
        key = hashlib.sha256(json.dumps([REGISTRATION, code_sha, VECTORS, seals], sort_keys=True).encode()).hexdigest()
        cache = Path(root) / 'transfer_tasks' / ('continuous-' + key + '.zip')
        if restore(cache, key, paths, folder):
            if progress:
                progress.activity('Restore verified continuous-score study', len(paths), 'files')
                progress.update(done=len(paths), reused=len(paths))
            return json.loads((pub / 'summary.json').read_bytes())
    if progress:
        progress.activity('Validate continuous NBA forecasts and preseason ensembles', 14, 'substeps')
    if check:
        check()
    fixtures, _, contracts, missing = selected(folder)
    rows = {m: sorted((r for r in contracts if r['market_type'] == m), key=lambda r: r['game_id']) for m in MARKETS}
    archives = read_archive(source)
    if progress:
        progress.update(done=1, detail='Bound canonical family vectors and closest eligible contracts')
    inventory = [dict(model_id=m['model_id'], target=t, family=f, variant=v, point_digest=m['points_sha256'],
                      original_rows_digest=m['rows_sha256'], clocks_digest=m['clocks_sha256'])
                 for (t, f, v), (m, *_) in sorted(archives.items())]
    cards, decisions, fits, lanes = [], [], {}, []
    def observe(market, data, start, names, votes, supports, residual, frozen, fit):
        held = np.arange(len(data)) >= start
        valid = np.array([bool(r['valid']) for r in data])
        y = np.array([r['settled_side'] == 'yes' for r in data])
        control = votes[:, 0].copy()
        mid = np.array([r['mid'] for r in data])
        offset = np.log(mid / (1 - mid))
        last = max(r['event'] for r in data[:start])
        if last >= min(r['freeze'] for r in data[start:]):
            raise ValueError('Preseason fit crosses the start of the held season')
        for variant in VARIANTS:
            matrices = features(archives, market, variant, data)
            for lane, x in matrices.items():
                if check:
                    check()
                full = np.isfinite(x).all(axis=1) & valid
                recorded = lane == 'recorded_by_t120'
                median = np.zeros(len(data))
                median[full] = np.median(x[full], axis=1)
                direct_pick = np.where(full & (median != 0), median > 0, control)
                results = {DIRECT: (direct_pick, full, None, int((full & ~held).sum()))}
                for design in DESIGNS:
                    needs_archive = design != DESIGNS[1]
                    use = full if needs_archive else valid
                    prior = use & ~held
                    matrix = (x if design == DESIGNS[0] else residual[:, None] if design == DESIGNS[1]
                              else np.column_stack([x, residual]))
                    score = mid.copy()
                    available = use.copy()
                    fit_key = '/'.join((market, variant, lane, design))
                    fits[fit_key] = dict(prior_n=int(prior.sum()), latest_prior_settlement_utc=datetime.fromtimestamp(last, timezone.utc).isoformat(),
                        features=list(FAMILIES) if needs_archive else [], training_season='2025-26', coefficient_row_order='intercept then features')
                    if design != DESIGNS[0]:
                        fits[fit_key]['features'].append('84_day_team_residual')
                    if prior.sum() >= 32:
                        mean, scale, beta = fit(matrix[prior], offset[prior], y[prior])
                        logit = offset[use] + beta[0] + ((matrix[use] - mean) / scale) @ beta[1:]
                        score[use] = 1 / (1 + np.exp(-np.clip(logit, -35, 35)))
                        fits[fit_key].update(mean=mean.tolist(), scale=scale.tolist(), coefficients=beta.tolist())
                    else:
                        available[:] = False
                    pick = np.where(available & (np.abs(score - .5) >= 1e-12), score > .5, control)
                    results[design] = (pick, available, score, int(prior.sum()))
                for design, (pick, available, probability, training) in results.items():
                    name = '/'.join((variant, lane, design))
                    card = binary_card(market, name, y[held], control[held], pick[held], available[held],
                                       probability[held] if probability is not None else None)
                    cards.append(dict(card, variant=variant, lane=lane, design=design, training_input_rows=training,
                        current_complete_vectors=int((held & full).sum()), prior_complete_vectors=int((~held & full).sum()),
                        direct_correct=int((held & available & (pick == y)).sum()), fallback_correct=int((held & ~available & (control == y)).sum())))
                    for i in np.flatnonzero(held):
                        r = data[i]
                        decisions.append(dict(game_id=r['game_id'], market=market, method=name, target_fingerprint=r['target_fingerprint'],
                            ticker=r['ticker'], quote_utc=r['quote_utc'], cutoff_utc=r['cutoff_utc'], price_tier=r['price_tier'],
                            observed_quote_lag_seconds=r['quote_lag_seconds'], model_side='yes' if pick[i] else 'no',
                            matched_kalshi_side=r['control_side'], settlement_side=r['settled_side'], source_families=int(np.isfinite(x[i]).sum()),
                            direct=bool(available[i]), model_probability_yes=float(probability[i]) if probability is not None else '',
                            model_correct=int(pick[i] == y[i]), kalshi_correct=int(control[i] == y[i])))
                lanes.append((market, variant, lane))
                if progress:
                    progress.update(done=1+len(lanes), detail=f'{market} · {variant} · {lane}')
    prior_donor(assets, folder, rows, lambda *a, **kw: None, check, observer=observe)
    summary = dict(registration=REGISTRATION, source_register_through=200, current_season='2026-27', training_season='2025-26',
        completed_fixtures=len(fixtures), selected_contracts=len(contracts), missing_contracts=len(missing),
        archived_members=len(inventory), scorecards=len(cards), held_decisions=len(decisions), coefficient_fits=sum('coefficients' in f for f in fits.values()),
        base_refits=0, independent_original_issues=0, proven_predictive_champion=None, canonical_promotions=0,
        cohort_exposure='Previously inspected current-season aggregate results; retrospective validation only.',
        support_rule='All eight signed continuous inputs must pass the stated clock gate. Residual-only has independent support.',
        recorded_gate='A stored early-outlook issue and its input clock must both be at or before T−120.')
    output(pub / 'families.csv', inventory, ('target', 'family', 'variant', 'model_id'))
    output(pub / 'scorecards.csv', cards, ('market','method','correct','graded','kalshi_correct'))
    output(pub / 'decisions.csv.gz', decisions, ('game_id','market','method','ticker'))
    for name, value in [('summary.json', summary), ('prior-fits.json', fits)]:
        write(pub / name, (json.dumps(value, indent=2, sort_keys=True) + '\n').encode())
    if cache:
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED) as archive:
            pins = {}
            for name in paths:
                body = (folder / name).read_bytes()
                pins[name] = hashlib.sha256(body).hexdigest()
                archive.writestr(name, body)
            archive.writestr('checksums.json', json.dumps(dict(input_key=key, files=pins), sort_keys=True))
        write(cache, buf.getvalue())
    if progress:
        progress.update(done=14, detail=f'{len(cards)} scorecards, {len(decisions)} matched decisions')
    return summary
