"""Payload-preserving public status regressions; no forecasts or retrieval."""
import copy
import json
from pathlib import Path
import subprocess
import unittest
import xml.etree.ElementTree as ET

from examples.ncaa_review.apply_repair2_status import apply_status_overlay,encoded_data

ROOT=Path(__file__).resolve().parents[2]
DOCS=ROOT/'docs/ncaa'

def fixture():
    data=dict(schema='sel.ncaa.r58.all_game_cards.v1',product='Spread & Totals',asof_utc='2026-12-01T19:15:30.850792Z',
        games=[dict(league=league,event_id='SYNTHETIC_SHARED_ID',winner=None,preferred_spread=None,preferred_total=None,expected_total=None) for league in ('ncaam','ncaaw')])
    encoded=json.dumps(data,separators=(',',':')).replace('<','\\u003c')
    return '<!doctype html><html><head><title>Saved NCAA fixture</title></head><body><script>const D='+encoded+";function download(c){return P.cardSvg(c,D)}</script></body></html>"

class PublicRepair2StatusTests(unittest.TestCase):
    def setUp(self):
        self.status=json.loads((DOCS/'repair2_status.json').read_text())
        self.section=(DOCS/'repair2_status_section.html').read_text()

    def test_original_full_encoded_game_object_is_preserved(self):
        before=fixture();after,evidence=apply_status_overlay(before,self.status,self.section)
        self.assertEqual(encoded_data(before),encoded_data(after))
        self.assertEqual(evidence['saved_game_count'],2)
        self.assertEqual(evidence['decorated_export_calls'],1)
        self.assertTrue(evidence['saved_data_bytes_unchanged'])
        self.assertEqual(evidence['new_forecasts'],0)
        self.assertIn('December 1, 2026, 11:15 a.m. Pacific',after)
        self.assertIn('NCAARepair2Status.decorateCardSvg(P.cardSvg(c,D),NCAA_REPAIR2_RELEASE_STATUS)',after)

    def test_wrong_owner_duplicate_identity_and_reapplication_are_rejected(self):
        for changed in (fixture().replace('"ncaaw"','"nba"'),fixture().replace('"ncaaw"','"ncaam"')):
            with self.assertRaises(ValueError):apply_status_overlay(changed,self.status,self.section)
        updated,_=apply_status_overlay(fixture(),self.status,self.section)
        with self.assertRaisesRegex(ValueError,'already applied'):apply_status_overlay(updated,self.status,self.section)
        shared=fixture().replace('</head>','<script src="jmac_presentation.js"></script></head>')
        with self.assertRaisesRegex(ValueError,'do not apply a second bridge'):
            apply_status_overlay(shared,self.status,self.section)

    def test_presentation_cannot_claim_new_forecasts(self):
        changed=copy.deepcopy(self.status);changed['science']['new_forecasts']=1
        with self.assertRaisesRegex(ValueError,'cannot assert refreshed'):apply_status_overlay(fixture(),changed,self.section)

    def test_failed_owner_run_and_actual_source_clock_remain_unchanged(self):
        current=json.loads((DOCS/'owner_status_latest.json').read_text())
        self.assertEqual(self.status['previous_owner_run'],current['owner_run'])
        self.assertEqual(current['owner_run']['run_id'],'20261201T202251Z_cf22e4e0')
        self.assertEqual(current['source_display']['saved_card_data_pin'],self.status['snapshot']['saved_card_data_pin'])
        self.assertEqual(self.status['snapshot']['capture_completed_at'],'2026-12-01T19:15:30.818881Z')
        self.assertFalse(current['successor_qualified'])
        self.assertFalse(self.status['native']['installation_readback_verified'])
        self.assertFalse(self.status['deployment']['new_deployment_receipt'])

    def test_actual_saved_svg_metadata_and_predictions_are_preserved(self):
        original=(DOCS/'jmac_sample.svg').read_text()
        decorated=(DOCS/'jmac_saved_sample_repair2.svg').read_text()
        layout_only=original.replace('y="1740"','y="1760"')
        self.assertTrue(decorated.startswith(layout_only[:-6]))
        ns={'s':'http://www.w3.org/2000/svg'}
        first=ET.fromstring(original);second=ET.fromstring(decorated)
        self.assertEqual(first.find("s:metadata[@id='saved-clock-evidence']",ns).text,
                         second.find("s:metadata[@id='saved-clock-evidence']",ns).text)
        metadata=json.loads(second.find("s:metadata[@id='ncaa-repair2-display-status']",ns).text)
        self.assertEqual(metadata['new_forecasts'],0);self.assertFalse(metadata['data_refreshed'])
        self.assertIn('Duquesne Dukes',decorated);self.assertIn('Buffalo Bulls',decorated)
        self.assertIn('not refreshed',decorated);self.assertIn('native qualification blocked',decorated)

    def test_js_refuses_changed_status_or_double_decoration(self):
        script="""const fs=require('fs'),assert=require('assert'),P=require(process.argv[1]);
const s=JSON.parse(fs.readFileSync(process.argv[2],'utf8')),svg=fs.readFileSync(process.argv[3],'utf8');
assert.throws(()=>P.validateStatus({...s,science:{...s.science,new_forecasts:1}}));
assert.throws(()=>P.validateStatus({...s,snapshot:{...s.snapshot,capture_completed_at:'2026-12-02T00:00:00Z'}}));
assert.throws(()=>P.decorateCardSvg(P.decorateCardSvg(svg,s),s));
console.log('status guards passed');"""
        result=subprocess.run(['node','-e',script,str(DOCS/'repair2_status.js'),str(DOCS/'repair2_status.json'),str(DOCS/'jmac_sample.svg')],check=True,capture_output=True,text=True)
        self.assertIn('status guards passed',result.stdout)

    def test_existing_presentation_asset_attaches_only_to_the_saved_ncaa_snapshot(self):
        script="""const fs=require('fs'),assert=require('assert'),vm=require('vm');
const source=fs.readFileSync(process.argv[1],'utf8');
function run(cutoff,product='Spread & Totals'){
 const D={product,source_projection:{capture_completed_at:cutoff},games:[{league:'ncaam',event_id:'SYNTHETIC',winner:null}]};
 const before=JSON.stringify(D),inserted=[],styles=[];
 const document={readyState:'complete',getElementById(){return null},head:{append(s){styles.push(s)}},
   createElement(kind){if(kind==='style')return {};return {set innerHTML(value){this.firstElementChild={html:value}}}},
   querySelector(){return {prepend(value){inserted.push(value)}}}};
 const context={D,document,Intl,Date,console};vm.runInNewContext(source,context);
 assert.strictEqual(JSON.stringify(D),before);return {inserted,styles,api:context.NCAAJmacPresentation};
}
let saved=run('2026-12-01T19:15:30.818881Z');assert.strictEqual(saved.inserted.length,1);
assert(saved.inserted[0].html.includes('Native AWS qualification'));
assert.strictEqual(typeof saved.api.positionHtml,'function');assert.strictEqual(typeof saved.api.cardSvg,'function');
assert.strictEqual(run('2026-12-02T20:00:00Z').inserted.length,0);
assert.strictEqual(run('2026-12-01T19:15:30.818881Z','Another owner').inserted.length,0);
console.log('existing source integration passed');"""
        result=subprocess.run(['node','-e',script,str(DOCS/'jmac_presentation.js')],check=True,capture_output=True,text=True)
        self.assertIn('existing source integration passed',result.stdout)

if __name__=='__main__':unittest.main(verbosity=2)
