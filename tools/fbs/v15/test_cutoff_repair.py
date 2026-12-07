"""A member excluded by an old payout floor can win the no-floor cutoff menu."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'tools/fbs/v14'),str(ROOT/'protocols/v15/reference')]
from datetime import datetime,timezone,timedelta
from tempfile import TemporaryDirectory
from unittest.mock import patch
import gzip,unittest
from urllib.parse import urlencode
from capture_board import API,atomic,encode,hash_bytes
from cutoff_repair import repair_cutoff,active_rank
class Recovery(unittest.TestCase):
    def test_old_floor_exclusion_and_cold_warm_resume(self):
        event='KXNCAAFTOTAL-26DEC12NAMED';a,b=event+'-A',event+'-B';cut=datetime(2026,12,12,19,45,tzinfo=timezone.utc);t=int(cut.timestamp())
        def bar(y,bid,ts=t):return {'end_period_ts':ts,'yes_ask':{'close_dollars':y},'yes_bid':{'close_dollars':bid}}
        with TemporaryDirectory() as tmp:
            src=Path(tmp)/'source';out=Path(tmp)/'v15'
            stamp=(cut+timedelta(seconds=90)).isoformat()
            def save(root,url,body):
                h=hash_bytes(encode(body));atomic(root/'raw'/(h+'.json.gz'),gzip.compress(encode(body),mtime=0))
                return {'url':url,'sha256':h,'observed_utc':stamp}
            url=API+'/series/KXNCAAFTOTAL/events/'+event+'/candlesticks?'+urlencode(sorted(dict(period_interval=1,start_ts=t-60,end_ts=t).items()))
            e={'market_tickers':[a,b],'market_candlesticks':[[bar('0.63','0.58')],[bar('0.99','0.01',t+60)]]}
            report={'targets':{'total':{'event_ticker':event,'cutoff_utc':cut.isoformat(),'catalog_evidence':[]}},'quote_receipts':[save(src,url,e)]}
            calls=[]
            class Native:
                def __init__(self,root):self.root=root
                def get(self,url,**params):
                    calls.append(url);assert url.endswith(b+'/candlesticks')
                    body={'ticker':b,'candlesticks':[bar('0.58','0.54')]}
                    return body,save(self.root,url+'?'+urlencode(sorted(params.items())),body)
            members={k:{'ticker':k,'terms_sha256':'d'*64,'yes_label':'Over 50.5','no_label':'Under 50.5','threshold':'50.5','predicate':'gt'} for k in (a,b)}
            with patch('cutoff_repair.native_roster',return_value=(members,{k:'f'*64 for k in members},['f'*64])),patch('cutoff_repair.now',return_value=cut+timedelta(seconds=90)):
                arg=(src,out,report,{'game_id':'1'},'total',cut,Native)
                cold=repair_cutoff(*arg);warm=repair_cutoff(*arg)
            self.assertEqual(len(calls),1);self.assertEqual(cold,warm)
            self.assertEqual(min(active_rank(row)[0] for row in warm[0])[-1],b)
    def test_later_candle_never_supplies_an_exact_pair(self):
        from capture_board import exact
        self.assertEqual(exact([{'end_period_ts':101,'yes_ask':{'close_dollars':'0.01'},'yes_bid':{'close_dollars':'0.00'}}],100),(None,None))
if __name__=='__main__':unittest.main()
