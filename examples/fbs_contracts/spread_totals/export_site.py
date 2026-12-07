"""Export an exact Git commit's public FBS tree with small root navigation.

All historical FBS routes remain. No other owner's files, private owner package,
provider cache, model state or credentials are read. This does not deploy a Site.
"""
from __future__ import annotations
import argparse
import hashlib
import html
import importlib.util
import json
from pathlib import Path
import posixpath
import re
import struct
import subprocess
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
REPO = "https://github.com/alvaromendizabal/sports-edge-lab"
ALLOWED = {".html", ".css", ".js", ".json", ".csv", ".md", ".gz", ".svg", ".png", ".jpg", ".webp"}
REVIEWED_TEXT_ASSETS = {
    "docs/fbs/v15/research/2026-12-07-owner-audit/reconcile.py":
        "92f43f5de4e27872badd908bf942e439cafde5b86d5998352c8715fb9981f1bb",
    "docs/fbs/v15/research/2026-12-07-owner-audit/bounds/recheck_fbs_bounds.py":
        "aa241e9b1972b0599cc4b7536514135e18e055059ffc43860d0e17015bbc1dfb",
    "docs/fbs/v15/research/v160/supplemental.py":
        "7a485dc870e85d62660a1e00b23393a133f66593e7679b835bfbdd67553efb3a",
    "docs/fbs/v15/research/v160/check_science.py":
        "de2cd39d91fe08fbf8705b876b55a59889e407c72fe8e9f1be33f35532efe515",
    "docs/fbs/v15/research/v160/feature_study.py":
        "5c74d40baf72e0bdd50f4b056d91d3706ee048e494bf819b5b6b28e66bdbb9af",
    "docs/fbs/v15/research/v160/v160_forward.py":
        "ca55ea293ae8a376e17fba014825f7db81c6d9480a2342a45872abf85b07f744",
    "docs/fbs/v15/research/v160/v160_science.py":
        "bebac372e1eb061c63c6f0d398f5f6e19c2b0159db97dfb5562f586d5d9b15bd",
    "docs/fbs/v15/research/transfer-ledger-entry.jsonl":
        "f8fbf914c43c5bcdaf78f24415c09b3b2f37debe58b5f6da5b80bd57b5864f4c",
    "docs/fbs/v14/research/settlement-weekly-2026-12-06/paired_effects.py":
        "2b0e6385d0f469a637d43716499678ec0f7425b87446ec08127343266bf18245",
    "docs/fbs/v14/research/settlement-weekly-2026-12-06/weekly_replay.py":
        "3ed6f1274cbc3a7475772b8e0fb6c019c4d6f24603657acb835a1bb194eb40ea",
    "docs/fbs/spread-totals/graphics/FBS_V124_GRAPHICS_ALT_TEXT.txt":
        "9510f5a85de0cfa2d48af3d88f698e684eb47f423fb40f01ce9abe317210d5dd",
}
BOARD = "docs/fbs/spread-totals/"
HOME_TARGET = "spread-totals/"


def homepage():
    """Navigate to the exact canonical route without copying its large assets."""
    return b'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="refresh" content="0; url=spread-totals/">
<title>FBS Spread &amp; Totals &middot; Sports Edge Lab</title>
<style>body{max-width:44rem;margin:12vh auto;padding:1.5rem;font:18px/1.6 system-ui,sans-serif;color:#f3f7fb;background:#08111f}a{color:#a9d1ff}a:focus-visible{outline:3px solid #a1ebcb;outline-offset:4px}</style>
</head>
<body>
<main>
<h1>FBS Spread &amp; Totals</h1>
<p><a href="spread-totals/">Open the all-game Spread &amp; Totals board</a>.</p>
<p>The board displays its release, forecast cutoff, coverage and publication status.</p>
<p><a href="retained-index-before-spread-totals.html">Open the preserved earlier FBS homepage</a>.</p>
</main>
</body>
</html>
'''


def require(value, message):
    if not value:
        raise ValueError(message)


def committed(commit, path):
    return subprocess.check_output(["git", "show", f"{commit}:{path}"], cwd=ROOT)


def export(commit, output):
    require(re.fullmatch(r"[0-9a-f]{40}", commit), "full exact source commit required")
    subprocess.run(["git", "cat-file", "-e", commit + "^{commit}"], cwd=ROOT, check=True)
    output = Path(output).resolve()
    require(not output.exists() or not any(output.iterdir()), "export destination must be empty")
    for name in ("build_board.py", "board.html.in", "export_site.py", "render_phone_cards.py"):
        rel = "examples/fbs_contracts/spread_totals/" + name
        require(committed(commit, rel) == (ROOT / rel).read_bytes(), "helper differs from exact commit: " + rel)
    spec = importlib.util.spec_from_file_location("fbs_spread_totals_exact_export", HERE / "build_board.py")
    builder = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(builder)
    data_raw = committed(commit, BOARD + "board.json")
    data = json.loads(data_raw)
    body = committed(commit, BOARD + "index.html")
    require(builder.build(data).encode() == body, "board differs from exact committed public data")
    science = {k: v for k, v in data.items() if k != "graphics"}
    digest = hashlib.sha256(json.dumps(science, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()).hexdigest()
    if data.get("graphics"):
        require(data["graphics"]["science_sha256"] == digest, "phone graphics refer to a different scientific snapshot")
        for item in data["graphics"]["pages"]:
            require(re.fullmatch(r"graphics/[a-z0-9_]+\.png", item["file"]), "invalid graphic path")
            raw = committed(commit, BOARD + item["file"])
            require(len(raw) == item["bytes"] and hashlib.sha256(raw).hexdigest() == item["sha256"], "graphic bytes changed")
            require(raw[:8] == b"\x89PNG\r\n\x1a\n" and struct.unpack(">II", raw[16:24]) == (1290, 2796),
                    "phone graphic dimensions changed")
    names = subprocess.check_output(["git", "ls-tree", "-r", "--name-only", commit, "docs/fbs"], cwd=ROOT, text=True).splitlines()
    require(names and all(n.startswith("docs/fbs/") for n in names), "FBS public tree missing")
    require(all(Path(n).suffix in ALLOWED or Path(n).name == ".nojekyll" or n in REVIEWED_TEXT_ASSETS
                for n in names), "unreviewed public file type")
    for name in set(names).intersection(REVIEWED_TEXT_ASSETS):
        require(hashlib.sha256(committed(commit, name)).hexdigest() == REVIEWED_TEXT_ASSETS[name],
                "reviewed public text bytes changed: " + name)
    sources = set(names)

    def link(target, source):
        parsed = urlsplit(html.unescape(target))
        if parsed.scheme or parsed.netloc:
            return target.replace(REPO + "/tree/main/", REPO + "/tree/" + commit + "/")
        if not parsed.path:
            return target
        resolved = posixpath.normpath(posixpath.join(posixpath.dirname(source), parsed.path))
        if resolved in sources:
            return target
        require(not resolved.startswith(("../", "/")), "navigation escaped repository")
        subprocess.run(["git", "cat-file", "-e", f"{commit}:{resolved}"], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
        return REPO + "/blob/" + commit + "/" + resolved + ("#" + parsed.fragment if parsed.fragment else "")

    output.mkdir(parents=True, exist_ok=True)
    records = {}

    def write(name, raw, source):
        target = output / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(raw)
        records[name] = {"name": name, "source_path": source, "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()}

    for source in names:
        name = source.removeprefix("docs/fbs/")
        raw = committed(commit, source)
        if name.endswith(".html") and not source.startswith(BOARD):
            raw = re.sub(r'href="([^"]+)"', lambda m: 'href="' + link(m.group(1), source) + '"', raw.decode()).encode()
        write(name, raw, source)
    previous = (output / "index.html").read_bytes()
    write("retained-index-before-spread-totals.html", previous, "docs/fbs/index.html")
    # Keep the dashboard and its relative assets at their exact committed route.
    # The root only navigates there; no second board or graphics tree is created.
    write("index.html", homepage(), "examples/fbs_contracts/spread_totals/export_site.py")
    records["index.html"]["transformation"] = "GENERATED_RELATIVE_REDIRECT"
    receipt = {"schema": "fbs.spread-totals.exact-commit-static-export.v1", "source_commit_sha": commit,
               "canonical_repository": REPO, "primary_dashboard_source": BOARD + "index.html",
               "canonical_dashboard_path": "spread-totals/index.html", "homepage_mode": "RELATIVE_REDIRECT",
               "root_redirect_target": HOME_TARGET, "mirrored_root_dashboard_assets": False,
               "previous_homepage_retained_at": "retained-index-before-spread-totals.html",
               "publication_status": "STATIC_EXPORT_VERIFIED_DEPLOYMENT_NOT_PERFORMED",
               "source_json_sha256": hashlib.sha256(data_raw).hexdigest(), "science_sha256": digest,
               "release": data["release"], "clocks": data["clocks"], "population": data["population"],
               "public_files": [records[n] for n in sorted(records)], "owner_runs_started": 0,
               "new_model_fits": 0, "new_provider_calls": 0, "production_model_promoted": False}
    (output / "published-snapshot.json").write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
    for item in records.values():
        raw = (output / item["name"]).read_bytes()
        require(len(raw) == item["bytes"] and hashlib.sha256(raw).hexdigest() == item["sha256"], "export readback mismatch")
    return {"status": "VERIFIED_STATIC_EXPORT_PREPARED", "source_commit": commit, "public_assets": len(records),
            "output": str(output), "new_model_fits": 0, "new_provider_calls": 0, "website_deployed": False,
            "other_owner_files_changed": False}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--commit", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    print(json.dumps(export(args.commit, args.output), sort_keys=True))
