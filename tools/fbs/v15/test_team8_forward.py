"""Reprice historical preview evidence and test capture clocks and settlement binding offline."""
from copy import deepcopy
from datetime import timedelta
from fractions import Fraction
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from team8_forward import digest,fixture_law,grade,prediction,stamp
from forward import ROOT

FOLDER=ROOT/'docs/fbs/v15/forward/401862844/preview'
LAW=ROOT/'docs/fbs/v15/research/v160/forward-freeze.json'
SOURCE='625780bd74c7a84eeb1d00794c093d6f802cce9162cd27d47368cd2e9ced51f1'


class Team8ForwardTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        report=json.loads((FOLDER/'records'/(SOURCE+'.json')).read_bytes())
        if digest(report)!=SOURCE:raise ValueError('Archived preview changed')
        cls.report=report;cls.law=fixture_law(LAW.read_bytes(),report);cls.cut=stamp(cls.law['cutoff_utc'])
    def test_authentic_preview(self):
        for name,expected in [('winner',('Army', '243/476')),('spread',('Army +1.5', '2951/5712')),('total',('Over 37.5', '286/357'))]:
            t=self.report['targets'][name];p=self.report['picks'][name]
            seal=json.loads((FOLDER/'records'/(p['target_seal']+'.json')).read_bytes())
            self.assertEqual(digest(seal),p['target_seal']);self.assertEqual(seal['targets'][name],t)
            got=prediction(self.law,t,'preview',self.report['issued_utc'],p['target_seal'])
            self.assertEqual(got['pick'],expected[0]);self.assertEqual(Fraction(got['pick_probability_exact']),Fraction(expected[1]))
            self.assertEqual(got['issue_category'],'early_quote_preview')
    def test_capture_and_settlement(self):
        # A controlled clock advance tests the cutoff code path. These are not issued picks.
        for kind in ('winner','spread','total'):
            t=deepcopy(self.report['targets'][kind]);t['quote_utc']=self.cut.isoformat()
            if kind!='winner':t['evidence_level']='certified';t['target_id']=t['target_id'].replace('OBSERVED','CERTIFIED')
            t.pop('target_sha256');t['target_sha256']=digest(t)
            seal=digest({'targets':{kind:t}})
            for seconds,category in [(0,'as_issued_at_cutoff'),(1,'late_pregame_issue'),(901,'retrospective_replay')]:
                p=prediction(self.law,t,'capture',(self.cut+timedelta(seconds=seconds)).isoformat(),seal)
                self.assertEqual(p['issue_category'],category)
                s={k:t[k] for k in ('game_id','ticker','target_id','target_sha256')}
                self.assertTrue(grade(p,t,dict(s,status='verified',native_result=p['side']))['correct'])
                self.assertIsNone(grade(p,t,dict(s,status='pending'))['correct'])
                with self.assertRaises(ValueError):grade(p,t,dict(s,ticker='DIFFERENT',status='verified',native_result='YES'))
            t['quote_utc']=(self.cut-timedelta(seconds=1)).isoformat();t.pop('target_sha256');t['target_sha256']=digest(t)
            with self.assertRaises(ValueError):prediction(self.law,t,'capture',self.cut.isoformat(),seal)
    def test_integrity(self):
        t=dict(self.report['targets']['spread'],ticker='DIFFERENT')
        with self.assertRaises(ValueError):prediction(self.law,t,'preview',self.report['issued_utc'],'0'*64)
        with self.assertRaises(ValueError):fixture_law(LAW.read_bytes()+b' ',self.report)


if __name__=='__main__':
    unittest.main()
