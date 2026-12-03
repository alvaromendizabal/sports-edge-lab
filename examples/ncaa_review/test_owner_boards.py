"""Public owner-board integrity checks with invented fixtures only."""
from html.parser import HTMLParser
import json
from pathlib import Path
import subprocess
import unittest

from examples.ncaa_review.attach_owner_navigation import attach,embedded

ROOT=Path(__file__).resolve().parents[2]

class OwnerBoardTests(unittest.TestCase):
    def test_javascript_owner_and_probability_contracts(self):
        run=subprocess.run(['node','--test',str(Path(__file__).with_suffix('.cjs'))],cwd=ROOT,capture_output=True,text=True,timeout=30)
        self.assertEqual(run.returncode,0,run.stdout+run.stderr)

    def test_navigation_preserves_both_saved_embedded_objects_byte_exact(self):
        data={'schema':'sel.ncaa.r58.all_game_cards.v1','product':'Spread & Totals','games':[{'league':league,'event_id':'INVENTED_SHARED','winner':None}for league in ('ncaam','ncaaw')]}
        html='<!doctype html><html><head></head><body><script>const D='+json.dumps(data)+';const OWNER_STATUS='+json.dumps({'status':'RETAINED_PRIOR_FAILURE','owner_command_available':False})+';</script></body></html>'
        updated,receipt=attach(html)
        self.assertEqual(embedded(updated,'D'),embedded(html,'D'));self.assertEqual(embedded(updated,'OWNER_STATUS'),embedded(html,'OWNER_STATUS'))
        self.assertEqual(receipt['saved_game_count'],2);self.assertEqual(receipt['new_forecasts'],0)
        with self.assertRaisesRegex(ValueError,'already applied'):attach(updated)
        with self.assertRaisesRegex(ValueError,'NCAA rows'):attach(html.replace('ncaaw','nba'))

    def test_static_pages_keep_distinct_owners_and_complete_controls(self):
        class Elements(HTMLParser):
            def __init__(self):super().__init__();self.ids=set();self.body={};self.links=[]
            def handle_starttag(self,tag,attrs):
                attrs=dict(attrs)
                if 'id'in attrs:self.ids.add(attrs['id'])
                if tag=='body':self.body=attrs
                if tag=='script':self.links.append(attrs.get('src'))
        required={'execution','source-cutoff','source-hash','canonical-source','qualification-evidence','current-source-diagnostic','observed-count','completed-count','week-count','forecast-count','data-state','coverage','settlement-ledger','search','view','sort','count','cards','page','previous','next','download-status','spread-ranks','total-ranks'}
        for route,owner in [('men','ncaam'),('women','ncaaw')]:
            text=(ROOT/'docs/ncaa'/f'{route}.html').read_text();p=Elements();p.feed(text)
            self.assertEqual(p.body['data-ncaa-owner'],owner);self.assertTrue(required<=p.ids)
            self.assertEqual(p.links,['jmac_presentation.js','owner_boards.js']);self.assertNotIn('data-ncaa-owner="all"',text)

if __name__=='__main__':unittest.main(verbosity=2)
