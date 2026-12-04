#!/usr/bin/env python3
"""Render an already-qualified selected NBA snapshot. No fitting or retrieval.

Input must be the small public projection, never a full private frontier bank.
The renderer copies saved aggregate metrics without regrading rounded rows.
"""
from __future__ import annotations
import argparse, copy, datetime as dt, hashlib, html, io, json, math, os, re
from collections import defaultdict
from pathlib import Path
from zoneinfo import ZoneInfo
import zipfile
from urllib.parse import urlparse

PT = ZoneInfo("America/Los_Angeles")
MAX_INPUT_BYTES = 12 * 1024 * 1024
SOURCE_BOARD_SHA = "77868c0cd2fc95120b95e6d57ef362097efba0de8a3411f1bfbae9252d97969d"
SCHEMA = "public.nba.frontier.selected.v2"
PREPARATION = {
    "release": "R14", "verified_at_utc": "2026-12-03T20:07:24.393167Z",
    "native_tests_passed": 2022, "registered_configurations": 284,
    "preserved_configurations": 228, "additive_configurations": 56,
    "prepare_only_seconds": 103.99, "bounded_estimators": 47,
    "bounded_calibrators": 3, "bounded_residual_fits": 3,
    "warm_new_fits": 0, "owner_main_launched_by_assistant": False,
    "outcome_qualification_scope": "B138/B139 Ridge margin T60 with player helpers",
    "full_campaign_performance_established": False,
    "occupancy_acceptance_established": False,
}
TEAMS = {
    "Atlanta Hawks": "ATL", "Boston Celtics": "BOS", "Brooklyn Nets": "BKN",
    "Charlotte Hornets": "CHA", "Chicago Bulls": "CHI", "Cleveland Cavaliers": "CLE",
    "Dallas Mavericks": "DAL", "Denver Nuggets": "DEN", "Detroit Pistons": "DET",
    "Golden State Warriors": "GSW", "Houston Rockets": "HOU", "Indiana Pacers": "IND",
    "LA Clippers": "LAC", "Los Angeles Clippers": "LAC", "Los Angeles Lakers": "LAL",
    "Memphis Grizzlies": "MEM", "Miami Heat": "MIA", "Milwaukee Bucks": "MIL",
    "Minnesota Timberwolves": "MIN", "New Orleans Pelicans": "NOP",
    "New York Knicks": "NYK", "Oklahoma City Thunder": "OKC", "Orlando Magic": "ORL",
    "Philadelphia 76ers": "PHI", "Phoenix Suns": "PHX", "Portland Trail Blazers": "POR",
    "Sacramento Kings": "SAC", "San Antonio Spurs": "SAS", "Toronto Raptors": "TOR",
    "Utah Jazz": "UTA", "Washington Wizards": "WAS",
}
INK, MUTED, GREEN, MINT, PAPER, LINE, WHITE = (
    "#102b32", "#52696c", "#12574b", "#d8eee3", "#f3f6f5", "#d8e1db", "#ffffff"
)
def digest_bytes(value):
    return hashlib.sha256(value).hexdigest()

def read_json(path, expected_sha256):
    p = Path(path)
    if p.stat().st_size > MAX_INPUT_BYTES:
        raise ValueError("PUBLICATION_INPUT_TOO_LARGE_USE_COMPACT_SELECTED_PROJECTION")
    raw = p.read_bytes()
    if not re.fullmatch(r"[0-9a-f]{64}", expected_sha256) or digest_bytes(raw) != expected_sha256:
        raise ValueError("PUBLIC_INPUT_HASH_MISMATCH")
    return json.loads(raw)

def parse_clock(value):
    if not value:
        return None
    return dt.datetime.fromisoformat(value.replace("Z", "+00:00"))

def clock(value, short=False):
    d = parse_clock(value)
    if not d:
        return "Not established"
    d = d.astimezone(PT)
    if short:
        return d.strftime("%b %d, %I:%M %p PT").replace(" 0", " ")
    return d.strftime("%b %d, %Y · %I:%M %p PT").replace(" 0", " ")

def number(value, places=1, missing="—"):
    return missing if value is None else f"{float(value):.{places}f}"

def probability(value, places=1):
    return "Unavailable" if value is None else number(100 * float(value), places) + "%"

def sane_number(value):
    return value is None or isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)

def validate_data(data, expected_completed=321):
    if data.get("schema") != SCHEMA:
        raise ValueError("PUBLICATION_REQUIRES_EXPLICIT_SELECTED_V2_SCHEMA")
    if data.get("source_digest") != SOURCE_BOARD_SHA:
        raise ValueError("UNEXPECTED_RECOVERED_BOARD_AUTHORITY")
    if data.get("window") != ["2026-12-03", "2026-12-10"]:
        raise ValueError("WRONG_SEVEN_DAY_PACIFIC_WINDOW")
    rows = data.get("games", [])
    ids = [str(g.get("id", "")) for g in rows]
    if not rows or any(not x for x in ids) or len(ids) != len(set(ids)):
        raise ValueError("GAME_UNIVERSE_MISSING_OR_DUPLICATED")
    completed = sum(g.get("completed") is True for g in rows)
    if completed != expected_completed or completed != data.get("completed_count"):
        raise ValueError("COMPLETED_CENSUS_MISMATCH")
    for g in rows:
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", g.get("date", "")):
            raise ValueError("MISSING_PACIFIC_GAME_DATE")
        if g.get("tip"):
            d = parse_clock(g["tip"])
            if d.tzinfo is None:
                raise ValueError("UNZONED_TIPOFF")
            if g["date"] != d.astimezone(PT).date().isoformat():
                raise ValueError("GAME_DATE_MUST_MATCH_DECLARED_TIP_PACIFIC_DATE")
        if g["completed"] and (g.get("actual_home") is None or g.get("actual_away") is None):
            raise ValueError("COMPLETED_GAME_MISSING_SAVED_RESULT")
        for score in ("actual_home", "actual_away"):
            if not sane_number(g.get(score)):
                raise ValueError("INVALID_ACTUAL_SCORE")
        for value in g.get("schedule_gap_days", {}).values():
            if value is not None and (not isinstance(value, int) or isinstance(value, bool) or value < 0):
                raise ValueError("INVALID_CALENDAR_GAP")
        if g.get("source_url"):
            u = urlparse(g["source_url"])
            if u.scheme != "https" or u.hostname not in ("nba.com", "www.nba.com") or u.username or u.password:
                raise ValueError("UNTRUSTED_PUBLIC_SCHEDULE_LINK")
        if not isinstance(g.get("forecasts"), dict):
            raise ValueError("FORECAST_MAP_REQUIRED")
        for horizon, f in g.get("forecasts", {}).items():
            if horizon not in ("60", "120"):
                raise ValueError("UNEXPECTED_PUBLIC_HORIZON")
            for k in ("probability", "p_home", "margin", "total", "away_score", "home_score"):
                if not sane_number(f.get(k)):
                    raise ValueError("NONFINITE_SELECTED_FORECAST")
            if f.get("probability") is not None and not 0 <= f["probability"] <= 1:
                raise ValueError("INVALID_SELECTED_PROBABILITY")
            if f.get("lane") not in ("RETROSPECTIVE_REPLAY", "SAVED_AS_ISSUED", "CURRENT_FROZEN_EARLY_OUTLOOK", "CURRENT_FORECAST", "RECONSTRUCTED"):
                raise ValueError("EXPOSURE_LANE_MISSING")
            for name in ("issued", "computed", "cutoff"):
                if f.get(name) and parse_clock(f[name]).tzinfo is None:
                    raise ValueError("UNZONED_FORECAST_CLOCK")
            if f.get("lane") == "SAVED_AS_ISSUED":
                if not f.get("issued") or not f.get("computed") or not g.get("tip"):
                    raise ValueError("AS_ISSUED_REQUIRES_AUTHENTIC_CLOCKS")
                if parse_clock(f["computed"]) > parse_clock(f["issued"]) or parse_clock(f["issued"]) > parse_clock(g["tip"]):
                    raise ValueError("AS_ISSUED_CLOCK_ORDER_INVALID")
            if not isinstance(f.get("display"), dict):
                raise ValueError("ORIGINAL_PRECISION_DISPLAY_FIELDS_REQUIRED")
            for key in ("away_score", "home_score", "total", "winner_probability"):
                display = f["display"].get(key)
                if display is not None and not re.fullmatch(r"-?[0-9]+(?:\.[0-9]+)?|—", str(display)):
                    raise ValueError("UNSAFE_NUMERIC_DISPLAY")
            for k in ("winner_market", "spread", "total_market"):
                c = f.get(k)
                if c is None:
                    continue
                if not c.get("contract") or c.get("side") not in ("YES", "NO") or c.get("probability") is None:
                    raise ValueError("SELECTED_CONTRACT_AUTHORITY_MISSING")
                if not 0 <= c["probability"] <= 1 or not c.get("observed"):
                    raise ValueError("SELECTED_CONTRACT_PROBABILITY_OR_CLOCK_MISSING")
                if parse_clock(c["observed"]).tzinfo is None:
                    raise ValueError("UNZONED_MARKET_OBSERVATION")
                if k != "winner_market" and (c.get("strike") is None or not c.get("operator") or not c.get("variable")):
                    raise ValueError("AUTHENTIC_CONTRACT_THRESHOLD_REQUIRED")
                if c.get("quote_current") is not False:
                    raise ValueError("SAVED_QUOTES_MUST_NOT_BE_DESCRIBED_AS_LIVE")
                if c.get("selected_ask") is not None and not 0 <= c["selected_ask"] <= 1:
                    raise ValueError("INVALID_OBSERVED_ASK")
    keys = [(r.get("horizon_minutes"), r.get("target")) for r in data.get("side_performance", [])]
    if len(keys) != len(set(keys)):
        raise ValueError("AMBIGUOUS_SIDE_METRIC_LANE")
    for metric in data.get("performance", []) + data.get("side_performance", []):
        n, k, a = metric.get("settled"), metric.get("correct"), metric.get("accuracy")
        if not isinstance(n, int) or not isinstance(k, int) or not 0 <= k <= n <= completed:
            raise ValueError("SAVED_AGGREGATE_DENOMINATOR_INVALID")
        if n and (a is None or abs(a - k / n) > 1e-12):
            raise ValueError("SAVED_AGGREGATE_COUNT_ACCURACY_DISAGREEMENT")
        if n == 0 and a is not None:
            raise ValueError("EMPTY_COHORT_MUST_NOT_CLAIM_ACCURACY")
        missing = metric.get("missing_completed_games")
        if not isinstance(missing, int) or isinstance(missing, bool) or missing != completed - n:
            raise ValueError("MISSING_COVERAGE_COUNT_DISAGREES")
        denominator = metric.get("expected_completed_games", metric.get("full_completed_game_denominator"))
        if denominator != completed:
            raise ValueError("AGGREGATES_USE_DIFFERENT_COMPLETED_CENSUS")
    prep = data.get("preparation", {})
    for key in ("native_tests_passed", "registered_configurations", "prepare_only_seconds"):
        if not sane_number(prep.get(key)) or prep.get(key) != PREPARATION[key]:
            raise ValueError("PREPARATION_RECEIPT_VALUE_MISMATCH")
    serialized = json.dumps(data, ensure_ascii=False)
    if re.search(r"s3://|arn:aws:|/home/sagemaker-user|/mnt/data/|AKIA[A-Z0-9]{16}|ASIA[A-Z0-9]{16}|authorization.{0,10}bearer", serialized, re.I):
        raise ValueError("PRIVATE_STORAGE_OR_CREDENTIAL_STRING_IN_PUBLIC_EXPORT")
    return {
        "status": "PASS_SELECTED_PUBLICATION_INVARIANTS",
        "completed_games": completed, "public_rows": len(rows),
        "immutable_manifest_count": data.get("manifest_count"),
        "calendar_only_rows": sum(g.get("calendar_only") is True for g in rows),
        "selected_forecast_rows": sum(len(g.get("forecasts", {})) for g in rows),
        "aggregate_metrics_copied_from_saved_full_precision": True,
        "headline_metrics_recomputed_from_rounded_exports": False,
        "new_model_fits": 0, "new_inference_calls": 0,
        "new_champion_selection": False, "new_market_threshold_selection": False,
        "source_digest": data["source_digest"],
    }

def condition(c, game):
    if not c:
        return "No verified contract in this snapshot"
    op = {"gt": ">", "ge": "≥", "gte": "≥", "lt": "<", "le": "≤", "lte": "≤", "eq": "="}.get(c.get("operator"), c.get("operator", ""))
    variable = c.get("variable")
    if variable == "total":
        proposition = f"total {op} {number(c.get('strike'))}"
    elif variable in ("away_margin", "home_margin"):
        team = game["a"] if variable == "away_margin" else game["h"]
        proposition = f"{team} margin {op} {number(c.get('strike'))}"
    else:
        proposition = c.get("yes_label") or c.get("proposition") or "named winner contract"
    return f"{c['side']} on {proposition}"

def line_wrap(text, max_width, measure):
    words, lines, current = str(text).split(), [], ""
    for word in words:
        candidate = current + (" " if current else "") + word
        if current and measure(candidate) > max_width:
            lines.append(current)
            current = word
        else:
            current = candidate
    if current:
        lines.append(current)
    return lines or [""]

class Canvas:
    """Same drawing calls produce portable SVG and, when Pillow exists, PNG."""
    def __init__(self, width=1080, height=1920):
        self.width, self.height, self.parts = width, height, []
        self.image = self.draw = None
        self.fonts = {}
        try:
            from PIL import Image, ImageDraw, ImageFont
            self.ImageFont = ImageFont
            self.image = Image.new("RGB", (width, height), PAPER)
            self.draw = ImageDraw.Draw(self.image)
        except ImportError:
            pass
        self.rect(0, 0, width, height, PAPER)

    def font(self, size, bold=False):
        key = (size, bold)
        if key not in self.fonts and self.image is not None:
            filename = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
            paths = [
                Path("/usr/share/fonts/truetype/dejavu") / filename,
                Path("/usr/share/fonts/dejavu-sans-fonts") / filename,
                Path("/usr/local/share/fonts") / filename,
            ]
            found = next((p for p in paths if p.is_file()), None)
            if found is None:
                raise RuntimeError("READABLE_GRAPHIC_FONT_UNAVAILABLE")
            self.fonts[key] = self.ImageFont.truetype(str(found), size)
        return self.fonts.get(key)

    def width_of(self, text, size=36, bold=False):
        font = self.font(size, bold)
        return self.draw.textlength(str(text), font=font) if self.draw else len(str(text)) * size * .55

    def rect(self, x, y, w, h, fill, radius=0, stroke=None):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}"' + (f' stroke="{stroke}"' if stroke else "") + '/>')
        if self.draw:
            self.draw.rounded_rectangle((x, y, x+w, y+h), radius, fill, outline=stroke)

    def line(self, x1, y1, x2, y2, fill=LINE, width=2):
        self.parts.append(f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{fill}" stroke-width="{width}"/>')
        if self.draw:
            self.draw.line((x1,y1,x2,y2), fill=fill, width=width)

    def text(self, x, y, text, size=36, color=INK, bold=False, anchor="start"):
        text = str(text)
        self.parts.append(f'<text x="{x}" y="{y}" fill="{color}" font-family="DejaVu Sans,Arial,sans-serif" font-size="{size}" font-weight="{700 if bold else 400}" text-anchor="{anchor}">{html.escape(text)}</text>')
        if self.draw:
            font = self.font(size, bold)
            self.draw.text((x, y), text, fill=color, font=font, anchor={"start": "ls", "middle": "ms", "end": "rs"}[anchor])

    def paragraph(self, x, y, text, width, size=36, color=MUTED, bold=False, line_height=None, max_lines=None):
        lines = line_wrap(text, width, lambda s: self.width_of(s,size,bold))
        if max_lines is not None and len(lines) > max_lines:
            lines = lines[:max_lines]
            last = lines[-1]
            while self.width_of(last + "…", size, bold) > width and last:
                last = last[:-1]
            lines[-1] = last.rstrip() + "…"
        height = line_height or int(size * 1.4)
        for line in lines:
            self.text(x,y,line,size,color,bold)
            y += height
        return y

    def save(self, base, title):
        base = Path(base)
        base.parent.mkdir(parents=True, exist_ok=True)
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.width}" height="{self.height}" viewBox="0 0 {self.width} {self.height}" role="img" aria-label="{html.escape(title,quote=True)}"><title>{html.escape(title)}</title>' + "".join(self.parts) + "</svg>\n"
        base.with_suffix(".svg").write_text(svg, encoding="utf-8")
        if self.image:
            self.image.save(base.with_suffix(".png"), optimize=True)
        return bool(self.image)

def card_header(c, right):
    c.rect(0,0,1080,180,GREEN)
    c.text(60,69,"SPORTS EDGE LAB",38,WHITE,True)
    c.text(60,121,"NBA · SELECTED FORECAST SNAPSHOT",26,"#c6ded2")
    c.text(1020,69,"SHARE CARDS",38,WHITE,True,"end")
    c.text(1020,121,right,26,"#c6ded2",False,"end")

def lane_label(f):
    if not f:
        return "SCHEDULE ONLY"
    return {
        "RETROSPECTIVE_REPLAY": "RETROSPECTIVE REPLAY",
        "SAVED_AS_ISSUED": "SAVED ORIGINAL ISSUE",
        "CURRENT_FROZEN_EARLY_OUTLOOK": "SAVED EARLY OUTLOOK",
        "CURRENT_FORECAST": "SAVED FORECAST",
        "RECONSTRUCTED": "RECONSTRUCTED FORECAST",
    }[f["lane"]]

def draw_individual(game, data, output):
    f = game.get("forecasts",{}).get("60")
    c = Canvas()
    card_header(c, "NOMINAL T60")
    c.text(60,246,clock(game.get("tip")) if game.get("tip") else "Tipoff TBD · "+game["date"]+" source date",38,INK,True)
    c.text(60,294,lane_label(f),28,GREEN,True)
    c.rect(42,330,996,480,WHITE,28,LINE)
    c.text(78,427,game["a"],100,INK,True)
    c.text(1002,427,game["h"],100,INK,True,"end")
    c.text(540,420,"at",36,MUTED,False,"middle")
    c.paragraph(78,477,game["away"],410,30,MUTED,max_lines=2)
    home_lines=line_wrap(game["home"],410,lambda s:c.width_of(s,30))
    for i,line in enumerate(home_lines[:2]):
        c.text(1002,477+i*42,line,30,MUTED,False,"end")
    if f:
        c.text(78,615,f["display"]["away_score"],92,INK,True)
        c.text(1002,615,f["display"]["home_score"],92,INK,True,"end")
        c.text(78,661,"Predicted score",27,MUTED)
        c.text(1002,661,"Predicted score",27,MUTED,False,"end")
        c.line(78,700,1002,700)
        c.text(78,747,"Margin: "+f["display"]["margin_label"],35,INK,True)
        c.text(1002,747,"Total: "+f["display"]["total"],35,INK,True,"end")
        c.text(78,789,"Winner and score forecasts use separate frozen models.",26,MUTED)
        c.rect(42,838,996,167,GREEN,24)
        c.text(76,882,"SELECTED WINNER",28,"#d1e5d8",True)
        c.paragraph(76,935,f["winner"],635,40,WHITE,True,max_lines=1)
        c.text(1002,946,f["display"]["winner_probability"]+"%",78,WHITE,True,"end")
        y=1051
        for label,key in (("KALSHI WINNER","winner_market"),("KALSHI SPREAD","spread"),("KALSHI TOTAL","total_market")):
            m=f.get(key)
            c.text(62,y,label,27,MUTED,True)
            y+=49
            if m:
                c.text(62,y,condition(m,game),35,INK,True)
                y+=43
                c.text(62,y,probability(m["probability"])+" selected-side probability",31,GREEN)
            else:
                c.text(62,y,"No verified contract in this snapshot",35,INK)
                y+=43
                c.text(62,y,"Side and threshold not inferred",30,MUTED)
            y+=25
            c.line(62,y,1018,y)
            y+=48
        c.text(62,1564,"Forecast: "+clock(f.get("computed") or f.get("issued"),True),31,INK)
        quotes=[v["observed"] for k in ("winner_market","spread","total_market") if (v:=f.get(k)) and v.get("observed")]
        quote_clocks=set(clock(v,True) for v in quotes)
        quote_label=("Quotes: "+clock(min(quotes),True)+(" to "+clock(max(quotes),True) if len(quote_clocks)>1 else "")) if quotes else "No verified market quote in this snapshot"
        c.paragraph(62,1612,quote_label,956,29,MUTED,max_lines=2)
    else:
        c.paragraph(78,602,"No qualified selected forecast is attached to this observed game.",924,46,INK,True,max_lines=3)
        c.paragraph(62,926,"The schedule is retained. A winner, score, spread side or total side has not been invented.",956,42,MUTED)
        c.paragraph(62,1160,"Availability and rotation inputs are not attached to this manifest-only game.",956,36,MUTED)
    c.rect(42,1704,996,140,MINT,20)
    c.paragraph(70,1749,"Saved observation, not live odds or a verified final pregame quote.",940,31,GREEN,True,max_lines=2)
    c.text(62,1888,"R13 FORECASTS · R14 RESEARCH PREPARED",28,GREEN,True)
    title=game["away"]+" at "+game["home"]+" · saved NBA forecast"
    return c.save(output,title)

def draw_slate(day, games, data, output, page, pages):
    c=Canvas()
    card_header(c,f"SLATE {page}/{pages}")
    display_day=dt.date.fromisoformat(day).strftime("%A · %b %d")
    c.text(60,251,display_day,48,INK,True)
    c.text(60,302,"Saved R13 outlooks · nominal T60",30,GREEN,True)
    for i,g in enumerate(games):
        y=348+i*700
        f=g.get("forecasts",{}).get("60")
        c.rect(42,y,996,658,WHITE,26,LINE)
        c.text(73,y+58,clock(g.get("tip"),True) if g.get("tip") else "Tipoff TBD · official source date",31,MUTED)
        c.text(73,y+146,g["a"]+"  at  "+g["h"],64,INK,True)
        if f:
            c.text(73,y+213,"Predicted score: "+f["display"]["away_score"]+" / "+f["display"]["home_score"],41,INK,True)
            c.rect(67,y+249,946,100,GREEN,18)
            winner=TEAMS.get(f["winner"],f["winner"])
            c.text(91,y+315,"WINNER  "+winner,40,WHITE,True)
            c.text(987,y+315,f["display"]["winner_probability"]+"%",48,WHITE,True,"end")
            c.text(73,y+400,"Margin "+f["display"]["margin_label"]+" · Total "+f["display"]["total"],35,INK,True)
            for j,(label,key) in enumerate((("Spread","spread"),("Total","total_market"))):
                m=f.get(key);my=y+457+j*77
                c.text(73,my,label.upper(),26,MUTED,True)
                if m:
                    c.text(234,my,condition(m,g),31,INK,True)
                    c.text(1006,my,probability(m["probability"]),33,GREEN,True,"end")
                    c.text(234,my+37,"Observed "+clock(m["observed"],True),26,MUTED)
                else:
                    c.text(234,my,"No verified contract in snapshot",31,MUTED)
            c.text(73,y+617,lane_label(f)+" · "+clock(f.get("computed") or f.get("issued"),True),26,GREEN)
        else:
            c.paragraph(73,y+270,"No selected forecast is attached to this observed game.",915,42,INK,True)
            c.paragraph(73,y+430,"Schedule only. Market thresholds and sides are not inferred.",915,34,MUTED)
    c.rect(42,1758,996,140,MINT,18)
    c.paragraph(68,1799,"Winner and score forecasts use separate frozen models. Saved quotes are not live or verified final pregame prices.",940,30,GREEN,True,max_lines=3)
    return c.save(output,display_day+" · NBA selected slate")

def graphic_gallery(data, rows, archive_name):
    cards=[]
    for row in rows:
        ext="png" if row["png"] else "svg"
        cards.append('<article><a href="'+html.escape(row["file"]+"."+ext)+'"><img loading="lazy" src="'+html.escape(row["file"]+"."+ext)+'" alt="'+html.escape(row["title"],quote=True)+'" width="1080" height="1920"></a><h2>'+html.escape(row["title"])+'</h2><p>'+html.escape(row["kind"])+'</p><a download href="'+row["file"]+"."+ext+'">Download '+ext.upper()+'</a> · <a download href="'+row["file"]+'.svg">SVG</a></article>')
    page="""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Share cards NBA cards · Sports Edge Lab</title><style>
*{box-sizing:border-box}body{margin:0;background:#f3f6f5;color:#102b32;font:16px/1.6 system-ui,-apple-system,sans-serif}main{max-width:1300px;padding:38px 24px;margin:auto}a{color:#12574b;text-underline-offset:4px}h1{font-family:Georgia,serif;font-weight:500;font-size:clamp(38px,5vw,62px);letter-spacing:-.04em;line-height:1.1}header p{max-width:850px}.note{background:#d8eee3;padding:18px 22px;border-radius:15px;margin:26px 0;font-size:14px}.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px}article{min-width:0}article img{width:100%;height:auto;display:block;border:1px solid #d8e1db;border-radius:16px;box-shadow:0 5px 20px #102b3210}article h2{font-size:16px;margin:13px 0 0}article p{font-size:14px;color:#52696c;margin:4px 0 8px}article a{font-size:14px}@media(max-width:850px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:520px){.grid{grid-template-columns:1fr}main{padding:26px 18px}}footer{margin:40px 0;font-size:14px;color:#52696c}
</style></head><body><main><header><a href="../../">Back to the game board</a><h1>Share cards · NBA cards</h1><p>Individual matchups and two-game slate cards for December 3–9, Pacific Time. Download the images or open a card full-screen for a readable phone screenshot.</p><p><a download href="__CARD_ARCHIVE__">Download all cards</a> · <a href="manifest.json">Card manifest</a></p></header><aside class="note">These cards reproduce saved R13 selected forecasts. Nominal T60 is a model role, not proof of an issue 60 minutes before tipoff. Missing authentic contracts stay missing. R14 research is prepared, with no new champion claimed.</aside><section class="grid">"""+"".join(cards)+"</section><footer>Forecast source SHA-256: "+html.escape(data["source_digest"])+"</footer></main></body></html>\n"
    return page.replace("__CARD_ARCHIVE__",html.escape(archive_name,quote=True))

def write_graphics(data, directory, public_snapshot_sha256):
    directory=Path(directory)
    directory.mkdir(parents=True,exist_ok=True)
    upcoming=sorted((g for g in data["games"] if not g["completed"] and data["window"][0]<=g["date"]<data["window"][1]),key=lambda g:(g["date"],g.get("tip") or "",g["id"]))
    rows=[]
    for g in upcoming:
        basename=re.sub(r"[^A-Za-z0-9_-]","_",f'{g["date"]}_{g["a"]}_{g["h"]}_{g["id"]}')
        png=draw_individual(g,data,directory/basename)
        rows.append({"file":basename,"title":g["away"]+" at "+g["home"],"kind":"Individual game · "+g["date"],"png":png,"game_ids":[g["id"]],"horizon_minutes":60})
    by_day=defaultdict(list)
    for g in upcoming:
        by_day[g["date"]].append(g)
    for day,games in sorted(by_day.items()):
        count=math.ceil(len(games)/2)
        for p in range(count):
            pair=games[p*2:p*2+2]
            basename=f"{day}_daily_slate_{p+1:02d}"
            png=draw_slate(day,pair,data,directory/basename,p+1,count)
            rows.append({"file":basename,"title":day+f" · slate {p+1}/{count}","kind":"Two-game daily card","png":png,"game_ids":[g["id"] for g in pair],"horizon_minutes":60})
    archive_name="NBA_R13_Recovered_Dec3-9_R14_"+public_snapshot_sha256[:12]+".zip"
    manifest={"schema":"public.nba.share_cards.cards.v2","source_digest":data["source_digest"],"public_snapshot_sha256":public_snapshot_sha256,"settlement_overlay_sha256":data.get("postgame_settlement_overlay_fingerprint"),"window":data["window"],"individual_game_count":len(upcoming),"card_count":len(rows),"width":1080,"height":1920,"horizon_minutes":60,"new_model_fits":0,"cards":rows,"archive_name":archive_name}
    for row in rows:
        row["artifacts"]={}
        for ext in ("svg","png"):
            p=directory/(row["file"]+"."+ext)
            if p.exists():
                b=p.read_bytes();row["artifacts"][ext]={"sha256":digest_bytes(b),"bytes":len(b)}
    (directory/"manifest.json").write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    (directory/"index.html").write_text(graphic_gallery(data,rows,archive_name),encoding="utf-8")
    with zipfile.ZipFile(directory/archive_name,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p in sorted(directory.iterdir()):
            if p.suffix!=".zip" and p.is_file():
                z.write(p,p.name)
    return manifest

def build(data, output, published_at, expected_completed=321):
    data=copy.deepcopy(data)
    data["published_at_utc"]=published_at
    data.setdefault("preparation",copy.deepcopy(PREPARATION))
    evidence=validate_data(data,expected_completed)
    directory=Path(output)
    directory.mkdir(parents=True,exist_ok=True)
    old=directory/"index.html"
    archive=directory/"history_r13_20261203.html"
    if old.is_file() and not archive.exists():
        archive.write_bytes(old.read_bytes())
    base=Path(__file__).resolve().parent
    css=(base/"r14_dashboard.css").read_text(encoding="utf-8")
    client=(base/"r14_dashboard_client.js").read_text(encoding="utf-8")
    template=(base/"r14_dashboard_template.html.in").read_text(encoding="utf-8")
    body=json.dumps(data,ensure_ascii=False,separators=(",",":"),allow_nan=False)
    content=template.replace("__CSS__",css).replace("__CLIENT__",client).replace("__DATA__",body.replace("<","\\u003c"))
    if any(marker in content for marker in ("__CSS__","__CLIENT__","__DATA__")):
        raise ValueError("UNRESOLVED_TEMPLATE_MARKER")
    (directory/"index.html").write_text(content,encoding="utf-8")
    (directory/"frontier.json").write_text(body+"\n",encoding="utf-8")
    old_status=directory/"preparation_status.json"
    status_archive=directory/"history_preparation_status_20261203.json"
    if old_status.is_file() and not status_archive.exists():
        status_archive.write_bytes(old_status.read_bytes())
    prior=json.loads(status_archive.read_text()) if status_archive.is_file() else None
    status={
        "schema":"public.nba.preparation_and_projection_status.v2",
        "observed_at_utc":published_at,
        "prepared_release":data["preparation"],
        "published_forecast_basis":{"release":"R13","source_asof":data["source_asof"],
            "forecast_completed":data["forecast_completed"],"completed_games":321,
            "all_completed_rows_are_replay":True,"source_digest":data["source_digest"],
            "new_forecast_reissuance":False,"new_inference_calls":0},
        "prior_status_snapshot":prior,
    }
    (directory/"preparation_status.json").write_text(json.dumps(status,indent=2)+"\n",encoding="utf-8")
    graphics=write_graphics(data,directory/"graphics"/"r14",digest_bytes((body+"\n").encode("utf-8")))
    evidence["graphics"]={"individual_game_count":graphics["individual_game_count"],"cards":graphics["card_count"],"png_cards":sum(c["png"] for c in graphics["cards"]),"svg_cards":len(graphics["cards"])}
    (directory/"projection_validation.json").write_text(json.dumps(evidence,indent=2)+"\n",encoding="utf-8")
    assets=[]
    for p in sorted(directory.rglob("*")):
        relative=p.relative_to(directory).as_posix()
        if p.is_file() and (relative in ("index.html","frontier.json","preparation_status.json","projection_validation.json") or relative.startswith("graphics/r14/")):
            b=p.read_bytes();assets.append({"path":relative,"bytes":len(b),"sha256":digest_bytes(b)})
    publication={"schema":"public.nba.frontier.publication.v2","published_at_utc":published_at,"source_digest":data["source_digest"],"source_asof":data["source_asof"],"forecast_completed":data["forecast_completed"],"completed_count":data["completed_count"],"manifest_count":data["manifest_count"],"upcoming_individual_cards":graphics["individual_game_count"],"main_campaign_launched_by_assistant":False,"new_model_fits":0,"new_inference_calls":0,"rounding_changes_saved_headline_metrics":False,"private_source_paths_exposed":False,"browser_visual_qa":"PENDING_EXTERNAL_VERIFICATION","assets":assets}
    (directory/"publication.json").write_text(json.dumps(publication,indent=2)+"\n",encoding="utf-8")
    return publication

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",required=True,help="Compact, allowlisted selected public v2 JSON")
    p.add_argument("--expected-input-sha256",required=True,help="SHA-256 of the verified compact selected input")
    p.add_argument("--output",required=True,help="Existing static dist directory; prior edition retained")
    p.add_argument("--published-at",required=True,help="Actual UTC build/publication observation clock")
    p.add_argument("--expected-completed",type=int,default=321)
    a=p.parse_args()
    if parse_clock(a.published_at).tzinfo is None:
        raise ValueError("PUBLICATION_CLOCK_REQUIRES_TIMEZONE")
    result=build(read_json(a.input,a.expected_input_sha256),a.output,a.published_at,a.expected_completed)
    print(json.dumps({"status":"BUILT_SELECTED_PUBLICATION","completed":result["completed_count"],"individual_cards":result["upcoming_individual_cards"],"assets":len(result["assets"]),"source_digest":result["source_digest"]}))

if __name__=="__main__":
    main()

