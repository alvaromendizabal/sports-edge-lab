"""Join pinned, reviewed settlement terms to an existing NCAA public projection.

This offline publication step reads existing artifacts. It never fetches data,
imports an owner executable, fits a model, chooses a side, or publishes a site.
Expected input hashes must come from the independently verified owner return.
Only explicit public fields survive the join; private artifact paths do not.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from copy import deepcopy
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
import hashlib
import json
import math
from pathlib import Path, PurePosixPath
import re


SCHEMA = 'sel.ncaa.contract_terms_publication.v1'
PAYLOAD_SCHEMA = 'sel.ncaa.r58.all_game_cards.v1'
LEDGER_SCHEMA = 'sel.ncaa.r51.native_terms_review_ledger.v1'
TERMS_SCHEMA = 'sel.ncaa.r51.reviewed_native_binary_terms.v1'
SHA = re.compile(r'[0-9a-f]{64}')
TERMS_URLS = {
    'margin': 'https://assets.kalshi.com/contract_terms/BASKETBALLSPREADS.pdf',
    'total': 'https://assets.kalshi.com/contract_terms/BASKETBALLTOTALS.pdf',
}
IDENTITY = ('contract_id', 'league', 'event_id', 'target', 'event_time',
            'metadata_observed_at', 'proposition', 'yes_label', 'no_label',
            'strike', 'operator', 'coordinate')
TERM_FIELDS = ('period', 'includes_overtime', 'postponement_rule', 'void_rule',
               'settlement_scope_id')
TERM_MATCH = ('league', 'event_id', 'target', 'proposition', 'yes_label',
              'no_label', 'strike', 'operator', 'coordinate', *TERM_FIELDS,
              'metadata_sha256', 'contract_sha256')


class TermsJoinError(ValueError):
    """A fixed public reason code, without private paths or provider payloads."""


def _digest(body):
    return hashlib.sha256(body).hexdigest()


def _encoded(value):
    return (json.dumps(value, sort_keys=True, separators=(',', ':'),
                       allow_nan=False) + '\n').encode('utf-8')


def _require(condition, reason):
    if not condition:
        raise TermsJoinError(reason)


def _pairs(items):
    result = {}
    for key, value in items:
        _require(key not in result, 'DUPLICATE_JSON_KEY')
        result[key] = value
    return result


def _json(body):
    try:
        value = json.loads(body, object_pairs_hook=_pairs,
                           parse_constant=lambda _: (_ for _ in ()).throw(TermsJoinError('NONFINITE_JSON')))
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise TermsJoinError('INVALID_JSON') from exc
    _require(isinstance(value, dict), 'JSON_OBJECT_REQUIRED')
    return value


def _sha(value):
    _require(isinstance(value, str) and SHA.fullmatch(value), 'EXACT_SHA256_REQUIRED')
    return value


def _clock(value):
    _require(isinstance(value, str) and value.strip(), 'EXACT_CLOCK_REQUIRED')
    try:
        stamp = datetime.fromisoformat(value.replace('Z', '+00:00'))
    except ValueError as exc:
        raise TermsJoinError('INVALID_CLOCK') from exc
    _require(stamp.tzinfo is not None, 'TIMEZONE_REQUIRED')
    return stamp.astimezone(timezone.utc)


def _identity(value):
    _require(isinstance(value, dict), 'CONTRACT_OBJECT_REQUIRED')
    _require(all(isinstance(value.get(k), str) and value[k].strip() for k in IDENTITY),
             'FULL_CONTRACT_IDENTITY_REQUIRED')
    _require(value['league'] in ('ncaam', 'ncaaw'), 'NCAA_LEAGUE_REQUIRED')
    allowed = {'margin': ('home_minus_away', 'away_minus_home'), 'total': ('total',)}
    _require(value['coordinate'] in allowed.get(value['target'], ()), 'TARGET_ORIENTATION_MISMATCH')
    _require(value['operator'] in ('gt', 'ge', 'lt', 'le'), 'EXPLICIT_THRESHOLD_OPERATOR_REQUIRED')
    try:
        strike = Decimal(value['strike'])
    except InvalidOperation as exc:
        raise TermsJoinError('EXACT_STRIKE_REQUIRED') from exc
    _require(strike.is_finite(), 'EXACT_STRIKE_REQUIRED')
    # The renderer normalizes event timestamps. Equivalent offsets are the
    # same instant, while proposition, labels and strike spelling stay exact.
    return tuple(_clock(value[k]) if k in ('event_time', 'metadata_observed_at')
                 else value[k] for k in IDENTITY)


def _reference(ref):
    _require(isinstance(ref, dict), 'ARTIFACT_REFERENCE_REQUIRED')
    size = ref.get('bytes', ref.get('size_bytes'))
    _require(type(size) is int and size > 0, 'EXACT_ARTIFACT_SIZE_REQUIRED')
    if 'bytes' in ref and 'size_bytes' in ref:
        _require(ref['bytes'] == ref['size_bytes'], 'CONFLICTING_ARTIFACT_SIZES')
    return {'bytes': size, 'sha256': _sha(ref.get('sha256'))}


def _read_pinned(reader, ref, kind):
    pin = _reference(ref)
    try:
        body = reader(ref)
    except (OSError, KeyError) as exc:
        raise TermsJoinError(kind + '_ARTIFACT_UNAVAILABLE') from exc
    _require(type(body) is bytes, kind + '_ARTIFACT_BYTES_REQUIRED')
    _require(len(body) == pin['bytes'] and _digest(body) == pin['sha256'], kind + '_ARTIFACT_PIN_MISMATCH')
    return body, pin


def _public_text(value):
    _require(isinstance(value, str) and value.strip(), 'PUBLIC_TERMS_TEXT_REQUIRED')
    # These fields are reviewed public rules, never a vehicle for local paths,
    # signed object URLs, credentials or diagnostic exception messages.
    _require(not any(token in value.lower() for token in
                     ('s3://', '/home/', '/workspace/', '/tmp/', 'x-amz-', 'bearer ', 'secret_access_key')),
             'PRIVATE_MATERIAL_IN_PUBLIC_TERMS_FIELD')
    return value


def _verify_review(record, ledger, read_terms, read_pdf):
    contract = record['contract']
    _identity(contract)
    _require(contract.get('venue') == 'Kalshi', 'KALSHI_REVIEW_REQUIRED')
    _require(record.get('native_bytes_reverified') is True, 'NATIVE_BYTES_NOT_REVERIFIED')
    for key in ('metadata_sha256', 'contract_sha256', 'terms_evidence_sha256'):
        _sha(contract.get(key))
    _require(record.get('resolution_metadata_sha256') == contract['metadata_sha256'], 'REVIEW_METADATA_PIN_CONFLICT')
    _require(_clock(record.get('resolution_observed_at')) == _clock(contract['metadata_observed_at']),
             'REVIEW_OBSERVATION_CLOCK_CONFLICT')
    body, terms_pin = _read_pinned(read_terms, record.get('terms_reference'), 'REVIEWED_TERMS')
    _require(terms_pin['sha256'] == contract['terms_evidence_sha256'], 'CONTRACT_TERMS_PIN_CONFLICT')
    terms = _json(body)
    _require(terms.get('schema') == TERMS_SCHEMA, 'REVIEWED_TERMS_SCHEMA_REQUIRED')
    _require(terms.get('native_market_id') == contract['contract_id'], 'TERMS_NATIVE_MARKET_MISMATCH')
    _require(all(key in terms and key in contract and terms[key] == contract[key] for key in TERM_MATCH),
             'TERMS_CONTRACT_IDENTITY_OR_RULES_CONFLICT')
    _require(all(isinstance(terms.get(k), str) and terms[k] for k in ('home_id', 'away_id'))
             and terms['home_id'] != terms['away_id'], 'REVIEWED_TEAM_ORIENTATION_REQUIRED')
    _require(contract.get('period') == 'full_game' and contract.get('includes_overtime') is True,
             'UNSUPPORTED_SAVED_BOARD_PERIOD')
    _require(terms.get('review_basis') == 'exact_native_terms_and_game_identity', 'EXACT_REVIEW_BASIS_REQUIRED')
    parser = terms.get('reviewer_or_parser_version')
    _require(isinstance(parser, str) and re.fullmatch(r'[A-Za-z0-9_.:-]{1,160}', parser),
             'PUBLIC_PARSER_IDENTITY_REQUIRED')
    _require(terms.get('normal_resolution_only') is True and terms.get('fair_price_is_not_binary_no') is True
             and terms.get('historical_asof_or_rights_qualification_inferred') is False,
             'NORMAL_RESOLUTION_AND_HISTORICAL_LIMITS_REQUIRED')
    official = terms.get('official_terms_pdf_reference')
    _require(isinstance(official, dict) and official.get('url') == TERMS_URLS[contract['target']],
             'OBSERVED_OFFICIAL_TERMS_URL_REQUIRED')
    ledger_pins = ledger.get('terms_pdf_pins')
    _require(isinstance(ledger_pins, dict), 'OFFICIAL_TERMS_LEDGER_REQUIRED')
    ledger_pin = ledger_pins.get(contract['target'])
    _require(isinstance(ledger_pin, dict) and ledger_pin.get('url') == official['url']
             and _reference(ledger_pin) == _reference(official), 'LEDGER_OFFICIAL_TERMS_PIN_CONFLICT')
    pdf, pdf_pin = _read_pinned(read_pdf, official, 'OFFICIAL_TERMS_PDF')
    _require(pdf.startswith(b'%PDF-'), 'OFFICIAL_TERMS_PDF_REQUIRED')
    _clock(official.get('retrieved_at_utc'))
    return {
        'status': 'VERIFIED_EXACT_REVIEWED_JOIN',
        **{key: contract[key] if type(contract[key]) is bool else _public_text(contract[key]) for key in TERM_FIELDS},
        'source': {'provider': contract['venue'], 'metadata_observed_at': contract['metadata_observed_at'],
                   'metadata_sha256': contract['metadata_sha256'], 'contract_sha256': contract['contract_sha256']},
        'reviewed_terms': terms_pin,
        'official_terms': {'url': official['url'], **pdf_pin, 'retrieved_at_utc': official['retrieved_at_utc']},
        'review': {'schema': terms['schema'], 'parser_version': parser, 'record_sha256': _digest(_encoded(record))},
        'hints': {'period_basis': _public_text(terms.get('period_basis')),
                  'normal_resolution_only': True, 'fair_price_is_not_binary_no': True,
                  'historical_asof_or_rights_qualification_inferred': False},
    }


def _position(position, card):
    key = _identity(position)
    _require(position['league'] == card['league'] and position['event_id'] == card['event_id']
             and _clock(position['event_time']) == _clock(card.get('event_time')), 'CARD_CONTRACT_GAME_MISMATCH')
    if position.get('season_end_year') is not None:
        _require(position['season_end_year'] == card.get('season_end_year'), 'CARD_CONTRACT_SEASON_MISMATCH')
    if position.get('priced_at') is not None:
        _require(_clock(position['metadata_observed_at']) <= _clock(position['priced_at']),
                 'TERMS_OBSERVED_AFTER_PRICING')
    return key


def _binary_invariants(position):
    _require(position.get('selected_side') in ('YES', 'NO') and position.get('half_credit_used') is False,
             'TWO_SIDED_BINARY_SELECTION_REQUIRED')
    values = [position.get(k) for k in ('yes_probability', 'no_probability', 'selected_side_probability')]
    _require(all(type(p) in (int, float) and math.isfinite(p) and 0 <= p <= 1 for p in values),
             'EXISTING_BINARY_PROBABILITIES_REQUIRED')
    yes, no, chosen = values
    _require(math.isclose(yes + no, 1., rel_tol=0, abs_tol=1e-12)
             and chosen == (yes if position['selected_side'] == 'YES' else no), 'BINARY_PROBABILITY_ORIENTATION_CONFLICT')
    _require(position.get('probability_checks') == 'COMPLEMENT_ORIENTATION_MONOTONICITY_PASSED',
             'SAVED_PROBABILITY_AUDIT_REQUIRED')


def enrich_contract_terms(payload_bytes, *, payload_sha256, ledger_bytes, ledger_sha256, read_terms, read_pdf):
    """Return an augmented copy and a public proof; never change saved science.

    Missing, conflicting and unverified matches retain the original position
    with an explicit unavailable status. No nearest-clock or latest fallback
    exists. Distinct same-clock witnesses are ambiguous because B171 omitted
    their source hashes; this function does not guess which one priced a side.
    """
    _require(_digest(payload_bytes) == _sha(payload_sha256), 'PAYLOAD_PIN_MISMATCH')
    _require(_digest(ledger_bytes) == _sha(ledger_sha256), 'LEDGER_PIN_MISMATCH')
    original, ledger = _json(payload_bytes), _json(ledger_bytes)
    _require(original.get('schema') == PAYLOAD_SCHEMA and original.get('product') == 'Spread & Totals',
             'NATIVE_NCAA_PAYLOAD_REQUIRED')
    _require('contract_terms_publication' not in original, 'ORIGINAL_UNENRICHED_PAYLOAD_REQUIRED')
    records = ledger.get('reviewed_contracts')
    _require(ledger.get('schema') == LEDGER_SCHEMA and isinstance(records, list)
             and type(ledger.get('reviewed_canonical_contracts')) is int
             and ledger['reviewed_canonical_contracts'] == len(records)
             and ledger.get('historical_asof_rights_qualification_inferred') is False, 'EXACT_REVIEW_LEDGER_REQUIRED')
    by_id = defaultdict(list)
    for record in records:
        _require(isinstance(record, dict) and isinstance(record.get('contract'), dict)
                 and isinstance(record['contract'].get('contract_id'), str) and record['contract']['contract_id'],
                 'MALFORMED_REVIEW_LEDGER')
        by_id[record['contract']['contract_id']].append(record)
    output = deepcopy(original)
    games = output.get('games')
    _require(isinstance(games, list), 'ALL_GAME_LIST_REQUIRED')
    seen_games, outcomes, joined_cache = set(), [], {}
    for card in games:
        _require(isinstance(card, dict) and card.get('league') in ('ncaam', 'ncaaw')
                 and isinstance(card.get('event_id'), str) and card['event_id'], 'EXACT_NCAA_GAME_REQUIRED')
        game_key = card['league'], card['event_id']
        _require(game_key not in seen_games, 'DUPLICATE_GAME_IDENTITY')
        seen_games.add(game_key)
        positions = card.get('kalshi_positions')
        _require(isinstance(positions, list), 'SAVED_POSITION_LIST_REQUIRED')
        occurrences = positions + [card[k] for k in ('preferred_spread', 'preferred_total') if card.get(k) is not None]
        for position in occurrences:
            _require(isinstance(position, dict) and 'contract_terms' not in position, 'ORIGINAL_POSITION_OBJECT_REQUIRED')
            _binary_invariants(position)
            try:
                identity = _position(position, card)
                if identity not in joined_cache:
                    candidates = by_id.get(position['contract_id'], [])
                    _require(candidates, 'EXACT_REVIEW_OBSERVATION_MISSING')
                    identities = [_identity(r['contract']) for r in candidates]
                    bindings = {(r['contract']['league'], r['contract']['event_id'], r['contract']['target']) for r in candidates}
                    _require(len(bindings) == 1, 'CONTRACT_REBOUND_TO_DIFFERENT_GAME_OR_TARGET')
                    same_clock = [(r, key) for r, key in zip(candidates, identities) if key[5] == identity[5]]
                    _require(same_clock, 'EXACT_REVIEW_OBSERVATION_MISSING')
                    _require(all(key == identity for _, key in same_clock), 'CONFLICTING_SAME_CLOCK_CONTRACT_IDENTITY')
                    unique = {_digest(_encoded(r)): r for r, _ in same_clock}
                    _require(len(unique) == 1, 'AMBIGUOUS_SAME_CLOCK_REVIEW_WITNESSES')
                    value = _verify_review(next(iter(unique.values())), ledger, read_terms, read_pdf)
                    value['review']['ledger_sha256'] = ledger_sha256
                    joined_cache[identity] = value
                value = deepcopy(joined_cache[identity])
            except TermsJoinError as exc:
                value = {'status': 'UNAVAILABLE', 'reason': str(exc)}
            position['contract_terms'] = value
            outcomes.append({'league': card['league'], 'event_id': card['event_id'],
                             'contract_id': position.get('contract_id'), 'status': value['status'],
                             'reason': value.get('reason')})
    counts = Counter(row['status'] for row in outcomes)
    proof = {'schema': SCHEMA, 'input_payload_sha256': payload_sha256, 'input_ledger_sha256': ledger_sha256,
             'game_count': len(games), 'position_occurrences': len(outcomes),
             'verified_occurrences': counts['VERIFIED_EXACT_REVIEWED_JOIN'], 'unavailable_occurrences': counts['UNAVAILABLE'],
             'distinct_verified_identities': len(joined_cache), 'decisions': outcomes,
             'saved_scientific_values_unchanged': True, 'new_forecasts': 0, 'new_fits': 0,
             'network_requests': 0, 'source_rights_or_historical_availability_inferred': False,
             'publication_performed': False}
    # The current zero-contract projection remains exactly equal, with no
    # manufactured terms or claim of a successful real-world contract join.
    if outcomes:
        output['contract_terms_publication'] = {k: v for k, v in proof.items() if k != 'decisions'}
    stripped = deepcopy(output)
    stripped.pop('contract_terms_publication', None)
    for card in stripped['games']:
        for position in card['kalshi_positions'] + [card[k] for k in ('preferred_spread', 'preferred_total') if card.get(k) is not None]:
            position.pop('contract_terms', None)
    _require(stripped == original, 'SAVED_SCIENTIFIC_VALUES_CHANGED')
    return output, proof


def _local_reader(root, *, official=False):
    root = root.resolve()
    def read(ref):
        if official:
            _require(ref.get('url') in TERMS_URLS.values(), 'PUBLIC_OFFICIAL_URL_REQUIRED')
            relative = PurePosixPath(ref['url'].rsplit('/', 1)[1])
        else:
            path = ref.get('path')
            _require(isinstance(path, str), 'RELATIVE_ARTIFACT_PATH_REQUIRED')
            relative = PurePosixPath(path)
            _require(not relative.is_absolute() and '..' not in relative.parts and '\\' not in path,
                     'UNSAFE_ARTIFACT_PATH')
        target = (root / relative).resolve()
        _require(target.is_relative_to(root), 'ARTIFACT_PATH_OUTSIDE_INPUT_ROOT')
        pin = _reference(ref)
        _require(target.stat().st_size == pin['bytes'], 'ARTIFACT_FILE_SIZE_MISMATCH')
        return target.read_bytes()
    return read


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input-json', required=True, type=Path)
    parser.add_argument('--input-sha256', required=True)
    parser.add_argument('--terms-ledger', required=True, type=Path)
    parser.add_argument('--terms-ledger-sha256', required=True)
    parser.add_argument('--artifacts-root', required=True, type=Path)
    parser.add_argument('--official-terms-root', required=True, type=Path)
    parser.add_argument('--input-native-html', type=Path)
    parser.add_argument('--input-native-html-sha256')
    parser.add_argument('--output-folder', required=True, type=Path)
    args = parser.parse_args()
    _require(bool(args.input_native_html) == bool(args.input_native_html_sha256), 'HTML_PATH_AND_PIN_REQUIRED_TOGETHER')
    before = args.input_json.read_bytes()
    enriched, proof = enrich_contract_terms(before, payload_sha256=args.input_sha256,
        ledger_bytes=args.terms_ledger.read_bytes(), ledger_sha256=args.terms_ledger_sha256,
        read_terms=_local_reader(args.artifacts_root), read_pdf=_local_reader(args.official_terms_root, official=True))
    files = {'share_cards.enriched.json': _encoded(enriched)}
    if args.input_native_html:
        try:
            from .apply_share_cards_presentation import encoded_data
        except ImportError:
            from apply_share_cards_presentation import encoded_data
        native = args.input_native_html.read_bytes()
        _require(_digest(native) == _sha(args.input_native_html_sha256), 'NATIVE_HTML_PIN_MISMATCH')
        text = native.decode('utf-8')
        _require(text.count('const D=') == 1, 'UNAMBIGUOUS_NATIVE_PAYLOAD_REQUIRED')
        encoded = encoded_data(text)
        _require(_json(encoded.encode()) == _json(before), 'NATIVE_HTML_PAYLOAD_MISMATCH')
        replacement = _encoded(enriched).decode().strip().replace('<', '\\u003c')
        files['native.enriched.html'] = text.replace('const D=' + encoded, 'const D=' + replacement, 1).encode('utf-8')
        proof['input_native_html_sha256'] = args.input_native_html_sha256
    proof['script_sha256'] = _digest(Path(__file__).read_bytes())
    proof['files'] = {name: {'bytes': len(body), 'sha256': _digest(body)} for name, body in files.items()}
    # Refuse to replace a prior projection or report, including on retries.
    args.output_folder.mkdir(parents=True, exist_ok=False)
    for name, body in files.items():
        (args.output_folder / name).write_bytes(body)
    (args.output_folder / 'contract_terms_enrichment_report.json').write_bytes(_encoded(proof))
    print(json.dumps({k: v for k, v in proof.items() if k != 'decisions'}, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
