"""Keep the five handoffs consistent with the research and editorial contracts."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class ResearchRequirements(unittest.TestCase):
    def test_identity_counts_and_budgets(self):
        spec = json.loads((ROOT / "contracts/algorithms.json").read_text())
        named = [name for family in spec["sklearn"].values() for name in family]
        self.assertEqual(len(set(named)), 28)
        for f in ["contracts/policy.json", "nfl/challenger-roster.json"]:
            rules = json.loads((ROOT / f).read_text())["research_requirements"]
            self.assertEqual(rules["distinct_sklearn_minimum_per_sport"], spec["minimum_distinct"])
            self.assertEqual(rules["named_methods_to_attempt"], len(named))
            self.assertTrue(rules["exclude_variants"] and rules["algorithm_leaderboard_required"])
            self.assertEqual(set(rules["extras"]), {"XGBoost", "LightGBM", "CatBoost", "PyTorch", "TensorFlow"})

    def test_directives_and_copyable_blocks(self):
        for key in ("nfl", "fbs", "nba", "ncaam", "ncaaw"):
            for name in ("owner", "run", "supplement"):
                raw = (ROOT / key / (name + ".md")).read_text()
                body = raw if name == "owner" else raw.split("```text\n")[1].split("\n```")[0]
                terms = ("25", "28", "scikit-learn", "Stories", "out-of-fold")
                if name == "run":
                    terms += ("Attempt 28 methods", "25+ distinct scikit-learn algorithms",
                              "per spread and total", "five external families", "injury ablations",
                              "expanding 2022–24 folds", "Save all fitted states before validation",
                              "stacking and three votes", "Freeze models, policies, delegates and cutoffs")
                else:
                    terms += ("lost and recovered production", "chronological",
                              "algorithm leaderboard", "spreads and totals")
                for term in terms:
                    self.assertIn(term.lower(), body.lower(), (key, name, term))
                for doc in ("algorithms.md", "injuries.md", "stories.md"):
                    self.assertIn(doc, raw, (key, name, doc))

    def test_editorial_boundary(self):
        guide = (ROOT / "stories.md").read_text()
        for name in ("detroit-injury-replacements", "rams-at-49ers", "vikings-at-patriots",
                     "giants-at-seahawks", "27 approved graphics", "Archived pregame preview",
                     "reconstructions", "320, 390 and 430", "Latest", "earlier four-card"):
            self.assertIn(name, guide)
        self.assertNotIn("file_id=", guide)
        self.assertNotIn("chatgpt.com/library", guide)

    def test_week14_approved_catalog(self):
        source = ROOT.parents[1] / "docs/nfl/v17/stories/catalog.json"
        stories = json.loads(source.read_text())["stories"]
        approved = {
            "detroit-injury-replacements": 12,
            "rams-at-49ers": 6,
            "vikings-at-patriots": 5,
            "giants-at-seahawks": 4,
        }
        selected = [s for s in stories if s["season"] == 2026 and s["week"] == 14
                    and s["slug"] in approved]
        self.assertEqual(len(selected), len(approved))
        cards = {s["slug"]: [c for edition in s["editions"] for c in edition["cards"]]
                 for s in selected}
        self.assertEqual({k: len(v) for k, v in cards.items()}, approved)
        self.assertEqual(len({c["sha256"] for group in cards.values() for c in group}), 27)
        self.assertEqual([c.get("share_id", c["position"]) for c in cards["rams-at-49ers"]],
                         [1, 2, 3, 4, 6, 7])
