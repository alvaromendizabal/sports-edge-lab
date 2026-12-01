"""Pure exact-identity update of a public NCAA observed-game board.

Only already captured, sanitized observations are accepted. No source retrieval,
model fitting, forecast generation, quote generation, or publication occurs.
"""
from collections import Counter
from copy import deepcopy
from datetime import datetime, timezone
import hashlib
import json
import re
from zoneinfo import ZoneInfo


LEAGUES = {'ncaam': '41', 'ncaaw': '54'}
PACIFIC = ZoneInfo('America/Los_Angeles')
SCIENCE_FIELDS = ('winner', 'predictions', 'preferred_spread', 'preferred_total',
                  'kalshi_positions', 'expected_home_minus_away_margin',
                  'expected_away_minus_home_margin', 'expected_total', 'margin_named_favorite')
SOURCE_FIELDS = ('league', 'event_id', 'event_time', 'event_time_pacific', 'home_team',
                 'away_team', 'source_status', 'completed', 'actual_outcomes',
                 'source_observed_at', 'source_sha256', 'source_row_qualification')
MISSING = [
    'Validation-selected winner probability/model',
    'Observed Kalshi winner proposition and executable price are not supplied by this spread/total registry',
    'Validation-selected expected margin', 'Validation-selected expected combined total',
    'Exact observed Kalshi spread proposition and authenticated frozen probability',
    'Exact observed Kalshi total proposition and authenticated frozen probability',
    'Qualified current injury/availability inputs and an evaluated frozen model',
]
TBD_MISSING = 'Opponent not yet named by source (TBD); no model input eligibility'


def clock(value):
    if not isinstance(value, str):
        raise ValueError('A recorded source clock is required')
    parsed = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if parsed.tzinfo is None:
        raise ValueError('A timezone-qualified source clock is required')
    return parsed.astimezone(timezone.utc)


def digest(value):
    data = json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False).encode()
    return hashlib.sha256(data).hexdigest()


def science(card):
    return {key: deepcopy(card.get(key)) for key in SCIENCE_FIELDS}


def source(card):
    return {key: deepcopy(card.get(key)) for key in SOURCE_FIELDS}


def identity(row, *, native=False):
    league = row.get('league')
    event_id = str(row.get('event_id', ''))
    if league not in LEAGUES:
        raise ValueError('Only separate NCAA men/women populations are supported')
    if native:
        if not re.fullmatch('[1-9][0-9]*', event_id):
            raise ValueError('Source event ID must be an actual positive native identifier')
        if row.get('native_event_uid') != f's:40~l:{LEAGUES[league]}~e:{event_id}':
            raise ValueError('Source league/event UID does not match the declared identity')
        event_id = f'{league}:espn:event:{event_id}'
    elif not event_id.startswith(league + ':espn:event:'):
        raise ValueError('The saved public event must have an exact league/native binding')
    return league, event_id


def new_card(league, event_id, previous):
    return {'league': league, 'event_id': event_id, 'season_end_year': 2027,
        'winner': None, 'predictions': [], 'kalshi_positions': [],
        'preferred_spread': None, 'preferred_total': None,
        'expected_home_minus_away_margin': None, 'expected_away_minus_home_margin': None,
        'expected_total': None, 'margin_named_favorite': None,
        'actual_outcomes': {}, 'completed': False, 'manifest_member': False,
        'official_manifest_membership_verified': False, 'official_manifest_sha256': None,
        'forecast_horizon_minutes': 60, 'missing_inputs': list(MISSING),
        'score_policy': previous.get('score_policy'), 'half_credit_used': False,
        'all_contract_alternatives_preserved': True, 'unpriced_forecasts_allowed': True,
        'original_issue_reclassified': False,
        'availability_status': 'UNKNOWN_NOT_INFERRED_FROM_SOURCE_SCOREBOARD',
        'may_enter_fitting_feature_selection_or_promotion': False}


def apply_source(card, row, week, *, display_only):
    if row.get('season_end_year') != 2027 or card.get('season_end_year') != 2027:
        raise ValueError('Current-source refresh cannot replace another season')
    for key in ('home_team', 'away_team'):
        if not isinstance(row.get(key), str) or not row[key].strip():
            raise ValueError('Reported team labels must be retained explicitly')
    if not re.fullmatch('[0-9a-f]{64}', str(row.get('source_sha256', ''))):
        raise ValueError('Source body hash is required')
    if (row.get('monitoring_only') is not True or row.get('may_enter_fitting_feature_selection_or_promotion') is not False
            or row.get('is_model_forecast_or_executable_quote') is not False):
        raise ValueError('Only source-only monitoring rows are accepted')
    stamp, observed = clock(row['event_time_utc']), clock(row['observed_at_utc'])
    if display_only and not row.get('display_only_reason'):
        raise ValueError('Unqualified display rows need their recorded source rejection')
    completed = row.get('status') == 'completed' and row.get('completed_reported') is True
    if completed:
        points = [row.get('home_score'), row.get('away_score')]
        if display_only or any(type(v) is not int or v < 0 for v in points) or points[0] == points[1] or observed < stamp:
            raise ValueError('Only authenticated normal completed scores may update outcomes')
        outcomes = {'margin': points[0] - points[1], 'total': sum(points), 'win': int(points[0] > points[1])}
    else:
        outcomes = {}
    card.update(home_team=row['home_team'], away_team=row['away_team'],
        event_time=stamp.isoformat(), event_time_pacific=stamp.astimezone(PACIFIC).isoformat(),
        source_observed_at=row['observed_at_utc'], source_sha256=row['source_sha256'],
        source_status=row.get('status', 'source_status_unqualified'), completed=completed,
        actual_outcomes=outcomes, this_week_pacific=clock(week['start_utc']) <= stamp < clock(week['end_utc']),
        source_name='ESPN reported TBD matchup; display only' if display_only else 'ESPN source-native schedule snapshot',
        source_row_qualification='UNQUALIFIED_DISPLAY_ONLY_TBD_TEAM' if display_only else 'AUTHENTICATED_SOURCE_ROW_DISPLAY_ONLY',
        phase_qualification='SOURCE_REPORTED_NOT_COMPLETE_OFFICIAL_PHASE',
        game_phase=row.get('phase_slug_reported') or card.get('game_phase'),
        evaluation_role='EXPOSED_TEST_EVALUATION' if completed else 'CURRENT_PREGAME',
        may_enter_fitting_feature_selection_or_promotion=False)
    card['missing_inputs'] = [v for v in card.get('missing_inputs', []) if v != TBD_MISSING]
    if display_only:
        card['missing_inputs'].insert(0, TBD_MISSING)
        card['source_rejection_reason'] = row['display_only_reason']
    else:
        card.pop('source_rejection_reason', None)


def refresh_observed_source(previous_payload, fresh_document, summary, display_only_rows=()):
    """Return (new public payload, source-only proof); never mutate the inputs."""
    previous_pin = digest(previous_payload)
    fresh_rows = fresh_document.get('rows')
    if not isinstance(fresh_rows, list):
        raise ValueError('A normalized observed-game list is required')
    if any(summary.get(k) != 0 for k in ('new_target_fits', 'new_calibrations', 'paid_requests')):
        raise ValueError('This adapter accepts source-only observations, not new scientific work')
    if summary.get('model_cache_modified') is not False or summary.get('complete_official_denominator') is not False:
        raise ValueError('Source refresh may not claim scientific-cache changes or official census completion')
    if summary.get('unique_games') != len(fresh_rows):
        raise ValueError('Normalized source population count does not match the supplied rows')
    data = deepcopy(previous_payload)
    cards = {}
    for card in data['games']:
        key = identity(card)
        if key in cards:
            raise ValueError('Duplicate prior public game identity')
        cards[key] = card
    prior_science = {key: science(card) for key, card in cards.items()}
    saved_rankings = deepcopy(data.get('rankings'))
    prior_keys = set(cards)
    seen, decisions, history, counts = set(), [], [], Counter()
    for row, display_only in [(r, False) for r in fresh_rows] + [(r, True) for r in display_only_rows]:
        key = identity(row, native=True)
        if key in seen:
            raise ValueError('Duplicate or conflicting current observation identity')
        seen.add(key)
        prior = cards.get(key)
        if prior and prior.get('source_observed_at') and clock(row['observed_at_utc']) <= clock(prior['source_observed_at']):
            disposition = 'RETAINED_EQUAL_OR_NEWER_PUBLIC_SOURCE_OBSERVATION'
        else:
            card = deepcopy(prior) if prior else new_card(*key, data)
            apply_source(card, row, data['week'], display_only=display_only)
            if prior:
                history.append({'league': key[0], 'event_id': key[1], 'previous_observation': source(prior)})
                disposition = 'NEWER_EXACT_ESPN_EVENT_OBSERVATION_DISPLAYED_PRIOR_RETAINED_IN_HISTORY'
                if 'TBD' in (prior.get('home_team'), prior.get('away_team')) and not display_only:
                    counts['prior_tbd_now_named'] += 1
            else:
                disposition = ('ADDED_AUTHENTIC_TBD_EVENT_DISPLAY_ONLY_NOT_SCIENTIFIC_INPUT' if display_only
                               else 'ADDED_AUTHENTIC_SOURCE_EVENT_WITH_UNAVAILABLE_FORECASTS')
                counts['added_display_only' if display_only else 'added_normalized'] += 1
            card['source_projection_disposition'] = disposition
            cards[key] = card
        counts[disposition] += 1
        decisions.append({'league': key[0], 'event_id': key[1], 'decision': disposition,
                          'source_sha256': row['source_sha256'], 'source_observed_at': row['observed_at_utc'],
                          'display_only': display_only})
    retained_absent = []
    for key in sorted(prior_keys - seen):
        cards[key]['source_projection_disposition'] = 'RETAINED_PREVIOUS_OBSERVATION_ABSENT_FROM_CURRENT_CAPTURE'
        retained_absent.append(source(cards[key]))
    if any(science(cards[key]) != saved for key, saved in prior_science.items()) or data.get('rankings') != saved_rankings:
        raise ValueError('Saved forecasts, contracts or rankings changed during source-only refresh')
    data['games'] = sorted(cards.values(), key=lambda c: (str(c.get('event_time') or '9999'), c['league'], c['event_id']))
    data['known_games'] = len(cards)
    data['completed_games'] = sum(c.get('completed') is True for c in cards.values())
    data['current_week_games'] = sum(c.get('this_week_pacific') is True for c in cards.values())
    data['official_full_census_verified'] = False
    data['missing_inputs_histogram'] = dict(Counter(value for c in cards.values() for value in c.get('missing_inputs', [])))
    for coverage in data.get('coverage', []):
        group = [c for c in cards.values() if c['league'] == coverage['league'] and c.get('season_end_year') == coverage['season_end_year']]
        if not group:
            continue
        done = [c for c in group if c.get('completed') is True]
        coverage.update(all_known_scheduled_games=len(group), completed_games=len(done),
            winner_missing_games=[c['event_id'] for c in done if not c.get('winner') or c['winner'].get('correct') is None],
            source_refresh_did_not_rescore_predictions=True)
        settled = coverage.get('winner_settled', 0)
        coverage['winner_coverage'] = settled / len(done) if done else None
    projected = data.setdefault('source_projection', {})
    projected.update(known_source_union_games=len(cards), diagnostic_observed_games=len(fresh_rows),
        retained_public_games=len(prior_keys), capture_completed_at=summary.get('latest_source_capture'),
        all_previous_public_games_retained=True, individual_source_clocks_preserved=True,
        unqualified_source_display_games=len(display_only_rows),
        source_union_population_sha256=digest(sorted([list(k) for k in cards])),
        current_availability_inferred=False, source_only_diagnostic_is_new_scientific_evidence=False,
        official_census_constructed_from_source_union=False, decision_counts=dict(counts))
    if digest(previous_payload) != previous_pin:
        raise ValueError('Input payload was mutated')
    proof = {'schema': 'sel.ncaa.public_source_union.v1', 'previous_public_payload_sha256': previous_pin,
        'previous_public_board_games': len(prior_keys), 'strict_normalized_source_games': len(fresh_rows),
        'display_only_current_observations': len(display_only_rows), 'known_source_union_games': len(cards),
        'completed_games': data['completed_games'], 'current_week_games': data['current_week_games'],
        'counts': dict(counts), 'decisions': decisions, 'retained_absent_games': retained_absent,
        'previous_observations': history, 'forecast_contract_ranking_values_unchanged': True,
        'new_forecasts': 0, 'new_model_fits': 0, 'source_retrieval_performed': False,
        'official_census_constructed': False, 'publication_performed': False}
    return data, proof
