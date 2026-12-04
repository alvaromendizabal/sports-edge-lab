"""Protect recovered R13 identities, outcome joins, missingness and source clocks."""
import hashlib
import json
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[3]
FOLDER = ROOT / "docs/nba/current-r13"


class RecoveredR13BoardTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = (FOLDER / "projection.json").read_bytes()
        cls.data = json.loads(cls.raw)
        cls.receipt = json.loads((FOLDER / "projection_validation.json").read_text())
        cls.html = (FOLDER / "index.html").read_text()

    def test_complete_population_and_separate_unresolved_future_identities(self):
        d = self.data
        self.assertEqual(len(d["full_manifest"]), 1226)
        self.assertEqual(len({g["game_id"] for g in d["full_manifest"]}), 1226)
        self.assertEqual(sum(g["completed"] for g in d["full_manifest"]), 321)
        self.assertEqual(len(d["games"]), 339)
        self.assertEqual(sum(g["completed"] for g in d["games"]), 321)
        manifest = {g["game_id"]: g for g in d["full_manifest"]}
        self.assertEqual({g["game_id"] for g in d["games"] if g["completed"]},
                         {g["game_id"] for g in d["full_manifest"] if g["completed"]})
        for game in d["games"]:
            for key in ("home_team", "away_team", "tip_at_utc", "completed", "phase"):
                self.assertEqual(game[key], manifest[game["game_id"]][key])
            self.assertEqual(set(game["horizons"]), {"60", "120", "1440", "4320"})
        self.assertFalse(d["future_schedule_completeness_proved"])
        pending = d["unresolved_upcoming_fixtures"]
        self.assertEqual({g["game_id"] for g in pending}, {"0022601229", "0022601230"})
        self.assertTrue(all(g["game_id"] not in manifest for g in pending))
        for game in pending:
            self.assertFalse(game["forecast_eligible"])
            self.assertIsNone(game["home_team"])
            self.assertIsNone(game["away_team"])
            self.assertIsNone(game["reliable_tip_at_utc"])

    def test_reconstruction_exposure_and_original_clocks_survive_every_row(self):
        d = self.data
        self.assertFalse(d["as_issued_forecasts"])
        self.assertEqual(d["new_model_fits_performed_for_projection"], 0)
        self.assertEqual(d["new_provider_requests_performed_for_projection"], 0)
        for game in d["games"]:
            for row in game["horizons"].values():
                self.assertIsNone(row["forecast_issued_at_utc"])
                self.assertTrue(row["prior_test_exposure"])
                self.assertEqual(row["source_clock_lane"],
                                 "RECONSTRUCTED_CAUSAL_NOT_ORIGINAL_HISTORICAL_ISSUE")
                self.assertTrue(row["nominal_cutoff_at_utc"])
                for model in row["models"].values():
                    self.assertEqual(set(model), {"public_role_alias", "coarse_family", "deployment_status"})
                    self.assertEqual(model["deployment_status"], "RESEARCH_ONLY")

    def test_actual_outcomes_grade_saved_winner_labels_without_numeric_reselection(self):
        for horizon in ("60", "120", "1440", "4320"):
            correct = 0
            for game in self.data["games"]:
                row = game["horizons"][horizon]
                if not game["completed"]:
                    self.assertIsNone(game["actual_home_score"])
                    self.assertIsNone(game["actual_away_score"])
                    self.assertIsNone(row["winner_correct"])
                    continue
                self.assertIsInstance(game["actual_home_score"], int)
                self.assertIsInstance(game["actual_away_score"], int)
                self.assertNotEqual(game["actual_home_score"], game["actual_away_score"])
                winner = game["home_team"] if game["actual_home_score"] > game["actual_away_score"] else game["away_team"]
                self.assertEqual(game["actual_winner"], winner)
                grade = int(row["predicted_winner"] == winner)
                self.assertEqual(row["winner_correct"], grade)
                correct += grade
            aggregate = self.data["public_performance"][horizon]["winner"]
            self.assertEqual(aggregate, {"correct": correct, "graded": 321, "missing": 0})

    def test_primary_market_denominators_no_pushes_and_missing_grades(self):
        for horizon in ("60", "120", "1440", "4320"):
            for target in ("spread", "total"):
                available = graded = correct = 0
                variables = {"home_margin", "away_margin"} if target == "spread" else {"total"}
                for game in self.data["games"]:
                    row = game["horizons"][horizon]
                    contracts = [c for c in row["contracts"] if c["primary_strike"] and c["variable"] in variables]
                    self.assertLessEqual(len(contracts), 1)
                    for c in row["contracts"]:
                        self.assertIn(c["most_probable_side"], ("YES", "NO"))
                        self.assertIsNotNone(c["strike"])
                        self.assertIn(c["correct"], (None, 0, 1))
                        self.assertFalse(c.get("admission", {}).get("price_qualified", False))
                        self.assertEqual(c["observed_prices"]["fee_status"], "EXACT_FEE_UNQUALIFIED_NET_RETURN_WITHHELD")
                        self.assertLessEqual(c["observed_at_utc"][:19], "2026-12-02T19:20:00")
                    if not game["completed"] or not contracts:
                        continue
                    available += 1
                    c = contracts[0]
                    if c["correct"] in (0, 1):
                        graded += 1
                        correct += c["correct"]
                        self.assertFalse(c["settlement"]["half_credit_used"])
                aggregate = self.data["public_performance"][horizon][target]
                self.assertEqual({k:v for k,v in aggregate.items() if k != "score_derived"},
                                 {"contract_available": available, "graded": graded,
                                  "correct": correct, "missing": 321 - graded})
                reconstructed = []
                for game in self.data["games"]:
                    if not game["completed"]:
                        continue
                    for contract in game["horizons"][horizon]["contracts"]:
                        if not contract["primary_strike"] or contract["variable"] not in variables:
                            continue
                        grade = contract.get("reconstructed_score_grading")
                        self.assertIsNotNone(grade)
                        self.assertFalse(grade["new_venue_settlement_verification_claimed"])
                        self.assertFalse(grade["half_credit_used"])
                        observed = game["actual_home_score"] - game["actual_away_score"]
                        if contract["variable"] == "away_margin":
                            observed = -observed
                        if contract["variable"] == "total":
                            observed = game["actual_home_score"] + game["actual_away_score"]
                        self.assertEqual(grade["observed_integer_value"], observed)
                        self.assertEqual(contract["operator"], "gt")
                        yes = int(observed > contract["strike"])
                        self.assertEqual(grade["yes_outcome"], yes)
                        chosen = yes if contract["most_probable_side"] == "YES" else 1 - yes
                        self.assertEqual(grade["chosen_side_correct"], chosen)
                        reconstructed.append(chosen)
                self.assertEqual(aggregate["score_derived"], {
                    "contract_available": available, "graded": len(reconstructed),
                    "correct": sum(reconstructed), "missing": 321-len(reconstructed),
                    "new_venue_settlement_verification_claimed": False})

    def test_missing_context_is_not_replaced_by_old_or_invented_data(self):
        self.assertFalse((FOLDER / "share-cards/upcoming.json").exists(),
                         "Full-precision rendering inputs belong in the private package")
        self.assertFalse((FOLDER / "share-cards/generate_cards.py").exists())
        review = json.loads((FOLDER / "share-cards/REVIEW.json").read_text())
        self.assertFalse(review["checks"]["full_precision_source_files_publicly_published"])
        for item in review["files"]:
            raw = (FOLDER / "share-cards" / item["path"]).read_bytes()
            self.assertEqual(hashlib.sha256(raw).hexdigest(), item["sha256"])
        for game in self.data["games"]:
            for key in ("venue", "availability", "expected_lineups", "rest_and_fatigue", "draftkings", "polymarket"):
                self.assertIsNone(game[key], (game["game_id"], key))
        forbidden = {"candidate_id", "recipe_id", "model_path", "hyperparameters", "coefficients",
                     "feature_names", "feature_columns", "calibration_weights", "source_evidence_reference"}
        def visit(value):
            if isinstance(value, dict):
                self.assertFalse(set(value).intersection(forbidden))
                for child in value.values():
                    visit(child)
            elif isinstance(value, list):
                for child in value:
                    visit(child)
            elif isinstance(value, str):
                self.assertNotRegex(value, r"s3://|/home/sagemaker-user|560403859723|\.pyz\b|AKIA[A-Z0-9]{16}")
        visit(self.data)

    def test_standalone_transport_and_evidence_pin(self):
        self.assertEqual(hashlib.sha256(self.raw).hexdigest(), self.receipt["public_projection_sha256"])
        embedded = re.search(r'<script id="r13-data" type="application/json">(.*?)</script>', self.html, re.S)
        self.assertIsNotNone(embedded)
        self.assertEqual(json.loads(embedded.group(1)), self.data)
        self.assertNotRegex(self.html, r'<script\b[^>]*\bsrc=')
        self.assertRegex(self.html, r'\[hidden\]\s*\{\s*display:none!important')
        self.assertIn("R14 · qualified, not launched", self.html)
        self.assertIn("future schedule completeness not proved", self.html)
        self.assertIn("./share-cards/index.html", self.html)
        self.assertTrue((FOLDER / "share-cards/index.html").is_file())


if __name__ == "__main__":
    unittest.main()
