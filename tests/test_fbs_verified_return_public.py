"""Meaningful public-boundary and same-row checks for the dated FBS return."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import re
import struct
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "examples/fbs_contracts/spread_totals"
sys.path.insert(0,str(MODULE))
from build_verified_return_board import build, validate

class VerifiedReturnPublicTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.folder=ROOT/"docs/fbs/spread-totals"
        cls.data=json.loads((cls.folder/"verified-return-v124.json").read_text())

    def change_rejected(self,change,message):
        data=deepcopy(self.data);change(data)
        with self.assertRaisesRegex(ValueError,message):validate(data)

    def test_exact_render_and_preserved_populations(self):
        validate(self.data)
        self.assertEqual(build(self.data),(self.folder/"verified-v124.html").read_text())
        self.assertEqual(len(self.data["games"]),902)
        self.assertEqual(sum(g["current_week"] for g in self.data["games"]),10)
        self.assertEqual(sum(not g["completed"] for g in self.data["games"]),11)
        self.assertEqual(len(self.data["contracts"]),495)
        self.assertEqual(sum(c["qualified_probability"] for c in self.data["contracts"]),190)

    def test_dynamic_renderer_is_valid_javascript(self):
        script=re.findall(r"<script>([\s\S]*?)</script>",(MODULE/"verified_return_board.html.in").read_text())[-1]
        with tempfile.TemporaryDirectory() as temporary:
            path=Path(temporary)/"board.js";path.write_text(script)
            subprocess.run(["node","--check",str(path)],check=True,capture_output=True,text=True)

    def test_serving_status_requires_exact_canonical_https_origin(self):
        template=(MODULE/"verified_return_board.html.in").read_text()
        function=re.search(r"function servingOriginLabel\(protocol,hostname\)\{[^}]+\}",template).group(0)
        cases=[
            ("https:","sports-edge-lab-fbs.alv-mendizabal.chatgpt.site","Served from public FBS hosted board"),
            ("http:","sports-edge-lab-fbs.alv-mendizabal.chatgpt.site","Local/export preview"),
            ("https:","sports-edge-lab-fbs.alv-mendizabal.chatgpt.site.example.com","Local/export preview"),
            ("https:","other.chatgpt.site","Local/export preview"),
            ("http:","127.0.0.1","Local/export preview"),
            ("file:","","Local/export preview"),
        ]
        script=function+"\nconst assert=require('node:assert/strict'); for(const [protocol,host,expected] of "+json.dumps(cases)+") assert.equal(servingOriginLabel(protocol,host),expected);"
        subprocess.run(["node","-e",script],check=True,capture_output=True,text=True)
        line=next(line for line in template.splitlines() if line.startswith("$('publication-line')"))
        self.assertNotIn("D.publication.hosted_state",line)
        self.assertNotIn("D.publication.source_state",line)
        self.assertIn("Source PR #488",line)
        self.assertIn("build-publication-line",template)

    def test_denominator_shrink_and_apparent_gain_rejected(self):
        self.change_rejected(lambda d:d["games"].pop(),"full game manifest")
        self.change_rejected(lambda d:d["comparison"].update(identical_settled_rows=610),"paired cohorts")
        self.change_rejected(lambda d:d["comparison"].update(new_total_correct=420),"paired gain")

    def test_current_season_selection_cannot_be_pristine_test(self):
        self.change_rejected(lambda d:d["science"].update({"2026_is_pristine_test":True}),"exposure")
        self.change_rejected(lambda d:d["comparison"].update(selection_adjusted=True),"post-selection")

    def test_unvalidated_winner_and_missing_sources_cannot_gain_credit(self):
        self.change_rejected(lambda d:d["games"][0].update(winner_calibrated_for_winner_target=True),"winner calibration")
        self.change_rejected(lambda d:d["models"][0].update(weather_value_features=1),"source feature")
        self.change_rejected(lambda d:d["models"][0].update(player_availability_features=1),"source feature")

    def test_later_source_progress_does_not_rewrite_the_model_return(self):
        p=self.data["source_preparation"]
        self.assertEqual((p["weather_games"],p["weather_manifest"]),(2698,2756))
        self.assertEqual(self.data["coverage"]["weather_total_available"],923)
        self.assertEqual(p["availability_2025_at_T60"]["some_side_qualified"],39)
        self.assertEqual(p["availability_2026_qualified_games"],0)
        self.change_rejected(lambda d:d["source_preparation"].update(new_model_fits=1),"cannot claim research")
        self.change_rejected(lambda d:d["source_preparation"].update(used_by_displayed_models=True),"cannot replace fitted inputs")

    def test_contract_complement_equality_and_net_return_guards(self):
        self.change_rejected(lambda d:next(c for c in d["contracts"] if c["qualified_probability"]).update(p_no=.2),"complements")
        self.change_rejected(lambda d:d["contracts"][0].update(equality_settles="YES"),"equality")
        self.change_rejected(lambda d:d["contracts"][0].update(chosen_side="PUSH"),"only YES or NO")
        self.change_rejected(lambda d:d["contracts"][0].update(net_return=.15),"execution or fees")
        self.change_rejected(lambda d:d["publication"].update(snapshot_is_live=True),"live feed")

    def test_quote_timing_hold_cannot_be_promoted_by_structural_checks(self):
        affected=[c for c in self.data["contracts"] if c.get("probability_publication_status")=="WITHHELD_QUOTE_TIMING_EXTRAPOLATION_UNVALIDATED"]
        self.assertEqual((len(affected),sum(c["primary"] for c in affected)),(274,9))
        self.assertTrue(all(not c["current_ranking_eligible"] and c["chosen_side"] is None and c["p_yes"] is None for c in affected))
        self.assertTrue(all(c["target"]=="total" for c in self.data["contracts"] if c["qualified_probability"]))
        self.assertEqual(self.data["coverage"]["current_spread_primary_rank_eligible"],0)
        def promote(d):
            c=d["contracts"][0]
            p=c["research_only_saved_probability_yes"]
            c.update(qualified_probability=True,current_ranking_eligible=True,p_yes=p,p_no=1-p,chosen_side="YES" if p>=.5 else "NO",chosen_probability=max(p,1-p))
        self.change_rejected(promote,"quote-timing affected")
        self.change_rejected(lambda d:d["forecast_audit"].update(diagnostic_values_are_replacement_forecasts=True),"diagnostic must not become")

    def test_current_winner_and_horizon_holds_leave_historical_result_intact(self):
        upcoming=[g for g in self.data["games"] if not g["completed"]]
        self.assertEqual(len(upcoming),11)
        self.assertTrue(all(g["predicted_winner"] is None and g["winner_probability"] is None and not g["prospective_current_horizon_validated"] for g in upcoming))
        self.assertTrue(all(g["research_only_saved_winner_probability"] is not None for g in upcoming))
        m=next(m for m in self.data["models"] if m["alias"]=="M01")
        self.assertEqual((m["metrics"]["correct"],m["metrics"]["settled_games"]),(431,772))
        self.change_rejected(lambda d:next(g for g in d["games"] if not g["completed"]).update(winner_probability=.9),"must remain withheld")
        self.change_rejected(lambda d:d["games"][0].update(prospective_current_horizon_validated=True),"horizon validation")

    def test_upcoming_csv_does_not_expose_withheld_values_as_current_predictions(self):
        import csv
        with (self.folder/"verified-v124-upcoming.csv").open(newline="") as stream:rows=list(csv.DictReader(stream))
        self.assertEqual(len(rows),11)
        self.assertTrue(all(not r["predicted_winner"] and not r["winner_probability"] for r in rows))
        self.assertTrue(all(r["forecast_horizon_validation_status"]=="EARLY_PREGAME_HORIZON_UNVALIDATED" for r in rows))
        self.assertTrue(all(r["winner_probability_publication_status"].startswith("WITHHELD_") for r in rows))

    def test_missing_market_prior_is_visible_and_unqualified(self):
        game=next(g for g in self.data["games"] if g["home"]=="UCLA" and not g["completed"])
        self.assertTrue(game["market_fallback"])
        spread=[c for c in self.data["contracts"] if c["game_id"]==game["game_id"] and c["target"]=="margin"]
        self.assertTrue(spread)
        self.assertTrue(all(not c["qualified_probability"] and c["chosen_side"] is None for c in spread))
        point_disagreements=[g for g in self.data["games"] if not g["completed"] and g["point_and_winner_agree"] is False]
        self.assertEqual(len(point_disagreements),5)

    def test_raw_provider_or_active_recipe_material_rejected(self):
        self.change_rejected(lambda d:d["models"][0].update(feature_names=["private recipe"]),"private field")
        self.change_rejected(lambda d:d["provenance"].update(path="s3://private/path"),"private material")
        self.change_rejected(lambda d:d["contracts"][0].update(orderbook={"raw":1}),"private field")

    def test_all_phone_graphics_are_exact_and_have_alt_text(self):
        self.assertEqual(len(self.data["graphics"]),10)
        for item in self.data["graphics"]:
            self.assertRegex(item["file"],r"^graphics/fbs_v124_verified_[a-z0-9_]+\.png$")
            raw=(self.folder/item["file"]).read_bytes()
            self.assertEqual(len(raw),item["bytes"])
            self.assertEqual(hashlib.sha256(raw).hexdigest(),item["sha256"])
            self.assertEqual(struct.unpack(">II",raw[16:24]),(1290,2796))
            self.assertGreater(len(item["alt"]),30)

if __name__=="__main__":unittest.main()
