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
            self.assertTrue(project["owner"].endswith(f"/protocols/v17/{key}/owner.md"))
            self.assertIn("I launch the main.",prompt)
            for row in POLICY["cutoffs"]:
                self.assertIn(row["label"],guide)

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
