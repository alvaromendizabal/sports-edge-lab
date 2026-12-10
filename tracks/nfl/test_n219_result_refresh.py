"""Public report contracts: preserve saved issues and grade only matching finals."""
import collections
import datetime as dt
import hashlib
import json
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
from legacy_publication_fixtures import historical_root_or_defer

ROOT = Path(__file__).resolve().parent / "current"
BOARD = ROOT / "week-12-field-notes/n219"
OLD = ROOT / "week-12-field-notes/n218r1"


def read(path):
    return json.loads(path.read_text())


def stamp(value):
    return dt.datetime.fromisoformat(value.replace("Z", "+00:00"))


def groups(game):
    for key in ("picks", "source_qualified_alternatives", "new_n216_alternatives", "new_n217_alternatives"):
        for role, rows in game.get(key, {}).items():
            yield key, role, rows
    for key in ("current_selected_replay", "latest_selected_replay", "earlier_issue"):
        for role, rows in game.get(key, {}).get("picks", {}).items():
            yield key, role, rows


def outcome(pick, target, game):
    if game["state"] != "final":
        return "Pending"
    away, home = (game["score"][game[k]] for k in ("away", "home"))
    if target == "margin":
        assert pick["side"] in (game["away"], game["home"])
        delta = (away-home if pick["side"] == game["away"] else home-away) + pick["line"]
    else:
        assert pick["side"].lower() in ("over", "under")
        delta = (away+home-pick["line"]) * (1 if pick["side"].lower() == "over" else -1)
    return "Won" if delta > 0 else "Lost" if delta < 0 else "Push"


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.targets, self.cards = [], [], []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.append(attrs["id"])
        if tag == "article" and attrs.get("data-game-id"):
            self.cards.append(attrs)
        if tag in ("a", "link", "script", "img"):
            target = attrs.get("href") if tag in ("a", "link") else attrs.get("src")
            if target:
                self.targets.append(target)


class N219ResultRefresh(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        global ROOT, BOARD, OLD
        ROOT = historical_root_or_defer(cls, 'N219', ('test_grade_rule_rejects_wrong_side_and_handles_push_and_nonfinal',))
        BOARD = ROOT / 'week-12-field-notes/n219'
        OLD = ROOT / 'week-12-field-notes/n218r1'
        cls.old = read(OLD / "week-12-picks.json")
        cls.new = read(BOARD / "week-12-picks.json")
        cls.summary = read(BOARD / "result-refresh.json")
        cls.html = (BOARD / "index.html").read_text()
        cls.page = Page()
        cls.page.feed(cls.html)
        cls.games = {g["id"]: g for g in cls.new["games"]}

    def test_every_original_game_and_forecast_is_preserved(self):
        self.assertEqual([g["id"] for g in self.old["games"]], list(self.games))
        derived = {"result", "grading_basis", "line_clock_qualification"}
        for before in self.old["games"]:
            after = self.games[before["id"]]
            for key in ("issue", "winner", "win_probability", "tie_probability", "margin", "total", "football_history_clock", "availability_clock"):
                self.assertEqual(before.get(key), after.get(key), (before["id"], key))
            originals, refreshed = list(groups(before)), list(groups(after))
            self.assertEqual(len(originals), len(refreshed))
            for (family, role, old_rows), (new_family, new_role, new_rows) in zip(originals, refreshed):
                self.assertEqual((family, role), (new_family, new_role))
                for target, pick in old_rows.items():
                    self.assertEqual({k:v for k,v in pick.items() if k not in derived}, {k:v for k,v in new_rows[target].items() if k not in derived})

    def test_all_grades_match_exact_saved_lines(self):
        for game in self.games.values():
            for family, role, rows in groups(game):
                for target, pick in rows.items():
                    self.assertEqual(pick["result"], outcome(pick, target, game), (game["id"], family, role, target))

    def test_grade_rule_rejects_wrong_side_and_handles_push_and_nonfinal(self):
        g = {"away":"A", "home":"B", "state":"final", "score":{"A":20,"B":23}}
        self.assertEqual(outcome({"side":"A", "line":3}, "margin", g), "Push")
        self.assertEqual(outcome({"side":"under", "line":43.5}, "total", g), "Won")
        with self.assertRaises(AssertionError):
            outcome({"side":"C", "line":3}, "margin", g)
        g["state"] = "started"
        self.assertEqual(outcome({"side":"A", "line":3}, "margin", g), "Pending")

    def test_later_reference_lines_are_explicitly_qualified(self):
        late = []
        for game in self.games.values():
            for role, rows in game["picks"].items():
                for target, pick in rows.items():
                    issue = stamp(pick.get("issued_utc", game["issue"]))
                    self.assertLess(issue, stamp(game["kickoff_utc"]))
                    if pick.get("quote_utc"):
                        quote = stamp(pick["quote_utc"])
                        self.assertLess(quote, stamp(game["kickoff_utc"]))
                        if quote > issue:
                            late.append((game["id"], role, target))
                            self.assertEqual(pick.get("line_clock_qualification"), "Graded against a later pregame reference line")
        self.assertEqual(len(late), 4)
        self.assertEqual({r[0] for r in late}, {"2026_12_GB_LA"})
        self.assertEqual(self.html.count("Graded against a later pregame reference line"), 4)

    def test_saved_most_wins_record_excludes_replays_and_missing_roles(self):
        counts = collections.defaultdict(collections.Counter)
        games = []
        for game in self.games.values():
            if game["state"] == "final" and "wins" in game["picks"]:
                games.append(game["id"])
                for target, pick in game["picks"]["wins"].items():
                    self.assertLessEqual(stamp(pick["quote_utc"]), stamp(pick["issued_utc"]))
                    counts[target][pick["result"]] += 1
        self.assertEqual(len(games), 13)
        self.assertNotIn("2026_12_GB_LA", games)
        self.assertEqual(counts["margin"], {"Won":8,"Lost":4,"Push":1})
        self.assertEqual(counts["total"], {"Won":8,"Lost":5})
        self.assertFalse(self.summary["as_issued_and_replay_combined"])

    def test_complete_fixed_population_and_fresh_result_capture(self):
        self.assertEqual(len(self.games), 16)
        self.assertEqual(self.summary["registered_population"], 272)
        self.assertEqual(self.summary["completed_population"], 177)
        self.assertEqual(self.summary["new_completed_games"], 9)
        self.assertEqual(self.summary["source_conflicts"], 0)
        self.assertEqual(collections.Counter(g["state"] for g in self.games.values()), {"final":14,"started":1,"upcoming":1})
        for receipt in self.summary["source_receipts"]:
            self.assertEqual(receipt["capture_clock_kind"], "HTTP_BODY_COMPLETE_UTC")
            self.assertRegex(receipt["sha256"], r"^[0-9a-f]{64}$")
            self.assertTrue(receipt["url"].startswith("https://site.api.espn.com/"))

    def test_started_game_is_not_presented_as_upcoming(self):
        game = self.games["2026_12_LV_CLE"]
        self.assertEqual(game["state"], "started")
        self.assertEqual(game["status_label"], "IN PROGRESS AT CAPTURE")
        self.assertLess(stamp(game["kickoff_utc"]), stamp(game["status_capture_utc"]))
        self.assertEqual([g["id"] for g in self.games.values() if g["state"] == "upcoming"], ["2026_12_CAR_TB"])

    def test_new_context_has_real_clocks_without_rewriting_forecasts(self):
        weather = read(BOARD / "monday-current-context.json")
        game = self.games[weather["game_id"]]
        self.assertEqual(weather["role"], "NEW_CONTEXT_ONLY_NOT_APPLIED_TO_SAVED_FORECASTS")
        self.assertFalse(weather["model_probabilities_adjusted"])
        self.assertLess(stamp(weather["weather_issued_utc"]), stamp(weather["weather_captured_utc"]))
        self.assertLess(stamp(weather["weather_captured_utc"]), stamp(game["kickoff_utc"]))
        self.assertEqual(weather["valid_game_hours"], 5)
        self.assertEqual(weather["roof_status"], "Fixed open")
        self.assertEqual((weather["temperature_first_f"],weather["temperature_last_f"]), (66,64))
        for team in weather["clinical"].values():
            self.assertLess(stamp(team["clinical_source_publication_utc"]), stamp(team["clinical_source_observed_utc"]))
            self.assertLess(stamp(team["clinical_source_observed_utc"]), stamp(game["kickoff_utc"]))
        self.assertIn("not the final inactive list", self.html)

    def test_circa_original_five_and_all_alternatives_are_preserved(self):
        circa = read(BOARD / "circa-result-refresh.json")
        self.assertEqual(circa["original_policy_selection_seasons"], [2024,2025])
        self.assertEqual(len(circa["all_sides"]), 32)
        self.assertEqual(len({r["game_id"] for r in circa["original_five"]}), 5)
        self.assertEqual([r["side"] for r in circa["original_five"]], ["NE","LV","LAR","ARI","CIN"])
        self.assertEqual(collections.Counter(r["result"] for r in circa["original_five"]), {"Won":2,"Lost":1,"Push":1,"Pending":1})
        self.assertFalse(circa["contest_entry_verified"])
        self.assertFalse(circa["lines_and_probabilities_changed"])
        for row in circa["all_sides"]:
            self.assertEqual(row["result"], outcome(row, "margin", self.games[row["game_id"]]))

    def test_no_new_scientific_or_prospective_claim(self):
        self.assertEqual(self.summary["forecast_values_changed"], 0)
        self.assertEqual(self.summary["model_fits_performed"], 0)
        self.assertFalse(self.summary["season_champions_rescored_on_177"])
        status = read(ROOT / "n219-execution-status.json")
        self.assertFalse(status["main_research_launched"])
        self.assertEqual(status["new_model_fits"], 0)
        self.assertEqual(status["scientific_acceptance"], "V13_INCOMPLETE")

    def test_board_navigation_and_sanitized_assets(self):
        self.assertEqual(len(self.page.cards), 16)
        self.assertEqual(len(self.page.ids), len(set(self.page.ids)))
        for target in self.page.targets:
            url = urlsplit(target)
            if url.scheme or url.netloc:
                continue
            if not url.path:
                self.assertIn(unquote(url.fragment), self.page.ids)
            else:
                self.assertTrue((BOARD / unquote(url.path)).resolve().exists(), target)
        for path in BOARD.iterdir():
            if path.suffix in (".html", ".json", ".js"):
                value = path.read_text()
                for forbidden in ("s3://", "/home/sagemaker-user", "TokenValue", "X-Amz-Credential", "feature_columns", "calibration_parameters"):
                    self.assertNotIn(forbidden, value, path.name)

    def test_source_manifest_matches_public_bytes(self):
        manifest = read(ROOT / "n219-source-review.json")
        self.assertEqual(manifest["source_only"], True)
        self.assertFalse(manifest["website_deployment_claimed"])
        for name, expected in manifest["files"].items():
            raw = (ROOT / name).read_bytes()
            self.assertEqual(len(raw), expected["bytes"])
            self.assertEqual(hashlib.sha256(raw).hexdigest(), expected["sha256"])


if __name__ == "__main__":
    unittest.main()
