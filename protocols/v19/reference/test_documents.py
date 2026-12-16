"""Check local cross-links, the five prompts, cadence and release boundaries."""
import hashlib
import json
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit

from janus import POLICY

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[1]


class Documents(unittest.TestCase):
    def test_owner_and_prompt_count(self):
        owners = {p.parent.name for p in ROOT.glob("*/owner.md")}
        self.assertEqual(owners, {"nfl","fbs","nba","ncaam","ncaaw"})
        self.assertEqual(owners, set(POLICY["projects"]))
        self.assertEqual(owners, {p.parent.name for p in ROOT.glob("*/run.md")})
        self.assertEqual((ROOT/"short-prompts.md").read_text().count("```text"),5)

    def test_prompt_parity_and_host(self):
        combined = (ROOT/"short-prompts.md").read_text()
        for key, project in POLICY["projects"].items():
            guide = (ROOT/key/"owner.md").read_text()
            prompt = (ROOT/key/"run.md").read_text().split("```text\n")[1].split("\n```")[0]
            self.assertIn(prompt,combined)
            self.assertIn(project["host"],guide)
            self.assertIn(project["owner"],prompt)
            self.assertTrue(project["owner"].endswith(f"/protocols/v19/{key}/owner.md"))
            self.assertIn("I launch the main.",prompt)
            version = project["owner"].rsplit("/",2)[0]
            for document in ("target-construction.md","venue-models.md"):
                self.assertIn(f"{version}/{document}",prompt)
            self.assertIn("Never refit",prompt)
            self.assertIn("Regrade up to 100 frozen models per venue, market and cutoff",prompt)
            self.assertIn("correct over all finals",prompt)
            for row in POLICY["cutoffs"]:
                self.assertIn(row["label"],guide)
                self.assertIn(row["label"],prompt)

    def test_target_guide_and_source_policy(self):
        rules = POLICY["target_construction"]
        guide = REPO / rules["guide"]
        self.assertEqual(guide, ROOT / "target-construction.md")
        body = guide.read_text()
        self.assertEqual(re.findall(r"`(T\d+[DHM])`",body),[c["key"] for c in POLICY["cutoffs"]])
        self.assertEqual(POLICY["snapshots"]["preferred_distance_seconds"],
                         dict(T2D=21600,T1D=21600,T2H=1800,T1H=600,T45M=600,
                              T30M=600,T15M=600,T10M=600,T5M=600))
        for term in ("Kalshi 2025 only","27 questions per game per venue","108 rows per game",
                     "47h03","2h24","earlier pair","target hashes","outcomes"):
            self.assertIn(term,body)
        self.assertTrue(POLICY["coverage"]["freeze_before_fitting"])
        self.assertTrue(POLICY["coverage"]["refresh_before_selection"])
        self.assertTrue(POLICY["coverage"]["owner_approval_for_unresolved_training_gaps"])

    def test_links(self):
        for p in ROOT.rglob("*.md"):
            for href in re.findall(r"\]\(([^\s)]+)", p.read_text()):
                u = urlsplit(href)
                if u.scheme or not u.path:
                    continue
                dest = (p.parent/unquote(u.path)).resolve()
                self.assertTrue(dest.is_relative_to(REPO) and dest.exists(), (p,href))

    def test_runtime_contract(self):
        e = POLICY["execution"]
        self.assertEqual(e["heartbeat_seconds"],[10,15])
        self.assertEqual(e["absolute_shared_max"],42)
        self.assertEqual(e["max_compute_cost_usd"],200)
        self.assertTrue(e["owner_launch_only"])

    def test_preserved_source(self):
        receipt = json.loads((ROOT/"contracts/v16-sources.json").read_text())
        self.assertEqual(len(receipt["files"]),24)
        for row in receipt["files"]:
            data=(REPO/receipt["directory"]/row["path"]).read_bytes()
            self.assertEqual(hashlib.sha256(data).hexdigest(),row["sha256"],row["path"])
