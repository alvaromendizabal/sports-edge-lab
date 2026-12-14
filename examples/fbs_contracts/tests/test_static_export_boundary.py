"""Invented static-export fixtures: exclusion custody and no active private links."""
from copy import deepcopy
import hashlib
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


class ReviewedV17BinaryBoundary(unittest.TestCase):
    def setUp(self):
        self.binary = 'docs/fbs/v17/assets/fbs-data-' + '1' * 64 + '.bin'
        self.offline = 'docs/fbs/v17/offline/game-center-v193-r9-' + '2' * 12 + '.zip'
        self.reviewed = {
            self.binary: {'git_blob_sha1': 'a' * 40, 'bytes': 150},
            self.offline: {'git_blob_sha1': 'b' * 40, 'bytes': 250},
        }
        self.excluded = {'docs/fbs/v15/owner-runs/invented/board.zip':
                         {'git_blob_sha1': 'c' * 40, 'bytes': 350}}
        self.entries = {**deepcopy(self.reviewed), **deepcopy(self.excluded),
                        'docs/fbs/index.html': {'git_blob_sha1': 'd' * 40, 'bytes': 20}}

    def test_exact_binary_exceptions_do_not_expand_extension_policy(self):
        actual = export.select_public_names(self.entries, self.excluded, self.reviewed)
        self.assertEqual(actual, sorted([self.binary, self.offline, 'docs/fbs/index.html']))
        self.assertNotIn('.bin', export.ALLOWED)
        self.assertNotIn('.zip', export.ALLOWED)
        self.assertNotIn('.py', export.ALLOWED)

    def test_dated_presentation_delta_requires_its_exact_reviewed_identity(self):
        name = 'docs/fbs/v17/offline/porcelain-20261214/patch-' + '4' * 64 + '.bin'
        identity = {'git_blob_sha1': 'e' * 40, 'bytes': 300}
        entries = {**self.entries, name: identity}
        reviewed = {**self.reviewed, name: identity}
        self.assertIn(name, export.select_public_names(entries, self.excluded, reviewed))
        self.assertNotIn('.bin', export.ALLOWED)
        with self.assertRaisesRegex(ValueError, 'unreviewed public file type'):
            export.select_public_names(entries, self.excluded, self.reviewed)
        with self.assertRaisesRegex(ValueError, 'reviewed V17 source identity changed'):
            export.select_public_names({**entries, name: {'git_blob_sha1': 'f' * 40, 'bytes': 300}},
                                       self.excluded, reviewed)
        with self.assertRaisesRegex(ValueError, 'reviewed V17 source identity changed'):
            export.select_public_names({**entries, name: {'git_blob_sha1': 'e' * 40, 'bytes': 301}},
                                       self.excluded, reviewed)

    def test_dated_presentation_exception_does_not_admit_other_dates_or_payloads(self):
        identity = {'git_blob_sha1': 'e' * 40, 'bytes': 300}
        for name in ('docs/fbs/v17/offline/porcelain-20261215/patch-' + '4' * 64 + '.bin',
                     'docs/fbs/v17/offline/porcelain-20261214/arbitrary.bin',
                     'docs/fbs/v17/offline/porcelain-20261214/patch-' + '4' * 64 + '.pyz'):
            with self.subTest(name=name), self.assertRaisesRegex(ValueError, 'finite public scope'):
                export.select_public_names({**self.entries, name: identity}, self.excluded,
                                           {**self.reviewed, name: identity})

    def test_model_input_delta_requires_its_exact_reviewed_blob_and_size(self):
        name = 'docs/fbs/v17/offline/model-inputs-20261214/patch-' + '5' * 64 + '.bin'
        identity = {'git_blob_sha1': 'e' * 40, 'bytes': 300}
        entries = {**self.entries, name: identity}
        reviewed = {**self.reviewed, name: identity}
        self.assertIn(name, export.select_public_names(entries, self.excluded, reviewed))
        self.assertNotIn('.bin', export.ALLOWED)
        with self.assertRaisesRegex(ValueError, 'unreviewed public file type'):
            export.select_public_names(entries, self.excluded, self.reviewed)
        for changed in ({'git_blob_sha1': 'f' * 40, 'bytes': 300},
                        {'git_blob_sha1': 'e' * 40, 'bytes': 301}):
            with self.subTest(changed=changed), self.assertRaisesRegex(ValueError, 'reviewed V17 source identity changed'):
                export.select_public_names({**entries, name: changed}, self.excluded, reviewed)

    def test_model_input_exception_rejects_other_dates_and_non_delta_payloads(self):
        identity = {'git_blob_sha1': 'e' * 40, 'bytes': 300}
        for name in ('docs/fbs/v17/offline/model-inputs-20261215/patch-' + '5' * 64 + '.bin',
                     'docs/fbs/v17/offline/model-inputs-20261214/arbitrary.bin',
                     'docs/fbs/v17/offline/model-inputs-20261214/patch-' + '5' * 64 + '.pyz'):
            with self.subTest(name=name), self.assertRaisesRegex(ValueError, 'finite public scope'):
                export.select_public_names({**self.entries, name: identity}, self.excluded,
                                           {**self.reviewed, name: identity})

    def test_unknown_binary_inside_or_outside_v17_remains_rejected(self):
        for name in ('docs/fbs/v17/assets/fbs-part-' + '3' * 64 + '.bin',
                     'docs/fbs/v17/offline/unknown.zip', 'docs/fbs/unknown.zip',
                     'docs/fbs/v17/private.py', 'docs/fbs/unknown.bin'):
            changed = {**self.entries, name: {'git_blob_sha1': 'e' * 40, 'bytes': 15}}
            with self.subTest(name=name), self.assertRaisesRegex(ValueError, 'unreviewed public file type'):
                export.select_public_names(changed, self.excluded, self.reviewed)

    def test_changed_or_missing_reviewed_blob_rejects(self):
        for name in self.reviewed:
            for changed in (
                {**self.entries, name: {'git_blob_sha1': 'f' * 40, 'bytes': self.entries[name]['bytes']}},
                {**self.entries, name: {'git_blob_sha1': self.entries[name]['git_blob_sha1'], 'bytes': 1}},
                {n: v for n, v in self.entries.items() if n != name},
            ):
                with self.subTest(name=name), self.assertRaisesRegex(ValueError, 'reviewed V17 source identity changed'):
                    export.select_public_names(changed, self.excluded, self.reviewed)

    def test_exception_registry_cannot_admit_other_payload_types_or_paths(self):
        for name in ('docs/nba/v17/assets/fbs-data-' + '1' * 64 + '.bin',
                     'docs/fbs/v17/assets/../../private.bin', 'docs/fbs/v17/private.py',
                     'docs/fbs/v17/offline/owner-package.pyz', 'docs/fbs/v17/assets/arbitrary.bin'):
            identity = {'git_blob_sha1': 'a' * 40, 'bytes': 10}
            with self.subTest(name=name), self.assertRaises(ValueError):
                export.select_public_names({**self.entries, name: identity}, self.excluded,
                                           {**self.reviewed, name: identity})

    def test_malformed_identity_and_exclusion_overlap_reject(self):
        for identity in ({'git_blob_sha1': 'a' * 40, 'bytes': True},
                         {'git_blob_sha1': 'not-an-object-id', 'bytes': 20},
                         {'git_blob_sha1': 'a' * 40, 'bytes': -1},
                         {'git_blob_sha1': 'a' * 40, 'bytes': 20, 'allow_any': True}):
            with self.subTest(identity=identity), self.assertRaisesRegex(ValueError, 'identity is not exact'):
                export.select_public_names(self.entries, self.excluded,
                                           {**self.reviewed, self.binary: identity})
        with self.assertRaisesRegex(ValueError, 'overlap'):
            export.select_public_names(self.entries, {**self.excluded, self.binary: self.reviewed[self.binary]},
                                       self.reviewed)

    def test_ordinary_future_json_gzip_and_historical_exclusions_keep_prior_rules(self):
        name = 'docs/fbs/v17/weekly/invented/panels/selected.json.gz'
        entries = {**self.entries, name: {'git_blob_sha1': 'e' * 40, 'bytes': 15}}
        self.assertIn(name, export.select_public_names(entries, self.excluded, self.reviewed))
        blocked = next(iter(self.excluded))
        entries[blocked] = {'git_blob_sha1': 'f' * 40, 'bytes': 350}
        with self.assertRaisesRegex(ValueError, 'excluded source identity changed'):
            export.select_public_names(entries, self.excluded, self.reviewed)


class ReviewedOutsideNavigation(unittest.TestCase):
    @staticmethod
    def identity(raw):
        return {'git_blob_sha1': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest(),
                'bytes': len(raw)}

    def setUp(self):
        self.source = 'docs/fbs/index.html'
        self.raw = b'<p>17 / 29 unchanged.</p><a href="../../examples/invented.py">Old code</a><a href="v123/">Earlier review</a>'
        self.entries = {self.source: self.identity(self.raw),
                        'docs/fbs/v123/index.html': self.identity(b'<p>Invented review</p>')}
        self.outside = {'examples/invented.py': self.identity(b'# invented withheld body\n')}
        self.rules = [
            {'source': self.source, 'source_identity': self.entries[self.source],
             'target': '../../examples/invented.py', 'resolved': 'examples/invented.py',
             'action': 'INERT', 'occurrences': 1, 'target_identity': self.outside['examples/invented.py']},
            {'source': self.source, 'source_identity': self.entries[self.source],
             'target': 'v123/', 'resolved': 'docs/fbs/v123', 'action': 'LOCAL_INDEX', 'occurrences': 1,
             'target_identity': self.entries['docs/fbs/v123/index.html'],
             'destination': 'docs/fbs/v123/index.html', 'replacement': 'v123/index.html'},
        ]

    def test_exact_payload_is_inert_and_known_exported_index_stays_local(self):
        navigation = export.prepare_navigation(self.rules, self.entries, self.outside)
        result, count = export.public_html(self.raw, self.source, {}, navigation=navigation)
        self.assertEqual(count, 2)
        self.assertIn(b'17 / 29 unchanged.', result)
        self.assertIn(b'Old code', result)
        self.assertIn(b'<code>../../examples/invented.py</code>', result)
        self.assertIn(export.UNAVAILABLE.encode(), result)
        self.assertIn(b'href="v123/index.html"', result)
        self.assertNotIn(b'href="../../examples/invented.py"', result)
        self.assertNotIn(b'github.com', result)

    def test_changed_source_metadata_or_bytes_reject_before_projection(self):
        changed = deepcopy(self.entries)
        changed[self.source]['bytes'] += 1
        with self.assertRaisesRegex(ValueError, 'source identity changed'):
            export.prepare_navigation(self.rules, changed, self.outside)
        navigation = export.prepare_navigation(self.rules, self.entries, self.outside)
        with self.assertRaisesRegex(ValueError, 'source body changed'):
            export.public_html(self.raw + b'!', self.source, {}, navigation=navigation)

    def test_changed_inert_target_or_local_destination_rejects(self):
        outside = deepcopy(self.outside)
        outside['examples/invented.py']['git_blob_sha1'] = 'f' * 40
        with self.assertRaisesRegex(ValueError, 'inert target identity changed'):
            export.prepare_navigation(self.rules, self.entries, outside)
        entries = deepcopy(self.entries)
        entries['docs/fbs/v123/index.html']['bytes'] += 1
        with self.assertRaisesRegex(ValueError, 'local index identity changed'):
            export.prepare_navigation(self.rules, entries, self.outside)

    def test_unknown_payload_and_directory_still_fail_actual_link_resolver(self):
        for target in ('../../examples/unknown.py', '../../notebooks/unknown.ipynb', 'unknown/', 'v123/'):
            with self.subTest(target=target), self.assertRaisesRegex(ValueError, 'outside target is not a reviewed public type'):
                export.public_link(target, self.source, 'a' * 40, set(self.entries), {})

    def test_v17_selected_index_home_links_stay_relative(self):
        for source in ('docs/fbs/v17/index.html',
                       'docs/fbs/v17/weekly/' + '1' * 64 + '/index.html'):
            for target in ('./', './#game-center', './?view=all'):
                with self.subTest(source=source, target=target):
                    self.assertEqual(export.public_link(target, source, 'a' * 40, {source}, {}), target)

    def test_v17_home_link_requires_its_exact_selected_index(self):
        for source, target, selected in (
            ('docs/fbs/v17/index.html', './', set()),
            ('docs/fbs/v17/other.html', './', {'docs/fbs/v17/index.html'}),
            ('docs/fbs/v17/index.html', '../', {'docs/fbs/v17/index.html'}),
            ('docs/fbs/v17/index.html', 'unknown/', {'docs/fbs/v17/index.html'}),
            ('docs/nba/v17/index.html', './', {'docs/nba/v17/index.html'}),
        ):
            with self.subTest(source=source, target=target), self.assertRaisesRegex(
                    ValueError, 'outside target is not a reviewed public type'):
                export.public_link(target, source, 'a' * 40, selected, {})

    def test_v17_header_home_link_passes_actual_html_callback_unchanged(self):
        source = 'docs/fbs/v17/index.html'
        raw = b'<!doctype html><a class="brand" href="./">Janus</a><script>{"correct":17,"graded":29}</script>'
        link = lambda target, name: export.public_link(target, name, 'a' * 40, {source}, {})
        actual, changes = export.public_html(raw, source, {}, link)
        self.assertEqual(actual, raw)
        self.assertEqual(changes, 0)

    def test_changed_resolution_action_or_occurrence_count_rejects(self):
        for mutate in (
            lambda rows: rows[0].update(resolved='examples/other.py'),
            lambda rows: rows[1].update(replacement='https://unreviewed.example.invalid/'),
            lambda rows: rows[0].update(action='NEW_EXTERNAL_LINK'),
        ):
            changed = deepcopy(self.rules); mutate(changed)
            with self.assertRaises(ValueError):
                export.prepare_navigation(changed, self.entries, self.outside)
        changed = deepcopy(self.rules); changed[0]['occurrences'] = 2
        navigation = export.prepare_navigation(changed, self.entries, self.outside)
        with self.assertRaisesRegex(ValueError, 'occurrence count changed'):
            export.public_html(self.raw, self.source, {}, navigation=navigation)


if __name__ == '__main__':
    unittest.main()
