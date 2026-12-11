"""Verify a released NFL public projection against its adjudicated cutoff ledger."""
import csv
import hashlib
import json
from datetime import datetime


ISSUE_FIELDS = {
    'contract_design', 'model', 'game_id', 'pick', 'purchased_side', 'control_pick',
    'state', 'direct', 'issue_utc', 'deadline_utc', 'quote_utc', 'source_observation_utc',
    'policy_selection_utc', 'feature_available_utc', 'feature_cutoff_utc',
    'training_settlement_utc', 'weekly_freeze_utc', 'missing_reason',
}
INDIVIDUAL_PICK = {'pick', 'direct', 'input_utc'}
SAVED_ISSUE = INDIVIDUAL_PICK | {'deadline_utc', 'state', 'observed_utc', 'calculated_utc',
                                 'quote_utc', 'issue_utc', 'matches_deadline_contract'}
SELECTED_GAME = {'status', 'picks', 'deadline_utc', 'observed_utc', 'calculated_utc',
                 'issues', 'deadline_issues', 'quote_utc'}
WAITED_GAME = {'status', 'picks', 'model_asof_utc', 'deadline_utc', 'observed_utc', 'calculated_utc'}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def fields(row, permitted, scope):
    require(isinstance(row, dict) and set(row) <= permitted, f'Unapproved public fields in {scope}')


def validate_selected_fields(data):
    for markets in data['current_issues'].values():
        for row in markets.values():
            fields(row, ISSUE_FIELDS, 'current issue')
    for games in data['cleared_issue_index'].values():
        for aliases in games.values():
            for row in aliases.values():
                fields(row, ISSUE_FIELDS, 'saved issue')
    for group in data['weekly_rankings']:
        for pick in group['picks']:
            fields(pick, ISSUE_FIELDS, 'weekly ranked pick')
    for panel in data['selected_roles']['panels'].values():
        for game in panel['games'].values():
            fields(game, SELECTED_GAME, 'selected matchup')
            for pick in game['picks'].values():
                fields(pick, INDIVIDUAL_PICK, 'selected role')
            for label in ('issues', 'deadline_issues'):
                for issue in game.get(label, {}).values():
                    fields(issue, SAVED_ISSUE, 'selected issue')
    for games in data['selected_waited'].values():
        for game in games.values():
            fields(game, WAITED_GAME, 'later decision')
            for pick in game['picks'].values():
                fields(pick, INDIVIDUAL_PICK, 'later pick')


def clock(value):
    return datetime.fromisoformat(value.replace('Z', '+00:00')) if value else None


def validate_coverage(data, oracle, clock_bases):
    panels = data['panels']
    sealed = data['repricing']
    finals = {f['game_id'] for f in data['fixtures'] if f['status'] == 'final'}
    require(len(finals) == sealed['official_finals'], 'Official final census differs from repricing')
    require(set(panels) == set(sealed['panels']) == set(oracle), 'Public and adjudicated panel sets differ')
    used_clock_bases = set()
    total_graded = 0
    for key, panel in panels.items():
        source = sealed['panels'][key]
        targets = panel['targets']
        require(set(targets) == set(source['evidence']), f'Fixture census differs in {key}')
        for gid, target in targets.items():
            evidence = source['evidence'][gid]
            flags = [target.get(f) for f in ('graded', 'eligible', 'exact_time', 'certified_target')]
            require(flags == evidence[:4], f'Sealed disposition differs in {key} {gid}')
            if target.get('graded'):
                clocks = [target.get(f) for f in ('deadline_utc', 'quote_utc', 'source_observation_utc')]
                deadline, quote, observed = map(clock, clocks)
                sealed_deadline, historical_quote, sealed_observed = map(clock, evidence[4:7])
                require((deadline,observed)==(sealed_deadline,sealed_observed), f'Sealed observation or deadline differs in {key} {gid}')
                if quote != historical_quote:
                    basis = clock_bases.get((key,gid))
                    require(basis is not None and (quote,historical_quote,observed) == tuple(map(clock,(
                        basis['canonical_quote_utc'],basis['historical_quote_utc'],basis['observed_utc']))),
                        f'Unadjudicated quote-time basis in {key} {gid}')
                    used_clock_bases.add((key,gid))
        graded = sum(bool(targets[g]['graded']) for g in finals)
        paired = sum(bool(targets[g]['eligible']) for g in finals)
        coverage = panel['coverage']
        require([coverage['finals'], coverage['quoted'], coverage['graded']] == [len(finals), paired, graded],
                f'Panel totals disagree with fixture rows in {key}')
        expected = oracle[key]
        require([len(finals), paired, graded] == [int(expected[k]) for k in ('official_finals', 'paired_at_deadline', 'binary_graded')],
                f'Independent cutoff ledger differs in {key}')
        for population, records in source['records'].items():
            exposed = panel['populations'][population]['records']
            require(len(exposed) == len(records), f'Rank count differs in {key}/{population}')
            for row, reference in zip(exposed, records):
                require(row['model'] == reference['alias'] and row['rank'] == reference['rank'],
                        f'Role identity differs in {key}/{population}')
                for metric in ('correct', 'graded', 'control_correct', 'direct', 'fallback'):
                    require(row['record'][metric] == reference[metric], f'Matched {metric} differs in {key}/{population}')
        leaders = panel['populations']['observed']['records']
        if leaders:
            first = leaders[0]
            require(first['model'] == expected['reviewed_leader'], f'Adjudicated leader differs in {key}')
            for target, field in [('correct','leader_correct'),('control_correct','matched_kalshi_correct'),
                                  ('direct','direct'),('fallback','fallback')]:
                require(first['record'][target] == int(expected[field]), f'Adjudicated leader record differs in {key}')
        total_graded += graded
    require(used_clock_bases == set(clock_bases),'Stale quote-time basis attestation')
    return total_graded


def verify_oracle(root, proof):
    path = root/'verified-cutoff-totals.csv'
    require(hashlib.sha256(path.read_bytes()).hexdigest() == proof['verified_cutoff_totals_sha256'],
            'Cutoff approval ledger digest differs')
    with path.open(newline='') as stream:
        rows = list(csv.DictReader(stream))
    oracle = {}
    for row in rows:
        design, market = row['market_design'].rsplit('_', 1)
        key = ('two_yes|' if design == 'two_yes' else '') + market + '|' + row['cutoff']
        require(key not in oracle, 'Duplicate adjudicated cutoff row')
        oracle[key] = row
    basis_path=root/'verified-quote-clock-bases.json'
    require(hashlib.sha256(basis_path.read_bytes()).hexdigest()==proof['quote_clock_basis_sha256'],'Quote basis digest differs')
    admission=json.loads(basis_path.read_bytes())
    require(admission['source_identity_verified'] and admission['same_contract_and_both_prices_verified'],'Unverified quote time basis')
    by_game={(r['panel'],r['game']):r for r in admission['cases']}
    require(len(by_game)==len(admission['cases']),'Repeated clock-basis case')
    return oracle,by_game


def order_digest(data):
    import json
    issued = [(g['week_key'], g['market'], g['cutoff'], g['design'], g['model'],
               [(p['game_id'], p['pick'], p['issue_utc']) for p in g['picks']])
              for g in data['weekly_rankings']]
    encoded = json.dumps(issued, separators=(',', ':'), ensure_ascii=False).encode()
    return hashlib.sha256(encoded).hexdigest()


def regression_checks(data, oracle, clock_bases):
    cases = []
    def reject(label, change, restore, check):
        change()
        try:
            try:
                check()
            except ValueError:
                cases.append(label)
            else:
                raise AssertionError(f'Failed to reject {label}')
        finally:
            restore()
    current = next(iter(next(iter(data['current_issues'].values())).values()))
    reject('unapproved preview price', lambda: current.update(gross_payout=1.9),
           lambda: current.pop('gross_payout'), lambda: validate_selected_fields(data))
    alias = next(iter(next(iter(next(iter(data['cleared_issue_index'].values())).values())).values()))
    reject('per-role probability in cleared issues', lambda: alias.update(probability=0.52),
           lambda: alias.pop('probability'), lambda: validate_selected_fields(data))
    panel = data['panels']['total|T1H']
    old = panel['coverage']['graded']
    reject('stale matched denominator', lambda: panel['coverage'].update(graded=old-1),
           lambda: panel['coverage'].update(graded=old), lambda: validate_coverage(data,oracle,clock_bases))
    p = next(target for target in panel['targets'].values() if target.get('graded'))
    reject('fixture dropped from current ledger', lambda: p.update(graded=False),
           lambda: p.update(graded=True), lambda: validate_coverage(data,oracle,clock_bases))
    return cases
