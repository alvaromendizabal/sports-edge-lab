"""Keep public retirement checks active while original private fixtures are absent."""
import hashlib,json,os,re,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
import legacy_publication_fixtures as fixtures
import test_n219_result_refresh as n219

class PublicRetirementContracts(unittest.TestCase):
    # This original exact-line grading assertion needs no withdrawn data and
    # therefore remains active even when the historical fixture class defers.
    test_original_exact_line_grading=n219.N219ResultRefresh.test_grade_rule_rejects_wrong_side_and_handles_push_and_nonfinal

    def test_exact_public_redirects_and_withdrawn_fixture_scope(self):
        for edition in ('N219','N220'):
            with self.subTest(edition=edition):
                result=fixtures.verify_public_retirement(edition)
                self.assertEqual(result['status'],'WITHDRAWN_PUBLIC_FIXTURES_VERIFIED')
                self.assertFalse(result['historical_results_validated'])

    def test_current_route_is_v16_public_and_distinct_from_the_retired_layout(self):
        # The old N206-layout assertion is retained only for an authenticated
        # N220 archive. Today's route is governed by the mandatory V16 gates.
        body=(fixtures.PUBLIC_ROOT/'index.html').read_text()
        match=re.search(r'<script\s+id="nfl-data"\s+type="application/json">(.*?)</script>',body,re.S)
        self.assertIsNotNone(match)
        data=json.loads(match.group(1))
        self.assertEqual(data['schema'],'NFL_V16_PUBLIC_DASHBOARD_R1')
        self.assertEqual(data['meta']['audience'],'public')
        self.assertIn('id="view"',body)
        self.assertEqual({p['market'] for p in data['panels'].values()},{'winner','spread','total'})

    def test_changed_redirect_or_unrecognized_fixture_cannot_be_deferred(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            for edition in fixtures.EDITIONS['N219']:
                path=root/fixtures.PREFIX/edition/'index.html';path.parent.mkdir(parents=True)
                path.write_bytes((fixtures.PUBLIC_ROOT/fixtures.PREFIX/edition/'index.html').read_bytes())
            fixtures.verify_public_retirement('N219',root)
            path=root/fixtures.PREFIX/'n219/index.html';path.write_bytes(path.read_bytes()+b' ')
            with self.assertRaises(ValueError):fixtures.verify_public_retirement('N219',root)
            path.write_bytes((fixtures.PUBLIC_ROOT/fixtures.PREFIX/'n219/index.html').read_bytes())
            (path.parent/'unexpected.json').write_text('{"invented":true}')
            with self.assertRaises(ValueError):fixtures.verify_public_retirement('N219',root)
            with self.assertRaises(ValueError):fixtures.verify_public_retirement('UNKNOWN',root)

    def test_unknown_new_assertion_cannot_join_a_historical_deferral(self):
        names=fixtures.DEFERRED_METHODS['N219']+list(fixtures.ALWAYS_RUN_METHODS['N219'])+['test_new_unreviewed_assertion']
        invented=type('InventedExpandedArchiveCase',(unittest.TestCase,),{name:lambda self:None for name in names})
        with patch.object(fixtures,'resolve_historical_root',return_value=None):
            with self.assertRaises(ValueError):fixtures.historical_root_or_defer(invented,'N219',fixtures.ALWAYS_RUN_METHODS['N219'])

class ExplicitArchiveContracts(unittest.TestCase):
    def archive(self,root,edition='N219'):
        for name in fixtures.REQUIRED[edition]:
            path=root/name;path.parent.mkdir(parents=True,exist_ok=True)
            path.write_bytes(b'{"invented_fixture":true,"files":{}}\n')
        values={p.relative_to(root).as_posix():{'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in root.rglob('*') if p.is_file()}
        raw=(json.dumps({'schema':'NFL_LEGACY_PUBLICATION_ARCHIVE_V1','edition':edition,'files':values},sort_keys=True)+'\n').encode()
        (root/'ARCHIVE_AUTHENTICATION.json').write_bytes(raw)
        return hashlib.sha256(raw).hexdigest()

    def test_explicit_pinned_archive_is_read_and_changed_bytes_fail(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp);pin=self.archive(root)
            self.assertEqual(fixtures.verify_archive('N219',root,pin),root.resolve())
            (root/fixtures.REQUIRED['N219'][0]).write_text('changed invented fixture')
            with self.assertRaises(ValueError):fixtures.verify_archive('N219',root,pin)

    def test_supplied_missing_or_wrong_archive_never_falls_back_to_deferral(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp);pin=self.archive(root)
            with patch.dict(os.environ,{'NFL_N219_ARCHIVE_ROOT':str(root),'NFL_N219_ARCHIVE_MANIFEST_SHA256':'0'*64}):
                with self.assertRaises(ValueError):fixtures.resolve_historical_root('N219')
            with patch.dict(os.environ,{'NFL_N219_ARCHIVE_ROOT':str(root/'missing'),'NFL_N219_ARCHIVE_MANIFEST_SHA256':pin}):
                with self.assertRaises(FileNotFoundError):fixtures.resolve_historical_root('N219')
            with patch.dict(os.environ,{'NFL_N219_ARCHIVE_ROOT':str(root),'NFL_N219_ARCHIVE_MANIFEST_SHA256':''}):
                with self.assertRaises(ValueError):fixtures.resolve_historical_root('N219')
            (root/fixtures.REQUIRED['N219'][0]).unlink()
            with self.assertRaises(ValueError):fixtures.verify_archive('N219',root,pin)

    def test_unpinned_extra_file_and_archive_scope_drift_are_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp);pin=self.archive(root)
            with self.assertRaises(ValueError):fixtures.verify_archive('N220',root,pin)
            (root/'extra.json').write_text('{"invented":true}')
            with self.assertRaises(ValueError):fixtures.verify_archive('N219',root,pin)

if __name__=='__main__':unittest.main()
