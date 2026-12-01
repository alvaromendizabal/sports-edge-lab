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

def export(commit, output):
    output = Path(output).resolve()
    for name in ("build_v126_replay_board.py", "v126_replay_board.html.in", "owner_status_v127.py", "owner_status_v128.py", "owner_status_v129.py", "owner_status_v130.py", "render_v126_phone_cards.py", "render_v128_status_card.py", "render_v129_status_card.py", "render_v130_status_card.py", "render_v130_saved_cards.py", "export_verified_site.py"):
        rel = "examples/fbs_contracts/spread_totals/" + name
        require(legacy.committed(commit, rel) == (ROOT / rel).read_bytes(), "current helper differs from exact commit")
    raw = legacy.committed(commit, BOARD + "verified-replay-v126.json")
    data = current.validate(json.loads(raw))
    status_raw = legacy.committed(commit, BOARD + "owner-status-v130.json")
    status = current.owner_status_v130.validate(json.loads(status_raw))
    prior_raw = legacy.committed(commit, BOARD + "owner-status-v129.json")
    prior_status = current.owner_status_v129.validate(json.loads(prior_raw))
    require(status["displayed_snapshot"]["data_sha256"] == hashlib.sha256(raw).hexdigest(), "owner status refers to another forecast snapshot")
    page = legacy.committed(commit, BOARD + "latest.html")
    require(current.build(data, status).encode() == page, "current page differs from reviewed snapshot")
    require(len(status["graphics"]) == 1, "qualified operational phone card required")
    for item in data["graphics"] + status["graphics"]:
        image = legacy.committed(commit, BOARD + item["file"])
        require(len(image) == item["bytes"] and hashlib.sha256(image).hexdigest() == item["sha256"], "current image bytes changed")
        require(image[:8] == b"\x89PNG\r\n\x1a\n" and struct.unpack(">II", image[16:24]) == (item["width"],item["height"]), "phone image dimensions changed")
    accounting_raw = legacy.committed(commit, BOARD + status["accounting"]["file"])
    require(len(accounting_raw) == status["accounting"]["bytes"]
            and hashlib.sha256(accounting_raw).hexdigest() == status["accounting"]["sha256"]
            and json.loads(accounting_raw) == current.owner_status_v130.accounting(data),
            "complete accounting differs from exact saved forecast projection")
    require(status["phone_cards"]["status"] == "SAVED_REPLAY_CARDS_READY", "individual phone cards not ready")
    phone_manifest_raw = legacy.committed(commit, BOARD + status["phone_cards"]["manifest_path"])
    phone_index = legacy.committed(commit, BOARD + status["phone_cards"]["index_path"])
    current.owner_status_v130.validate_phone_cards(data, phone_manifest_raw,
        lambda name: legacy.committed(commit, BOARD + "phone-cards-v130/" + name))
    result = legacy.export(commit, output)
    root = legacy.homepage().replace(b'url=spread-totals/',b'url=spread-totals/latest.html').replace(b'href="spread-totals/"',b'href="spread-totals/latest.html"')
    (output / "index.html").write_bytes(root)
    receipt_path = output / "published-snapshot.json"
    receipt = json.loads(receipt_path.read_text())
    receipt["prior_dashboard_snapshot"] = {key: receipt[key] for key in ("source_json_sha256","science_sha256","release","clocks","population")}
    receipt.update(schema="fbs.spread-totals.verified-replay-static-export.v130",
                   primary_dashboard_source=BOARD+"latest.html", canonical_dashboard_path="spread-totals/latest.html",
                   root_redirect_target="spread-totals/latest.html", source_json_sha256=hashlib.sha256(raw).hexdigest(),
                   science_sha256=hashlib.sha256(json.dumps({k:v for k,v in data.items() if k not in {"graphics","publication"}},sort_keys=True,separators=(",",":")).encode()).hexdigest(),
                   release=data["release"], clocks={k:data[k] for k in ("snapshot_utc","forecast_input_cutoff_utc","market_capture_utc")},
                   population=data["population"], scientific_status=data["science"]["status"],
                   saved_owner_release="V125", displayed_snapshot_preparation_release="V126",
                   preparation_release="V130", displayed_snapshot_replay_new_fits=0)
    receipt["source_preparation"]={"availability_2026_games_restored":29,"used_by_displayed_models":False}
    receipt["latest_owner_attempt_status"] = {"source_path": BOARD + "owner-status-v129.json",
        "sha256": hashlib.sha256(prior_raw).hexdigest(), "bytes": len(prior_raw),
        "owner_release": prior_status["owner_attempt"]["release"],
        "run_id": prior_status["owner_attempt"]["run_id"],
        "status": prior_status["owner_attempt"]["status"],
        "new_model_fits": prior_status["owner_attempt"]["new_model_fits"],
        "new_calibrator_fits": prior_status["owner_attempt"]["new_calibrator_fits"],
        "reused_fit_states": prior_status["owner_attempt"]["reused_fit_states"],
        "counts_complete": prior_status["owner_attempt"]["fit_counts_complete"], "preparation_release": "V130",
        "preparation_status": status["preparation"]["status"],
        "later_v129_owner_result": status["scientific_status"]["later_v129_owner_result"],
        "new_v130_results_available": False,
        "published_forecasts_refreshed": False}
    receipt["latest_preparation_status"] = {"source_path": BOARD + "owner-status-v130.json",
        "sha256": hashlib.sha256(status_raw).hexdigest(), "bytes": len(status_raw),
        **status["preparation"], "training": status["training"], "observed_schedule": status["observed_schedule"]}
    receipt["preserved_prior_owner_attempt"] = {
        "release": prior_status["prior_work"]["release"],
        "known_base_fits_lower_bound": prior_status["prior_work"]["known_base_fits_lower_bound"],
        "known_calibrations_lower_bound": prior_status["prior_work"]["known_calibrations_lower_bound"],
        "counts_complete": False, "combined_selection_complete": False,
        "partial_selection_promoted": False}
    receipt["engineering_qualification"] = {key: status["preparation"][key] for key in (
        "software_tests_passed", "native_runtime_qualification", "private_delivery_status",
        "owner_research_executions_by_preparation", "new_owner_model_fits", "new_owner_calibrator_fits")}
    receipt["requested_execution_policy"] = status["execution_policy"]
    receipt["next_research_scope"] = {"training": status["training"],
        "maximum_new_base_fits": status["preparation"]["maximum_new_base_fits"],
        "maximum_new_calibration_components": status["preparation"]["maximum_new_calibration_components"],
        "completed_new_fit_counts_claimed": False}
    receipt["full_game_accounting"] = status["accounting"]
    receipt["individual_phone_cards"] = {**status["phone_cards"],
        "manifest_sha256": hashlib.sha256(phone_manifest_raw).hexdigest(),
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
