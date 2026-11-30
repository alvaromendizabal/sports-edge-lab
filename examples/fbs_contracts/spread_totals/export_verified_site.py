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
    from . import build_verified_return_board as current
    from . import export_site as legacy
else:
    import build_verified_return_board as current
    import export_site as legacy

ROOT = Path(__file__).resolve().parents[3]
BOARD = "docs/fbs/spread-totals/"

def require(value, message):
    if not value:
        raise ValueError(message)

def export(commit, output):
    output = Path(output).resolve()
    for name in ("build_verified_return_board.py", "verified_return_board.html.in", "render_verified_phone_cards.py", "export_verified_site.py"):
        rel = "examples/fbs_contracts/spread_totals/" + name
        require(legacy.committed(commit, rel) == (ROOT / rel).read_bytes(), "current helper differs from exact commit")
    raw = legacy.committed(commit, BOARD + "verified-return-v124.json")
    data = current.validate(json.loads(raw))
    page = legacy.committed(commit, BOARD + "latest.html")
    require(current.build(data).encode() == page, "current page differs from reviewed snapshot")
    for item in data["graphics"]:
        image = legacy.committed(commit, BOARD + item["file"])
        require(len(image) == item["bytes"] and hashlib.sha256(image).hexdigest() == item["sha256"], "current image bytes changed")
        require(image[:8] == b"\x89PNG\r\n\x1a\n" and struct.unpack(">II", image[16:24]) == (item["width"],item["height"]), "phone image dimensions changed")
    result = legacy.export(commit, output)
    root = legacy.homepage().replace(b'url=spread-totals/',b'url=spread-totals/latest.html').replace(b'href="spread-totals/"',b'href="spread-totals/latest.html"')
    (output / "index.html").write_bytes(root)
    receipt_path = output / "published-snapshot.json"
    receipt = json.loads(receipt_path.read_text())
    receipt["prior_dashboard_snapshot"] = {key: receipt[key] for key in ("source_json_sha256","science_sha256","release","clocks","population")}
    receipt.update(schema="fbs.spread-totals.verified-return-static-export.v1",
                   primary_dashboard_source=BOARD+"latest.html", canonical_dashboard_path="spread-totals/latest.html",
                   root_redirect_target="spread-totals/latest.html", source_json_sha256=hashlib.sha256(raw).hexdigest(),
                   science_sha256=hashlib.sha256(json.dumps({k:v for k,v in data.items() if k not in {"graphics","publication"}},sort_keys=True,separators=(",",":")).encode()).hexdigest(),
                   release=data["release"], clocks={k:data[k] for k in ("snapshot_utc","forecast_input_cutoff_utc","market_capture_utc")},
                   population=data["population"], scientific_status=data["science"]["status"],
                   verified_owner_return_sha256=data["provenance"]["return_sha256"])
    receipt["source_preparation_as_of"]=data["source_preparation"]["as_of"]
    receipt["current_forecast_qualification"]={
        "audit_as_of":data["forecast_audit"]["as_of"],
        "status":data["forecast_audit"]["status"],
        "current_spread_primary_rank_eligible":data["coverage"]["current_spread_primary_rank_eligible"],
        "withheld_spread_alternatives":data["coverage"]["kalshi_withheld_quote_timing"],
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
