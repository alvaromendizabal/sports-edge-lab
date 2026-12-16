"""Offline acceptance tests. The full replay comparison uses the operator's R260 mirror."""
import csv
import json
import os
import tempfile
import unittest
from pathlib import Path

import regrade as r

ROOT = Path(os.environ.get('NFL_TEST_ROOT', Path(__file__).resolve().parents[3]))
RUN = ROOT / 'nfl/finished260'
BEFORE = ROOT / 'nfl/r257/finals207.json'
AFTER = ROOT / 'nfl260/repair/src/finals208.json'
SEAL = '9206fed7ede417b54d9b2ba27930cc37662f3a51f6b378b6d4b8d792cde55da4'
SHA207 = 'f142e41761b8be4de38e3064ac0777f8e6d500b1181df9dbfcfb24c4f60483df'
SHA208 = '148cd88b7dc3e9985b896f300323c98efe9d7ff333314e1b7c606de607e4d6dc'


def rows(path):
    with path.open() as f:
        return list(csv.DictReader(f))


class Settlement(unittest.TestCase):
    def setUp(self):
        self.game = '2026_01_AA_BB'
        self.score = dict(home_score=24, away_score=20, kickoff_utc='2026-09-10T00:00:00Z')
        self.q = dict(line=-4, mode='earlier', tie=True, pair=[
            self.game, 'spread', 'T1D', '2026-09-09T00:00:00Z', '2026-09-08T23:58:00Z',
            'provider','BB -4','AA +4','1.8','2.1','example','-4','digest'])

    def value(self):
        return r.settle(self.game, self.score, 'draftkings', 'spread', 'T1D', self.q, 1)

    def test_push_and_signed_line(self):
        self.assertIsNone(self.value())
        self.score['home_score'] = 23
        self.assertEqual(self.value(), 0)
        self.q['line'] = 4
        self.assertRaises(ValueError, self.value)

    def test_late_and_flex(self):
        self.score['kickoff_utc'] = '2026-09-10T01:00:00Z'
        self.assertRaises(ValueError, self.value)
        self.score['kickoff_utc'] = '2026-09-10T00:00:00Z'
        self.q['pair'][4] = '2026-09-09T00:00:01Z'
        self.assertRaises(ValueError, self.value)

    def test_duplicate_rejected(self):
        self.assertRaises(ValueError, json.loads, '{"a":0, "a":1}', object_pairs_hook=r.unique)


@unittest.skipUnless((RUN/'election/manifest.json').is_file() and BEFORE.exists() and AFTER.exists(),
                     'Supply NFL_TEST_ROOT with the authorized R260 archive for integration')
class Replay(unittest.TestCase):
    def test_full_sequence(self):
        with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parents[1]) as tmp:
            dest = Path(tmp) / 'editions'
            def send(path, sha, revision, previous=None, correct=()):
                return r.refresh(RUN/'election', path, dest, SEAL, sha, revision, previous, correct)

            baseline = send(BEFORE, SHA207, 'original')
            current = send(AFTER, SHA208, 'append', baseline)
            self.assertEqual(current, send(AFTER, SHA208, 'append', baseline))
            self.assertRaises(ValueError, send, BEFORE, SHA207, 'remove', current)
            self.assertRaises(ValueError, send, AFTER, SHA208, 'original')
            self.assertRaises(ValueError, send, AFTER, '0'*64, 'invalid', current)
            self.assertRaises(ValueError, send, AFTER, SHA208, 'stale', baseline)
            old = rows(dest/'original/individuals.csv')
            self.assertEqual((len(old), {a['official'] for a in old}), (12000, {'207'}))
            self.assertEqual(r.sha((dest/'original/receipt.json').read_bytes()), baseline)
            edition = dest/'append'
            receipt = json.loads((edition/'receipt.json').read_bytes())
            self.assertEqual(receipt['panel_games'], dict(graded=20336, missing_or_late=4509, tie_or_push=115))
            self.assertEqual(receipt['forward_issues'], 0)
            ledger = rows(edition/'games.csv')
            self.assertEqual(len(ledger), 120*208)
            self.assertEqual(sum(a['game']==r.APPEND for a in ledger), 120)
            self.assertTrue(all(len(a['individual_codes']) == 101 and len(a['all_pro_codes']) == 11
                                for a in ledger if a['status']=='graded'))
            keys = ['venue','market','cutoff','official','graded','held','correct','market_correct',
                    'market_gains','market_losses','direct','direct_correct','fallback','fallback_correct']
            for name, original, more in [('individuals', 'top100_replay', ['id','historical_rank']),
                                         ('all-pro', 'scores', ['model'])]:
                def compare(data):
                    return sorted(tuple(a[key] for key in keys+more) for a in data)
                source = rows(RUN / f'exposed-replay/public/{original}.csv')
                reference = [a for a in source if a['cohort']=='exposed_all'
                             and not a.get('kind','').startswith('leader')]
                got = rows(edition/f'{name}.csv')
                self.assertEqual(len(got), 12000 if name=='individuals' else 1200)
                self.assertEqual(compare(got),compare(reference))
            changed = json.loads(AFTER.read_bytes())
            changed[r.APPEND].update(home_score=3, away_score=24)
            fixture = Path(tmp)/'synthetic.json'
            fixture.write_bytes(r.encode(changed))
            altered = r.sha(fixture.read_bytes())
            self.assertRaises(ValueError, send, fixture, altered, 'correct', current)
            revised = send(fixture, altered, 'correct', current, [r.APPEND])
            self.assertEqual(revised, send(fixture, altered, 'correct', current, [r.APPEND]))
            self.assertEqual(r.sha((edition/'receipt.json').read_bytes()), current)
            def fixed(name):
                return {(a['venue'],a['market'],a['cutoff'],a['id']):(a['validation_rank'],a['correct'])
                        for a in rows(dest/name/'individuals.csv')}
            initial, newer = fixed('append'), fixed('correct')
            self.assertEqual({k:v[0] for k,v in initial.items()}, {k:v[0] for k,v in newer.items()})
            self.assertNotEqual(initial, newer)
            changed['2026_15_AA_BB'] = dict(home_score=3, away_score=0, status='final',
                kickoff_utc='2026-12-10T00:00:00Z', final_utc='2099-12-10T03:00:00Z')
            fixture.write_bytes(r.encode(changed))
            self.assertRaises(ValueError, send, fixture, r.sha(fixture.read_bytes()), 'future', revised)
            changed['2026_15_AA_BB']['final_utc'] = '2026-12-10T03:00:00Z'
            fixture.write_bytes(r.encode(changed))
            send(fixture, r.sha(fixture.read_bytes()), 'newgame', revised)
            new = json.loads((dest/'newgame/receipt.json').read_bytes())
            self.assertEqual(new['panel_games']['no_frozen_forecast'], 120)
            self.assertEqual(fixed('newgame'), newer)
            self.assertTrue(all(int(a['graded']) + int(a['held']) == 209
                                for a in rows(dest/'newgame/individuals.csv')))


if __name__ == '__main__':
    unittest.main()
