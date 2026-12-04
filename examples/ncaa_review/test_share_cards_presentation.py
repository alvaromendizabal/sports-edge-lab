"""Run the nonempty public presentation fixtures in the existing NCAA CI job."""
from pathlib import Path
import json
import shutil
import subprocess
import unittest


ROOT = Path(__file__).resolve().parents[2]


class ShareCardPresentation(unittest.TestCase):
    def test_invented_probability_and_price_fixtures(self):
        node = shutil.which('node')
        self.assertIsNotNone(node, 'Node is required for the public card presentation fixtures')
        result = subprocess.run([node, '--test', str(Path(__file__).with_suffix('.cjs'))],
                                cwd=ROOT, capture_output=True, text=True, timeout=30)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_served_page_uses_adapter_and_preserves_saved_data(self):
        folder = ROOT / 'docs/ncaa'
        html = (folder / 'share-cards.html').read_text()
        saved = json.loads((folder / 'share_cards_latest.json').read_text())
        rendered, _ = json.JSONDecoder().raw_decode(html.split('const D=', 1)[1])
        self.assertEqual(rendered, saved)
        self.assertIn('<script src="share_cards_presentation.js"></script>', html)
        self.assertIn("script-src 'self' 'unsafe-inline'", html)
        self.assertIn('P.positionHtml(p,title)', html)
        self.assertIn('P.returnBoard(D,{league,query})', html)
        # The compiled export test checks current failure text and exact saved
        # observations; implementation call spelling is not a contract.
        current_status, _ = json.JSONDecoder().raw_decode(html.split('const OWNER_STATUS=', 1)[1])
        self.assertEqual(current_status, json.loads((folder / 'owner_status_latest.json').read_text()))
        self.assertFalse(current_status['owner_command_available'])
        self.assertIn('P.evaluationLabel(c,D)', html)
        self.assertIn('P.gameState(c,D)', html)
        self.assertIn('data-export-format="png"', html)
        self.assertIn('Download iPhone PNG', html)
        self.assertIn("'data:image/svg+xml;charset=utf-8,'", html)
        self.assertIn("canvas.toBlob", html)
        self.assertIn('value="net_return"', html)
        self.assertNotIn('function position(p,title){if(!p)', html)

    def test_repository_landing_links_current_boards_before_historical_evidence(self):
        html = (ROOT / 'docs/ncaa/previous-live-before-frontier-r01.html').read_text()
        current = html.split('id="v12-current-evidence"', 1)[1].split('</section>', 1)[0]
        self.assertIn('href="share-cards.html"', current)
        self.assertIn('href="spread_totals.html"', current)
        self.assertIn('dated historical research below', current)
        self.assertNotIn('Latest verified execution R19', current)


if __name__ == '__main__':
    unittest.main()
