"""Render dated V122 status cards with the existing deterministic phone style.

This is a public presentation only: no source retrieval, fitting, new model
probability, scientific board edit or deployment is performed by this renderer.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from render_phone_cards import Page, MINT, AMBER, INK, MUTED, LINE, PANEL, stamp


def render(status, directory):
    assert status["owner"] == "FBS" and status["product"] == "Spread & Totals"
    assert status["release"] == "V122" and not status["owner_research_result_verified"]
    limits, snapshot = status["execution_limits"], status["public_snapshot"]
    assert limits["default_total_minutes"] == 360 and limits["maximum_total_minutes"] == 1380
    assert limits["zero_wall_limit_allowed"] is False and limits["max_workers"] == 42
    assert limits["max_estimated_compute_cost_usd"] == 200
    assert snapshot["forecast_snapshot_replaced"] is False
    assert snapshot["qualified_primary_spread_probability_ranks"] == 0
    assert snapshot["qualified_primary_total_probability_ranks"] == 0
    digest = hashlib.sha256(json.dumps(status, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    directory.mkdir(parents=True, exist_ok=True)
    records = []
    for kind in ("status", "coverage"):
        p = Page()
        p.text((52, 55), "SPORTS EDGE LAB · FBS", 43, MINT, True)
        p.text((48, 130), "Spread & Totals", 94, INK, True)
        p.text((52, 265), "V122 · bounded next execution", 48, INK, True, width=1180)
        p.text((52, 345), "VERIFIED RESEARCH RETURN PENDING", 40, AMBER, True, width=1180)
        p.draw.line((50, 420, 1240, 420), fill=LINE, width=2)
        if kind == "status":
            p.text((52, 490), "6 hours", 140, MINT, True)
            p.text((52, 685), "Default total run limit", 59, INK, True, width=1170)
            p.text((52, 805), "Includes startup, recovery, fits, scoring, finalization and shutdown.", 47, MUTED, width=1170, max_lines=3)
            p.draw.rounded_rectangle((48, 1050, 1242, 1395), radius=24, fill=PANEL, outline=LINE, width=2)
            p.text((82, 1090), "42 workers · $200", 70, INK, True, width=1100)
            p.text((82, 1220), "Hard worker ceiling and an independent estimated compute-cost guard.", 44, MUTED, width=1100, max_lines=3)
            p.text((52, 1470), "23-hour maximum · zero rejected", 48, AMBER, True, width=1170, max_lines=2)
            p.text((52, 1620), "Stop, preserve and resume", 57, INK, True, width=1170)
            p.text((52, 1735), "Completed work stays reusable. A limit can leave a partial return. No automatic restart; no promise that every branch finishes.", 46, MUTED, width=1170, max_lines=5)
            p.text((52, 2080), "Up to 120 registered base fits", 49, INK, True, width=1170, max_lines=2)
            p.text((52, 2215), "72 opponent + up to 48 weather / venue; authentic coverage required.", 44, MUTED, width=1170, max_lines=3)
        else:
            p.text((52, 485), "69 saved weekly games", 70, MINT, True, width=1170, max_lines=2)
            p.text((52, 620), snapshot["week_label"], 43, MUTED, width=1170, max_lines=2)
            p.draw.rounded_rectangle((48, 775, 1242, 1175), radius=24, fill=PANEL, outline=LINE, width=2)
            p.text((82, 815), "0 qualified primary ranks", 65, AMBER, True, width=1100, max_lines=2)
            p.text((82, 1000), "Calibrated spread and total probability rankings remain unavailable.", 44, MUTED, width=1100, max_lines=3)
            p.text((52, 1260), "132 unranked point baselines", 56, INK, True, width=1170, max_lines=2)
            p.text((52, 1435), "66 spread + 66 total choices. A point-estimate rule does not supply a calibrated YES/NO probability.", 46, MUTED, width=1170, max_lines=4)
            p.text((52, 1740), "Weather and opponents retained", 54, INK, True, width=1170, max_lines=2)
            p.text((52, 1880), "Weather forecasts, dome / open structure and actual roof state stay distinct. Opponent strength and common-opponent comparisons remain registered work.", 44, MUTED, width=1170, max_lines=5)
            p.text((52, 2210), "No fresh forecast or price claimed.", 45, AMBER, True, width=1170, max_lines=2)
        p.draw.line((50, 2450, 1240, 2450), fill=LINE, width=2)
        p.text((52, 2500), "Forecast cutoff: " + stamp(snapshot["forecast_as_of"]), 40, INK, width=1170, max_lines=2)
        p.text((52, 2610), "Qualified " + stamp(status["qualified_at_utc"]), 38, MUTED, width=1170)
        p.text((52, 2690), "Public status update · science not refreshed", 35, AMBER, width=1170)
        name = "fbs_v122_release_" + kind + ".png"
        info = p.save(directory / name, {"owner": "FBS", "product": "Spread & Totals", "release": "V122",
            "kind": "release_preparation_only", "status_sha256": digest,
            "forecast_as_of": snapshot["forecast_as_of"], "research_result_verified": False})
        records.append({"file": "graphics/" + name, "kind": kind,
            "title": "V122 bounded run" if kind == "status" else "V122 dated public coverage",
            "alt": "V122 release readiness and dated public coverage; no new forecast or executable price.",
            "caption": "Six-hour total default. Verified research return pending. November 25 forecasts retained.", **info})
    result = {"schema": "fbs.spread-totals.release-phone-cards.v1", "release": "V122",
        "status_sha256": digest, "pages": records, "scientific_board_changed": False,
        "new_model_fits": 0, "new_probabilities": 0, "text_bounds_checked": True}
    (directory / "v122_release_graphics.json").write_text(json.dumps(result, indent=2) + "\n")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--status", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = render(json.loads(args.status.read_text()), args.output)
    print(json.dumps({"status": "PASS", "pages": len(result["pages"]),
        "text_bounds_checked": True, "scientific_board_changed": False}))
