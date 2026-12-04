"""Verify owner navigation and preserve every byte of the relocated legacy review."""
from pathlib import Path
from html.parser import HTMLParser
from unittest.mock import patch
import contextlib
import hashlib
import io
import runpy
import unittest

from landing_routes import CURRENT_LANDING, LEGACY_LANDING, ROOT, historical_outputs, original_browser_routes


class LandingRoutes(unittest.TestCase):
    def test_current_landing_is_exact_owner_choice_with_saved_board_link(self):
        owner = (ROOT/'docs/ncaa/owners.html').read_bytes()
        self.assertEqual(CURRENT_LANDING.read_bytes(), owner)
        class Links(HTMLParser):
            def __init__(self):
                super().__init__(); self.links = set()
            def handle_starttag(self, tag, attrs):
                if tag == 'a':
                    self.links.add(dict(attrs).get('href'))
        links = Links(); links.feed(owner.decode())
        self.assertTrue({'men.html', 'women.html', 'shareable.html'} <= links.links)
        for name in ('men.html', 'women.html', 'shareable.html', LEGACY_LANDING.name):
            self.assertTrue((CURRENT_LANDING.parent/name).is_file(), name)

    def test_archived_landing_keeps_exact_authorized_branding_redacted_blob(self):
        body = LEGACY_LANDING.read_bytes()
        # Authorized privacy edit changes branding only; scientific data retained.
        self.assertEqual(len(body), 4905225)
        self.assertEqual(hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest(),
                         'cada0828f27ec035738ed51455701f58cd1a5e16')

    def test_historical_generator_and_owner_landing_keep_separate_exact_outputs(self):
        import build_dashboard
        prior = build_dashboard.outputs()
        self.assertNotIn(CURRENT_LANDING, prior)
        self.assertEqual(prior[LEGACY_LANDING], LEGACY_LANDING.read_text())
        published = build_dashboard.publication_outputs()
        self.assertEqual(published[LEGACY_LANDING], LEGACY_LANDING.read_text())
        self.assertEqual(published[CURRENT_LANDING], (CURRENT_LANDING.parent/'owners.html').read_text())

    def test_browser_migration_changes_only_two_path_literals(self):
        body = (ROOT/'examples/ncaa_review/test_dashboard_browser.cjs').read_bytes()
        original = original_browser_routes(body)
        self.assertEqual(hashlib.sha1(b'blob '+str(len(original)).encode()+b'\0'+original).hexdigest(),
                         '77f2ba655aa35293d0f0e0ab9be7e7db6bb6da7b')
        with self.assertRaises(ValueError):
            original_browser_routes(body.replace(b'previous-live-before-frontier-r01.html', b'wrong.html', 1))

    def test_output_remap_keeps_other_pages_and_rejects_ambiguity(self):
        other = ROOT/'docs/ncaa/b063r9.html'
        self.assertEqual(historical_outputs({CURRENT_LANDING:'old', other:'report'}),
                         {LEGACY_LANDING:'old', other:'report'})
        with self.assertRaises(ValueError):
            historical_outputs({CURRENT_LANDING:'one', LEGACY_LANDING:'two'})

    def test_standalone_legacy_writers_never_write_current_owner_landing(self):
        for filename in ('b063r2_dashboard.py', 'b063r9_status.py'):
            writes = {}
            script = ROOT/'examples/ncaa_review'/filename
            def capture(path, text, *args, **kwargs):
                writes[path] = text
                return len(text)
            with self.subTest(writer=filename), patch('sys.argv', [str(script)]), \
                 patch.object(Path, 'mkdir'), patch.object(Path, 'write_text', capture), \
                 contextlib.redirect_stdout(io.StringIO()):
                runpy.run_path(str(script), run_name='__main__')
            self.assertIn(LEGACY_LANDING, writes)
            self.assertNotIn(CURRENT_LANDING, writes)


if __name__ == '__main__':
    unittest.main()
