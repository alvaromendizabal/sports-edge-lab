"""Verify coverage priorities and reference ledger arithmetic with invented IDs."""
from pathlib import Path
import re
import unittest

from janus import POLICY, census

ROOT = Path(__file__).resolve().parents[1]


class KalshiCoverage(unittest.TestCase):
    def test_all_five_projects(self):
        combined = (ROOT / "short-prompts.md").read_text()
        for key in POLICY["projects"]:
            for name in ("owner", "run", "supplement"):
                guide = (ROOT / key / (name + ".md")).read_text()
                intro = guide.split("```text\n")[0]
                for link in ("kalshi.md","line-inputs.md","target-construction.md","venue-models.md"):
                    self.assertIn(f"(../{link})", intro)
                self.assertLess(intro.index("(../kalshi.md)"),intro.index("(../line-inputs.md)"))
                body = guide if name == "owner" else guide.split("```text\n")[1].split("\n```")[0]
                self.assertIn("validate and select exclusively on Kalshi 2025–26", body)
                self.assertIn("only on Polymarket US 2026–27",body)
                if name == "owner":
                    continue
                first, = [p for p in body.split("\n\n") if p.startswith("Kalshi first.")]
                self.assertIn("winner, spread and total",first)
                self.assertLess(body.index(first),body.index("Combine sport features"))
                if name == "run":
                    self.assertEqual(combined.count(body),1)
                    self.assertEqual(re.findall(r"T−\d+[dhm]",first),
                                     [c["label"] for c in POLICY["cutoffs"]])
                    terms = ("Kalshi, DraftKings, FanDuel and Polymarket US",
                             "exact or latest eligible earlier pairs", "actual times",
                             "Freeze coverage by season, venue, market and cutoff","recheck before selection")
                    if key == "nfl":
                        terms += ("44 approved NFL exclusions by ID","new gaps or get approval before fitting")
                    else:
                        terms += ("approval for unresolved training gaps before fitting",)
                        self.assertNotIn("NFL exclusions",body)
                else:
                    terms = ("all nine cutoffs", "2025–26 validation", "2026–27 testing",
                             "before training", "alternates", "native bid/ask", "pending",
                             "refresh before selection", "without shifts")
                for term in terms:
                    self.assertIn(term.lower(), first.lower())

    def test_line_inputs_follow_coverage(self):
        for key in POLICY["projects"]:
            for name in ("owner", "run", "supplement"):
                guide = (ROOT / key / (name + ".md")).read_text()
                self.assertIn("(../line-inputs.md)", guide.split("```text\n")[0])
                if name != "owner":
                    prompt = guide.split("```text\n")[1].split("\n```")[0]
                    paragraph, = [p for p in prompt.split("\n\n") if "Combine sport features" in p]
                    terms = (("signed lines", "both payouts", "exact predicates", "movement", "freshness")
                             if name == "run" else
                             ("signed spread", "both quoted payouts", "winners", "movement", "freshness",
                              "missing training prices", "prior sport-only work in the audit"))
                    for term in (*terms, "interactions","out-of-fold"):
                        self.assertIn(term,paragraph)
        for name in ("kalshi", "master", "README", "short-prompts", "models",
                     "features", "dashboard", "markets", "acceptance"):
            self.assertIn("(line-inputs.md)", (ROOT / (name + ".md")).read_text())

    def test_timing_and_source_rules(self):
        sheet = (ROOT / "kalshi.md").read_text()
        for term in ["bookmakers=kalshi", "previous_timestamp", "next_timestamp",
                     "alternate_spreads", "alternate_totals", "provider-only", "native-only",
                     "7,695", "5,589", "5,616", "positive offset", "Never fill"]:
            self.assertIn(term, sheet)
        for cutoff in POLICY["cutoffs"]:
            self.assertIn(cutoff["label"], sheet)

    def test_kalshi_panels_without_dropping_other_venues(self):
        self.assertEqual(POLICY["coverage"]["base_opportunities_per_game"],108)
        self.assertEqual(POLICY["coverage"]["opportunities_per_game_per_venue"],27)
        for size, expected in ((272 + 13, 7695), (207, 5589), (208, 5616)):
            games = [f"example-{i}" for i in range(size)]
            rows = set(census("nfl", games))
            self.assertEqual(len(rows), 4 * expected)
            self.assertEqual(sum(row[-1] == "kalshi" for row in rows), expected)
        for sport in POLICY["projects"]:
            kalshi = {r[2:4] for r in census(sport, ["example"]) if r[-1] == "kalshi"}
            self.assertEqual(len(kalshi), 27)

    def test_separate_sources_and_exception_counts(self):
        guide = (ROOT / "target-construction.md").read_text()
        rules = POLICY["selection"]
        training = 1408 * 27 * len(POLICY["books"])
        validation = 285 * 27 * len(set(rules["validation_source_by_venue"].values()))
        replay = 208 * 27 * len(set(rules["test_source_by_venue"].values()))
        self.assertEqual((training,validation,replay),(76032,23085,22464))
        for accepted, total in ((training-44,training),(validation,validation),
                                (replay,replay),(training//2-3,training//2)):
            self.assertIn(f"{accepted:,} of {total:,}",guide)
        self.assertIn(f"{validation-27-2:,} ordinary on-time",guide)
        self.assertIn(f"{285*27-27-2:,} ordinary on-time",(ROOT/"kalshi.md").read_text())
