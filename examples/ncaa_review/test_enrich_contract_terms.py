"""Invented contract fixtures; no real quote, PDF, forecast, or source retrieval."""
from copy import deepcopy
from contextlib import redirect_stdout
import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from examples.ncaa_review.enrich_contract_terms import (
    LEDGER_SCHEMA, PAYLOAD_SCHEMA, TERMS_SCHEMA, TERMS_URLS, TermsJoinError,
    _local_reader, enrich_contract_terms, main,
)


def encoded(value):
    return (json.dumps(value, sort_keys=True, separators=(',', ':')) + '\n').encode()


def digest(body):
    return hashlib.sha256(body).hexdigest()


def fixture(league='ncaam', target='margin'):
    pdf = b'%PDF-1.7\nInvented test content; this is not an official terms document.\n'
    pdf_ref = {'url': TERMS_URLS[target], 'bytes': len(pdf), 'sha256': digest(pdf),
               'retrieved_at_utc': '2026-11-01T00:00:00Z', 'private_extra': 'must not escape'}
    contract = {'contract_id': 'INVENTED-' + league + '-' + target, 'league': league,
                'event_id': 'same-local-game-id', 'target': target, 'event_time': '2026-12-06T17:00:00Z',
                'metadata_observed_at': '2026-12-01T19:00:00Z', 'proposition': 'Invented exact proposition',
                'yes_label': 'Invented YES', 'no_label': 'Invented NO', 'strike': '7', 'operator': 'gt',
                'coordinate': 'home_minus_away' if target == 'margin' else 'total', 'period': 'full_game',
                'includes_overtime': True, 'postponement_rule': 'Invented postponement rule, preserved exactly.',
                'void_rule': 'Invented exceptional-settlement rule, preserved exactly.', 'settlement_scope_id': 'invented-scope',
                'metadata_sha256': 'a' * 64, 'contract_sha256': 'b' * 64, 'venue': 'Kalshi'}
    terms = {key: value for key, value in contract.items() if key not in
             ('contract_id', 'event_time', 'metadata_observed_at', 'venue')}
    terms.update(schema=TERMS_SCHEMA, native_market_id=contract['contract_id'], home_id='invented-home',
                 away_id='invented-away', review_basis='exact_native_terms_and_game_identity',
                 reviewer_or_parser_version='invented-public-parser.v1', period_basis='Invented explicit period proof.',
                 normal_resolution_only=True, fair_price_is_not_binary_no=True,
                 historical_asof_or_rights_qualification_inferred=False, official_terms_pdf_reference=pdf_ref,
                 native_rules_text='Invented public fixture rules; never exported as a raw source response.',
                 private_extension={'credential': 'do-not-export', 'path': 'private-fixture-only'})
    terms_body = encoded(terms)
    contract['terms_evidence_sha256'] = digest(terms_body)
    reference = {'path': 'reports/v13/spread_totals/terms/' + digest(terms_body) + '.json',
                 'sha256': digest(terms_body), 'bytes': len(terms_body)}
    review = {'contract': contract, 'terms_reference': reference, 'native_bytes_reverified': True,
              'resolution_observed_at': contract['metadata_observed_at'], 'resolution_metadata_sha256': 'a' * 64,
              'market_status': 'settled', 'venue_result': 'no', 'fair_price_settlement': False}
    position = {key: contract[key] for key in ('contract_id', 'league', 'event_id', 'target', 'event_time',
                'metadata_observed_at', 'proposition', 'yes_label', 'no_label', 'strike', 'operator', 'coordinate')}
    position.update(selected_side='NO', yes_probability=.4, no_probability=.6, selected_side_probability=.6,
                    half_credit_used=False, probability_checks='COMPLEMENT_ORIENTATION_MONOTONICITY_PASSED',
                    priced_at='2026-12-01T19:01:00Z', market_quote_time='2026-12-01T19:00:30Z',
                    status='settled', resolved_side='NO', score_equals_strike=True, selection_correct=True,
                    model_id='invented-saved-model', season_end_year=2027)
    card = {'league': league, 'event_id': contract['event_id'], 'event_time': '2026-12-06T17:00:00+00:00',
            'season_end_year': 2027, 'home_team': 'Invented home', 'away_team': 'Invented away',
            'kalshi_positions': [position], 'preferred_spread': position if target == 'margin' else None,
            'preferred_total': position if target == 'total' else None,
            'winner': {'side': 'HOME', 'side_probability': .61}, 'expected_home_minus_away_margin': 4.2,
            'expected_total': 145.7, 'missing_inputs': []}
    payload = {'schema': PAYLOAD_SCHEMA, 'product': 'Spread & Totals', 'games': [card],
               'rankings': {league: {'spread': [{'contract_id': contract['contract_id'], 'rank': 1}]}},
               'asof_utc': '2026-12-01T19:02:00Z', 'owner_status': 'invented research state'}
    ledger = {'schema': LEDGER_SCHEMA, 'reviewed_canonical_contracts': 1, 'reviewed_contracts': [review],
              'historical_asof_rights_qualification_inferred': False, 'terms_pdf_pins': {target: pdf_ref},
              'native_evidence_reference': {'path': 'PRIVATE-NOT-PUBLIC'}}
    return payload, ledger, {digest(terms_body): terms_body, digest(pdf): pdf}


def run_join(payload, ledger, artifacts):
    body, review_body = encoded(payload), encoded(ledger)
    return enrich_contract_terms(body, payload_sha256=digest(body), ledger_bytes=review_body,
        ledger_sha256=digest(review_body), read_terms=lambda ref: artifacts[ref['sha256']],
        read_pdf=lambda ref: artifacts[ref['sha256']])


class ContractTermsPublication(unittest.TestCase):
    def test_exact_join_preserves_science_and_integer_equality_no(self):
        for league in ('ncaam', 'ncaaw'):
            for target in ('margin', 'total'):
                with self.subTest(league=league, target=target):
                    payload, ledger, artifacts = fixture(league, target)
                    before = deepcopy(payload)
                    result, proof = run_join(payload, ledger, artifacts)
                    position = result['games'][0]['kalshi_positions'][0]
                    terms = position.pop('contract_terms')
                    self.assertEqual(position, before['games'][0]['kalshi_positions'][0])
                    self.assertEqual(position['resolved_side'], 'NO')
                    self.assertTrue(position['score_equals_strike'])
                    self.assertFalse(position['half_credit_used'])
                    self.assertEqual(result['rankings'], before['rankings'])
                    self.assertEqual(result['games'][0]['winner'], before['games'][0]['winner'])
                    self.assertEqual(terms['status'], 'VERIFIED_EXACT_REVIEWED_JOIN')
                    self.assertEqual(terms['official_terms']['url'], TERMS_URLS[target])
                    self.assertEqual(terms['source']['metadata_observed_at'], position['metadata_observed_at'])
                    self.assertEqual(proof['verified_occurrences'], 2)
                    self.assertEqual(proof['distinct_verified_identities'], 1)
                    self.assertEqual(payload, before)
                    public = json.dumps(terms)
                    for omitted in ('PRIVATE-NOT-PUBLIC', 'do-not-export', 'private-fixture-only', 'native_rules_text', 'source_url'):
                        self.assertNotIn(omitted, public)

    def test_each_identity_component_must_match_without_nearest_clock_fallback(self):
        replacements = {'league': 'ncaaw', 'event_id': 'another', 'target': 'total',
                        'event_time': '2026-12-06T18:00:00Z', 'metadata_observed_at': '2026-12-01T18:59:59Z',
                        'proposition': 'Changed', 'yes_label': 'Changed', 'no_label': 'Changed',
                        'strike': '7.0', 'operator': 'ge', 'coordinate': 'away_minus_home', 'contract_id': 'OTHER'}
        for key, value in replacements.items():
            with self.subTest(field=key):
                payload, ledger, artifacts = fixture()
                ledger['reviewed_contracts'][0]['contract'][key] = value
                result, proof = run_join(payload, ledger, artifacts)
                self.assertEqual(proof['verified_occurrences'], 0)
                self.assertEqual(result['games'][0]['kalshi_positions'][0]['contract_terms']['status'], 'UNAVAILABLE')
                self.assertEqual(len(result['games']), 1)

    def test_ambiguous_witnesses_and_rebound_game_are_rejected(self):
        for variant, reason in [('metadata', 'AMBIGUOUS_SAME_CLOCK_REVIEW_WITNESSES'),
                                ('operator', 'CONFLICTING_SAME_CLOCK_CONTRACT_IDENTITY'),
                                ('event_id', 'CONTRACT_REBOUND_TO_DIFFERENT_GAME_OR_TARGET')]:
            payload, ledger, artifacts = fixture()
            other = deepcopy(ledger['reviewed_contracts'][0])
            key = 'metadata_sha256' if variant == 'metadata' else variant
            other['contract'][key] = {'metadata': 'c' * 64, 'operator': 'ge', 'event_id': 'other'}[variant]
            ledger['reviewed_contracts'].append(other)
            ledger['reviewed_canonical_contracts'] = 2
            result, _ = run_join(payload, ledger, artifacts)
            self.assertEqual(result['games'][0]['kalshi_positions'][0]['contract_terms']['reason'], reason)
        payload, ledger, artifacts = fixture()
        ledger['reviewed_contracts'] *= 2
        ledger['reviewed_canonical_contracts'] = 2
        _, proof = run_join(payload, ledger, artifacts)
        self.assertEqual(proof['distinct_verified_identities'], 1)

    def test_different_league_game_ids_never_collide(self):
        men, ml, ma = fixture('ncaam')
        women, wl, wa = fixture('ncaaw')
        men['games'] += women['games']
        ml['reviewed_contracts'] += wl['reviewed_contracts']
        ml['reviewed_canonical_contracts'] = 2
        result, proof = run_join(men, ml, {**ma, **wa})
        self.assertEqual(proof['distinct_verified_identities'], 2)
        self.assertEqual([g['league'] for g in result['games']], ['ncaam', 'ncaaw'])

    def test_unverified_or_tampered_artifact_never_populates_terms(self):
        for failure in ('native', 'terms', 'pdf', 'missing', 'reference', 'pdf_pin_container'):
            payload, ledger, artifacts = fixture()
            record = ledger['reviewed_contracts'][0]
            if failure == 'native': record['native_bytes_reverified'] = False
            if failure == 'terms': artifacts[record['terms_reference']['sha256']] += b'changed'
            if failure == 'pdf':
                pdf_sha = ledger['terms_pdf_pins']['margin']['sha256']
                artifacts[pdf_sha] += b'changed'
            if failure == 'missing': artifacts.clear()
            if failure == 'reference': record['contract']['terms_evidence_sha256'] = 'd' * 64
            if failure == 'pdf_pin_container': ledger['terms_pdf_pins'] = []
            result, proof = run_join(payload, ledger, artifacts)
            self.assertEqual(proof['verified_occurrences'], 0, failure)
            self.assertEqual(result['games'][0]['kalshi_positions'][0]['contract_terms']['status'], 'UNAVAILABLE')

    def test_pinned_terms_conflicts_and_private_or_unobserved_urls_are_rejected(self):
        for field, value in [('includes_overtime', False), ('postponement_rule', 'Changed'),
                             ('period_basis', '/home/private/report'), ('official_terms_pdf_reference',
                              {'url': 'https://example.invalid/unobserved', 'bytes': 10, 'sha256': 'a' * 64})]:
            payload, ledger, artifacts = fixture()
            record = ledger['reviewed_contracts'][0]
            terms = json.loads(artifacts[record['terms_reference']['sha256']])
            terms[field] = value
            body = encoded(terms)
            artifacts[digest(body)] = body
            record['terms_reference'].update(bytes=len(body), sha256=digest(body))
            record['contract']['terms_evidence_sha256'] = digest(body)
            result, _ = run_join(payload, ledger, artifacts)
            self.assertEqual(result['games'][0]['kalshi_positions'][0]['contract_terms']['status'], 'UNAVAILABLE')

    def test_input_hashes_binary_invariants_and_duplicate_json_fail_closed(self):
        payload, ledger, artifacts = fixture()
        with self.assertRaisesRegex(TermsJoinError, 'PAYLOAD_PIN_MISMATCH'):
            enrich_contract_terms(encoded(payload), payload_sha256='f' * 64, ledger_bytes=encoded(ledger),
                ledger_sha256=digest(encoded(ledger)), read_terms=lambda r: b'', read_pdf=lambda r: b'')
        for key, value in [('selected_side', 'push'), ('yes_probability', .9), ('half_credit_used', True)]:
            candidate = deepcopy(payload)
            candidate['games'][0]['kalshi_positions'][0][key] = value
            with self.assertRaises(TermsJoinError): run_join(candidate, ledger, artifacts)
        bad = b'{"schema":1,"schema":2}'
        with self.assertRaisesRegex(TermsJoinError, 'DUPLICATE_JSON_KEY'):
            enrich_contract_terms(bad, payload_sha256=digest(bad), ledger_bytes=encoded(ledger),
                ledger_sha256=digest(encoded(ledger)), read_terms=lambda r: b'', read_pdf=lambda r: b'')

    def test_future_metadata_is_not_relabelled_as_pregame(self):
        payload, ledger, artifacts = fixture()
        payload['games'][0]['kalshi_positions'][0]['priced_at'] = '2026-12-01T18:00:00Z'
        result, _ = run_join(payload, ledger, artifacts)
        self.assertEqual(result['games'][0]['kalshi_positions'][0]['contract_terms']['reason'], 'TERMS_OBSERVED_AFTER_PRICING')

    def test_empty_contracts_are_an_exact_noop_and_existing_enrichment_is_not_overwritten(self):
        payload, ledger, artifacts = fixture()
        payload['games'][0].update(kalshi_positions=[], preferred_spread=None)
        result, proof = run_join(payload, ledger, artifacts)
        self.assertEqual(result, payload)
        self.assertEqual(proof['verified_occurrences'], 0)
        payload, ledger, artifacts = fixture()
        result, _ = run_join(payload, ledger, artifacts)
        with self.assertRaisesRegex(TermsJoinError, 'ORIGINAL_UNENRICHED_PAYLOAD_REQUIRED'):
            run_join(result, ledger, artifacts)

    def test_local_artifact_reader_rejects_escape_and_symlink(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / 'root'
            root.mkdir()
            outside = Path(directory) / 'outside'
            outside.write_bytes(b'private')
            (root / 'link').symlink_to(outside)
            reader = _local_reader(root)
            for path in ('../outside', str(outside), 'link'):
                with self.assertRaises(TermsJoinError):
                    reader({'path': path, 'sha256': digest(b'private'), 'bytes': 7})

    def test_cli_preserves_originals_and_enriches_the_exact_native_html_payload(self):
        from examples.ncaa_review.apply_share_cards_presentation import encoded_data
        payload, ledger, artifacts = fixture()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            cards, reviews, native = root / 'cards.json', root / 'ledger.json', root / 'native.html'
            cards.write_bytes(encoded(payload)); reviews.write_bytes(encoded(ledger))
            native.write_text('<!doctype html><script>const D=' + encoded(payload).decode().strip() + ';render();</script>')
            ref = ledger['reviewed_contracts'][0]['terms_reference']
            term_file = root / ref['path']; term_file.parent.mkdir(parents=True)
            term_file.write_bytes(artifacts[ref['sha256']])
            pdf_ref = ledger['terms_pdf_pins']['margin']
            (root / 'BASKETBALLSPREADS.pdf').write_bytes(artifacts[pdf_ref['sha256']])
            originals = {p: p.read_bytes() for p in (cards, reviews, native)}
            args = ['enrich_contract_terms', '--input-json', str(cards), '--input-sha256', digest(cards.read_bytes()),
                    '--terms-ledger', str(reviews), '--terms-ledger-sha256', digest(reviews.read_bytes()),
                    '--artifacts-root', str(root), '--official-terms-root', str(root),
                    '--input-native-html', str(native), '--input-native-html-sha256', digest(native.read_bytes()),
                    '--output-folder', str(root / 'new-output')]
            with patch('sys.argv', args), redirect_stdout(io.StringIO()): main()
            folder = root / 'new-output'
            enriched = json.loads((folder / 'share_cards.enriched.json').read_bytes())
            self.assertEqual(json.loads(encoded_data((folder / 'native.enriched.html').read_text())), enriched)
            proof = json.loads((folder / 'contract_terms_enrichment_report.json').read_bytes())
            for name, pin in proof['files'].items():
                body = (folder / name).read_bytes()
                self.assertEqual({'bytes': len(body), 'sha256': digest(body)}, pin)
            for path, body in originals.items(): self.assertEqual(path.read_bytes(), body)
            with patch('sys.argv', args), self.assertRaises(FileExistsError): main()


if __name__ == '__main__':
    unittest.main()
