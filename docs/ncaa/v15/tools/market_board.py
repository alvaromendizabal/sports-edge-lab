"""Render a dated market board from a published NCAA V15 owner week.csv."""
import argparse
import csv
from collections import Counter
from datetime import datetime
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path
from zoneinfo import ZoneInfo

PACIFIC = ZoneInfo("America/Los_Angeles")
MARKETS = ("winner", "spread", "total")
LEAGUES = {"ncaam": "men", "ncaaw": "women"}


def moment(value):
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.utcoffset() is None:
        raise ValueError(f"Clock lacks a UTC offset: {value}")
    return parsed


def clock(value):
    stamp = moment(value).astimezone(PACIFIC)
    return stamp.strftime("%b %-d, %-I:%M:%S %p")


def payout(value):
    exact = Fraction(value)
    if exact <= 0:
        raise ValueError(f"Nonpositive gross payout: {value}")
    with localcontext() as context:
        context.prec = 32
        decimal = Decimal(exact.numerator) / Decimal(exact.denominator)
        return f"{decimal:.4f}".rstrip("0").rstrip(".") + "×"


def escape(value):
    return str(value).replace("|", r"\|").replace("\n", " ")


def market_cell(row, market):
    prefix = f"pregame_{market}_"
    def field(name):
        return row.get(prefix + name, "")

    pick = field("model_pick")
    issue = field("side_issued_at")
    quote = field("quote_observed_at")
    gross = field("provider_gross")
    reason = field("refresh_issue")
    tip = row["scheduled_start"]
    if pick and issue and quote and gross and tip:
        if not moment(quote) <= moment(issue) < moment(tip):
            raise ValueError(f"Invalid price or issue clock for {row['game_id']} {market}")
        side = field("model_side")
        label = escape(pick)
        if side in ("YES", "NO"):
            label += f" (model {side})"
        probability = field("side_probability")
        if probability:
            label += f" · {float(probability):.1%}"
        items = [f"**{label}** · {payout(gross)}",
                 f"Quote {clock(quote)} · issue {clock(issue)}"]
        retained = field("last_known").lower() == "true" or field("state") == "last_known"
        if retained:
            items.append("Earlier issue retained" + (" · " + escape(reason) if reason else ""))
        state = "retained" if retained else "quoted"
        if field("state") == "original_pregame_issue":
            state = "original"
            items.append("Original pregame issue")
        return "<br>".join(items), state
    if pick and issue and field("state") == "original_pregame_issue":
        detail = f"Quote {clock(quote)} · numeric payout unavailable" if quote else "Original quote unavailable"
        return f"**{escape(pick)}** · issued {clock(issue)}<br>{detail}", "unpriced"
    if market == "winner":
        forecast = field("pick") or row.get("winner_score_projection_pick")
        forecast_clock = row.get("pregame_forecast_issued_at") or row.get("winner_score_projection_side_issue_clock")
        if forecast and forecast_clock:
            basis = "Conditional score preview" if not tip else "Score forecast"
            issue = f"{basis} {escape(forecast)} · issued {clock(forecast_clock)}"
            return issue + "<br>" + escape(reason or "Price for projected winner unavailable"), "unpriced"
    return escape(reason or field("state") or "Pregame pick and quote unavailable"), "unavailable"


def render(rows, evidence_url):
    if not rows:
        raise ValueError("Owner week has no fixture rows")
    league, = {row["league"] for row in rows}
    if league not in LEAGUES or len({r["game_id"] for r in rows}) != len(rows):
        raise ValueError("Unexpected competition or duplicate fixture")
    dates = sorted({row["date_pacific"] for row in rows})
    counts = {m: Counter() for m in MARKETS}
    days = {d: [] for d in dates}
    for row in rows:
        cells = []
        for market in MARKETS:
            cell, state = market_cell(row, market)
            cells.append(cell)
            counts[market][state] += 1
        when = clock(row["scheduled_start"]) if row["scheduled_start"] else "Tip time unverified"
        fixture = f"**{escape(row['away'])} at {escape(row['home'])}**<br>{when}"
        if row.get("status") != "upcoming":
            fixture += "<br>" + escape(row.get("status", "status unavailable"))
        scores = [row.get("predicted_" + team + "_score") for team in ("away", "home")]
        if all(scores):
            fixture += f"<br>Projected {float(scores[0]):.1f}–{float(scores[1]):.1f}"
        days[row["date_pacific"]].append("| " + " | ".join([fixture, *cells]) + " |")
    updated = max(moment(r["as_of_utc"]) for r in rows)
    lines = [f"# NCAA Division I {LEAGUES[league]} · {dates[0]} through {dates[-1]}", "",
             f"{len(rows):,} fixtures. Board snapshot {clock(updated.isoformat())} Pacific. All clocks below are Pacific. Projected scores list the visiting team first. Each × value is gross payout per unit staked, rounded to four decimal places. The source ledger retains exact payout ratios and issue timestamps.", "",
             "| Market | Priced in latest observation | Earlier priced issue retained | Original issue on a started game | Without a priced pick |",
             "| --- | ---: | ---: | ---: | ---: |"]
    for market, c in counts.items():
        lines.append(f"| {market.title()} | {c['quoted']} | {c['retained']} | {c['original']} | {len(rows)-c['quoted']-c['retained']-c['original']} |")
    lines.extend(["", "Upcoming spreads and totals use the largest smaller payout among the observed opposing pairs. The model labels YES and NO refer to the displayed team handicap or total predicate. A retained pick shows its original quote and issue clocks. Completed-game exact-T−15 validation is recorded separately.", "",
                  f"[Source week with exact terms and UTC clocks]({evidence_url})", ""])
    for date, fixtures in days.items():
        lines.extend([f"## {date} · {len(fixtures)} fixtures", "",
                      "| Game and projected score | Winner | Spread | Total |",
                      "| --- | --- | --- | --- |", *fixtures, ""])
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("week_csv", type=Path)
    parser.add_argument("output_md", type=Path)
    parser.add_argument("--source-link", required=True)
    args = parser.parse_args()
    with args.week_csv.open(encoding="utf-8", newline="") as handle:
        body = render(list(csv.DictReader(handle)), args.source_link)
    args.output_md.write_text(body, encoding="utf-8")
