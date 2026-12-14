"""Verify coverage priorities and reference ledger arithmetic with invented IDs."""
from pathlib import Path
import unittest

from janus import POLICY, census

ROOT = Path(__file__).resolve().parents[1]


class KalshiCoverage(unittest.TestCase):
    def test_all_five_projects(self):
        combined = (ROOT / "short-prompts.md").read_text()
        for key in POLICY["projects"]:
            for name in ("owner", "run", "supplement"):
                guide = (ROOT / key / (name + ".md")).read_text()
                self.assertIn("(../kalshi.md)", guide.split("\n\n")[1])
                if name != "owner":
                    prompt = guide.split("```text\n")[1].split("\n```")[0]
                    if name == "run":
                        self.assertEqual(combined.count(prompt), 1)
                    first = prompt.split("\n\n")[1]
                    self.assertTrue(first.startswith("Kalshi first."))
                    for term in ("all ten cutoffs", "winner, spread and total",
                                 "2025–26 validation", "2026–27 testing", "before training",
                                 "alternates", "native bid/ask", "pending"):
                        self.assertIn(term.lower(), first.lower())

    def test_line_inputs_follow_coverage(self):
        for key in POLICY["projects"]:
            for name in ("owner", "run", "supplement"):
                guide = (ROOT / key / (name + ".md")).read_text()
                self.assertIn("(../line-inputs.md)", guide.split("\n\n")[2])
                if name != "owner":
                    prompt = guide.split("```text\n")[1].split("\n```")[0]
                    paragraph = prompt.split("\n\n")[2]
                    for term in ("signed spread", "both quoted payouts", "winners",
                                 "price-free", "line-only", "missing training prices"):
                        self.assertIn(term, paragraph)
        for name in ("kalshi", "master", "README", "short-prompts", "models",
                     "features", "dashboard", "markets", "acceptance"):
            self.assertIn("(line-inputs.md)", (ROOT / (name + ".md")).read_text())

    def test_timing_and_source_rules(self):
        sheet = (ROOT / "kalshi.md").read_text()
        for term in ["bookmakers=kalshi", "previous_timestamp", "next_timestamp",
                     "alternate_spreads", "alternate_totals", "provider-only", "native-only",
                     "8,550", "6,210", "positive offset", "Never fill"]:
            self.assertIn(term, sheet)
        for cutoff in POLICY["cutoffs"]:
            self.assertIn(cutoff["label"], sheet)

    def test_kalshi_panels_without_dropping_other_venues(self):
        for size, expected in ((272 + 13, 8550), (207, 6210), (208, 6240)):
            games = [f"example-{i}" for i in range(size)]
            rows = set(census("nfl", games))
            self.assertEqual(len(rows), 4 * expected)
            self.assertEqual(sum(row[-1] == "kalshi" for row in rows), expected)
        for sport in POLICY["projects"]:
            kalshi = {r[2:4] for r in census(sport, ["example"]) if r[-1] == "kalshi"}
            self.assertEqual(len(kalshi), 30)
