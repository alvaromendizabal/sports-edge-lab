"""Run original dated checks only from authenticated, complete owner archives.

The two December 6 reports were withdrawn before this publication. Their exact
retained public inventory is checked instead of claiming historical test passes.
Current V16 coverage, clocks, privacy and browser checks run separately in CI.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
PHASES = {"verify": ("verify.py", sys.executable), "browser": ("browser.cjs", "node")}
SCOPES = {
    "T15_20261206": {
        "directory": "tracks/nfl/current/research/t15-20261206",
        "files": {
            "POSTSEASON_CALENDAR_AUDIT.md": (1342, "3a3cdf2dab41d9fc3eba3ea376afca4d30411f43"),
            "README.md": (6646, "eb4ee9b6cd9030e13cf71eeb37ca1de27a68ed1c"),
            "index.html": (672, "6013dd959ff029a4fc9c9e806f32bbccc95ba310"),
        },
    },
    "FORECAST_BOARD_20261206": {
        "directory": "tracks/nfl/current/research/forecast-board-20261206",
        "files": {
            "README.md": (17484, "b1b473f79fbb791d5edae6ee8d809d30232ef942"),
            "all-27-dated-forecasts.html": (672, "6013dd959ff029a4fc9c9e806f32bbccc95ba310"),
            "all-27-dated-forecasts.md": (6382, "2c914cd9ce3587572fbc9a33991c7d5dca24a5b0"),
            "index.html": (672, "6013dd959ff029a4fc9c9e806f32bbccc95ba310"),
            "preview-1131.html": (672, "6013dd959ff029a4fc9c9e806f32bbccc95ba310"),
        },
    },
}

def require(condition, message):
    if not condition:
        raise ValueError(message)

def git_blob(raw):
    return hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()

def verify_retirement(edition, root=ROOT):
    require(edition in SCOPES, "Unknown dated scope cannot be deferred")
    spec = SCOPES[edition]
    folder = Path(root) / spec["directory"]
    require(folder.is_dir() and not folder.is_symlink(), "Retired public directory missing or redirected")
    paths = list(folder.rglob("*"))
    require(not any(p.is_symlink() or p.is_dir() for p in paths), "Unexpected retired public directory or symlink")
    require({p.name for p in paths} == set(spec["files"]), "Retired public file inventory changed")
    for name, (size, digest) in spec["files"].items():
        raw = (folder / name).read_bytes()
        require(len(raw) == size and git_blob(raw) == digest, "Retained public identity changed: " + name)
    require(not (folder / "verify.py").exists() and not (folder / "browser.cjs").exists(),
            "A historical check reappeared without review")
    return folder

def verify_archive(edition, supplied, pin):
    require(edition in SCOPES, "Unknown dated archive scope")
    require(re.fullmatch(r"[0-9a-f]{64}", pin or "") is not None,
            "Explicit archive requires NFL_" + edition + "_ARCHIVE_MANIFEST_SHA256")
    given = Path(supplied)
    require(given.is_dir() and not given.is_symlink(), "Explicit archive directory missing or redirected")
    archive = given.resolve()
    manifest_path = archive / "ARCHIVE_AUTHENTICATION.json"
    require(manifest_path.is_file() and not manifest_path.is_symlink(), "Explicit archive manifest missing or redirected")
    raw = manifest_path.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == pin, "Explicit archive external manifest pin differs")
    manifest = json.loads(raw)
    require(manifest.get("schema") == "NFL_DATED_PUBLICATION_ARCHIVE_V1" and manifest.get("edition") == edition,
            "Explicit archive edition differs")
    files = manifest.get("files")
    required = {SCOPES[edition]["directory"] + "/" + name for name in ("verify.py", "browser.cjs", "index.html")}
    require(isinstance(files, dict) and required <= set(files),
            "Explicit archive lacks original verification, browser or page bytes")
    paths = list(archive.rglob("*"))
    require(not any(p.is_symlink() for p in paths), "Explicit archive contains a symlink")
    actual = {p.relative_to(archive).as_posix() for p in paths if p.is_file() and p != manifest_path}
    require(actual == set(files), "Explicit archive has missing or unpinned files")
    for name, item in files.items():
        relative = Path(name)
        require(not relative.is_absolute() and ".." not in relative.parts and relative.as_posix() == name,
                "Explicit archive path is not canonical")
        path = (archive / relative).resolve()
        require(path.is_relative_to(archive), "Explicit archive path escapes root")
        data = path.read_bytes()
        require(isinstance(item, dict) and type(item.get("bytes")) is int and item["bytes"] == len(data)
                and item.get("sha256") == hashlib.sha256(data).hexdigest(), "Explicit archive bytes differ: " + name)
    return archive

def execute_phase(phase, root=ROOT, environ=None, runner=None):
    require(phase in PHASES, "Unknown historical check phase cannot be deferred")
    environ = os.environ if environ is None else environ
    runner = subprocess.run if runner is None else runner
    resolved = {}
    # Authenticate every requested scope before running any historical script.
    for edition in SCOPES:
        key = "NFL_" + edition + "_ARCHIVE_ROOT"
        pin_key = "NFL_" + edition + "_ARCHIVE_MANIFEST_SHA256"
        supplied, pin = environ.get(key), environ.get(pin_key)
        if supplied:
            resolved[edition] = verify_archive(edition, supplied, pin)
        else:
            require(not pin, "Archive manifest pin supplied without explicit root")
            verify_retirement(edition, root)
            resolved[edition] = None
    records = []
    script, interpreter = PHASES[phase]
    for edition, archive in resolved.items():
        original = SCOPES[edition]["directory"] + "/" + script
        if archive is None:
            record = {"schema": "NFL_DATED_SCRIPT_DEFERRAL_V1", "edition": edition,
                      "status": "DEFERRED_WITHDRAWN_PUBLIC_SCRIPT", "original_command": interpreter + " " + original,
                      "phase": phase, "historical_result_pass_claimed": False,
                      "retained_inventory_verified": True,
                      "archive_opt_in": "NFL_" + edition + "_ARCHIVE_ROOT with NFL_" + edition + "_ARCHIVE_MANIFEST_SHA256"}
        else:
            # Preserve both the original repository-relative command and cwd.
            runner([interpreter, original], cwd=str(archive), check=True)
            record = {"schema": "NFL_DATED_SCRIPT_EXECUTION_V1", "edition": edition,
                      "status": "ORIGINAL_AUTHENTICATED_ARCHIVE_CHECK_PASSED", "phase": phase,
                      "original_command": interpreter + " " + original}
        print(json.dumps(record, sort_keys=True), flush=True)
        records.append(record)
    return records

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase", choices=tuple(PHASES), required=True)
    execute_phase(parser.parse_args().phase)
