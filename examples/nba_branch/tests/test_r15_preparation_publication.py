"""Keep R15 preparation, scientific recovery, clocks and public boundaries distinct."""
from copy import deepcopy
from datetime import datetime
import hashlib
import json
import re
import unittest

from examples.nba_branch import build_r15_preparation as report


class R15PreparationPublicationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = (report.FOLDER / "status.json").read_bytes()
        cls.data = json.loads(cls.raw)
        cls.html = (report.FOLDER / "index.html").read_text()

    def test_generated_page_and_current_copies_have_identical_evidence(self):
        self.assertEqual(self.html, report.rendered(self.data))
        embedded = re.search(r'<script id="r15-status" type="application/json">(.*?)</script>', self.html, re.S)
        self.assertIsNotNone(embedded)
        self.assertEqual(json.loads(embedded.group(1)), self.data)
        for path in ("docs/nba/frontier/preparation_status.json", "tracks/nba/reports/b120_r15_preparation_status.json"):
            self.assertEqual((report.ROOT / path).read_bytes(), self.raw)
        self.assertNotRegex(self.html, r'<script\b[^>]*\bsrc=')

    def test_all_registered_stages_and_substages_are_visible(self):
        self.assertEqual(len(re.findall(r'<details class="stage"', self.html)), 12)
        self.assertEqual(len(re.findall(r'<li data-substage=', self.html)), 62)
        for stage in self.data["campaign"]["stages"]:
            self.assertIn(report.text(stage["label"]), self.html)
            for substage in stage["substages"]:
                self.assertIn(report.text(substage["label"]), self.html)

    def test_release_package_and_page_clocks_cannot_be_conflated(self):
        release = self.data["prepared_release"]
        self.assertEqual(release["as_of_scope"], "RELEASE_QUALIFICATION_ONLY_NOT_PACKAGE_OR_LIVE_OWNER_STATUS")
        self.assertEqual(release["live_owner_execution_status"], "NOT_OBSERVED_BY_THIS_PUBLICATION")
        clocks = [release["as_of_pacific"], self.data["release_integrity"]["verification_completed_after_utc"],
                  self.data["publication"]["assembled_at_utc"]]
        clocks = [datetime.fromisoformat(v.replace("Z", "+00:00")) for v in clocks]
        self.assertLess(clocks[0], clocks[1])
        self.assertLess(clocks[1], clocks[2])
        self.assertIn("No main launch by preparer", self.html)
        self.assertIn("owner activity after delivery is not observed here", self.html.lower())
        self.assertIn("after 6:34 p.m.", self.html)

    def test_preparation_cannot_promote_main_execution_or_champions(self):
        mutations = [
            ("prepared_release", "main_campaign_launched_at_release", True),
            ("prepared_release", "live_owner_execution_status", "NOT_RUNNING"),
            ("publication", "live_owner_execution_status_observed", True),
            ("publication", "new_forecast_or_champion_claims", True),
            ("forecast_publication", "new_r15_forecast_board_verified_by_preparation", True),
        ]
        for group, key, value in mutations:
            with self.subTest(group=group, key=key):
                data = deepcopy(self.data)
                data[group][key] = value
                with self.assertRaises(ValueError):
                    report.validate(data)

    def test_native_test_catalog_cannot_shrink_or_skip(self):
        for key, value in (("tests", 2122), ("modules", 162), ("skipped", 1), ("errors", 1)):
            data = deepcopy(self.data)
            data["qualification"]["full_native_engineering"][key] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                report.validate(data)

    def test_registered_work_cannot_be_hidden_or_marked_complete(self):
        for mutation in ("missing_stage", "missing_substage", "completed_stage"):
            data = deepcopy(self.data)
            stages = data["campaign"]["stages"]
            if mutation == "missing_stage":
                stages.pop()
            elif mutation == "missing_substage":
                stages[0]["substages"].pop()
            else:
                stages[0]["status"] = "COMPLETED"
            with self.subTest(mutation=mutation), self.assertRaises(ValueError):
                report.validate(data)

    def test_binary_settlement_and_selection_boundaries_fail_closed(self):
        for key, value in (("canonical_current_outcome_selection_allowed", True),
                           ("weight_changes_refit_estimators", True),
                           ("binary_pushes_or_abstention_allowed", True),
                           ("authentic_contracts_required", False),
                           ("accuracy_target_established", True)):
            data = deepcopy(self.data)
            data["scientific_policy"][key] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                report.validate(data)

    def test_fit_reuse_and_partial_recovery_counts_are_not_promotions(self):
        data = deepcopy(self.data)
        data["qualification"]["warm_recovery"]["new_estimator_fits"] = 1
        with self.assertRaises(ValueError):
            report.validate(data)
        data = deepcopy(self.data)
        data["latest_actual_owner_execution"]["completed_tasks"] = 40
        with self.assertRaises(ValueError):
            report.validate(data)
        data = deepcopy(self.data)
        data["recovery_authorities"]["latest_verified_packaged_scientific_return"] = "R15"
        with self.assertRaises(ValueError):
            report.validate(data)

    def test_private_model_fields_and_runtime_locations_are_rejected(self):
        for value in ({"candidate_id": "private"}, {"note": "s3://private-bucket/key"},
                      {"selected_features": ["private"]}, {"model_path": "/home/owner/model"}):
            data = deepcopy(self.data)
            data["extra"] = value
            with self.subTest(value=value), self.assertRaises(ValueError):
                report.rendered(data)

    def test_previous_status_and_forecast_payloads_remain_byte_identical(self):
        pins = {
            "docs/nba/frontier/r14_preparation_status.json": "216df34588d3b9fd7e4b697362e0f681bb4d62e772943272033d5fd11f313ddf",
            "docs/nba/frontier/frontier.json": "3e76e136ee6abd468c796861bad0fcc29e0c4b2ef045a9ccbd9bdebe1c267245",
            "docs/nba/current-r13/projection.json": "8a4e6426f3ddf06d1c4c3c39db12892887803c81cb2ad61b5e8399fa0b5f136c",
            "docs/nba/current-r13/projection_validation.json": "2a7957e384c0e46be608d25a855d08bc7f07e9cf85ac2435a39451179f918d97",
            "docs/nba/frontier/r14/frontier.json": "6ec2e6ae5b061187bc336ec8c2962d7fe004d0557340bafd8fc1df084f5b6ab3",
            "tracks/nba/current/board.json.gz": "66d1aa0a7eed6e6dd4a67bd1989853d11626e21ca1b6bd2575d39a463996cafe",
        }
        for name, expected in pins.items():
            with self.subTest(name=name):
                self.assertEqual(hashlib.sha256((report.ROOT / name).read_bytes()).hexdigest(), expected)

    def test_manifest_member_is_separate_from_pinned_payloads(self):
        integrity = self.data["release_integrity"]
        self.assertEqual((integrity["zip_members"], integrity["manifest_pinned_files"]), (834, 833))
        data = deepcopy(self.data)
        data["release_integrity"]["zip_members"] = 833
        with self.assertRaises(ValueError):
            report.validate(data)


if __name__ == "__main__":
    unittest.main()
