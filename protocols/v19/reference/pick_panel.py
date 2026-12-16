"""V19 multi-venue adapter for the V16 offline matchup comparison."""

import argparse
import base64
from datetime import datetime, timedelta, timezone
from html import escape
import json
from pathlib import Path
import re
from zoneinfo import ZoneInfo


from janus import POLICY, check_source, price_sources

HORIZONS = tuple((r["key"], r["label"], r["minutes"]) for r in POLICY["cutoffs"])
VENUES = {
    "kalshi": "Kalshi", "polymarket_us": "Polymarket US",
    "draftkings": "DraftKings", "fanduel": "FanDuel"
}
MARKETS = (("winner", "Winner"), ("spread", "Spread"), ("total", "Total"))


def text(value):
    return escape(str(value), quote=True) if value is not None else ""


def option(value, label):
    return f'<option value="{text(value)}">{text(label)}</option>'


def team_mark(team):
    name = text(team["name"])
    abbreviation = text(team["abbreviation"])
    logo = team.get("logo_png", "")
    picture = ""
    if logo:
        raw = base64.b64decode(logo, validate=True)
        if not raw.startswith(b"\x89PNG\r\n\x1a\n"):
            raise ValueError("logo_png must contain an approved PNG asset")
        picture = f'<img alt="" src="data:image/png;base64,{logo}" onerror="this.remove()">'
    accent = team.get("color", "")
    style = f' style="--accent:{accent}"' if re.fullmatch(r"#[0-9A-Fa-f]{6}", accent) else ""
    return f'<span class="team"><span class="mark" aria-hidden="true"{style}>{abbreviation}{picture}</span>{name}</span>'


def ballot_row(ballot, model, venue):
    record = ballot.get("record")
    source, = price_sources(venue,2025)
    if record:
        correct, graded, control = (record[k] for k in ("correct", "graded", "control_correct"))
        check_source(venue,2025,record.get("validation_source"))
        finals = record["finals"]
        if (any(type(n) is not int for n in (finals,correct,graded,control))
                or not (0 <= correct <= graded <= finals and 0 <= control <= graded)):
            raise ValueError("Model and control require the same finals and matched games")
        accuracy = f"{correct}/{finals} finals · {correct/finals:.1%}" if finals else "Awaiting finals"
        benchmark = f"{VENUES[source]} {control}/{finals} finals" if finals else ""
        if graded:
            accuracy += f" · {correct}/{graded} matched"
            benchmark += f" · {control}/{graded} matched"
    else:
        accuracy, benchmark = "Awaiting grades", ""
    rank = ballot["rank"]
    if type(rank) is not int or rank < 1:
        raise ValueError("ranks start at one")
    picked = ballot.get("pick")
    if not picked and not ballot.get("missing"):
        raise ValueError("a model ballot needs its own pick or missing-input reason")
    pick_label = text(picked or ballot["missing"])
    basis = " · ".join(text(x) for x in (ballot.get("state"), ballot.get("probability_label"),
                                        ballot.get("price_label")) if x)
    issue = text(ballot.get("issue_time"))
    if picked and (ballot.get("state") not in {"Preview · awaiting cutoff", "Verified at cutoff", "Unverified", "Later replay", "Historical replay"} or not issue):
        raise ValueError("a pick needs its timing class and issue or replay time")
    quote = "Quote " + text(ballot["quote_time"]) if ballot.get("quote_time") else ""
    clock = " · ".join(x for x in (basis, issue, quote) if x)
    group = " · ".join(text(x) for x in [model["family"], *model["feature_groups"]] if x)
    role = " · Leader" if ballot.get("leader") else ""
    return (
        f'<li class="ballot" data-model="{text(model["id"])}" data-rank="{rank}">'
        f'<div><small>#{rank}{role}</small><strong>{text(model["name"])}</strong><span>{group}</span></div>'
        f'<div><strong>{pick_label}</strong><span>{clock}</span></div>'
        f'<div><small>{VENUES[source]} 2025 validation</small><strong>{accuracy}</strong><span>{benchmark}</span></div></li>'
    )


def render(game):
    """Render already-approved display fields. Model IDs here are display aliases."""
    models = {m["id"]: m for m in game["models"]}
    if len(models) != len(game["models"]) or any(not isinstance(key, str) or not key for key in models):
        raise ValueError("display model IDs must be distinct and nonempty")
    start = datetime.fromisoformat(game["scheduled_start"].replace("Z", "+00:00"))
    if start.utcoffset() is None:
        raise ValueError("scheduled_start must include a time zone")
    start = start.astimezone(timezone.utc)
    local_start = start.astimezone(ZoneInfo("America/Los_Angeles"))
    start_text = local_start.strftime("%b %d, %Y · %I:%M %p %Z") + start.strftime(" · %b %d, %H:%M UTC")
    panels = []
    if set(game["venues"]) - set(VENUES):
        raise ValueError("Unknown venue")
    for venue in VENUES:
        venue_data = game["venues"].get(venue, {})
        for market_key, market in MARKETS:
            for key, horizon, minutes in HORIZONS:
                cell = venue_data.get(market_key, {}).get(key, {})
                ballots = sorted(cell.get("ballots", []), key=lambda b: b["rank"])
                if len({b["model"] for b in ballots}) != len(ballots):
                    raise ValueError("duplicate model in a fixture-market-cutoff cell")
                if len({b["rank"] for b in ballots}) != len(ballots):
                    raise ValueError("duplicate role")
                records = [b["record"] for b in ballots if b.get("record")]
                if len({(r["finals"], r["graded"], r["control_correct"], r["cohort"]) for r in records}) > 1:
                    raise ValueError("mixed validation cohorts")
                rows = "".join(ballot_row(b, models[b["model"]], venue) for b in ballots)
                status = cell.get("missing") or "No verified cutoff record in this edition."
                deadline = (start - timedelta(minutes=minutes)).strftime("%b %d, %H:%M UTC")
                evidence = " · ".join(text(x) for x in (f"Deadline {deadline}", cell.get("contract"),
                                                        cell.get("quote_time"), cell.get("quote_age"),
                                                        cell.get("coverage"), cell.get("missing") if ballots else None) if x)
                gap = text(status) if not ballots else "This model has no ballot at this cutoff."
                panels.append(f'<section class="panel" data-venue="{venue}" hidden data-h="{key}" data-market="{market_key}">'
                              f'<header><h2>{horizon}</h2><span>{market}</span></header>'
                              f'<p class="evidence">{evidence}</p><ul>{rows}</ul>'
                              f'<p class="gap">{gap}</p></section>')
    controls = (
        '<label>Venue<select id="venue">' + "".join(option(k, v) for k, v in VENUES.items()) + '</select></label>'
        '<label>Market<select id="market"><option value="">All markets</option>' + "".join(option(k, v) for k, v in MARKETS) + '</select></label>'
        '<label>Cutoff<select id="horizon">' + option("", "All cutoffs") +
        "".join(option(k, v) for k, v, _ in HORIZONS) + '</select></label>'
        '<label>Model<select id="model">' + option("top", "Compare top five") + option("all", "All reviewed models") +
        "".join(option("model/" + k, v["name"]) for k, v in models.items()) + '</select></label>'
    )
    title = text(game["away"]["name"]) + " at " + text(game["home"]["name"])
    matchup = team_mark(game["away"]) + '<span class="at">at</span>' + team_mark(game["home"])
    return (PAGE_START.replace("PANEL_TITLE", title)
            + f'<main><div class="mast">JANUS FORECAST &nbsp; / &nbsp; {text(game["competition"])} · {text(game["edition"])}</div>'
            + f'<h1>{matchup}</h1><p class="start">{text(start_text)}</p>'
            + f'<form onsubmit="return false">{controls}</form>'
            + '<p id="summary" aria-live="polite"></p>'
            + "".join(panels) + '</main>' + SCRIPT + '</body></html>')


PAGE_START = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>PANEL_TITLE · Model comparison</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f4f6f8;color:#192923;font:16px/1.45 "DM Sans",Arial,sans-serif}
main{max-width:940px;margin:auto;padding:32px 24px 60px}.mast,small{font-size:.78rem;font-weight:700;color:#395b50}
h1,.team,.mark,header{display:flex;align-items:center}h1{gap:16px;flex-wrap:wrap;font-size:clamp(1.5rem,4vw,2.65rem);line-height:1.15;margin:16px 0 6px}
.team{gap:10px}.mark{position:relative;justify-content:center;width:1.85em;height:1.85em;border-radius:50%;background:var(--mark,#174e48);color:white;font-size:.73em}
.team:last-child .mark{--mark:#85452e}.mark{box-shadow:0 0 0 3px var(--accent,#d5ddd8)}.mark img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;background:#fff;border-radius:50%}
.at,.start,.evidence,.ballot span{color:#435950}.at{font-size:.6em}.start{margin:5px 0 22px}
form{display:flex;flex-wrap:wrap;gap:12px;padding:16px;background:#10283f;color:#fff;border-radius:12px}
label{display:grid;flex:1 1 150px;gap:4px;font-size:.82rem;font-weight:700}select{width:100%;min-height:43px;padding:5px 10px;border-radius:6px;border:0;color:#192923;background:#fff;font:inherit;font-size:1rem}
select:focus-visible{outline:3px solid #ffce75;outline-offset:3px}#summary{font-size:.9rem;font-weight:700}
.panel{background:#fff;border:1px solid #ced8d3;border-radius:10px;padding:16px 20px;margin:12px 0}
header{justify-content:space-between;gap:12px}header span{color:#395b50}h2{font:600 1.28rem/1.3 "DM Sans",Arial,sans-serif;margin:0}
.evidence,.gap{margin:8px 0;font-size:.9rem}.evidence:empty{display:none}ul{list-style:none;padding:0;margin:8px 0 0}
.ballot{display:grid;grid-template-columns:1.25fr 1.25fr .8fr;gap:14px;border-top:1px solid #dce4df;padding:12px 0}.ballot>*{min-width:0}
.ballot span,.ballot strong,small{display:block;overflow-wrap:anywhere}.ballot span{font-size:.86rem}small{color:#3a6654}
[hidden]{display:none!important}@media(max-width:560px){main{padding:20px 12px}.panel{padding:14px}.ballot{grid-template-columns:1fr 1fr;gap:6px 12px}.ballot>div:first-child{grid-column:1/-1}.ballot strong{font-size:.97rem}h1{gap:8px}.team{gap:6px}}
.mast{color:#19556a;letter-spacing:.05em}select:focus-visible{outline:3px solid #82d4ff;outline-offset:3px}
form{position:sticky;top:0;z-index:1}select{min-height:44px}label{min-width:0}.ballot span,small{font-size:.9rem}
@media(max-width:560px){form{position:static;padding:12px;gap:8px}label{flex-basis:42%}.team{font-size:1.35rem}}
</style></head><body>"""

SCRIPT = """<script>
const venue = document.getElementById("venue"), market = document.getElementById("market"), horizon = document.getElementById("horizon"), model = document.getElementById("model");
function refresh() {
  let sections = 0;
  for (const panel of document.querySelectorAll(".panel")) {
    panel.hidden = panel.dataset.venue !== venue.value || (market.value && panel.dataset.market !== market.value) || Boolean(horizon.value && horizon.value !== panel.dataset.h);
    if (panel.hidden) continue;
    sections++;
    let visible = 0;
    for (const row of panel.querySelectorAll(".ballot")) {
      row.hidden = model.value === "top" ? Number(row.dataset.rank) > 5 :
        model.value !== "all" && ("model/" + row.dataset.model) !== model.value;
      if (!row.hidden) visible++;
    }
    panel.querySelector(".gap").hidden = visible > 0;
  }
  document.getElementById("summary").textContent = venue.selectedOptions[0].text + " · " + market.selectedOptions[0].text + " · " +
    model.selectedOptions[0].text + " · " + sections + (sections === 1 ? " panel" : " panels");
}
market.value = "winner";
document.querySelector("form").addEventListener("change", refresh); refresh();
</script>"""


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("game", type=Path, help="sanitized fixture display JSON")
    parser.add_argument("output", type=Path, help="standalone HTML destination")
    args = parser.parse_args()
    args.output.write_text(render(json.loads(args.game.read_text(encoding="utf-8"))), encoding="utf-8")
