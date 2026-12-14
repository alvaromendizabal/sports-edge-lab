"""Verify project routing, shared catalog shape and prompt identity offline."""
import csv
import json
from pathlib import Path
import re
import unittest
from janus import POLICY, CUTOFFS

ROOT = Path(__file__).resolve().parents[1]


def catalog(name):
    with (ROOT/"contracts"/name).open(encoding="utf-8",newline="") as stream:
        return list(csv.DictReader(stream))


class TransferTests(unittest.TestCase):
    def test_source_and_receiver(self):
        entries = catalog("exchange.csv")
        projects = set(POLICY["projects"])
        self.assertEqual({r["origin"] for r in entries},projects)
        self.assertEqual({r["target"] for r in entries},projects)
        self.assertEqual(len({r["target_trial_id"] for r in entries}),len(entries))
        for r in entries:
            self.assertNotEqual(r["origin"],r["target"])
            self.assertIn(r["market"],POLICY["markets"])
            self.assertIn(r["venue"],POLICY["venues"])
            self.assertIn(r["cutoff"],CUTOFFS)
            self.assertRegex(r["public_evidence"], r"^https://github\.com/alvaromendizabal/sports-edge-lab/blob/[a-f0-9]{40}/")
            self.assertTrue(all(r[k].strip() for k in ("target_trial_id","local_trial","source_limit",
                "ablation","negative_control","adoption_gate","reject_if")))
        for r in catalog("transfer-template.csv"):
            a = next(e for e in entries if e["target_trial_id"] == r["target_trial_id"])
            for k in ("origin","target","market","venue","cutoff","design","basis"):
                self.assertEqual(a[k],r[k])
            self.assertEqual((r["phase"],r["disposition"]),("design","proposed"))
            self.assertFalse(r["graded"] or r["forward_graded"] or r["candidate_correct"])

    def test_owner_prompt_parity(self):
        combined = (ROOT/"short-prompts.md").read_text()
        for k,p in POLICY["projects"].items():
            short = (ROOT/k/"run.md").read_text().split("```text\n")[1].split("\n```")[0]
            supplement = (ROOT/k/"supplement.md").read_text()
            self.assertEqual(combined.count(short),1)
            for txt in (short,supplement):
                for phrase in (p["host"][8:-1],p["owner"],f"~/Janus/{k}/","Cutback #53",
                               "Porcelain","$200","75%","V57","100","47","42","$2.57"):
                    self.assertIn(phrase,txt)
                for other,entry in POLICY["projects"].items():
                    if k!=other:
                        self.assertNotIn(entry["host"][8:-1],txt)
            owner=(ROOT/k/"owner.md").read_text()
            self.assertIn("../exchange.md",owner)
            self.assertIn("../caucus.md",owner)

    def test_public_contract(self):
        methods=json.loads((ROOT/"contracts/methods.json").read_text())
        self.assertEqual(methods["forecast_families"],POLICY["caucus"]["families"])
        self.assertEqual(POLICY["selection"]["milestones"],[0.669,0.70,0.75])
        self.assertEqual(POLICY["brand"]["reset"],"Porcelain")
        self.assertEqual(POLICY["execution"]["qualified_solo_max"],47)
        for f in ROOT.rglob("*.md"):
            self.assertNotRegex(f.read_text(),re.compile(r"\bkoi\b|gold on black|black gold",re.I))
