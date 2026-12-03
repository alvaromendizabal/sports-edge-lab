"""Verify the selected public export from its exact bytes; no providers or fits."""
from pathlib import Path
import hashlib
import json
import re
import zipfile
import r14_publication as pub

root = Path(__file__).resolve().parents[3]
folder = root / "docs/nba/frontier/r14"
raw = (folder / "frontier.json").read_bytes()
data = json.loads(raw)
receipt = pub.validate_data(data, 321)
page = (folder / "index.html").read_text(encoding="utf-8")
embedded = re.search(r'<script id="nba-data" type="application/json">(.*?)</script>', page, re.S)
assert embedded and json.loads(embedded.group(1)) == data
source = Path(__file__).resolve().parent
expected = (source / "r14_dashboard_template.html.in").read_text(encoding="utf-8")
expected = expected.replace("__CSS__", (source / "r14_dashboard.css").read_text(encoding="utf-8"))
expected = expected.replace("__CLIENT__", (source / "r14_dashboard_client.js").read_text(encoding="utf-8"))
expected = expected.replace("__DATA__", raw.decode("utf-8").rstrip("\n").replace("<", "\\u003c"))
assert page == expected, "Committed HTML must match the selected data and renderer sources"
publication = json.loads((folder / "publication.json").read_text())
for asset in publication["assets"]:
    target = (folder / asset["path"]).resolve()
    assert target.is_relative_to(folder.resolve())
    value = target.read_bytes()
    assert len(value) == asset["bytes"]
    assert hashlib.sha256(value).hexdigest() == asset["sha256"]
cards = folder / "graphics/r14"
manifest = json.loads((cards / "manifest.json").read_text())
assert manifest["public_snapshot_sha256"] == hashlib.sha256(raw).hexdigest()
assert manifest["individual_game_count"] == 20
assert len(manifest["cards"]) == manifest["card_count"]
assert (manifest["width"], manifest["height"]) == (1080, 1920)
for card in manifest["cards"]:
    for ext, reference in card["artifacts"].items():
        value = (cards / (card["file"] + "." + ext)).read_bytes()
        assert len(value) == reference["bytes"]
        assert hashlib.sha256(value).hexdigest() == reference["sha256"]
with zipfile.ZipFile(cards / manifest["archive_name"]) as archive:
    assert archive.testzip() is None
    for member in archive.infolist():
        assert archive.read(member) == (cards / member.filename).read_bytes()
assert sum(g.get("availability") is not None for g in data["games"]) == 5
assert sum(len(g.get("availability", {}).get("players", [])) for g in data["games"] if g.get("availability")) == 31
assert all(row.get("model_probability_at_observed_line") is None for g in data["games"] for row in g.get("current_markets", []))
print(json.dumps({"status":"PASS_EXACT_R14_EXPORT", "completed":receipt["completed_games"],
    "selected_forecast_rows":receipt["selected_forecast_rows"], "verified_assets":len(publication["assets"]),
    "cards":manifest["card_count"], "zip_crc_and_member_reconstruction":True, "source_matches_html":True}))
