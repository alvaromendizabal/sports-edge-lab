"""Apply an explicitly sanitized status capsule without changing the game board.

This reporting tool does not fetch sources, fit models, or publish the site. It
updates the embedded public JSON and its summary together. The caller supplies
the exact current projection hash so a stale local copy cannot silently replace
a newer status. Game, market, cohort, and scientific forecast data are immutable
through this interface.
"""
from __future__ import annotations

import argparse
import base64
import copy
from datetime import date
import gzip
import hashlib
from html import escape
import json
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / "docs/ncaa/spread_totals.html"
DATA_TAG = re.compile(r'(<script id="board-data"[^>]*>)(.*?)(</script>)', re.S)
ALLOWED_FIELDS = frozenset({
    "release", "review_updated_at", "current_review", "owner_return",
    "engineering_preparation", "research_program", "current_publication", "source_refresh_status",
    "publication_status", "deployment_status", "deployed",
})
PRESERVED_FIELDS = (
    "games", "schedule_snapshot", "market_snapshot", "native_coverage",
    "native_menus", "cohorts", "scientific_state", "preserved_prior_science",
)
PRIVATE_MARKERS = (
    "s3://", "/home/sagemaker-user", "sagemaker-sports-edge-lab-",
    "BEGIN PRIVATE KEY", "AKIA", "Authorization: Bearer", "http.extraheader",
)


def canonical(value):
    return json.dumps(value, ensure_ascii=True, sort_keys=True,
                      separators=(",", ":")).encode("utf-8")


def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def week_label(review: dict, *, long_month=False, include_year=False) -> str:
    """Render the declared review interval, independently of source clocks."""
    start = date.fromisoformat(review['week_start_pacific'])
    end = date.fromisoformat(review['week_end_pacific'])
    if (end - start).days != 6:
        raise ValueError('Review week must be seven declared Pacific dates')
    month = '%B' if long_month else '%b'
    if start.year != end.year:
        return f'{start.strftime(month)} {start.day}, {start.year}–{end.strftime(month)} {end.day}, {end.year}'
    label = (f'{start.strftime(month)} {start.day}–{end.day}' if start.month == end.month else
             f'{start.strftime(month)} {start.day}–{end.strftime(month)} {end.day}')
    return label + (f', {start.year}' if include_year else '')


def read_projection(page: Path):
    html = page.read_text(encoding="utf-8")
    match = DATA_TAG.search(html)
    if match is None:
        raise ValueError("Public board has no embedded data tag")
    raw = gzip.decompress(base64.b64decode(match.group(2), validate=True))
    return html, raw, json.loads(raw)


def apply_status(data: dict, status: dict) -> dict:
    if not isinstance(status, dict) or not status:
        raise ValueError("A non-empty sanitized status object is required")
    unexpected = set(status) - ALLOWED_FIELDS
    if unexpected:
        raise ValueError("Status cannot replace these fields: " + ", ".join(sorted(unexpected)))
    encoded = canonical(status).decode("utf-8")
    for marker in PRIVATE_MARKERS:
        if marker.lower() in encoded.lower():
            raise ValueError("Status includes a private-source or credential marker")
    result = copy.deepcopy(data)
    new_return = status.get("owner_return")
    if new_return is not None:
        if not re.fullmatch(r"[0-9a-f]{64}", new_return.get("sha256", "")):
            raise ValueError("Owner return requires an exact archive SHA-256")
        if new_return.get("retained_return_integrity_verified") is not True:
            raise ValueError("Owner return replacement requires verified integrity")
        for name in ("new_owner_fits", "current_physical_fit_reuses"):
            count = new_return.get(name)
            if count is not None and (type(count) is not int or count < 0):
                raise ValueError(name + " must be a nonnegative integer or unknown")
        previous = data.get("owner_return", {})
        if previous.get("sha256") != new_return["sha256"]:
            history = copy.deepcopy(data.get("owner_return_history", []))
            for record in (data.get("previous_verified_return"), previous):
                if record and record.get("sha256") not in {r.get("sha256") for r in history}:
                    history.append(copy.deepcopy(record))
            result["owner_return_history"] = history
            result["previous_verified_return"] = copy.deepcopy(previous)
        preparation = result.get("r53_preparation")
        if preparation and new_return.get("release") == "B063R53":
            preparation.setdefault("historical_status_at_preparation", preparation.get("status"))
            preparation["historical_preparation_snapshot"] = True
            preparation["superseded_by_subsequent_owner_execution"] = True
            preparation["status"] = "R53 engineering qualification preceded the failed owner execution"
    result.update(copy.deepcopy(status))
    for name in PRESERVED_FIELDS:
        if digest(data.get(name)) != digest(result.get(name)):
            raise ValueError("Status update changed protected field " + name)
    return result


def render_noscript(data: dict) -> str:
    """Keep the accessible fallback on the same verified execution as the board."""
    owner = data["owner_return"]
    week = data["current_review"]
    prep = data.get("engineering_preparation", {})
    count = lambda value: "unknown" if value is None else f"{value:,}"
    text = (
        f"The retained schedule contains {len(data['games']):,} dated rows; "
        f"{count(week['week_captured_rows'])} fall in {week_label(week)} Pacific "
        f"({count(week['week_captured_men_rows'])} men, "
        f"{count(week['week_captured_women_rows'])} women). "
        "Current model forecasts are unavailable. "
        f"Latest verified return: {owner['release'].replace('B063', '')}, "
        f"{owner['status'].replace('_', ' ').lower()}. "
        f"{count(owner['science_stages_completed'])} of "
        f"{count(owner['science_stages_registered'])} workflow stages completed "
        f"({count(owner['new_science_stages_completed'])} new, "
        f"{count(owner['previously_completed_stages_reused'])} reused). "
        f"{count(owner['new_owner_fits'])} "
        f"{owner.get('new_owner_fit_display_label', 'new owner fits recorded')}. "
        f"{owner.get('failure', {}).get('public_summary', '')} "
        f"Separate engineering preparation: {prep.get('status', 'not reported')}. "
        "Preparation checks do not establish forecast accuracy or deployment."
    )
    return (
        '<noscript><p style="margin:24px;padding:20px;border:1px solid #d5dfe5">'
        'JavaScript is required for the game filters. '
        '<a href="spread_totals_latest.json">Download the review summary</a>. '
        + escape(text) + '</p></noscript>'
    )


def update_files(page: Path, status: dict, expected_projection_sha256: str) -> dict:
    html, before, data = read_projection(page)
    actual = hashlib.sha256(before).hexdigest()
    if actual != expected_projection_sha256:
        raise ValueError("Current projection hash changed; inspect the newer source before updating")
    updated = apply_status(data, status)
    raw = canonical(updated)
    packed = base64.b64encode(gzip.compress(raw, mtime=0)).decode("ascii")
    rendered = DATA_TAG.sub(lambda m: m.group(1) + packed + m.group(3), html, count=1)
    fallback = render_noscript(updated)
    if "<noscript>" in rendered:
        rendered = re.sub(r"<noscript>.*?</noscript>", lambda _: fallback,
                          rendered, count=1, flags=re.S)
    else:
        rendered = rendered.replace('<script id="board-data"', fallback + '<script id="board-data"', 1)
    summary = {key: value for key, value in updated.items() if key != "games"}
    summary["public_projection_sha256"] = hashlib.sha256(raw).hexdigest()
    page.write_text(rendered, encoding="utf-8")
    (page.parent / "spread_totals_latest.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    _, readback, readback_data = read_projection(page)
    saved_summary = json.loads((page.parent / "spread_totals_latest.json").read_text())
    if readback != raw or saved_summary["owner_return"] != readback_data["owner_return"]:
        raise ValueError("Public projection or summary failed readback")
    return {
        "status": "VERIFIED_STATUS_ONLY_UPDATE",
        "previous_projection_sha256": actual,
        "public_projection_sha256": hashlib.sha256(raw).hexdigest(),
        "games_sha256": digest(updated["games"]),
        "game_rows": len(updated["games"]),
        "protected_fields_unchanged": list(PRESERVED_FIELDS),
        "source_retrievals": 0,
        "model_fits": 0,
        "published": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--status", type=Path, required=True,
                        help="Sanitized public status JSON; never a raw owner return")
    parser.add_argument("--expected-projection-sha256", required=True)
    args = parser.parse_args()
    result = update_files(PAGE, json.loads(args.status.read_text()), args.expected_projection_sha256)
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
