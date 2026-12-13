"""Invented-fixture checks for the public binary-contract presentation boundary."""
from copy import deepcopy
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import runpy
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "examples/fbs_contracts/spread_totals"
sys.path.insert(0, str(MODULE))
from build_board import build, probability_rank, return_rank, point_baseline_rows, validate
from render_phone_cards import render, science_sha
import export_site


def fixture():
    clocks = {"generated_at": "2026-11-25T22:00:00Z", "forecast_as_of": "2026-11-25T21:00:00Z",
              "market_as_of": None, "forecast_horizon": "INVENTED TEST FIXTURE"}
    game = {"game_id": "invented-1", "home": "Home Example", "away": "Away Example",
            "kickoff_utc": "2026-11-28T22:00:00Z", "status": "scheduled", "is_current_week": True,
            "winner": {"home_probability": .67, "model": "P06", "calibration_status": "fitted_component_blend"},
            "margin": {"home_minus_away": 3.2, "model": "P03"},
            "total": {"points": 49.5, "model": "P05"}, "forecast_kind": "INVENTED_FIXTURE_ONLY",
            "forecast_as_of": clocks["forecast_as_of"], "nominal_cutoff_utc": "2026-11-28T21:00:00Z",
            "forecast_horizon": "Invented fixture", "original_issued": False}
    second = deepcopy(game)
    second.update(game_id="invented-2", home="Other Home", away="Other Away")
    base = {"contract_id": "invented-contract-1", "game_id": "invented-1", "market": "spread",
            "source": "Kalshi", "proposition": "Home Example wins by more than 7 points",
            "operator": ">", "strike": 7, "basis": "home_margin", "period": "Full game",
            "terms_summary": "Invented fixture. Includes overtime; void when fixture cancellation applies.",
            "source_url": None, "equality_settles": "NO", "settlement_status": "pending", "model": "P01",
            "forecast_as_of": clocks["forecast_as_of"], "observed_at": "2026-11-25T20:59:00Z",
            "forecast_horizon": "Invented fixture", "probability_qualified": True,
            "p_yes": .4, "p_no": .6, "integer_mass_preserved": True, "orientation_checked": True,
            "monotonicity_checked": True, "comparable_group": "invented-same-distribution",
            "most_probable_side": "NO", "primary_for_game": True, "best_return_side": "YES",
            "sides": {"YES": {"executable_price": .3, "executable_at_observation": True,
                              "observed_at": "2026-11-25T20:59:00Z", "fee_per_contract": .01,
                              "fees_qualified": True, "expected_net_per_contract": .09,
                              "return_method": "Invented fixture: one-dollar payout less price and fee"},
                      "NO": {"executable_price": .7, "executable_at_observation": True,
                             "observed_at": "2026-11-25T20:59:00Z", "fee_per_contract": .01,
                             "fees_qualified": True, "expected_net_per_contract": -.11,
                             "return_method": "Invented fixture: one-dollar payout less price and fee"}}}
    alternate = deepcopy(base)
    alternate.update(contract_id="invented-contract-2", proposition="Home Example wins by more than 10 points",
                     strike=10, p_yes=.3, p_no=.7, primary_for_game=False, sides={}, best_return_side=None)
    return {"schema": "fbs.spread-totals.public-board.v1", "owner": "fbs", "product": "Spread & Totals",
            "release": {"label": "FIXTURE", "status": "Test only", "new_model_fits": 0}, "clocks": clocks,
            "selection": {"validation_seasons": [2024, 2025], "test_season": 2026, "primary_weights": [.5, .5],
                          "test_used_for_selection": False, "training_year_reweighting": False,
                          "primary_strike_rule": "Invented fixture: predeclared first observed strike, no outcome use."},
            "population": {"manifest_games": 2, "current_week_games": 2},
            "models": {a: {"name": "Invented model", "family": "Fixture", "role": "Fixture"}
                       for a in ["P01", "P03", "P05", "P06"]},
            "games": [game, second], "contracts": [base, alternate],
            "missing_inputs": [{"game_id": "invented-2", "market": "spread", "code": "NO_OBSERVATION",
                                "detail": "Invented test fixture has no observed contract."}],
            "performance": [], "provenance": [],
            "publication": {"source_state": "Invented fixture", "deployment_state": "Not deployed",
                            "graphics_status_label": "INVENTED FIXTURE · not a forecast"}}


class PublicBoardTests(unittest.TestCase):
    def rejected(self, change, message):
        data = fixture()
        change(data)
        with self.assertRaisesRegex(ValueError, message):
            validate(data)

    def test_full_population_and_distinct_ranking_criteria(self):
        d = validate(fixture())
        self.assertEqual(len(d["games"]), 2)
        self.assertEqual(probability_rank(d, "spread")[0]["most_probable_side"], "NO")
        self.assertEqual(return_rank(d, "spread")[0]["best_return_side"], "YES")
        self.assertEqual(len(probability_rank(d, "spread")), 1)
        self.assertEqual(len(d["contracts"]), 2)

    def test_negative_zero_cannot_break_exact_json_download(self):
        self.rejected(lambda d: d["games"][0]["margin"].update(home_minus_away=-0.0), "negative zero")
        d = fixture()
        d["games"][0]["margin"]["home_minus_away"] = 0.0
        validate(d)

    def test_no_manifest_shrink(self):
        self.rejected(lambda d: d["games"].pop(), "manifest denominator")

    def test_strict_equality_reaches_no(self):
        self.rejected(lambda d: d["contracts"][0].update(equality_settles="YES"), "equality must follow")

    def test_inclusive_equality_reaches_yes(self):
        d = fixture()
        d["contracts"][0].update(operator=">=", equality_settles="YES")
        validate(d)

    def test_no_half_credit_or_noncomplementary_probabilities(self):
        self.rejected(lambda d: d["contracts"][0].update(p_no=.55), "must be complements")

    def test_adjacent_strikes_cannot_reverse_monotonicity(self):
        self.rejected(lambda d: d["contracts"][1].update(p_yes=.45, p_no=.55), "tail probability increases")

    def test_orientation_is_required(self):
        self.rejected(lambda d: d["contracts"][0].update(orientation_checked=False), "orientation and monotonicity")

    def test_total_cannot_use_team_margin_basis(self):
        self.rejected(lambda d: d["contracts"][0].update(market="total"), "orientation mismatch")

    def test_only_yes_no_are_offered(self):
        self.rejected(lambda d: d["contracts"][0].update(most_probable_side="PUSH"), "only YES or NO")

    def test_unqualified_probability_is_not_published(self):
        self.rejected(lambda d: d["contracts"][0].update(probability_qualified=False), "unqualified probability")

    def test_price_and_fees_are_required_for_net_return(self):
        self.rejected(lambda d: d["contracts"][0]["sides"]["YES"].update(fees_qualified=False), "lacks fees")
        self.rejected(lambda d: d["contracts"][0]["sides"]["YES"].update(executable_at_observation=False), "executability")

    def test_pending_or_void_is_not_a_ranked_selection(self):
        d = fixture()
        d["contracts"][0]["settlement_status"] = "void"
        self.assertEqual(probability_rank(d, "spread"), [])

    def test_exceptional_fair_price_does_not_become_a_binary_selection(self):
        d = fixture()
        d["contracts"][0]["settlement_status"] = "fair_price"
        validate(d)
        self.assertEqual(probability_rank(d, "spread"), [])
        self.assertEqual(return_rank(d, "spread"), [])

    def test_net_return_must_match_the_quoted_side_and_fee(self):
        self.rejected(lambda d: d["contracts"][0]["sides"]["YES"].update(expected_net_per_contract=.9),
                      "net return disagrees")

    def test_stale_observed_ask_is_not_executable_or_priced_profit(self):
        d = fixture()
        d["contracts"][0]["sides"]["YES"] = {
            "observed_ask_price": .3, "observed_ask_at": "2026-11-25T18:00:00Z",
            "observed_ask_status": "STALE", "executable_price": None,
            "expected_net_per_contract": None, "fees_qualified": False,
        }
        d["contracts"][0]["best_return_side"] = None
        validate(d)
        d["contracts"][0]["sides"]["YES"].update(executable_price=.3, executable_at_observation=True,
                                                       observed_at="2026-11-25T18:00:00Z")
        with self.assertRaisesRegex(ValueError, "stale or closed"):
            validate(d)

    def test_point_baseline_is_distinct_from_binary_probability(self):
        d = fixture()
        for c in d["contracts"]:
            c.update(probability_qualified=False, p_yes=None, p_no=None, most_probable_side=None,
                     gap_reason="Integer-mass fit not executed", sides={}, best_return_side=None)
        d["contracts"][0].update(point_baseline_side="NO", point_baseline_model="P03",
                                 point_baseline_value=7, point_baseline_comparison_checked=True)
        validate(d)
        self.assertEqual(probability_rank(d, "spread"), [])
        self.assertEqual(len(point_baseline_rows(d, "spread")), 1)
        with tempfile.TemporaryDirectory() as t:
            result = render(d, Path(t))
            self.assertEqual([p["kind"] for p in result["pages"]], ["all_games", "spread_point_baseline"])
        d["contracts"][0]["point_baseline_side"] = "YES"
        with self.assertRaisesRegex(ValueError, "point baseline violates"):
            validate(d)

    def test_source_coverage_preserves_denominators_and_does_not_become_a_benchmark(self):
        d = fixture()
        d["source_coverage"] = [{"provider": "The Odds API", "bookmaker": "invented_book", "season": 2026,
            "target": "margin", "horizon": "CURRENT_OBSERVATION_NOT_CANONICAL_T60",
            "observed_at": d["clocks"]["forecast_as_of"], "received_rows": 1, "qualified_rows": 1,
            "qualified_game_count": 1, "manifest_games": 2, "weekly_game_count": 1,
            "weekly_manifest_games": 2, "gap_counts": {},
            "benchmark_status": "CURRENT_REFERENCE_ONLY_NO_SCORED_COMPARISON"}]
        validate(d)
        d["source_coverage"][0]["manifest_games"] = 1
        with self.assertRaisesRegex(ValueError, "coverage denominator cannot shrink"):
            validate(d)
        d["source_coverage"][0].update(manifest_games=2, benchmark_status="HISTORICAL_PERFORMANCE")
        with self.assertRaisesRegex(ValueError, "historical scored comparison"):
            validate(d)

    def test_no_test_selection_or_training_weight_sweep(self):
        self.rejected(lambda d: d["selection"].update(test_used_for_selection=True), "test selection")
        self.rejected(lambda d: d["selection"].update(training_year_reweighting=True), "training reweighting")

    def test_prepared_2026_selected_branch_cannot_relabel_forecasts_or_credit_fits(self):
        d = fixture()
        previous = deepcopy(d["games"])
        d["release"]["next_research"] = {
            "release": "V118", "status": "PREPARED_AWAITING_OWNER_LAUNCH", "scope": ["margin", "total"],
            "training_seasons": [2024, 2025], "selection_season": 2026,
            "selection_regime": "2026_EXPOSED_VALIDATION", "prior_test_exposure_disclosed": True,
            "prospective_test": "Games after the launch-time cutoff only.",
            "forecast_snapshot_replaced": False, "new_fits_reported": 0, "new_calibrations_reported": 0,
            "campaign_summary": "Invented status fixture. No research execution.",
            "resource_policy": "Invented fixture.", "incumbent_comparison": "Same eligible observations.",
        }
        validate(d)
        self.assertEqual(d["games"], previous)
        self.assertEqual(d["selection"]["validation_seasons"], [2024, 2025])
        with tempfile.TemporaryDirectory() as t:
            rendered = render(d, Path(t))
            self.assertEqual(rendered["pages"][0]["kind"], "release_status")
            self.assertEqual(rendered["games_rendered"], 2)
        for key, value, message in [
            ("new_fits_reported", 1, "unexecuted fits"),
            ("forecast_snapshot_replaced", True, "cannot replace inherited"),
            ("prior_test_exposure_disclosed", False, "disclose prior exposure"),
        ]:
            changed = deepcopy(d)
            changed["release"]["next_research"][key] = value
            with self.assertRaisesRegex(ValueError, message):
                validate(changed)

    def test_private_path_and_model_recipe_are_rejected(self):
        self.rejected(lambda d: d["provenance"].append({"label": "s3://private/bucket"}), "private material")
        self.rejected(lambda d: d["models"]["P06"].update(feature_names=["private_transform"]), "public scope")

    def test_prepared_weather_cannot_claim_execution_or_roof_certainty(self):
        d = fixture()
        d["release"]["next_research"] = {
            "release": "V120", "status": "PREPARED_AWAITING_OWNER_LAUNCH", "scope": ["margin", "total"],
            "training_seasons": [2024, 2025], "selection_season": 2026,
            "selection_regime": "2026_EXPOSED_VALIDATION", "prior_test_exposure_disclosed": True,
            "prospective_test": "Invented future cutoff.", "forecast_snapshot_replaced": False,
            "new_fits_reported": 0, "new_calibrations_reported": 0,
            "campaign_summary": "Invented prepared weather branch.",
            "weather_campaign": {"status": "REGISTERED_NOT_EXECUTED", "registered_base_fit_jobs": 48,
                "completed_base_fit_jobs": 0, "new_calibration_fits": 0, "forecast_rows_published": 0,
                "source_summary": "Archived forecasts keep their availability assumptions.",
                "roof_semantics": "Structural roof metadata does not prove actual retractable-roof position.",
                "comparison_scope": "Finite comparison on identical rows."}}
        validate(d)
        rendered = build(d)
        self.assertIn("Weather and stadium research", rendered)
        for key, value, message in (
            ("completed_base_fit_jobs", 1, "cannot claim fits or forecasts"),
            ("new_calibration_fits", 1, "cannot claim fits or forecasts"),
            ("forecast_rows_published", 1, "cannot claim fits or forecasts"),
            ("registered_base_fit_jobs", True, "finite job count"),
            ("roof_semantics", "", "qualifications required"),
            ("status", "COMPLETED", "must remain unexecuted"),
        ):
            changed = deepcopy(d)
            changed["release"]["next_research"]["weather_campaign"][key] = value
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, message):
                validate(changed)

    def test_saved_recovery_counts_cannot_claim_finished_science(self):
        d = fixture()
        d["release"]["recovery_audit"] = {
            "qualified_base_jobs": 10, "source_blocked_base_jobs": 2, "registered_base_jobs": 12,
            "saved_base_fit_states": 4, "saved_calibration_components": 8,
            "completed_prediction_partitions": 3, "saved_states_requiring_prediction_export": 1,
            "unfinished_attempts_without_commit": 1, "remaining_base_fits_if_unchanged": 6,
            "remaining_calibrations_if_unchanged": 12, "condition": "Invented fixture; identities must match.",
            "native_release_verified": True, "native_self_test_passed": True,
            "owner_run_launched_by_preparation": False, "scientific_callbacks_changed": False,
            "new_champions_selected": False, "fixes": ["Invented operational fixture."]}
        validate(d)
        for key, value, message in [
            ("completed_prediction_partitions", 4, "prediction partitions disagree"),
            ("remaining_base_fits_if_unchanged", 7, "remaining fit denominator"),
            ("source_blocked_base_jobs", 3, "blocked and qualified budgets"),
            ("new_champions_selected", True, "cannot imply a new execution or champion"),
            ("native_self_test_passed", False, "native readiness"),
        ]:
            changed = deepcopy(d)
            changed["release"]["recovery_audit"][key] = value
            with self.assertRaisesRegex(ValueError, message):
                validate(changed)

    def test_script_payload_is_escaped_and_no_runtime_fetch_exists(self):
        d = fixture()
        d["games"][0]["home"] = "</script><script>bad()</script>"
        rendered = build(d)
        self.assertNotIn("<script>bad()", rendered)
        self.assertIn("\\u003c/script>", rendered)
        self.assertNotIn("fetch(", rendered)

    def test_served_status_requires_exact_https_site_origin(self):
        template = (MODULE / "board.html.in").read_text()
        helper = re.search(r"function publicationDisplay\(\).*?(?=\nfunction model)", template, re.S).group()
        script = "const D={publication:{site_url:'https://fbs.example.test',deployment_state:'Source preparation only'}};let window={location:{}};" + helper + "\n" + """
const cases=[
 [{protocol:'http:',origin:'http://localhost:8000'},false],
 [{protocol:'https:',origin:'https://localhost'},false],
 [{protocol:'https:',origin:'https://fbs.example.test.attacker.invalid'},false],
 [{protocol:'http:',origin:'http://fbs.example.test'},false],
 [{protocol:'https:',origin:'https://fbs.example.test'},true]
];
for(const [location,served] of cases){window.location=location;const value=publicationDisplay();if(value.includes('being served here')!==served)throw new Error('Origin status mismatch');if(value.includes('version 49'))throw new Error('Invented deployment version');}
"""
        subprocess.run(["node", "-e", script], check=True, capture_output=True, text=True)

    def test_prepared_preface_does_not_weaken_historical_readme_guards(self):
        # Execute the real pinned historical guards, including their byte checks.
        guards = [
            ("071", "test_prior_landing_content_preserved_outside_latest_link"),
            ("072", "test_prior_landing_and_numerical_assets_remain_preserved"),
            ("090", "test_entire_pre_v090_readme_suffix_is_byte_preserved"),
            ("098", "test_complete_previous_landing_and_v097_assets_are_unchanged"),
            ("099", "test_previous_landing_and_all_v098_assets_are_byte_preserved"),
            ("101", "test_complete_preexisting_readme_is_preserved"),
            ("116", "test_entire_previous_fbs_readme_is_preserved"),
        ]
        read_text, read_bytes = Path.read_text, Path.read_bytes
        landing = ROOT / "docs/fbs/README.md"
        for version, method in guards:
            prior = runpy.run_path(str(ROOT / f"tests/test_fbs_v{version}_public.py"))
            classes = [value for value in prior.values() if isinstance(value, type)
                       and issubclass(value, unittest.TestCase) and hasattr(value, method)]
            self.assertEqual(len(classes), 1)
            check = getattr(classes[0](method), method)
            check()
            for mutation in (
                lambda raw: raw + b"\nUnexpected edit to historical owner evidence.\n",
                lambda raw: b"<!-- UNRECOGNIZED_PREFACE -->\n" + raw,
            ):
                def altered_text(path, *args, **kwargs):
                    text = read_text(path, *args, **kwargs)
                    return mutation(text.encode()).decode() if path == landing else text
                def altered_bytes(path, *args, **kwargs):
                    raw = read_bytes(path, *args, **kwargs)
                    return mutation(raw) if path == landing else raw
                with self.subTest(version=version, mutation=mutation), \
                        patch.object(Path, "read_text", altered_text), \
                        patch.object(Path, "read_bytes", altered_bytes):
                    with self.assertRaises(AssertionError):
                        check()

    def test_deterministic_phone_graphics_keep_all_game_ids(self):
        d = fixture()
        with tempfile.TemporaryDirectory() as t:
            result = render(d, Path(t))
            self.assertEqual(result["games_rendered"], 2)
            game_pages = [p for p in result["pages"] if p["kind"] == "all_games"]
            self.assertEqual(game_pages[0]["game_ids"], ["invented-1", "invented-2"])
            self.assertEqual(result["science_sha256"], science_sha(d))
            self.assertEqual(len(result["pages"]), 3)
            self.assertTrue(all(p["width"] == 1290 and p["height"] == 2796 for p in result["pages"]))
            self.assertTrue(all(p["text_runs"] for p in result["pages"]))


class ExactStaticExportTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.directory = Path(temporary.name)
        self.repo = self.directory / "invented-repository"
        self.repo.mkdir()
        self.output = self.directory / "export"
        self.helpers = self.repo / "examples/fbs_contracts/spread_totals"
        self.helpers.mkdir(parents=True)
        for name in ("build_board.py", "board.html.in", "export_site.py", "render_phone_cards.py"):
            (self.helpers / name).write_bytes((MODULE / name).read_bytes())
        self.public = self.repo / "docs/fbs"
        self.canonical = self.public / "spread-totals"
        (self.canonical / "graphics").mkdir(parents=True)
        self.prior_home = b'<!doctype html><a href="archive/index.html">Invented historical FBS homepage</a>'
        (self.public / "index.html").write_bytes(self.prior_home)
        (self.public / "archive").mkdir()
        (self.public / "archive/index.html").write_bytes(b'<!doctype html><p>Invented historical route.</p>')
        png = self.canonical / "graphics/invented_phone.png"
        Image.new("RGB", (1290, 2796), (8, 17, 31)).save(png)
        raw = png.read_bytes()
        data = fixture()
        data["graphics"] = {"science_sha256": science_sha(data), "scope": "week", "pages": [
            {"file": "graphics/invented_phone.png", "bytes": len(raw),
             "sha256": hashlib.sha256(raw).hexdigest(), "width": 1290, "height": 2796}]}
        (self.canonical / "board.json").write_text(json.dumps(data, indent=2) + "\n")
        (self.canonical / "index.html").write_text(build(data))
        (self.canonical / "terms.html").write_text(
            '<!doctype html><a href="https://github.com/alvaromendizabal/sports-edge-lab/tree/main/docs/fbs">Invented terms</a>')
        (self.canonical / "weekly.csv").write_bytes(b'game_id,status\ninvented-1,fixture\n')
        # This invented repository has one explicitly withheld fixture artifact.
        # Pin its exact bytes; never borrow the production exclusion inventory.
        excluded_path = "docs/fbs/invented-withheld-fixture.txt"
        excluded_raw = b"Invented fixture-only excluded export artifact.\n"
        (self.repo / excluded_path).write_bytes(excluded_raw)
        excluded_identity = {
            "git_blob_sha1": hashlib.sha1(
                b"blob " + str(len(excluded_raw)).encode() + b"\0" + excluded_raw
            ).hexdigest(),
            "bytes": len(excluded_raw),
        }
        (self.helpers / "public_export_exclusions.json").write_text(json.dumps({
            "schema": "FBS_STATIC_EXPORT_EXCLUDED_BLOBS_V1",
            "files": {excluded_path: excluded_identity},
        }, indent=2) + "\n")
        self._git("init", "--quiet")
        self.commit = self._commit()

    def _git(self, *args):
        return subprocess.run(["git", *args], cwd=self.repo, check=True,
                              capture_output=True).stdout

    def _commit(self):
        self._git("add", ".")
        self._git("-c", "user.name=Invented Export Fixture", "-c", "user.email=fixture@example.invalid",
                  "-c", "commit.gpgsign=false", "commit", "--quiet", "-m", "Invented export fixture")
        return self._git("rev-parse", "HEAD").decode().strip()

    def _export(self):
        with patch.object(export_site, "ROOT", self.repo), patch.object(export_site, "HERE", self.helpers), \
                patch.object(export_site, "EXCLUSIONS", self.helpers / "public_export_exclusions.json"):
            return export_site.export(self.commit, self.output)

    def test_small_relative_homepage_preserves_all_canonical_route_hashes(self):
        expected = {str(p.relative_to(self.public)): p.read_bytes()
                    for p in self.canonical.rglob("*") if p.is_file()}
        result = self._export()
        landing = (self.output / "index.html").read_text()
        self.assertLess(len(landing.encode()), 4096)
        self.assertIn('<meta http-equiv="refresh" content="0; url=spread-totals/">', landing)
        self.assertIn('<a href="spread-totals/">Open the all-game', landing)
        self.assertNotIn("<script", landing)
        self.assertNotIn("invented-1", landing)
        self.assertTrue((self.output / "spread-totals/index.html").is_file())
        self.assertFalse((self.output / "board.json").exists())
        self.assertFalse((self.output / "graphics").exists())
        self.assertEqual((self.output / "retained-index-before-spread-totals.html").read_bytes(), self.prior_home)
        self.assertEqual((self.output / "archive/index.html").read_bytes(),
                         (self.public / "archive/index.html").read_bytes())
        receipt = json.loads((self.output / "published-snapshot.json").read_text())
        records = {item["name"]: item for item in receipt["public_files"]}
        self.assertEqual(receipt["homepage_mode"], "RELATIVE_REDIRECT")
        self.assertEqual(receipt["root_redirect_target"], "spread-totals/")
        self.assertFalse(receipt["mirrored_root_dashboard_assets"])
        self.assertEqual(records["index.html"]["transformation"], "GENERATED_RELATIVE_REDIRECT")
        self.assertFalse(result["website_deployed"])
        self.assertEqual(result["new_model_fits"], 0)
        for name, raw in expected.items():
            with self.subTest(path=name):
                self.assertEqual((self.output / name).read_bytes(), raw)
                self.assertEqual(records[name]["sha256"], hashlib.sha256(raw).hexdigest())
                self.assertEqual(records[name]["bytes"], len(raw))
                self.assertEqual(records[name]["source_path"], "docs/fbs/" + name)

    def test_preexisting_root_assets_are_preserved_without_new_mirrors(self):
        (self.public / "board.json").write_bytes(b'{"kind":"invented historical overview"}\n')
        (self.public / "graphics").mkdir()
        (self.public / "graphics/historical.png").write_bytes(
            (self.canonical / "graphics/invented_phone.png").read_bytes())
        self.commit = self._commit()
        self._export()
        self.assertEqual((self.output / "board.json").read_bytes(), (self.public / "board.json").read_bytes())
        self.assertEqual((self.output / "graphics/historical.png").read_bytes(),
                         (self.public / "graphics/historical.png").read_bytes())
        self.assertFalse((self.output / "graphics/invented_phone.png").exists())

    def test_exact_helper_pin_still_rejects_local_modification(self):
        helper = self.helpers / "export_site.py"
        helper.write_bytes(helper.read_bytes() + b"\n# Uncommitted fixture modification\n")
        with self.assertRaisesRegex(ValueError, "helper differs from exact commit"):
            self._export()
        self.assertFalse(self.output.exists())

    def test_reviewed_release_graphics_alt_text_is_preserved_exactly(self):
        name = "docs/fbs/spread-totals/graphics/FBS_V124_GRAPHICS_ALT_TEXT.txt"
        raw = (ROOT / name).read_bytes()
        (self.repo / name).write_bytes(raw)
        self.commit = self._commit()
        self._export()
        self.assertEqual((self.output / name.removeprefix("docs/fbs/")).read_bytes(), raw)

    def test_reviewed_release_graphics_alt_text_rejects_changed_bytes(self):
        name = "docs/fbs/spread-totals/graphics/FBS_V124_GRAPHICS_ALT_TEXT.txt"
        (self.repo / name).write_bytes((ROOT / name).read_bytes() + b"Unreviewed change\n")
        self.commit = self._commit()
        with self.assertRaisesRegex(ValueError, "reviewed public text bytes changed"):
            self._export()
        self.assertFalse(self.output.exists())

    def test_unregistered_text_asset_still_blocks_export(self):
        (self.canonical / "graphics/unreviewed.txt").write_text("Unreviewed fixture\n")
        self.commit = self._commit()
        with self.assertRaisesRegex(ValueError, "unreviewed public file type"):
            self._export()
        self.assertFalse(self.output.exists())

    def test_canonical_graphic_pin_still_rejects_changed_committed_bytes(self):
        graphic = self.canonical / "graphics/invented_phone.png"
        graphic.write_bytes(graphic.read_bytes() + b"changed fixture bytes")
        self.commit = self._commit()
        with self.assertRaisesRegex(ValueError, "graphic bytes changed"):
            self._export()
        self.assertFalse(self.output.exists())

    def _reviewed_v17_fixture(self):
        import gzip
        import io
        import zipfile
        raw = gzip.compress(b'{"scope":"invented-public-fixture"}\n', mtime=0)
        binary = 'docs/fbs/v17/assets/fbs-data-' + hashlib.sha256(raw).hexdigest() + '.bin'
        html = b'<!doctype html><p>Invented offline public view.</p>'
        offline = 'docs/fbs/v17/offline/game-center-v193-r9-' + hashlib.sha256(html).hexdigest()[:12] + '.zip'
        stream = io.BytesIO()
        with zipfile.ZipFile(stream, 'w') as archive:
            archive.writestr('invented-public.html', html)
        bodies = {binary: raw, offline: stream.getvalue()}
        identities = {}
        for name, body in bodies.items():
            path = self.repo / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(body)
            identities[name] = {'git_blob_sha1': hashlib.sha1(
                b'blob ' + str(len(body)).encode() + b'\0' + body).hexdigest(), 'bytes': len(body)}
        manifest = self.helpers / export_site.REVIEWED_V17_FILENAME
        manifest.write_text(json.dumps({'schema': 'FBS_STATIC_EXPORT_REVIEWED_V17_BLOBS_V1',
                                        'files': identities}, sort_keys=True) + '\n')
        self.commit = self._commit()
        return bodies, manifest

    def test_reviewed_v17_binary_and_offline_archive_copy_exactly(self):
        bodies, _ = self._reviewed_v17_fixture()
        self._export()
        for name, body in bodies.items():
            self.assertEqual((self.output / name.removeprefix('docs/fbs/')).read_bytes(), body)
        receipt = json.loads((self.output / 'published-snapshot.json').read_text())
        self.assertEqual(receipt['reviewed_v17_assets']['count'], 2)
        self.assertFalse(receipt['reviewed_v17_assets']['new_extensions_allowed'])
        self.assertEqual(receipt['root_redirect_target'], 'spread-totals/')
        self.assertEqual(receipt['excluded_public_assets']['excluded_bodies_read_or_copied'], 0)

    def test_reviewed_v17_changed_blob_stops_before_writing(self):
        bodies, _ = self._reviewed_v17_fixture()
        name = next(iter(bodies))
        (self.repo / name).write_bytes(bodies[name] + b'changed')
        self.commit = self._commit()
        with self.assertRaisesRegex(ValueError, 'reviewed V17 source identity changed'):
            self._export()
        self.assertFalse(self.output.exists())

    def test_reviewed_v17_manifest_has_the_same_exact_helper_pin(self):
        _, manifest = self._reviewed_v17_fixture()
        manifest.write_bytes(manifest.read_bytes() + b'\n')
        with self.assertRaisesRegex(ValueError, 'helper differs from exact commit'):
            self._export()
        self.assertFalse(self.output.exists())


class V123ReleaseStatusTests(unittest.TestCase):
    """Protect the approved preparation-only claims and dated science boundary."""
    PUBLIC = ROOT / "docs/fbs/spread-totals"

    def status(self):
        return json.loads((self.PUBLIC / "release-preparation-v123.json").read_text())

    def test_readiness_cannot_credit_an_owner_run_or_weather_qualification(self):
        d = self.status()
        self.assertEqual(d["release"], "V123")
        self.assertEqual(d["status"], "PREPARED_INSTALLED_NATIVE_QUALIFIED_READY_FOR_OWNER_LAUNCH")
        self.assertFalse(d["owner_research_launched_by_preparation"])
        self.assertFalse(d["owner_research_result_verified"])
        for field in ("new_model_fits_from_preparation", "new_calibration_fits_from_preparation", "new_forecasts_from_preparation"):
            self.assertEqual(d[field], 0)
        q = d["native_engineering_qualification"]
        self.assertEqual(q["checks_passed"], 6)
        self.assertEqual(q["total_seconds"], 62.51)
        self.assertTrue(all(c["status"] == "PASS" for c in q["checks"]))
        self.assertFalse(q["full_six_hour_campaign_executed"])
        self.assertFalse(q["scientific_cpu_acceptance_claimed"])
        custody = q["finite_opponent_input_custody"]
        self.assertEqual((custody["registered_jobs_checked"], custody["physical_files_checked"], custody["physical_bytes_checked"]), (4, 17, 246284757))
        self.assertFalse(custody["historical_metadata_expansion"])
        self.assertFalse(custody["weather_native_inputs_qualified"])
        self.assertEqual(custody["model_fits"], 0)
        self.assertEqual(d["previous_owner_attempt"]["status"], "STARTUP_PRICE_ADMISSION_REFUSED")

    def test_limits_and_machine_price_do_not_reuse_the_previous_size(self):
        d = self.status()
        limits = d["execution_limits"]
        self.assertEqual((limits["default_total_minutes"], limits["maximum_total_minutes"]), (360, 1380))
        self.assertFalse(limits["zero_wall_limit_allowed"])
        self.assertEqual(limits["max_estimated_compute_cost_usd"], 200)
        self.assertEqual(limits["current_verified_instance_type"], "ml.c7i.4xlarge")
        self.assertEqual(limits["current_logical_cpus"], 16)
        self.assertEqual(limits["current_hourly_full_host_compute_usd"], .857)
        self.assertAlmostEqual(limits["six_hour_full_host_compute_estimate_usd"], 6 * .857)
        self.assertTrue(limits["price_rechecked_at_owner_launch"])
        self.assertFalse(limits["automatic_restart"])
        self.assertEqual(d["registered_base_fit_budget"]["total_maximum"], 120)
        self.assertTrue(d["science_protocol"]["prior_test_exposure_disclosed"])
        self.assertFalse(d["science_protocol"]["original_registry_replaced"])

    def test_dated_science_and_historical_notice_remain_exact(self):
        board = (self.PUBLIC / "board.json").read_bytes()
        expected = "9ef268bb2e494cc0d025df7e2eed21fdc53b4579c49c1a2a15db5e7dc32c1575"
        self.assertEqual(hashlib.sha256(board).hexdigest(), expected)
        d = json.loads(board)
        self.assertEqual(d["clocks"]["forecast_as_of"], "2026-11-25T23:30:00.818383Z")
        self.assertEqual(len(d["games"]), 895)
        self.assertEqual(sum(g["is_current_week"] for g in d["games"]), 69)
        template = (MODULE / "board.html.in").read_text()
        page = (self.PUBLIC / "index.html").read_text()
        self.assertEqual(build(d), page)
        self.assertLess(template.index('id="v123-preparation"'), template.index('id="v122-preparation"'))
        history = template.index('data-v123-history="v122"')
        start = template.index('<section id="v122-preparation"')
        end = template.index('</section>', start) + len('</section>')
        self.assertLess(history, start)
        self.assertIn("A later V122 launch was refused at startup", template[history:start])
        self.assertEqual(hashlib.sha256(template[start:end].encode()).hexdigest(),
                         "b87154eb256a509ee95fdd237415f55d0d3d502563de9079d2be49bfe4a308a0")

    def test_new_phone_cards_and_public_status_have_exact_sanitized_pins(self):
        status = (self.PUBLIC / "release-preparation-v123.json").read_bytes()
        index = json.loads((self.PUBLIC / "graphics/v123_release_graphics.json").read_text())
        self.assertEqual(index["status_record_sha256"], hashlib.sha256(status).hexdigest())
        self.assertTrue(index["public_forecast_snapshot_unchanged"])
        self.assertEqual(index["new_owner_model_fits"], 0)
        self.assertEqual(len(index["pages"]), 2)
        template = (MODULE / "board.html.in").read_text()
        notice = template.split("<!-- FBS_V123_RELEASE_NOTICE_START -->", 1)[1].split("<!-- FBS_V123_RELEASE_NOTICE_END -->", 1)[0]
        public_text = status.decode() + notice + json.dumps(index)
        self.assertNotRegex(public_text, r"s3://|arn:aws:|/home/|/workspace/|AKIA[A-Z0-9]{16}|(?i:secret_access_key|access_token|api[_-]?key|authorization:)")
        for record in index["pages"]:
            raw = (self.PUBLIC / record["file"]).read_bytes()
            self.assertEqual(len(raw), record["bytes"])
            self.assertEqual(hashlib.sha256(raw).hexdigest(), record["sha256"])
            with Image.open(self.PUBLIC / record["file"]) as img:
                self.assertEqual(img.size, (1170, 2532))
            self.assertIn(record["file"], notice)


class V124ReleaseStatusTests(unittest.TestCase):
    """Current source readiness must not create a forecast or rewrite history."""
    PUBLIC = ROOT / "docs/fbs/spread-totals"

    def status(self):
        return json.loads((self.PUBLIC / "release-preparation-v124.json").read_text())

    def test_preparation_is_separate_from_retained_science_and_configurable_limits(self):
        d = self.status()
        self.assertFalse(d["owner_research_launched_by_preparation"])
        self.assertFalse(d["owner_research_result_verified"])
        for name in ("new_model_fits_from_preparation", "new_calibration_fits_from_preparation", "new_forecasts_from_preparation"):
            self.assertEqual(d[name], 0)
        previous = d["previous_owner_attempt"]
        self.assertEqual((previous["new_base_model_fits"], previous["new_calibration_fits"]), (70, 140))
        self.assertTrue(previous["native_completed_checkpoints_preserved"])
        limits = d["execution_limits"]
        self.assertEqual(limits["issued_owner_command_total_minutes"], 360)
        self.assertEqual(limits["default_total_minutes"], 360)
        self.assertEqual(limits["maximum_configurable_total_minutes"], 1380)
        self.assertFalse(limits["zero_wall_limit_allowed"])
        self.assertEqual(limits["max_estimated_compute_cost_usd"], 200)
        self.assertEqual(len(limits["supported_instance_types"]), 4)
        self.assertIn(limits["native_verified_instance_type"], limits["supported_instance_types"])
        q = d["native_engineering_qualification"]
        self.assertEqual(q["checks_passed"], len(q["checks"]))
        self.assertTrue(all(c["status"] == "PASS" for c in q["checks"]))
        self.assertEqual((q["tests_passed"], q["tests_skipped"], q["guardian_process_cases"]), (123, 0, 13))
        self.assertFalse(q["scientific_cpu_acceptance_claimed"])

    def test_current_week_preserves_missing_games_without_forecasts_or_quotes(self):
        d = self.status()["current_week_source_readiness"]
        self.assertFalse(d["new_forecast_board"])
        games = d["games"]
        self.assertEqual(len(games), d["full_game_denominator"])
        self.assertEqual(len({g["game_id"] for g in games}), 10)
        self.assertEqual(sum(g["market_input_status"] == "AUTHENTIC_EARLY_SNAPSHOT_PAIR_AVAILABLE" for g in games), 9)
        self.assertEqual(sum(g["availability_status"] == "REPORT_PENDING" for g in games), 4)
        self.assertEqual(sum(g["availability_status"] == "MISSING_REPORT" for g in games), 6)
        self.assertTrue(all(g["forecast_status"] == "AWAITING_VERIFIED_V124_OWNER_RETURN" for g in games))
        self.assertTrue(all(g["weather_status"] == "NO_QUALIFIED_CURRENT_FORECAST" for g in games))
        permitted = {"game_id", "away_team", "home_team", "kickoff_utc", "market_input_status", "availability_status", "weather_status", "forecast_status"}
        self.assertTrue(all(set(g) == permitted for g in games))
        page = (self.PUBLIC / "index.html").read_text()
        rendered_ids = re.findall(r'<tr data-source-game-id="([^"]+)"', page)
        self.assertEqual(set(rendered_ids), {g["game_id"] for g in games})
        self.assertEqual(len(rendered_ids), 10)
        self.assertLess(page.index('id="current-week-source-readiness"'), page.index('id="board-snapshot"'))
        conflicted = next(g for g in games if g["game_id"] == "401869534")
        self.assertEqual(conflicted["market_input_status"], "ORDERED_TEAM_ORIENTATION_CONFLICT")

    def test_unchanged_historical_bytes_and_sanitized_new_status(self):
        d = self.status()
        self.assertEqual(hashlib.sha256((self.PUBLIC / "board.json").read_bytes()).hexdigest(),
                         d["published_scientific_snapshot"]["board_json_sha256"])
        template = (MODULE / "board.html.in").read_text()
        start = template.index("<!-- FBS_V123_RELEASE_NOTICE_START -->")
        stop = template.index("<!-- FBS_V123_RELEASE_NOTICE_END -->") + len("<!-- FBS_V123_RELEASE_NOTICE_END -->")
        self.assertEqual(hashlib.sha256(template[start:stop].encode()).hexdigest(),
                         "a8af5e4db78c453422505445d8f83418bce1ffb84d43c8ce18f758d708f2ba1f")
        self.assertLess(template.index('data-v124-history="v123"'), start)
        self.assertLess(template.index('id="v124-preparation"'), start)
        new_notice = template.split("<!-- FBS_V124_RELEASE_NOTICE_START -->", 1)[1].split("<!-- FBS_V124_RELEASE_NOTICE_END -->", 1)[0]
        public_text = json.dumps(d) + new_notice
        self.assertNotRegex(public_text, r"s3://|arn:aws:|/home/|/workspace/|AKIA[A-Z0-9]{16}|(?i:secret_access_key|access_token|api[_-]?key|authorization:)")
        self.assertNotIn("fit_identity", public_text)
        self.assertNotIn("model_state_sha256", public_text)
        self.assertFalse(d["science_protocol"]["is_pristine_test"])
        self.assertIsNone(d["previous_selected_models"]["historical_native_kalshi_accuracy"])
        self.assertIsNone(d["previous_selected_models"]["fee_adjusted_returns"])
        self.assertEqual(d["previous_selected_models"]["sportsbook_cohort_games"], 610)
        self.assertEqual(d["previous_selected_models"]["point_forecast_games"], 891)


if __name__ == "__main__":
    unittest.main()
