import copy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import r14_publication as pub
from r14_normalize import attach_injury_context, attach_market_context

def fixture():
    f={
        "winner":"Atlanta Hawks","probability":0.64,"p_home":0.64,
        "margin":-5.1,"total":214.0,"away_score":104.5,"home_score":109.6,
        "lane":"RETROSPECTIVE_REPLAY","issued":None,"computed":None,
        "cutoff":"2026-12-02T23:00:00Z","actual_lead_minutes":None,
        "prior_exposure":True,"winner_correct":True,
        "models":{"winner":{"family":"ridge","alias":"FROZEN_WINNER_T60"}},
        "winner_market":None,"spread":None,"total_market":None,
        "display":{"winner_probability":"64.0","away_score":"104.5","home_score":"109.6","total":"214.0","margin_label":"ATL by 5.1"},
    }
    g={"id":"fixture-completed","date":"2026-12-02","tip":"2026-12-03T00:00:00Z",
       "away":"Boston Celtics","home":"Atlanta Hawks","a":"BOS","h":"ATL",
       "completed":True,"actual_away":100,"actual_home":110,
       "forecasts":{"60":f},"schedule_gap_days":{"away":2,"home":1},
       "source_url":"https://www.nba.com/games?date=2026-12-02","phase":"regular"}
    u=copy.deepcopy(g)
    u.update(id="fixture-future",date="2026-12-03",tip="2026-12-04T00:00:00Z",completed=False,actual_away=None,actual_home=None)
    uf=u["forecasts"]["60"]
    uf.update(lane="CURRENT_FROZEN_EARLY_OUTLOOK",issued="2026-12-03T08:00:00Z",computed="2026-12-03T08:00:00Z",cutoff="2026-12-03T23:00:00Z",actual_lead_minutes=960,winner_correct=None)
    return {
        "schema":pub.SCHEMA,"source_digest":pub.SOURCE_BOARD_SHA,
        "source_asof":"2026-12-03T07:40:02.809797Z",
        "forecast_completed":"2026-12-03T08:07:51Z","forecast_projected":"2026-12-03T20:20:00Z",
        "window":["2026-12-03","2026-12-10"],"manifest_count":2,"completed_count":1,
        "schedule_gap_notice":"Fixture only.","provider_gaps":{"DraftKings":"Missing","Polymarket":"Missing"},
        "availability_gap":"Missing current context.","preparation":copy.deepcopy(pub.PREPARATION),
        "performance":[{"horizon_minutes":60,"lane":"ALL_AVAILABLE_LOCKED_FORECASTS_REPLAY_INCLUDED","settled":1,"correct":1,"accuracy":1.0,"expected_completed_games":1,"missing_completed_games":0}],
        "side_performance":[{"horizon_minutes":60,"target":"spread","settled":0,"correct":0,"accuracy":None,"full_completed_game_denominator":1,"missing_completed_games":1}],
        "games":[g,u],
    }

class PublicationInvariants(unittest.TestCase):
    def test_named_polymarket_quotes_are_not_raw_outcome_probabilities(self):
        d=fixture(); before=copy.deepcopy(d["games"][1]["forecasts"])
        row={"game_id":"fixture-future","provider":"POLYMARKET_US","market_id":"invented-public-fixture",
            "market_type":"basketball_team_full_game_winner","observed_at_utc":"2026-12-03T13:00:00Z",
            "current_context_only":True,"incorporated_into_frozen_forecasts":False,
            "primary_historical_grading_eligible":False,"model_probability_at_observed_line":None,
            "raw_outcome_prices_are_not_assumed_to_be_complementary_outcome_probabilities":True,
            "outcome_prices_raw":"[0.20,0.21]",
            "side_quotes":[{"team_name":"Boston Celtics","team_ordering":"away","quote":{"currency":"USD","value":"0.21"}},
                           {"team_name":"Atlanta Hawks","team_ordering":"home","quote":{"currency":"USD","value":"0.80"}}]}
        context={"schema":"public.nba.r14.current_market_context.reconciled.v1","new_fits":0,"new_inference_calls":0,
            "frozen_forecasts_changed":False,"historical_market_prices_changed":False,"observed_at_utc":"2026-12-03T12:00:00Z","rows":[row]}
        attach_market_context(d,context,"b"*64)
        selected=d["games"][1]["current_markets"][0]
        self.assertEqual([s["quote"] for s in selected["side_quotes"]],[0.21,0.8])
        self.assertEqual(selected["type"],"winner")
        self.assertEqual(d["games"][1]["forecasts"],before)
        self.assertNotIn("outcome_prices_raw",json.dumps(selected))
        self.assertEqual(d["current_market_context"]["observed_at_utc"],row["observed_at_utc"])
        for key,value in [("team_name","Chicago Bulls"),("team_ordering","other")]:
            bad=copy.deepcopy(context);bad["rows"][0]["side_quotes"][0][key]=value
            with self.assertRaises(ValueError):
                attach_market_context(fixture(),bad,"b"*64)

    def test_current_injury_is_separate_and_exact_game_bound(self):
        d=fixture(); before=copy.deepcopy(d["games"][1]["forecasts"])
        injury={"schema":"public.nba.current_injury_context.v2","frozen_board_fingerprint":pub.SOURCE_BOARD_SHA,
            "current_context_only":True,"incorporated_into_frozen_forecasts":False,"forecast_values_changed":False,
            "new_fits":0,"new_inference_calls":0,"game_count":1,"player_status_count":0,
            "report_at_utc":"2026-12-03T12:00:00Z","observed_at_utc":"2026-12-03T13:00:00Z",
            "games":[{"game_id":"fixture-future","away":"Boston Celtics","home":"Atlanta Hawks","pacific_date":"2026-12-03",
                "current_context_only":True,"incorporated_into_frozen_forecasts":False,
                "report_at_utc":"2026-12-03T12:00:00Z","observed_at_utc":"2026-12-03T13:00:00Z",
                "source_url":"https://ak-static.cms.nba.com/referee/injury/fixture.pdf","team_report_status":{"BOS":"NOT_YET_SUBMITTED"},"players":[]}]}
        attach_injury_context(d,injury,"a"*64)
        self.assertEqual(d["games"][1]["forecasts"],before)
        self.assertEqual(d["games"][1]["availability"]["team_report_status"]["BOS"],"NOT_YET_SUBMITTED")
        for field,value in [("home","Brooklyn Nets"),("report_at_utc","2026-12-04T13:00:00Z"),("source_url","https://nba.com.evil.test/a")]:
            bad=copy.deepcopy(injury);bad["games"][0][field]=value
            with self.assertRaises(ValueError):
                attach_injury_context(fixture(),bad,"a"*64)

    def test_exact_input_bytes_required(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"data.json";p.write_text("{}")
            self.assertEqual(pub.read_json(p,hashlib.sha256(b"{}").hexdigest()),{})
            with self.assertRaisesRegex(ValueError,"PUBLIC_INPUT_HASH"):
                pub.read_json(p,"0"*64)

    def test_declared_census_and_duplicate_ids_fail_closed(self):
        d=fixture();self.assertEqual(pub.validate_data(d,1)["completed_games"],1)
        d["games"][1]["id"]=d["games"][0]["id"]
        with self.assertRaisesRegex(ValueError,"DUPLICATED"):
            pub.validate_data(d,1)

    def test_numeric_display_and_result_injection_refused(self):
        for kind in ("display","result","missing"):
            d=fixture()
            if kind=="display":
                d["games"][0]["forecasts"]["60"]["display"]["total"]="<svg onload=alert(1)>"
            elif kind=="result":
                d["games"][0]["actual_home"]="<img>"
            else:
                d["performance"][0]["missing_completed_games"]="<img>"
            with self.assertRaises(ValueError):
                pub.validate_data(d,1)

    def test_only_official_https_schedule_links(self):
        for url in ("javascript:alert(1)","https://nba.com.evil.test/","https://a@www.nba.com/games"):
            d=fixture();d["games"][0]["source_url"]=url
            with self.assertRaisesRegex(ValueError,"UNTRUSTED_PUBLIC"):
                pub.validate_data(d,1)

    def test_saved_as_issued_clock_order(self):
        d=fixture();f=d["games"][0]["forecasts"]["60"]
        f.update(lane="SAVED_AS_ISSUED",issued="2026-12-03T01:00:00Z",computed="2026-12-03T01:00:00Z")
        with self.assertRaisesRegex(ValueError,"AS_ISSUED_CLOCK_ORDER"):
            pub.validate_data(d,1)

    def test_side_metric_lane_is_unique(self):
        d=fixture();d["side_performance"].append(copy.deepcopy(d["side_performance"][0]))
        with self.assertRaisesRegex(ValueError,"AMBIGUOUS_SIDE"):
            pub.validate_data(d,1)

    def test_no_side_condition_retains_yes_proposition(self):
        self.assertEqual(pub.condition({"side":"NO","variable":"total","operator":"gt","strike":220.5},fixture()["games"][0]),"NO on total > 220.5")
        self.assertEqual(pub.condition({"side":"YES","yes_label":"Atlanta wins"},fixture()["games"][0]),"YES on Atlanta wins")

    def test_no_graded_total_is_not_zero_percent_accuracy(self):
        d=fixture();d["side_performance"][0]["accuracy"]=0.0
        with self.assertRaisesRegex(ValueError,"EMPTY_COHORT"):
            pub.validate_data(d,1)

    def test_static_build_preserves_prior_edition_and_aggregate(self):
        d=fixture();d["games"][0]["away"]="</script><img src=x onerror=alert(1)>"
        with tempfile.TemporaryDirectory() as td:
            root=Path(td);(root/"index.html").write_text("prior-index")
            (root/"preparation_status.json").write_text('{"prior":"verified status"}')
            out=pub.build(d,root,"2026-12-03T21:00:00Z",1)
            self.assertEqual((root/"history_r13_20261203.html").read_text(),"prior-index")
            self.assertEqual(json.loads((root/"frontier.json").read_text())["performance"],d["performance"])
            page=(root/"index.html").read_text()
            self.assertNotIn("</script><img",page)
            self.assertIn("\\u003c/script",page)
            self.assertEqual(out["upcoming_individual_cards"],1)
            cards=json.loads((root/"graphics/r14/manifest.json").read_text())
            self.assertEqual(cards["card_count"],2)
            self.assertEqual(cards["individual_game_count"],1)
            self.assertEqual((cards["width"],cards["height"]),(1080,1920))
            for row in cards["cards"]:
                for ext,ref in row["artifacts"].items():
                    raw=(root/"graphics/r14"/(row["file"]+"."+ext)).read_bytes()
                    self.assertEqual(hashlib.sha256(raw).hexdigest(),ref["sha256"])
            self.assertEqual(json.loads((root/"preparation_status.json").read_text())["prior_status_snapshot"],{"prior":"verified status"})

if __name__=="__main__":
    unittest.main()

