"""Invented static-export fixtures: exclusion custody and no active private links."""
from html.parser import HTMLParser
import unittest

from examples.fbs_contracts.spread_totals import export_site as export


class StaticExportBoundary(unittest.TestCase):
    def setUp(self):
        self.blocked = 'docs/fbs/v15/owner-runs/invented/board.zip'
        self.excluded = {self.blocked: {'git_blob_sha1': 'a' * 40, 'bytes': 1234}}
        self.entries = {self.blocked: dict(self.excluded[self.blocked]),
                        'docs/fbs/index.html': {'git_blob_sha1': 'b' * 40, 'bytes': 25},
                        'docs/fbs/data.json': {'git_blob_sha1': 'c' * 40, 'bytes': 50}}

    def test_exact_exclusion_retains_only_existing_reviewed_types(self):
        self.assertEqual(export.select_public_names(self.entries, self.excluded), ['docs/fbs/data.json', 'docs/fbs/index.html'])
        self.assertNotIn('.zip', export.ALLOWED)
        self.assertNotIn('.py', export.ALLOWED)

    def test_unknown_addition_or_excluded_blob_drift_rejected(self):
        for changed in (
            {**self.entries, 'docs/fbs/new-unreviewed.zip': {'git_blob_sha1': 'd' * 40, 'bytes': 1}},
            {**self.entries, self.blocked: {'git_blob_sha1': 'e' * 40, 'bytes': 1234}},
            {**self.entries, self.blocked: {'git_blob_sha1': 'a' * 40, 'bytes': 1235}},
            {key: value for key, value in self.entries.items() if key != self.blocked},
        ):
            with self.subTest(changed=changed), self.assertRaises(ValueError):
                export.select_public_names(changed, self.excluded)

    def test_board_and_absolute_links_become_inert_without_changing_values(self):
        raw = b'''<!doctype html><html><body><script type="application/json">{"correct":17,"graded":29}</script><a href="../v15/owner-runs/invented/board.zip">Old <b>archive</b></a><a href="https://github.com/alvaromendizabal/sports-edge-lab/blob/main/docs/fbs/v15/owner-runs/invented/board.zip?download=1">Mirror</a><a href="data.json">Reviewed data</a></body></html>'''
        result, changed = export.public_html(raw, 'docs/fbs/spread-totals/latest.html', self.excluded)
        class Links(HTMLParser):
            def __init__(self):super().__init__(); self.hrefs = []
            def handle_starttag(self, tag, attrs):
                for key, value in attrs:
                    if key in {'href', 'src'}:self.hrefs.append(value)
        links = Links();links.feed(result.decode())
        self.assertEqual(changed, 2)
        self.assertEqual(links.hrefs, ['data.json'])
        self.assertIn(b'{"correct":17,"graded":29}', result)
        self.assertIn(b'Old <b>archive</b>', result)
        self.assertEqual(result.count(export.UNAVAILABLE.encode()), 2)
        self.assertIn(b'../v15/owner-runs/invented/board.zip', result)

    def test_active_source_tag_cannot_load_excluded_body(self):
        with self.assertRaises(ValueError):
            export.public_html(b'<script src="v15/owner-runs/invented/board.zip"></script>', 'docs/fbs/index.html', self.excluded)

    def test_normalized_absolute_path_is_still_inert(self):
        raw = b'<a href="https://github.com/alvaromendizabal/sports-edge-lab/blob/main/docs/fbs/v15/owner-runs/invented/sub/../board.zip">Archive</a>'
        result, changed = export.public_html(raw, 'docs/fbs/index.html', self.excluded)
        self.assertEqual(changed, 1)
        self.assertNotIn(b'href=', result)
        self.assertIn(export.UNAVAILABLE.encode(), result)

    def test_each_srcset_candidate_is_checked(self):
        for raw in (b'<img srcset="data.png 1x, v15/owner-runs/invented/board.zip 2x">',
                    b'<img srcset="data.png 1x, v15/owner-runs/invented/board.zip 2x"/>'):
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                export.public_html(raw, 'docs/fbs/index.html', self.excluded)

    def test_markdown_inline_reference_shortcut_and_bare_urls_are_inert(self):
        target = 'v15/owner-runs/invented/board.zip'
        absolute = 'https://github.com/alvaromendizabal/sports-edge-lab/blob/main/docs/fbs/' + target
        raw = ('17 of 29 unchanged.\n[Archive](' + target + ')\n[Reference][saved]\n[saved]\n[saved]: ' + target + '\n' + absolute + '.\n[Reviewed](data.json)\n').encode()
        result, changed = export.public_markdown(raw, 'docs/fbs/index.md', self.excluded)
        self.assertGreaterEqual(changed, 5)
        self.assertNotIn(('](' + target + ')').encode(), result)
        self.assertNotIn(b'[Reference][saved]', result)
        self.assertNotIn(('[saved]: ' + target).encode(), result)
        self.assertIn(b'[Reviewed](data.json)', result)
        self.assertIn(b'17 of 29 unchanged.', result)
        self.assertIn(('`' + absolute + '`').encode(), result)

    def test_nested_markdown_label_does_not_keep_active_destination(self):
        raw = b'[Old [archive]](v15/owner-runs/invented/board.zip)\n'
        result, changed = export.public_markdown(raw, 'docs/fbs/index.md', self.excluded)
        self.assertEqual(changed, 1)
        self.assertNotIn(b'](v15/owner-runs/invented/board.zip)', result)
        self.assertIn(export.UNAVAILABLE.encode(), result)

    def test_reviewed_content_without_excluded_targets_stays_byte_exact(self):
        raw = b'<!DOCTYPE html>\n<a href="data.json">Reviewed</a>\n<script>{"x":1}</script>\n'
        self.assertEqual(export.public_html(raw, 'docs/fbs/spread-totals/index.html', self.excluded), (raw, 0))
        markdown = b'# Results\n\n[Reviewed](data.json)\n\n17 / 29\n'
        self.assertEqual(export.public_markdown(markdown, 'docs/fbs/index.md', self.excluded), (markdown, 0))


if __name__ == '__main__':
    unittest.main()
