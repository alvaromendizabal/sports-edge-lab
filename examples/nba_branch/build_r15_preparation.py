"""Render the dated R15 public preparation report without fitting or retrieval."""
from __future__ import annotations

import argparse
from html import escape
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
FOLDER = ROOT / "docs/nba/frontier/r15"
TEMPLATE = Path(__file__).with_name("r15_preparation.html.in")
SCHEMA = "SPORTS_EDGE_LAB_NBA_R15_PUBLIC_SCIENCE_STATUS_V1"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def validate(data):
    require(data.get("schema") == SCHEMA, "R15 public schema required")
    release = data["prepared_release"]
    require(release["revision"] == "R15" and release["main_campaign_launched_at_release"] is False
            and release["snapshot_not_live_process_status"] is True, "Preparation cannot become owner execution")
    require(release["as_of_scope"] == "RELEASE_QUALIFICATION_ONLY_NOT_PACKAGE_OR_LIVE_OWNER_STATUS"
            and release["live_owner_execution_status"] == "NOT_OBSERVED_BY_THIS_PUBLICATION"
            and data["publication"]["live_owner_execution_status_observed"] is False,
            "Release qualification and live owner execution clocks must remain separate")
    require(data["release_integrity"]["verification_completed_after_utc"] > "2026-12-04T02:10:32Z"
            and data["publication"]["assembled_at_utc"] > data["release_integrity"]["verification_completed_after_utc"],
            "Package verification cannot inherit the earlier release clock")
    q = data["qualification"]
    full = q["full_native_engineering"]
    require(full["status"] == "PASS" and full["tests"] == 2123 and full["modules"] == 163
            and full["distinct_tests_executed_exactly_once"] is True
            and all(full[k] == 0 for k in ("failures", "errors", "skipped")), "Exact full native gate required")
    require(q["authentic_dispatch"]["main_research_execution"] is False
            and q["authentic_dispatch"]["new_champion_claimed"] is False
            and q["owner_command_rehearsal"]["main_campaign_launched"] is False,
            "Qualification cannot become scientific promotion")
    require(all(q["warm_recovery"][k] == 0 for k in
                ("new_estimator_fits", "new_calibrator_fits", "new_residual_distribution_fits", "fit_cpu_seconds")),
            "Warm reuse cannot be counted as new fits")
    campaign = data["campaign"]
    stages = campaign["stages"]
    require(campaign["status"] == "REGISTERED_NOT_COMPLETED" and campaign["stage_count"] == len(stages) == 12
            and campaign["substage_count"] == sum(len(s["substages"]) for s in stages) == 62,
            "Exact registered stage and substage totals required")
    require([s["ordinal"] for s in stages] == list(range(1, 13)), "Stage order must be complete")
    for stage in stages:
        children = stage["substages"]
        require(stage["substage_count"] == len(children)
                and [s["ordinal"] for s in children] == list(range(1, len(children) + 1))
                and stage["status"] == "REGISTERED_AWAITING_OWNER_EXECUTION",
                "Registered work cannot be marked completed")
    execution = data["latest_actual_owner_execution"]
    require(execution["revision"] == "R14" and execution["status"] == "RESOURCE_DEFERRED_RESUMABLE"
            and sum(r["completed"] for r in execution["task_breakdown"]) == execution["completed_tasks"] == 45
            and execution["new_canonical_or_exploratory_champion"] is False,
            "Recovered R14 tasks and terminal disposition must remain distinct")
    require(data["recovery_authorities"]["latest_verified_scientific_checkpoint"] == "R14"
            and data["recovery_authorities"]["latest_verified_packaged_scientific_return"] == "R13",
            "Scientific checkpoint and packaged return are separate authorities")
    policy = data["scientific_policy"]
    require(policy["canonical_current_outcome_selection_allowed"] is False
            and policy["weight_changes_refit_estimators"] is False
            and policy["binary_pushes_or_abstention_allowed"] is False
            and policy["authentic_contracts_required"] is True
            and policy["accuracy_target_established"] is False, "Scientific selection and contract boundaries required")
    require(data["forecast_publication"]["new_r15_forecast_board_verified_by_preparation"] is False
            and all(data["publication"][k] is False for k in
                    ("forecast_values_modified", "market_values_modified", "original_issue_clocks_modified",
                     "new_forecast_or_champion_claims", "private_payloads_or_commands_published")),
            "Status publication cannot refresh or reissue forecasts")
    require(data["release_integrity"]["zip_members"] == data["release_integrity"]["manifest_pinned_files"] + 1,
            "ZIP manifest and payload counts must remain distinct")
    forbidden = {"recipe_id", "candidate_id", "feature_names", "selected_features", "hyperparameters",
                 "calibration_weights", "model_path", "s3_bucket", "s3_key", "account_id", "access_token"}

    def visit(value):
        if isinstance(value, dict):
            require(not forbidden.intersection(value), "Private model or source field is forbidden")
            for child in value.values():
                visit(child)
        elif isinstance(value, list):
            for child in value:
                visit(child)
        elif isinstance(value, str):
            require(not re.search(r"s3://|/home/|/workspace/|/tmp/|arn:aws|sha256sum|\.pyz\b|\b(?:AKIA|ASIA)[A-Z0-9]{16}\b", value),
                    "Private runtime locator or command is forbidden")

    visit(data)
    return data


def text(value):
    return escape(str(value), quote=True)


def paragraph(value):
    return "<p>" + text(value) + "</p>"


def card(title, body):
    return '<article class="card"><h3>' + text(title) + "</h3>" + body + "</article>"


def rows(values):
    return "".join('<div class="status-row"><span>' + text(label) + "</span><b>" + text(value) + "</b></div>"
                   for label, value in values)


def bullets(values):
    return "<ul>" + "".join("<li>" + text(value) + "</li>" for value in values) + "</ul>"


def rendered(data=None):
    d = validate(data if data is not None else json.loads((FOLDER / "status.json").read_text()))
    q = d["qualification"]
    actual = d["latest_actual_owner_execution"]
    limits = d["operating_limits"]
    metrics = [("2,123 / 2,123", "Native engineering checks passed", "163 modules · no failures, errors or skips"),
               ("47 + 3 + 3", "Bounded qualification fits", "Estimator components + calibrators + residuals"),
               ("12 / 62", "Registered stages / substages", "Registered at release · no completed-stage claim"),
               ("45", "Recovered R14 completed tasks", "40 player-helper tasks + 5 outcome tasks")]
    metric_html = "".join('<article class="metric"><strong>' + text(n) + "</strong><span>" + text(label)
                          + "</span><small>" + text(note) + "</small></article>" for n, label, note in metrics)
    qualification = card("Complete engineering and framework gates", rows([
        ("Full native catalog", "2,123 distinct checks · PASS"), ("Targeted framework checks", "23 / 23 · PASS"),
        ("Registered families covered by targeted checks", "13"), ("Preparation-only owner command", "PASS · no main launch by preparer")]))
    qualification += card("Authentic fitting and zero-fit recovery", rows([
        ("New estimator components", "47"), ("New calibrators / residual fits", "3 / 3"),
        ("Accepted optimizer records", "50 · zero warning events"), ("Measured component fit CPU", "89.820 seconds"),
        ("Warm replay new fits / fit CPU", "0 / 0 seconds")]) + paragraph(q["authentic_dispatch"]["scope"]))
    integrity = d["release_integrity"]
    qualification += card("Saved transformations and units", paragraph(q["saved_scaling_and_units"]["description"])
                          + paragraph("The bounded authentic subset is separate from full-campaign accuracy and from the targeted family checks."))
    qualification += card("Preparation delivery verified", rows([
        ("ZIP members / manifest-pinned files", f'{integrity["zip_members"]} / {integrity["manifest_pinned_files"]}'),
        ("Archive bytes / parts", f'{integrity["zip_bytes"]:,} / {integrity["parts"]}'),
        ("Full member hashes, CRC and reconstruction", "PASS"), ("Uploaded full-body hash readback", "PASS")])
        + paragraph(integrity["verification_clock_note"])
        + paragraph("This package is preparation evidence. The verified packaged scientific return remains R13."))
    recovery = card("Actual R14 work", rows([
        ("Completed tasks", "45"), ("New estimator components", "128"), ("Reused estimator components", "20"),
        ("New calibrators / residual fits", "5 / 5"), ("New canonical or exploratory champions", "0")])
        + paragraph(actual["counting_note"]))
    recovery += card("Separate recovery authorities", rows([
        ("Newest verified scientific checkpoint", "R14"), ("Last verified packaged scientific return", "R13 · partial"),
        ("Qualified prepared release", "R15")]) + paragraph(d["recovery_authorities"]["launch_behavior"])
        + paragraph(actual["preservation"]))
    stages = "".join('<details class="stage" id="stage-' + str(s["ordinal"]) + '"><summary><span class="ordinal">'
                     + str(s["ordinal"]) + '/12</span><span class="stage-label">' + text(s["label"])
                     + '<small>' + str(s["substage_count"]) + ' substages · registered plan at release</small></span></summary><ol>'
                     + "".join('<li data-substage="' + str(t["ordinal"]) + '">' + text(t["label"]) + "</li>" for t in s["substages"])
                     + "</ol></details>" for s in d["campaign"]["stages"])
    scaling = d["scaling"]
    science = card("Training-fold transformations", bullets([scaling[k] for k in ("new_fits", "inference", "historical_models")]))
    science += card("Numerical acceptance", bullets([scaling[k] for k in ("optimizer_acceptance", "framework_corrections", "why_it_matters")]))
    science += card("Separate scientific tracks", paragraph("Canonical selection uses 2024–25 and 2025–26. The primary evaluation weights are 50/50, with 40/60, 30/70, 20/80 and 10/90 sensitivity checks using identical base predictions; these weights do not refit estimators.")
                    + paragraph(d["campaign"]["tracks"][1]["selection_rule"])
                    + paragraph("Every eligible authentic binary contract requires a side with predeclared ties, no pushes and no abstention. Missing authentic thresholds remain missing; sportsbook pushes stay separate."))
    science += card("Bounded resources and honest progress", rows([
        ("Scientific worker target / hard ceiling", "4 when capacity permits / 42"), ("Compute guard", "USD 200"),
        ("Total wall ceiling / return reserve", "24 hours / 60 minutes"), ("Bounded idle-resource wait", "900 seconds"),
        ("Independent heartbeat", "Every 10–15 seconds")]) + paragraph(d["progress"]["display"])
        + paragraph(d["progress"]["denominator_rule"])
        + paragraph("Resource admission keeps CPU and memory safeguards. Partial results survive deferral; unavailable capacity does not earn a fit ETA or a completion mark."))
    sources = "".join('<article class="source"><h3>' + text(s["label"]) + '</h3><p class="asof">'
                      + text(s["observed_pacific"]) + "</p>" + paragraph(s["summary"]) + paragraph(s["limitation"]) + "</article>"
                      for s in d["source_observations"])
    evidence = "".join('<div class="evidence-item"><strong>' + text(label) + '</strong><span class="digest">SHA-256 '
                       + text(digest) + "</span></div>" for label, digest in d["evidence_digests"].items())
    packed = json.dumps(d, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    packed = packed.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
    values = {"LEAD": text(d["prepared_release"]["summary"]), "ASOF": text(d["prepared_release"]["display_time"]
              + ". " + d["publication"]["assembled_display_time"]
              + ". Package verification followed after 6:34 p.m. This is not a live owner process monitor."), "METRICS": metric_html,
              "QUALIFICATION": qualification, "RECOVERY_INTRO": text(actual["stop_reason"]), "RECOVERY": recovery,
              "STAGES": stages, "SCIENCE": science, "SOURCES": sources, "LIMITATIONS": bullets(d["limitations"] + d["source_coverage"]["gaps"]),
              "EVIDENCE": evidence, "STATUS_JSON": packed}
    html = TEMPLATE.read_text()
    for key, value in values.items():
        html = html.replace("{{" + key + "}}", value)
    require(not re.search(r"\{\{[A-Z_]+\}\}", html), "Unfilled report template field")
    return html


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    expected = rendered()
    target = FOLDER / "index.html"
    if args.check:
        require(target.is_file() and target.read_text() == expected, "R15 report must be regenerated")
        raw = (FOLDER / "status.json").read_bytes()
        for path in (ROOT / "docs/nba/frontier/preparation_status.json", ROOT / "tracks/nba/reports/b120_r15_preparation_status.json"):
            require(path.read_bytes() == raw, "Current and dated R15 status copies must agree")
        print("PASS: R15 report matches its sanitized status; all 12 stages and 62 substages retained")
    else:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(expected)


if __name__ == "__main__":
    main()
