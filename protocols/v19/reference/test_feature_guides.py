"""Keep all owner, short and full feature instructions aligned."""
import unittest
from pathlib import Path

from janus import POLICY

ROOT = Path(__file__).resolve().parents[1]


class FeatureGuides(unittest.TestCase):
    def test_active_directives(self):
        for name in ("README", "master", "frontier", "models", "dashboard", "acceptance", "short-prompts"):
            self.assertIn("(features.md", (ROOT / (name + ".md")).read_text(), name)
        guide = (ROOT / "features.md").read_text()
        for phrase in ("# Football research", "# Basketball research",
                       "# What this model uses", "Input details unavailable for this version.",
                       "first defensible availability", "No current page", "out-of-fold",
                       "no common opponent"):
            self.assertIn(phrase, guide)

    def test_project_specific_engineering(self):
        for key in POLICY["projects"]:
            football = key in {"nfl", "fbs"}
            sport = "football" if football else "basketball"
            owner = (ROOT / key / "owner.md").read_text()
            self.assertIn(f"../features.md#{sport}-research", owner)
            for name in ("owner.md", "run.md", "supplement.md"):
                with self.subTest(project=key, file=name):
                    body = (ROOT / key / name).read_text()
                    if name != "owner.md":
                        body = body.split("```text\n")[1].split("\n```")[0]
                    if name == "run.md":
                        self.assertEqual((ROOT / "short-prompts.md").read_text().count(body), 1)
                        groups = {
                            "nfl": ("weather", "pressure", "passing", "rushing", "penalties", "coaching"),
                            "fbs": ("weather", "quarterback", "pressure", "coaching", "conference strength"),
                            "nba": ("shot quality", "projected minutes", "rotations", "travel", "back-to-backs"),
                            "ncaam": ("pace", "opponent-adjusted efficiency", "rotations", "travel", "venue effects"),
                            "ncaaw": ("pace", "opponent-adjusted efficiency", "rotations", "travel", "sparse data"),
                        }
                        for token in (*groups[key], "sport features", "interactions", "opponent matchups",
                                      "injury ablations", "out-of-fold", "stacking", "three votes",
                                      "features and team histories"):
                            self.assertIn(token,body,(key,name))
                    elif name == "supplement.md":
                        self.assertIn(body.split("Build and test new ")[1].split("\n\nRun the eight-family")[0], owner)
                    if name != "run.md":
                        for token in (sport + " features and interactions", "common and unique opponents",
                                      "cross-family ensembles", "brief feature summary in plain language",
                                      "weather" if football else "back-to-backs"):
                            self.assertIn(token, body, (key, name))
                        groups = (("air yards", "sack rate", "tackles for loss", "turnovers",
                                   "penalties", "coaching") if football else
                                  ("shot quality", "expected minutes", "rotations", "travel"))
                        for term in (*groups, "strength of schedule", "out-of-fold",
                                     "scikit-learn", "XGBoost", "LightGBM", "CatBoost",
                                     "PyTorch", "TensorFlow", "fallback"):
                            self.assertIn(term, body, (key, name))
                    if not football:
                        self.assertNotIn("air yards", body)
                        self.assertNotIn("sack rate", body)
