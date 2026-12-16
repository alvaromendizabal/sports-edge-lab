"""Verify the maintenance instructions copied into all five sport projects."""
from pathlib import Path
import unittest

from janus import POLICY

ROOT = Path(__file__).resolve().parents[1]


class SiteMaintenance(unittest.TestCase):
    def test_maintenance_links_and_copyable_prompts(self):
        for page in ('README.md', 'dashboard.md', 'acceptance.md', 'short-prompts.md'):
            self.assertIn('](site-maintenance.md)', (ROOT / page).read_text(), page)
        blocks = (ROOT / 'short-prompts.md').read_text().split('```text\n')[1:]
        copied = [block.split('\n```')[0] for block in blocks]
        self.assertEqual(len(copied), 5)
        for sport, project in POLICY['projects'].items():
            with self.subTest(sport=sport):
                owner = (ROOT / sport / 'owner.md').read_text()
                run = (ROOT / sport / 'run.md').read_text()
                prompt = run.split('```text\n')[1].split('\n```')[0]
                self.assertEqual(copied.count(prompt), 1)
                for document in (owner, run):
                    self.assertIn('](../site-maintenance.md)', document)
                for text in (owner, prompt):
                    self.assertIn('Keep run numbers, model versions, internal IDs and pipeline labels private.', text)
                    self.assertIn('Preserve the existing layout.', text)
                expected = project['owner'].rsplit('/', 2)[0] + '/site-maintenance.md'
                self.assertIn('Apply site maintenance at ' + expected, prompt)
                self.assertIn('Create no unattended jobs.', prompt)

    def test_private_identity_and_public_history(self):
        dashboard = (ROOT / 'dashboard.md').read_text()
        self.assertIn('Use descriptive model names', dashboard)
        self.assertIn('private identity mapping', dashboard)
        self.assertIn('Never join by rank', dashboard)
        self.assertNotIn('stable public alias and version', dashboard)
        self.assertNotIn('frozen side, model ID', dashboard)
        guide = (ROOT / 'site-maintenance.md').read_text()
        for phrase in ('Create no unattended jobs', 'never trains, refits',
                       'earlier picks for the team', 'running record', 'clean public routes',
                       'tooltips', 'accessible names', 'all nine deadlines'):
            self.assertIn(phrase, guide)

    def test_refresh_and_release_rules(self):
        guide = (ROOT / 'site-maintenance.md').read_text()
        for phrase in ('Regrade each affected pick', 'Only the new final increases the denominator',
                       'majority of five distinct picks on the same offer', 'both new payouts',
                       'Keep an older call beside its original line', 'all five ranks',
                       'Cutback #53', 'Porcelain default and reset', 'disconnected reload',
                       'restore the last verified bundle', 'verify recovery'):
            self.assertIn(phrase, guide)
