import unittest
import refresh_champions as c


class TestRefresh(unittest.TestCase):
    def setUp(self):
        self.rows = []
        for panel in sorted(c.PANELS):
            v, _, m, t, _ = panel.split('|')
            self.rows.append(dict(replay_venue=v, selection_venue='fanduel' if v=='polymarket_us' else v,
                                  market=m, cutoff=t, selection_season='2025', official='285',
                                  model='A', configuration_rank='1', frozen_individual_slot='1'))
        self.p = 'kalshi|native|spread|T1D|causal'
        self.cfg = c.registry_index(self.rows)[self.p]
        self.cfg[2] = dict(self.cfg[1], rank=2, model='B', fixed=0)
        self.calls = [dict(panel=self.p, rank=i, model=m, game=g, graded='True', late='False',
                           correct='True', direct='True', control_correct='True', control='SF +2',
                           pick='SF +2', deadline='2026-12-16T01:15Z', reason='')
                      for i,m in enumerate('AB',1) for g in 'abc']
        self.calls[0].update(graded='False', correct='', control_correct='', reason='No pair')
        self.calls[1]['late'] = 'True'
        self.calls[2].update(correct='False', pick='LAC -2')

    def report(self):
        return c.grade_panel(set('abc'), self.cfg, self.calls)

    def test_separate_replay(self):
        out = self.report()
        self.assertEqual(out['frozen_five'], ['A'])
        self.assertEqual(out['all']['descriptive_five'], ['B','A'])
        a = out['all']['records'][1]
        self.assertEqual((a['correct'], a['graded'], a['finals'], a['matched']), (1,2,3,2))
        self.assertEqual(out['strict']['records'][1]['exclusions'], {'No pair':1, 'late':1})

    def test_incomplete(self):
        self.calls.pop()
        self.assertRaises(ValueError, self.report)
        self.assertRaises(ValueError, c.registry_index, self.rows[1:])

    def test_fake_grade(self):
        self.calls[0]['correct'] = 'False'
        self.assertRaises(ValueError, self.report)

    def test_strike(self):
        self.calls[-1]['pick'] = 'SF +1'
        self.assertRaises(ValueError, self.report)

    def test_test_selection(self):
        self.rows[0]['selection_season'] = '2026'
        self.assertRaises(ValueError, c.registry_index, self.rows)

    def test_wrong_venue(self):
        self.rows[-1]['selection_venue'] = 'polymarket_us'
        self.assertRaises(ValueError, c.registry_index, self.rows)

    def test_duplicate(self):
        self.calls.append(self.calls[-1])
        self.assertRaises(ValueError, self.report)

    def test_unknown_model(self):
        self.calls[-1]['model'] = 'C'
        self.assertRaises(ValueError, self.report)

    def test_wrong_identity(self):
        self.calls[-1]['game'] = 'other'
        self.assertRaises(ValueError, self.report)

    def test_over_limit(self):
        self.rows[-1]['configuration_rank'] = '101'
        self.assertRaises(ValueError, c.registry_index, self.rows)

if __name__ == '__main__':
    unittest.main()
