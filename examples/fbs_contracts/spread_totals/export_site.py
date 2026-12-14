"""Export an exact Git commit's public FBS tree with small root navigation.

Reviewed historical FBS routes remain. Explicitly excluded source/archive assets
are retained in Git and represented by inactive text in this derived export.
No excluded body, private package or credential is read. This does not deploy a Site.
"""
from __future__ import annotations
import argparse
import hashlib
import html
from html.parser import HTMLParser
import importlib.util
import json
from pathlib import Path
import posixpath
import re
import struct
import subprocess
from urllib.parse import unquote, urlsplit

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
EXCLUSIONS = HERE / "public_export_exclusions.json"
REVIEWED_V17_FILENAME = "public_export_v17_assets.json"
UNAVAILABLE = "unavailable in this public snapshot"


def public_kind(name):
    return Path(name).suffix in ALLOWED or Path(name).name == ".nojekyll" or name in REVIEWED_TEXT_ASSETS


def load_exclusions():
    manifest = json.loads(EXCLUSIONS.read_bytes())
    require(manifest.get("schema") == "FBS_STATIC_EXPORT_EXCLUDED_BLOBS_V1", "unknown exclusion manifest")
    files = manifest["files"]
    require(files and all(n.startswith("docs/fbs/") and not public_kind(n) for n in files), "exclusion scope differs")
    for identity in files.values():
        require(re.fullmatch(r"[0-9a-f]{40}", identity["git_blob_sha1"]) and isinstance(identity["bytes"], int) and identity["bytes"] >= 0,
                "excluded identity is not exact")
    return files


def reviewed_v17_identity(name, identity):
    # This is an exact-blob exception, never permission for a new extension.
    require(isinstance(name, str) and re.fullmatch(
        r"docs/fbs/v17/(?:assets/fbs-(?:data|part|replay)-[0-9a-f]{64}\.bin|"
        r"offline/game-center-v193-r[0-9]+-[0-9a-f]{12}\.zip|"
        r"offline/porcelain-20261214/patch-[0-9a-f]{64}\.bin|"
        r"offline/model-inputs-20261214/patch-[0-9a-f]{64}\.bin)", name),
        "reviewed V17 asset escaped its finite public scope")
    require(type(identity) is dict and set(identity) == {"git_blob_sha1", "bytes"} and
            isinstance(identity["git_blob_sha1"], str) and
            re.fullmatch(r"[0-9a-f]{40}", identity["git_blob_sha1"]) and
            type(identity["bytes"]) is int and identity["bytes"] > 0,
            "reviewed V17 identity is not exact")


def load_reviewed_v17():
    path = HERE / REVIEWED_V17_FILENAME
    # Earlier/invented public trees have no V17 exception inventory. Any new
    # binary in such a tree still fails the ordinary unreviewed-type check.
    if not path.exists():
        return {}
    manifest = json.loads(path.read_bytes())
    require(manifest.get("schema") == "FBS_STATIC_EXPORT_REVIEWED_V17_BLOBS_V1",
            "unknown reviewed V17 manifest")
    files = manifest.get("files")
    require(type(files) is dict and files, "reviewed V17 inventory is empty")
    for name, identity in files.items():
        reviewed_v17_identity(name, identity)
    return files


def select_public_names(entries, excluded, reviewed_v17=None):
    """Authenticate finite public exceptions and exclusions by Git metadata.

    Excluded bodies are never opened. JSON/gzip publication remains governed by
    the prior public-type boundary; only these separately reviewed binary blobs
    are admitted without changing ALLOWED.
    """
    names = set(entries)
    require(names and all(n.startswith("docs/fbs/") for n in names), "FBS public tree missing")
    reviewed_v17 = {} if reviewed_v17 is None else reviewed_v17
    require(type(reviewed_v17) is dict and not set(reviewed_v17).intersection(excluded),
            "reviewed V17 assets overlap the excluded inventory")
    for name, identity in reviewed_v17.items():
        reviewed_v17_identity(name, identity)
        require(entries.get(name) == identity, "reviewed V17 source identity changed: " + name)
    unreviewed = {n for n in names if not public_kind(n) and n not in reviewed_v17}
    require(unreviewed == set(excluded), "unreviewed public file type or exclusion inventory drift")
    for name, identity in excluded.items():
        require(entries[name] == identity, "excluded source identity changed: " + name)
    return sorted(names - unreviewed)


def load_navigation():
    # The exact helper pin already covers this manifest. Invented trees may
    # declare no dispositions; their unknown outside links still fail closed.
    rules = json.loads(EXCLUSIONS.read_bytes()).get("navigation_dispositions", [])
    require(type(rules) is list, "navigation dispositions must be a finite list")
    return rules


def git_blob_entries(commit, paths):
    if not paths:
        return {}
    lines = subprocess.check_output(["git", "ls-tree", "-r", "-l", commit, "--", *paths],
                                    cwd=ROOT, text=True).splitlines()
    entries = {}
    for line in lines:
        fields, name = line.split("\t", 1)
        mode, kind, blob, size = fields.split()
        require(kind == "blob" and mode in {"100644", "100755"}, "nonregular navigation member")
        entries[name] = {"git_blob_sha1": blob, "bytes": int(size)}
    return entries


def prepare_navigation(rules, entries, outside):
    """Bind only the reviewed source/target pairs; never open outside bodies."""
    result = {}
    for rule in rules:
        expected = {"source", "source_identity", "target", "resolved", "action", "occurrences", "target_identity"}
        if rule.get("action") == "LOCAL_INDEX":
            expected |= {"destination", "replacement"}
        require(set(rule) == expected and rule.get("action") in {"INERT", "LOCAL_INDEX"},
                "unknown navigation disposition")
        source, target = rule["source"], rule["target"]
        parsed = urlsplit(target)
        require(source.startswith("docs/fbs/") and source.endswith(".html") and
                not (parsed.scheme or parsed.netloc or parsed.query or parsed.fragment),
                "navigation disposition escaped its reviewed relative scope")
        require(type(rule["occurrences"]) is int and rule["occurrences"] > 0,
                "navigation occurrence count is not exact")
        require(entries.get(source) == rule["source_identity"], "navigation source identity changed: " + source)
        resolved = target_source(target, source)
        require(resolved == rule["resolved"] and not resolved.startswith(("../", "/")),
                "navigation target resolution changed")
        if rule["action"] == "INERT":
            require(not resolved.startswith("docs/fbs/") and not public_kind(resolved),
                    "inert disposition is not a reviewed outside payload")
            require(outside.get(resolved) == rule["target_identity"],
                    "inert target identity changed: " + resolved)
        else:
            destination = rule["destination"]
            require(destination == resolved + "/index.html" and destination.startswith("docs/fbs/") and
                    public_kind(destination) and entries.get(destination) == rule["target_identity"],
                    "local index identity changed: " + destination)
            require(rule["replacement"] == posixpath.relpath(destination, posixpath.dirname(source)),
                    "local index replacement changed")
        require((source, target) not in result, "duplicate navigation disposition")
        result[source, target] = rule
    return result


def navigation_for_commit(commit, entries=None):
    rules = load_navigation()
    if entries is None:
        entries = git_blob_entries(commit, ["docs/fbs"])
    outside_names = sorted({r["resolved"] for r in rules if r.get("action") == "INERT"})
    return prepare_navigation(rules, entries, git_blob_entries(commit, outside_names))


def target_source(target, source):
    parsed = urlsplit(html.unescape(target))
    path = unquote(parsed.path).replace("\\", "/")
    if parsed.netloc:
        host = (parsed.hostname or "").lower()
        if host not in {"github.com", "www.github.com", "raw.githubusercontent.com", "api.github.com"}:
            return None
        prefix = "/repos/alvaromendizabal/sports-edge-lab/" if host == "api.github.com" else "/alvaromendizabal/sports-edge-lab/"
        if not path.startswith(prefix):
            return None
        marker = "/docs/fbs/"
        return posixpath.normpath("docs/fbs/" + path.split(marker, 1)[1]) if marker in path else None
    if parsed.scheme or not path:
        return None
    if path.startswith("/docs/fbs/"):
        return posixpath.normpath(path.lstrip("/"))
    return posixpath.normpath(posixpath.join(posixpath.dirname(source), path))


def public_html(raw, source, excluded, link=None, navigation=None):
    """Keep labels and historical paths as text, never as new archive/code links."""
    navigation = navigation or {}
    applicable = {target: rule for (name, target), rule in navigation.items() if name == source}
    if applicable:
        identity = {"git_blob_sha1": hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest(),
                    "bytes": len(raw)}
        require(all(rule["source_identity"] == identity for rule in applicable.values()),
                "navigation source body changed: " + source)
    seen = {target: 0 for target in applicable}
    def check_resources(attrs):
        for key, value in attrs:
            if value and key in {"href", "src", "poster", "data", "action", "srcset"}:
                targets = [part.strip().split()[0] for part in value.split(',') if part.strip()] if key == "srcset" else [value]
                for target in targets:
                    require(target_source(target, source) not in excluded, "excluded body used as an active resource: " + source)
    class Projection(HTMLParser):
        def __init__(self):
            super().__init__(convert_charrefs=False)
            self.parts, self.anchors, self.changed = [], [], 0
        def handle_starttag(self, tag, attrs):
            attrs_dict = dict(attrs)
            target = attrs_dict.get("href")
            rule = applicable.get(target)
            if rule:
                require(tag == "a", "reviewed navigation became an active resource")
                seen[target] += 1
            blocked = target is not None and (target_source(target, source) in excluded or
                                              rule and rule["action"] == "INERT")
            if tag == "a":
                self.anchors.append(target if blocked else None)
                if blocked:
                    self.changed += 1
                    self.parts.append('<span class="unavailable-public-asset">')
                    return
            check_resources(attrs)
            original = self.get_starttag_text()
            if target is not None and (link is not None or rule):
                rewritten = rule["replacement"] if rule and rule["action"] == "LOCAL_INDEX" else link(target, source)
                if rewritten != target:
                    original = re.sub(r'''\bhref\s*=\s*(?:"[^"]*"|'[^']*'|[^\s>]+)''',
                        lambda match: 'href="' + html.escape(rewritten, quote=True) + '"', original, count=1, flags=re.I)
                    self.changed += 1
            self.parts.append(original)
        def handle_startendtag(self, tag, attrs):
            if tag == "a":
                self.handle_starttag(tag, attrs)
                self.handle_endtag(tag)
            else:
                check_resources(attrs)
                self.parts.append(self.get_starttag_text())
        def handle_endtag(self, tag):
            target = self.anchors.pop() if tag == "a" and self.anchors else None
            if target is not None:
                self.parts.append(' <span class="unavailable-public-note">(<code>' + html.escape(target) + '</code> — ' + UNAVAILABLE + ')</span></span>')
            else:
                self.parts.append('</' + tag + '>')
        def handle_data(self, data):self.parts.append(data)
        def handle_entityref(self, name):self.parts.append('&' + name + ';')
        def handle_charref(self, name):self.parts.append('&#' + name + ';')
        def handle_comment(self, data):self.parts.append('<!--' + data + '-->')
        def handle_decl(self, decl):self.parts.append('<!' + decl + '>')
        def handle_pi(self, data):self.parts.append('<?' + data + '>')
    projection = Projection()
    projection.feed(raw.decode());projection.close()
    require(all(seen[target] == rule["occurrences"] for target, rule in applicable.items()),
            "reviewed navigation occurrence count changed: " + source)
    require(not projection.anchors, "unclosed anchor in static projection: " + source)
    return (''.join(projection.parts).encode() if projection.changed else raw), projection.changed


def public_markdown(raw, source, excluded):
    """Remove active inline/reference/autolinks to the exact excluded inventory."""
    body = raw.decode()
    changes = 0
    def inert(label, target):
        return label + ' (`' + target.replace('`', '&#96;') + '` — ' + UNAVAILABLE + ')'
    def inline(match):
        nonlocal changes
        target = match.group(2).strip('<>')
        if target_source(target, source) in excluded:
            changes += 1
            return inert(match.group(1), target)
        return match.group(0)
    body = re.sub(r'''!?\[([^\]\n]*)\]\(\s*(<[^>\n]+>|[^\s)]+)(?:\s+["'][^\n]*?["'])?\s*\)''', inline, body)
    def remaining_destination(match):
        nonlocal changes
        target = match.group(1).strip('<>')
        if target_source(target, source) in excluded:
            changes += 1
            return '] — ' + inert('Retained source path', target)
        return match.group(0)
    body = re.sub(r'''\]\(\s*(<[^>\n]+>|[^\s)]+)(?:\s+["'][^\n]*?["'])?\s*\)''', remaining_destination, body)
    references = {}
    def definition(match):
        nonlocal changes
        target = match.group(2).strip('<>')
        if target_source(target, source) in excluded:
            references[match.group(1).strip().lower()] = target
            changes += 1
            return inert('Reference ' + match.group(1), target)
        return match.group(0)
    body = re.sub(r'''(?m)^ {0,3}\[([^\]\n]+)\]:\s*(<[^>\n]+>|\S+)(?:\s+["'][^\n]*?["'])?\s*$''', definition, body)
    def reference(match):
        nonlocal changes
        key = (match.group(2) or match.group(1)).strip().lower()
        if key in references:
            changes += 1
            return inert(match.group(1), references[key])
        return match.group(0)
    body = re.sub(r'!?\[([^\]\n]+)\](?:\[([^\]\n]*)\])?(?!\()', reference, body)
    def automatic(match):
        nonlocal changes
        value = match.group(0)
        if value.startswith('`'):
            return value
        target = value.strip('<>').rstrip('.,;:!?)')
        suffix = value.strip('<>')[len(target):]
        if target_source(target, source) in excluded:
            changes += 1
            return inert('Retained source path', target) + suffix
        return value
    body = re.sub(r'`[^`\n]*`|<?https?://[^\s<>`]+>?', automatic, body)
    rendered, html_changes = public_html(body.encode(), source, excluded)
    return rendered, changes + html_changes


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


def public_link(target, source, commit, sources, excluded):
    parsed = urlsplit(html.unescape(target))
    if parsed.scheme or parsed.netloc:
        return target.replace(REPO + "/tree/main/", REPO + "/tree/" + commit + "/")
    if not parsed.path:
        return target
    resolved = posixpath.normpath(posixpath.join(posixpath.dirname(source), parsed.path))
    if resolved in sources:
        return target
    # A V17 index may link to its own already-selected directory index. Keep
    # the original relative URL; no outside directory or new file is admitted.
    if (source.startswith("docs/fbs/v17/") and source.endswith("/index.html") and
            parsed.path == "./" and resolved + "/index.html" == source and source in sources):
        return target
    require(not resolved.startswith(("../", "/")), "navigation escaped repository")
    require(public_kind(resolved) and resolved not in excluded,
            "outside target is not a reviewed public type: " + source + " -> " + target)
    subprocess.run(["git", "cat-file", "-e", f"{commit}:{resolved}"], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
    return REPO + "/blob/" + commit + "/" + resolved + ("#" + parsed.fragment if parsed.fragment else "")


def export(commit, output):
    require(re.fullmatch(r"[0-9a-f]{40}", commit), "full exact source commit required")
    subprocess.run(["git", "cat-file", "-e", commit + "^{commit}"], cwd=ROOT, check=True)
    output = Path(output).resolve()
    require(not output.exists() or not any(output.iterdir()), "export destination must be empty")
    helpers = ("build_board.py", "board.html.in", "export_site.py", "render_phone_cards.py", "public_export_exclusions.json")
    if (HERE / REVIEWED_V17_FILENAME).exists():
        helpers += (REVIEWED_V17_FILENAME,)
    for name in helpers:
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
    tree = subprocess.check_output(["git", "ls-tree", "-r", "-l", commit, "docs/fbs"], cwd=ROOT, text=True).splitlines()
    entries = {}
    for line in tree:
        fields, name = line.split("\t", 1)
        mode, kind, blob, size = fields.split()
        require(kind == "blob" and mode in {"100644", "100755"}, "nonregular public tree member")
        entries[name] = {"git_blob_sha1": blob, "bytes": int(size)}
    excluded = load_exclusions()
    reviewed_v17 = load_reviewed_v17()
    names = select_public_names(entries, excluded, reviewed_v17)
    navigation = navigation_for_commit(commit, entries)
    for name in set(names).intersection(REVIEWED_TEXT_ASSETS):
        require(hashlib.sha256(committed(commit, name)).hexdigest() == REVIEWED_TEXT_ASSETS[name],
                "reviewed public text bytes changed: " + name)
    sources = set(names)

    def link(target, source):
        return public_link(target, source, commit, sources, excluded)

    output.mkdir(parents=True, exist_ok=True)
    records = {}
    projection_changes = 0

    def write(name, raw, source):
        target = output / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(raw)
        records[name] = {"name": name, "source_path": source, "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()}

    for source in names:
        name = source.removeprefix("docs/fbs/")
        raw = committed(commit, source)
        if name.endswith(".html"):
            raw, changed = public_html(raw, source, excluded, None if source.startswith(BOARD) else link, navigation)
            projection_changes += changed
        elif name.endswith(".md"):
            raw, changed = public_markdown(raw, source, excluded)
            projection_changes += changed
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
               "reviewed_v17_assets": {"count": len(reviewed_v17),
                   "manifest_sha256": hashlib.sha256((HERE / REVIEWED_V17_FILENAME).read_bytes()).hexdigest() if reviewed_v17 else None,
                   "source_blob_metadata_verified": True, "new_extensions_allowed": False},
               "excluded_public_assets": {"count": len(excluded), "manifest_sha256": hashlib.sha256(EXCLUSIONS.read_bytes()).hexdigest(),
                   "source_blob_metadata_verified": True, "excluded_bodies_read_or_copied": 0,
                   "new_links_to_excluded_sources": 0, "derived_navigation_transformations": projection_changes},
               "reviewed_navigation": {"pairs": len(navigation),
                   "inert_pairs": sum(r["action"] == "INERT" for r in navigation.values()),
                   "local_index_pairs": sum(r["action"] == "LOCAL_INDEX" for r in navigation.values()),
                   "source_and_target_identities_verified": True, "outside_payload_bodies_read": 0},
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

