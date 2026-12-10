"""Project an exact Git commit's current verified-return view for static hosting.

Preserve all earlier FBS routes through the existing exporter. This wrapper makes
the separately qualified latest return the root navigation target and records its
exact sanitized data, page and phone-image identities. It never deploys a Site.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import struct

if __package__:
    from . import build_v126_replay_board as current
    from . import export_site as legacy
else:
    import build_v126_replay_board as current
    import export_site as legacy

ROOT = Path(__file__).resolve().parents[3]
BOARD = "docs/fbs/spread-totals/"

def require(value, message):
    if not value:
        raise ValueError(message)

def verify_snapshot(commit):
    """Verify exact committed source, status, replay and card closure without copying the site."""
    for name in ("build_v126_replay_board.py", "v126_replay_board.html.in", "owner_status_v127.py", "owner_status_v128.py", "owner_status_v129.py", "owner_status_v130.py", "owner_status_v131.py", "owner_status_v133.py", "render_v133_saved_cards.py", "render_v126_phone_cards.py", "render_v128_status_card.py", "render_v129_status_card.py", "render_v130_status_card.py", "render_v130_saved_cards.py", "export_verified_site.py"):
        rel = "examples/fbs_contracts/spread_totals/" + name
        require(legacy.committed(commit, rel) == (ROOT / rel).read_bytes(), "current helper differs from exact commit")
    raw = legacy.committed(commit, BOARD + "verified-replay-v126.json")
    data = current.validate(json.loads(raw))
    status_raw = legacy.committed(commit, BOARD + "owner-status-v131.json")
    status = current.owner_status_v131.validate(json.loads(status_raw))
    prior_raw = legacy.committed(commit, BOARD + "owner-status-v130.json")
    prior_status = current.owner_status_v130.validate(json.loads(prior_raw))
    older_raw = legacy.committed(commit, BOARD + "owner-status-v129.json")
    older_status = current.owner_status_v129.validate(json.loads(older_raw))
    require(hashlib.sha256(prior_raw).hexdigest() == status["evidence"]["prior_public_status_sha256"], "V131 prior source mismatch")
    require(hashlib.sha256(older_raw).hexdigest() == prior_status["evidence"]["prior_public_status_sha256"], "V130 prior source mismatch")
    require(status["displayed_snapshot"]["data_sha256"] == hashlib.sha256(raw).hexdigest(), "owner status refers to another forecast snapshot")
    reporting_raw = legacy.committed(commit, BOARD + "owner-status-v133.json")
    require(reporting_raw == (ROOT / (BOARD + "owner-status-v133.json")).read_bytes(), "current reporting status differs from exact commit")
    reporting_status = current.owner_status_v133.validate(json.loads(reporting_raw), data)
    new_phone_manifest = legacy.committed(commit, BOARD + "phone-cards-v133/manifest.json")
    current.owner_status_v133.validate_saved_cards(data, new_phone_manifest,
        lambda name: legacy.committed(commit, BOARD + "phone-cards-v133/" + name))
    source_page = BOARD + "latest.html"
    page = legacy.committed(commit, source_page)
    if b'href="archive-before-v157.html"' in page:
        source_page = BOARD + "archive-before-v157.html"
        page = legacy.committed(commit, source_page)
    require(current.build(data, status).encode() == page, "current page differs from reviewed snapshot")
    require(status["graphics"] == [], "no new unverified V131 raster graphic")
    for item in data["graphics"] + prior_status["graphics"]:
        image = legacy.committed(commit, BOARD + item["file"])
        require(len(image) == item["bytes"] and hashlib.sha256(image).hexdigest() == item["sha256"], "current image bytes changed")
        require(image[:8] == b"\x89PNG\r\n\x1a\n" and struct.unpack(">II", image[16:24]) == (item["width"],item["height"]), "phone image dimensions changed")
    accounting_raw = legacy.committed(commit, BOARD + prior_status["accounting"]["file"])
    require(len(accounting_raw) == prior_status["accounting"]["bytes"]
            and hashlib.sha256(accounting_raw).hexdigest() == prior_status["accounting"]["sha256"]
            and json.loads(accounting_raw) == current.owner_status_v130.accounting(data),
            "complete accounting differs from exact saved forecast projection")
    require(prior_status["phone_cards"]["status"] == "SAVED_REPLAY_CARDS_READY", "original individual phone cards not ready")
    phone_manifest_raw = legacy.committed(commit, BOARD + prior_status["phone_cards"]["manifest_path"])
    original_phone_index = legacy.committed(commit, BOARD + prior_status["phone_cards"]["index_path"])
    phone_index = legacy.committed(commit, BOARD + status["phone_cards"]["index_path"])
    require(phone_index == current.owner_status_v131.update_gallery(original_phone_index.decode(), status).encode(),
        "V131 phone gallery differs from preserved assets and current status")
    current.owner_status_v130.validate_phone_cards(data, phone_manifest_raw,
        lambda name: legacy.committed(commit, BOARD + "phone-cards-v130/" + name))
    return {"page": page, "source_page": source_page, "raw": raw, "data": data, "status_raw": status_raw, "status": status,
        "prior_raw": prior_raw, "prior_status": prior_status, "older_raw": older_raw,
        "older_status": older_status, "phone_manifest_raw": phone_manifest_raw,
        "original_phone_index": original_phone_index, "phone_index": phone_index}


def export(commit, output):
    verified = verify_snapshot(commit)
    raw, data = verified["raw"], verified["data"]
    status_raw, status = verified["status_raw"], verified["status"]
    prior_raw, prior_status = verified["prior_raw"], verified["prior_status"]
    older_raw, older_status = verified["older_raw"], verified["older_status"]
    phone_manifest_raw = verified["phone_manifest_raw"]
    original_phone_index, phone_index = verified["original_phone_index"], verified["phone_index"]
    output = Path(output).resolve()
    result = legacy.export(commit, output)
    root = legacy.homepage().replace(b'url=spread-totals/',b'url=spread-totals/latest.html').replace(b'href="spread-totals/"',b'href="spread-totals/latest.html"')
    (output / "index.html").write_bytes(root)
    receipt_path = output / "published-snapshot.json"
    receipt = json.loads(receipt_path.read_text())
    receipt["prior_dashboard_snapshot"] = {key: receipt[key] for key in ("source_json_sha256","science_sha256","release","clocks","population")}
    receipt.update(schema="fbs.spread-totals.verified-replay-static-export.v131",
                   primary_dashboard_source=verified["source_page"], canonical_dashboard_path="spread-totals/latest.html",
                   root_redirect_target="spread-totals/latest.html", source_json_sha256=hashlib.sha256(raw).hexdigest(),
                   science_sha256=hashlib.sha256(json.dumps({k:v for k,v in data.items() if k not in {"graphics","publication"}},sort_keys=True,separators=(",",":")).encode()).hexdigest(),
                   release=data["release"], clocks={k:data[k] for k in ("snapshot_utc","forecast_input_cutoff_utc","market_capture_utc")},
                   population=data["population"], scientific_status=data["science"]["status"],
                   saved_owner_release="V125", displayed_snapshot_preparation_release="V126",
                   preparation_release="V131", displayed_snapshot_replay_new_fits=0)
    receipt["source_preparation"] = status["source_coverage"]
    receipt["latest_owner_attempt_status"] = {
        "source_path": BOARD + "owner-status-v131.json",
        "sha256": hashlib.sha256(status_raw).hexdigest(), "bytes": len(status_raw),
        **status["owner_attempt"], "published_forecasts_refreshed": False}
    receipt["latest_preparation_status"] = {
        "source_path": BOARD + "owner-status-v131.json",
        "sha256": hashlib.sha256(status_raw).hexdigest(), "bytes": len(status_raw),
        **status["preparation"], "training": status["training"]}
    receipt["archived_execution_status"] = [
        {"source_path": BOARD + "owner-status-v130.json",
         "sha256": hashlib.sha256(prior_raw).hexdigest(), "bytes": len(prior_raw),
         "historical_record_preserved": True},
        {"source_path": BOARD + "owner-status-v129.json",
         "sha256": hashlib.sha256(older_raw).hexdigest(), "bytes": len(older_raw),
         "historical_record_preserved": True}]
    receipt["preserved_prior_owner_attempt"] = {
        "release": older_status["prior_work"]["release"],
        "known_base_fits_lower_bound": older_status["prior_work"]["known_base_fits_lower_bound"],
        "known_calibrations_lower_bound": older_status["prior_work"]["known_calibrations_lower_bound"],
        "counts_complete": False, "combined_selection_complete": False,
        "partial_selection_promoted": False}
    receipt["requested_execution_policy"] = {key: status["preparation"][key]
        for key in ("cores_min", "cores_max", "compute_guard_usd", "wall_minutes")}
    receipt["next_research_scope"] = {"training": status["training"],
        "maximum_retained_base_fits": status["preparation"]["maximum_retained_base_fits"],
        "maximum_retained_calibration_components": status["preparation"]["maximum_retained_calibration_components"],
        "maximum_new_source_control_base_fits": status["preparation"]["maximum_new_source_control_base_fits"],
        "maximum_new_source_control_calibration_components": status["preparation"]["maximum_new_source_control_calibration_components"],
        "maximum_combined_base_fits": status["preparation"]["maximum_combined_base_fits"],
        "maximum_combined_calibration_components": status["preparation"]["maximum_combined_calibration_components"],
        "completed_new_fit_counts_claimed": False}
    receipt["full_game_accounting"] = prior_status["accounting"]
    receipt["individual_phone_cards"] = {**status["phone_cards"],
        "original_manifest_path": prior_status["phone_cards"]["manifest_path"],
        "original_manifest_sha256": hashlib.sha256(phone_manifest_raw).hexdigest(),
        "original_index_sha256": hashlib.sha256(original_phone_index).hexdigest(),
        "index_sha256": hashlib.sha256(phone_index).hexdigest()}
    receipt["current_forecast_qualification"]={
        "audit_as_of":data["snapshot_utc"],
        "status":"CURRENT_ELIGIBLE_REPLAY_WITH_EARLY_HORIZON_AND_STALE_PRICE_QUALIFICATIONS",
        "current_spread_primary_rank_eligible":data["coverage"]["primary_spreads"],
        "current_roles":data["current_roles"],
        "remaining_structural_probability_contracts":data["coverage"]["kalshi_probability_qualified"],
        "current_horizon_validated":False,
        "historical_spread_result_changed":False,
    }
    reporting_raw = legacy.committed(commit, BOARD + "owner-status-v133.json")
    reporting = current.owner_status_v133.validate(json.loads(reporting_raw), data)
    receipt["preserved_v131_public_status"] = receipt["latest_owner_attempt_status"]
    receipt["latest_owner_attempt_status"] = {"source_path": BOARD + "owner-status-v133.json",
        "sha256": hashlib.sha256(reporting_raw).hexdigest(), "bytes": len(reporting_raw),
        **reporting["latest_verified_owner_attempt"], "newer_owner_execution": reporting["newer_owner_execution"],
        "published_forecasts_refreshed": False}
    receipt["reporting_preparation"] = reporting["preparation"]
    receipt["reporting_update_release"] = "V133"
    receipt["preserved_individual_phone_cards"] = receipt["individual_phone_cards"]
    receipt["individual_phone_cards"] = {"index_path": "phone-cards-v133/index.html",
        "manifest_path": "phone-cards-v133/manifest.json", "games": 11,
        "new_forecasts": 0, "new_model_fits": 0, "source_cutoff_unchanged": True}
    historic_page, historic_link_changes = legacy.public_html(
        verified["page"], verified["source_page"], legacy.load_exclusions(),
        navigation=legacy.navigation_for_commit(commit))
    receipt["excluded_public_assets"]["verified_page_navigation_transformations"] = historic_link_changes
    (output / "spread-totals/latest.html").write_bytes(historic_page)
    historic_record = next(r for r in receipt["public_files"] if r["name"] == "spread-totals/latest.html")
    historic_record.update(bytes=len(historic_page),sha256=hashlib.sha256(historic_page).hexdigest(),source_path=verified["source_page"])
    root_record = next(r for r in receipt["public_files"] if r["name"] == "index.html")
    root_record.update(bytes=len(root),sha256=hashlib.sha256(root).hexdigest(),source_path="examples/fbs_contracts/spread_totals/export_verified_site.py")
    receipt_path.write_text(json.dumps(receipt,indent=2,sort_keys=True)+"\n")
    for item in receipt["public_files"]:
        checked=(output/item["name"]).read_bytes()
        require(len(checked)==item["bytes"] and hashlib.sha256(checked).hexdigest()==item["sha256"],"static export readback mismatch")
    result["canonical_dashboard_path"] = "spread-totals/latest.html"
    return result

if __name__ == "__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--commit",required=True);parser.add_argument("--output",required=True);args=parser.parse_args()
    print(json.dumps(export(args.commit,args.output),sort_keys=True))
