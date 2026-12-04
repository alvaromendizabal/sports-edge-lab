"""The downloaded board carries exact saved data and no network dependencies."""
import json
from pathlib import Path
import tempfile
import unittest
import subprocess

from export_standalone_share_cards import compile_review


ROOT = Path(__file__).resolve().parents[2] / 'docs/ncaa'


class StandaloneReview(unittest.TestCase):
    def test_saved_current_review_is_self_contained_and_has_no_deployment_claim(self):
        html, proof = compile_review(ROOT)
        self.assertEqual(proof['known_games'], 3990)
        self.assertEqual(proof['current_week_games'], 712)
        self.assertEqual(proof['completed_games'], 3274)
        self.assertEqual(proof['week_by_league'], {'ncaam': 364, 'ncaaw': 348})
        self.assertTrue(proof['encoded_saved_data_unchanged'])
        self.assertEqual(proof['external_dependencies'], 0)
        self.assertFalse(proof['deployment_performed'])
        self.assertIn('Downloaded review · deployment not asserted', html)
        self.assertNotIn('Live public board', html)
        self.assertNotIn('<script src=', html)
        saved, _ = json.JSONDecoder().raw_decode(html.split('const D=', 1)[1])
        self.assertEqual(saved, json.loads((ROOT / 'share_cards_latest.json').read_text()))

    def test_actual_compiled_scripts_filters_and_saved_svg_download(self):
        html, _ = compile_review(ROOT)
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / 'review.html'
            target.write_text(html)
            script = Path(__file__).with_name('test_standalone_share_cards.cjs')
            result = subprocess.run(['node', str(script), str(target)], capture_output=True, text=True, check=False)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            proof = json.loads(result.stdout)
            self.assertTrue(proof['exactJsonDownload'])
            self.assertTrue(proof['svgDownload'])
            self.assertFalse(proof['pngRasterizationVerified'])

    def test_a_changed_data_or_script_boundary_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for name in ('share-cards.html', 'share_cards_latest.json', 'share_cards_presentation.js'):
                (folder / name).write_bytes((ROOT / name).read_bytes())
            data = json.loads((folder / 'share_cards_latest.json').read_text())
            data['known_games'] += 1
            (folder / 'share_cards_latest.json').write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError, 'not identical'):
                compile_review(folder)
            (folder / 'share_cards_latest.json').write_bytes((ROOT / 'share_cards_latest.json').read_bytes())
            (folder / 'share_cards_presentation.js').write_text('</script><script src="foreign.js">')
            with self.assertRaisesRegex(ValueError, 'unsafe saved script'):
                compile_review(folder)


if __name__ == '__main__':
    unittest.main()
