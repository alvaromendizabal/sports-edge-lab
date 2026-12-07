"""Exercise both normal entry points and the distinction between live issues and validation."""
from copy import deepcopy
from datetime import timedelta
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import forward
import capture_board
import preview_board
from team8_forward import grade
from weekly_board import latest_market

GAME = forward.ROOT/'docs/fbs/v14/forward/401862844/forecast.json'
ARCHIVE = GAME.parent/'preview'
TAPE = json.loads(GAME.read_bytes())
KICK = forward.utc(TAPE['scheduled_start_utc'])
CUT = forward.utc(TAPE['cutoff_utc'])


class PregameRefresh(unittest.TestCase):
    def test_historical_collector_returns_immediately_before_cutoff(self):
        for lead in (6*3600, 16*60, 15*60+1):
            with self.subTest(lead=lead), TemporaryDirectory() as temp:
                with patch.object(capture_board, 'now', return_value=KICK-timedelta(seconds=lead)), \
                     patch.object(capture_board, 'schedule_check'), \
                     patch.object(capture_board, 'sleep', side_effect=AssertionError('future wait')), \
                     patch.object(capture_board, 'capture', side_effect=AssertionError('future quote')):
                    capture_board.main(['--forecasts',str(GAME),'--game-id',TAPE['game_id'],'--out',temp])
                self.assertEqual(json.loads((Path(temp)/'pending.json').read_bytes())['status'],'historical_cutoff_in_future')
                self.assertFalse((Path(temp)/'latest.json').exists())

    def test_historical_collector_runs_one_pass_when_incomplete(self):
        def missing(root,game,kind,event,cut):
            self.assertEqual(cut,CUT)
            return [dict(kind=kind,status='unresolved')], []
        with TemporaryDirectory() as temp, patch.object(capture_board, 'now', return_value=KICK+timedelta(days=1)), \
             patch.object(capture_board,'schedule_check'), patch.object(capture_board,'sleep',side_effect=AssertionError('deadline wait')), \
             patch.object(capture_board,'capture',side_effect=missing) as fetch:
            capture_board.main(['--forecasts',str(GAME),'--game-id',TAPE['game_id'],'--out',temp])
            doc=json.loads((Path(temp)/'latest.json').read_bytes())
            self.assertEqual(fetch.call_count,3)
            self.assertEqual(len(doc['attempts']),1)
            self.assertFalse(doc['complete'])

    def test_forward_inside_final_fifteen_minutes_preserves_receipts(self):
        with TemporaryDirectory() as temp:
            out=Path(temp)
            at=KICK-timedelta(minutes=4)
            with patch.object(forward,'now',return_value=at):
                data=forward.issue(GAME,ARCHIVE,out,'preview')
            self.assertEqual(set(data['picks']),{'winner','spread','total'})
            self.assertEqual(data['targets']['total']['target_id'],'V15_PREGAME_LATEST_TOTAL_MAXIMIN_R1')
            for kind,pick in data['picks'].items():
                self.assertEqual(pick['issue_category'],'latest_pregame_preview')
                self.assertEqual(forward.utc(pick['issued_utc']),at)
                self.assertLess(forward.utc(data['targets'][kind]['quote_utc']),CUT)
            with self.assertRaises(ValueError):
                forward.settle(out,out)
            with self.assertRaises(ValueError):
                grade(data['team8_picks']['spread'],data['targets']['spread'],{})
            saved=(out/'latest.json').read_bytes()
            for time in [KICK,KICK+timedelta(hours=1)]:
                with patch.object(forward,'now',return_value=time):
                    self.assertIsNone(forward.issue(GAME,ARCHIVE,out,'preview'))
                    self.assertEqual(saved,(out/'latest.json').read_bytes())

    def test_source_receipt_inside_window_and_partial_failure(self):
        source_doc=json.loads((ARCHIVE/'latest.json').read_bytes())
        at=KICK-timedelta(minutes=4)
        prior={r['kind']:r for r in source_doc['observations']}
        class Native:
            def __init__(self,root):
                self.receipts=[]
        def schedule(src,game,prior):
            src.receipts.append(source_doc['receipts'][0])
        def read(src,game,kind,event):
            if kind=='spread':
                raise TimeoutError('spread source timed out')
            row=deepcopy(prior[kind])
            ref=next(r for r in source_doc['receipts'] if r['sha256']==row['source_sha256'] and r['observed_utc']==row['quote_observed_utc'])
            src.receipts.append(ref)
            return row
        with TemporaryDirectory() as temp:
            out=Path(temp); (out/'issues').mkdir()
            old=(ARCHIVE/'latest.json').read_bytes()
            (out/'latest.json').write_bytes(old)
            (out/'issues'/(forward.hash_bytes(old)+'.json')).write_bytes(old)
            args=['preview','--forecasts',str(GAME),'--out',temp]
            with patch('sys.argv',args),patch.object(preview_board,'now',return_value=at), \
                 patch.object(preview_board,'Source',Native),patch.object(preview_board,'schedule_check',schedule),patch.object(preview_board,'observe',read):
                preview_board.main()
            rows={r['kind']:r for r in json.loads((out/'latest.json').read_bytes())['observations']}
            self.assertEqual(rows['spread']['availability'],'last known')
            self.assertEqual(rows['spread']['quote_observed_utc'],prior['spread']['quote_observed_utc'])
            self.assertEqual(rows['spread']['refresh_error'],'spread source timed out')
            self.assertEqual(rows['total'],prior['total'])
            saved=(out/'latest.json').read_bytes()
            with patch('sys.argv',args),patch.object(preview_board,'now',return_value=KICK),patch.object(preview_board,'Source',side_effect=AssertionError('post-kickoff fetch')):
                preview_board.main()
            self.assertEqual((out/'latest.json').read_bytes(),saved)

    def test_book_observation_inside_final_fifteen_minutes(self):
        raw=json.loads((ARCHIVE/'latest.json').read_bytes())
        obs=next(r for r in raw['observations'] if r['kind']=='total')
        native=forward.immutable(ARCHIVE,obs['source_sha256'],True)
        listed={row['ticker']:row for row in native['markets']}
        event=native['markets'][0]['event_ticker']
        reference=next(r for r in raw['receipts'] if r['sha256']==obs['source_sha256'])
        from unittest.mock import Mock
        src=Mock()
        for when in (CUT, KICK-timedelta(seconds=1), KICK):
            src.get.return_value=(native,dict(reference,observed_utc=when.isoformat()))
            with patch.object(preview_board,'catalog',return_value=(listed,{})):
                if when==KICK:
                    with self.assertRaises(ValueError):preview_board.observe(src,TAPE,'total',event)
                else:
                    result=preview_board.observe(src,TAPE,'total',event)
                    self.assertEqual(forward.utc(result['quote_observed_utc']),when)

    def test_latest_market_uses_each_clock_and_honors_withdrawal(self):
        def view(mode,minutes,kind,status='selected'):
            key=kind if mode in ('preview','latest_pregame') else kind+'_certified'
            stamp=(KICK-timedelta(minutes=minutes)).isoformat()
            target=dict(quote_utc=stamp,status=status)
            return dict(mode=mode,issued_utc=stamp,targets={key:target},picks={key:{'pick':'Under'}} if status=='selected' else {})
        captured=view('capture',15,'total')
        early=view('preview',360,'total')
        late=view('preview',4,'total')
        owner=view('latest_pregame',2,'total')
        absent=view('preview',1,'total','no verified pair observed')
        t=KICK-timedelta(seconds=5)
        for reports,expected in [([early,captured],captured),([captured,late],late),([late,owner],owner),([captured,absent],absent)]:
            self.assertIs(latest_market(reports,'total',KICK,t,False)[0],expected)
        self.assertIs(latest_market([captured,late,owner],'total',KICK,KICK+timedelta(hours=4),True)[0],captured)
        self.assertEqual(latest_market([late],'total',KICK,KICK+timedelta(hours=4),True)[0],{})

if __name__=='__main__':
    unittest.main()
