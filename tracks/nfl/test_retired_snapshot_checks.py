"""Invented identity/archive failures for the exact dated-script deferral boundary."""
import contextlib
import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest import mock
from tracks.nfl import retired_snapshot_checks as checks

class DatedSnapshotBoundaryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.folder = self.root / "invented-report"
        self.folder.mkdir()
        raw = b"Invented retained public redirect.\n"
        (self.folder / "index.html").write_bytes(raw)
        self.scope = {"T15_20261206": {"directory": "invented-report", "files": {
            "index.html": (len(raw), checks.git_blob(raw))}}}
        self.patch = mock.patch.object(checks, "SCOPES", self.scope)
        self.patch.start()
        self.addCleanup(self.patch.stop)

    def run_phase(self, phase="verify", environ=None, runner=None):
        with contextlib.redirect_stdout(io.StringIO()):
            return checks.execute_phase(phase, root=self.root, environ=environ or {}, runner=runner)

    def archive(self):
        folder = self.root / "invented-archive"
        folder.mkdir()
        data = {"invented-report/verify.py": b"# invented original checker\n", "invented-report/browser.cjs": b"// invented browser checker\n",
                "invented-report/index.html": b"<p>invented archived page</p>\n"}
        for name, raw in data.items():
            (folder / name).parent.mkdir(parents=True, exist_ok=True)
            (folder / name).write_bytes(raw)
        manifest = {"schema": "NFL_DATED_PUBLICATION_ARCHIVE_V1", "edition": "T15_20261206", "files": {
            name: {"bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()} for name, raw in data.items()}}
        raw = (json.dumps(manifest, sort_keys=True) + "\n").encode()
        (folder / "ARCHIVE_AUTHENTICATION.json").write_bytes(raw)
        env = {"NFL_T15_20261206_ARCHIVE_ROOT": str(folder),
               "NFL_T15_20261206_ARCHIVE_MANIFEST_SHA256": hashlib.sha256(raw).hexdigest()}
        return folder, env

    def test_exact_retirement_names_deferral_without_historical_pass(self):
        for phase in ("verify", "browser"):
            records = self.run_phase(phase)
            self.assertEqual(len(records), 1)
            self.assertEqual(records[0]["status"], "DEFERRED_WITHDRAWN_PUBLIC_SCRIPT")
            self.assertFalse(records[0]["historical_result_pass_claimed"])

    def test_missing_changed_or_unrecognized_retained_inventory_fails(self):
        file = self.folder / "index.html"
        original = file.read_bytes()
        for mutate, undo in (
            (lambda: file.unlink(), lambda: file.write_bytes(original)),
            (lambda: file.write_bytes(original + b"changed"), lambda: file.write_bytes(original)),
            (lambda: (self.folder / "unreviewed.json").write_text("{}"), lambda: (self.folder / "unreviewed.json").unlink()),
        ):
            mutate()
            with self.assertRaises(ValueError): self.run_phase()
            undo()

    def test_unknown_scope_and_phase_fail(self):
        with self.assertRaises(ValueError): checks.verify_retirement("UNKNOWN", self.root)
        with self.assertRaises(ValueError): self.run_phase("new-check")

    def test_explicit_missing_archive_or_pin_never_defers(self):
        for env in ({"NFL_T15_20261206_ARCHIVE_ROOT": str(self.root / "missing")},
                    {"NFL_T15_20261206_ARCHIVE_ROOT": str(self.root / "missing"), "NFL_T15_20261206_ARCHIVE_MANIFEST_SHA256": "0" * 64},
                    {"NFL_T15_20261206_ARCHIVE_MANIFEST_SHA256": "0" * 64}):
            with self.assertRaises(ValueError): self.run_phase(environ=env)

    def test_authenticated_archive_runs_original_python_and_node_scripts(self):
        folder, env = self.archive()
        runner = mock.Mock()
        for phase, (script, interpreter) in checks.PHASES.items():
            records = self.run_phase(phase, env, runner)
            self.assertEqual(records[0]["status"], "ORIGINAL_AUTHENTICATED_ARCHIVE_CHECK_PASSED")
            runner.assert_called_with([interpreter, "invented-report/" + script], cwd=str(folder), check=True)
        self.assertEqual(runner.call_count, 2)

    def test_bad_pin_missing_file_changed_bytes_extra_file_and_symlink_fail(self):
        folder, env = self.archive()
        bad = dict(env); bad["NFL_T15_20261206_ARCHIVE_MANIFEST_SHA256"] = "0" * 64
        with self.assertRaises(ValueError): self.run_phase(environ=bad)
        file = folder / "invented-report/verify.py"; original = file.read_bytes()
        for mutate, undo in (
            (lambda: file.unlink(), lambda: file.write_bytes(original)),
            (lambda: file.write_bytes(original + b"changed"), lambda: file.write_bytes(original)),
            (lambda: (folder / "extra.json").write_text("{}"), lambda: (folder / "extra.json").unlink()),
            (lambda: (folder / "redirect").symlink_to(file), lambda: (folder / "redirect").unlink()),
        ):
            mutate()
            with self.assertRaises(ValueError): self.run_phase(environ=env)
            undo()

    def test_original_script_failure_is_not_reclassified_as_deferral(self):
        _, env = self.archive()
        failure = RuntimeError("invented original checker failure")
        with self.assertRaisesRegex(RuntimeError, "original checker failure"):
            self.run_phase(environ=env, runner=mock.Mock(side_effect=failure))

if __name__ == "__main__":
    unittest.main()
