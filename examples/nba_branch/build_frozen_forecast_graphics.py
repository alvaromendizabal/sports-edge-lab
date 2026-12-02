"""Render or reuse one shareable phone card per saved current-week NBA game."""
from __future__ import annotations

import argparse
from datetime import datetime
import hashlib
import html
import json
from pathlib import Path
import shutil
from zoneinfo import ZoneInfo

from .frozen_forecast_board import primary_forecast, contract_for, validate_frozen_forecast_board
from .saved_market_overlay import overlay_row, winner_contract, validate_market_overlay
from .last_observed_market import validate_last_observed_market

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "tracks/nba/current/board.json"
OUT = ROOT / "tracks/nba/current/graphics"
FONT = Path("/usr/share/fonts/truetype/dejavu")
TZ = ZoneInfo("America/Los_Angeles")
NAVY, INK, MUTED, PAPER, LINE, TEAL = "#101f31", "#172a40", "#627184", "#f4f6f7", "#dce3e7", "#007b72"
W, H = 1080, 1920


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n").encode()


def digest(value):
    return hashlib.sha256(value).hexdigest()


def font(size, bold=False):
    from PIL import ImageFont
    return ImageFont.truetype(str(FONT / ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf")), size)


def clock(value):
    if not value:
        return "No saved pregame issue"
    return datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(TZ).strftime("%b %-d, %-I:%M %p PST")


def lines(draw, value, width, size=28, bold=False):
    result, current = [], ""
    for word in str(value).split():
        proposed = (current + " " + word).strip()
        if draw.textlength(proposed, font=font(size, bold)) > width and current:
            result.append(current)
            current = word
        else:
            current = proposed
    return result + ([current] if current else [])


def text(draw, x, y, value, size=28, color=INK, bold=False):
    box = draw.textbbox((x, y), str(value), font=font(size, bold))
    if box[0] < 0 or box[1] < 0 or box[2] > W - 32 or box[3] > H - 24:
        raise ValueError("Phone card text would clip: " + str(value))
    draw.text((x, y), str(value), font=font(size, bold), fill=color)


def paragraph(draw, x, y, value, width=920, size=28, color=MUTED, bold=False, line_height=None):
    for line in lines(draw, value, width, size, bold):
        text(draw, x, y, line, size, color, bold)
        y += line_height or int(size * 1.38)
    return y


LANES = {
    "CURRENT_FROZEN_EARLY_OUTLOOK": "Frozen early outlook",
    "CURRENT_FROZEN_PREGAME_APPLICATION": "Frozen pregame application",
    "SAVED_AS_ISSUED": "Saved pregame issue",
    "RETROSPECTIVE_REPLAY": "Retrospective replay",
    "SAVED_EARLY_OUTLOOK_NOT_A_FRESH_PREGAME_ISSUE": "Saved outlook; source qualification unavailable",
}


def contract_block(draw, row, target, y):
    contract = contract_for(row, target)
    title = "PREFERRED SPREAD" if target == "spread" else "PREFERRED TOTAL"
    start = y
    text(draw, 76, y, title, 25, MUTED, True)
    y += 42
    if contract:
        side = contract["most_probable_side"]
        text(draw, 76, y, f"{side}  {contract['chosen_side_probability'] * 100:.1f}%", 48, TEAL, True)
        y += 68
        y = paragraph(draw, 76, y, contract["proposition"], 920, 27, INK)
        ask = (contract.get("observed_prices") or {}).get(side.lower() + "_ask")
        y += 9
        issues = (contract.get("observed_prices") or {}).get("quote_issues") or contract.get("quote_issues")
        price = "Invalid or crossed price withheld" if issues else f"Observed {side} ask: {ask * 100:.0f}¢" if isinstance(ask, (int, float)) else "Executable side price unavailable"
        y = paragraph(draw, 76, y, price + " · " + clock(contract.get("observed_at_utc")), 920, 23)
        y = paragraph(draw, 76, y, "Best return after fees: unavailable" if not contract.get("best_net_return_side") else "Best return side: " + str(contract["best_net_return_side"]), 920, 23)
    else:
        text(draw, 76, y, "Contract unavailable", 38, INK, True)
        y += 58
        reason = "Observed strike needs its matching saved probability distribution." if (row or {}).get("last_observed_market_notes") else "No eligible observed Kalshi proposition for this game."
        y = paragraph(draw, 76, y, reason + " The model point forecast remains available.", 920, 27)
    y = max(y + 20, start + 220)
    draw.line((70, y, 1010, y), fill=LINE, width=2)
    return y + 22


def winner_block(draw, row, y):
    contract=winner_contract(row)
    if not contract:
        text(draw,76,y,"KALSHI WINNER · CONTRACT UNAVAILABLE",24,MUTED,True)
        return y+62
    side=contract["most_probable_side"]
    text(draw,76,y,f"KALSHI WINNER · {side} {contract['chosen_side_probability']*100:.1f}%",26,TEAL,True)
    y=paragraph(draw,76,y+40,contract["proposition"],920,22,INK)
    ask=contract.get(side.lower()+"_ask")
    price="Invalid or crossed price withheld" if contract.get("quote_issues") else f"Observed {side} ask: {ask*100:.0f}¢" if isinstance(ask,(int,float)) else "Executable side price unavailable"
    y=paragraph(draw,76,y+5,price+" · "+clock(contract["observed_at_utc"]),920,21)
    draw.line((70,y+14,1010,y+14),fill=LINE,width=2)
    return y+32


def draw_card(game, data):
    from PIL import Image, ImageDraw
    horizon, row, rule = primary_forecast(game)
    row = overlay_row(data,game,horizon) if horizon else (row or {})
    image = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, W, 205), fill=NAVY)
    text(draw, 62, 38, "SPORTS EDGE LAB  /  NBA", 29, "#9cd7c8", True)
    text(draw, 62, 91, "Spread & Totals", 65, "#ffffff", True)
    text(draw, 62, 216, clock(game["tip_at_utc"]), 29, MUTED)
    y = paragraph(draw, 62, 263, game["away"] + " at " + game["home"], 956, 49, INK, True, 61)
    outlook = "Saved outlook + last observed pregame quotes" if row.get("last_observed_market_lane") else LANES.get(row.get("evidence_lane"), "Forecast unavailable")
    y = paragraph(draw, 62, y + 14, outlook + " · " + ("T−60 model" if horizon == "60" else "T−120 fallback model" if horizon else "No complete primary"), 956, 26, TEAL)
    y += 25
    draw.rounded_rectangle((50, y, 1030, y + 250), radius=16, fill="white", outline=LINE, width=2)
    text(draw, 76, y + 18, "PREDICTED WINNER", 24, MUTED, True)
    winner = row.get("predicted_winner") or "Unavailable"
    text(draw, 76, y + 58, winner, 38 if len(winner) < 26 else 34, INK, True)
    if isinstance(row.get("win_probability"), (int, float)):
        p = f"{row['win_probability'] * 100:.1f}%"
        width = draw.textlength(p, font=font(49, True))
        text(draw, 1006-width, y + 54, p, 49, TEAL, True)
    draw.line((76, y + 122, 1005, y + 122), fill=LINE, width=2)
    text(draw, 76, y + 141, "EXPECTED MARGIN", 23, MUTED, True)
    text(draw, 750, y + 141, "TOTAL", 23, MUTED, True)
    margin = row.get("expected_away_minus_home_margin")
    if isinstance(margin, (int, float)):
        favorite = row.get("favorite") or "Equal expected scores"
        margin_text = f"{favorite} by {abs(margin):.1f}" if margin else favorite
        text(draw, 76, y + 177, margin_text, 26 if len(margin_text)>29 else 30, INK, True)
        text(draw, 76, y + 216, f"{margin:+.1f} away minus home", 22, MUTED)
    else:
        text(draw, 76, y + 177, "Unavailable", 30, INK, True)
    total = row.get("expected_total")
    text(draw, 750, y + 177, f"{total:.1f}" if isinstance(total, (int,float)) else "Unavailable", 42 if isinstance(total,(int,float)) else 25, INK, True)
    y += 279
    y = winner_block(draw,row,y)
    y = contract_block(draw, row, "spread", y)
    y = contract_block(draw, row, "total", y)
    if y > 1615:
        raise ValueError("Contract text collides with phone card clocks: " + game["game_id"])
    y = max(y + 10, 1550)
    y = paragraph(draw, 62, y, "Forecast issue: " + clock(row.get("forecast_issued_at_utc")), 956, 24, INK)
    y = paragraph(draw, 62, y + 7, "Model inputs: " + clock(game["source_as_of_at_utc"]), 956, 24)
    models = row.get("models") or {}
    for role,label in (("winner","Winner"),("spread_probability","Spread"),("total_probability","Total")):
        model=models.get(role) or {}
        y = paragraph(draw, 62, y + 5, label + ": " + str(model.get("family", "unavailable")) + " · " + str(model.get("model_identity", "unavailable")), 956, 22)
    y = paragraph(draw, 62, y + 8, "NBA schedule; actual Kalshi terms. Forecast and quote clocks are separate. The model horizon is not a fresh issue claim. Current execution and fees unverified. YES/NO only; equality follows the exact terms. Full identities on the board.", 956, 21)
    return image


def build(data, output_root=OUT, check=False):
    validate_frozen_forecast_board(data)
    validate_market_overlay(data)
    validate_last_observed_market(data)
    board = data["frozen_forecast_board"]
    week = sorted((g for g in board["games"] if g["in_current_week"]), key=lambda g:(g["tip_at_utc"],g["game_id"]))
    source_digest = digest(encoded({"board": board,"market_overlay":data.get("current_market_overlay"),
        "last_observed_pregame_market": data.get("last_observed_pregame_market"),
        "phone_card_renderer":digest(Path(__file__).read_bytes()),
        "overlay_adapter":digest(Path(__file__).with_name("saved_market_overlay.py").read_bytes())}))
    directory = output_root / ("frozen_" + board["week_start_pacific"] + "_" + source_digest[:12])
    manifest_path = directory / "manifest.json"
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text())
        if manifest["source_bundle_sha256"] != source_digest or manifest["game_ids"] != [g["game_id"] for g in week]:
            raise ValueError("Existing phone set differs from its saved input")
        for record in manifest["images"]:
            path = directory / record["filename"]
            if digest(path.read_bytes()) != record["sha256"] or path.stat().st_size != record["bytes"]:
                raise ValueError("Phone card hash differs: " + record["filename"])
        return manifest, directory, True
    if check:
        raise ValueError("No saved phone set matches the current forecast input")
    directory.mkdir(parents=True, exist_ok=False)
    images = []
    for game in week:
        filename = f"nba_{game['pacific_date']}_{game['game_id']}.png"
        path = directory / filename
        draw_card(game, data).save(path, format="PNG", optimize=True)
        images.append({"game_id": game["game_id"], "date": game["pacific_date"],
            "away": game["away"], "home": game["home"], "filename": filename,
            "bytes": path.stat().st_size, "sha256": digest(path.read_bytes()),
            "path": "graphics/" + directory.name + "/" + filename})
    manifest = {"schema": "public.nba.frozen_phone_graphics.v1", "games":len(week),
        "game_ids":[g["game_id"] for g in week], "images":images,
        "source_bundle_sha256":source_digest, "source_as_of_at_utc":board["source_as_of_at_utc"],
        "forecast_projected_at_utc":board["projected_at_utc"], "new_fits":0,
        "later_market_capture_at_utc":data.get("current_market_overlay",{}).get("captured_at_utc"),
        "last_observed_pregame_capture_at_utc":data.get("last_observed_pregame_market",{}).get("captured_at_utc"),
        "new_model_inference_calls":0, "new_provider_requests":0,
        "gallery_path":"graphics/" + directory.name + "/index.html"}
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    gallery = "<!doctype html><html lang='en'><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>NBA phone cards · Spread & Totals</title><style>body{margin:0;background:#101f31;color:white;font:17px/1.5 system-ui;padding:24px}main{max-width:1250px;margin:auto}a{color:#91d8c8}h1{font-size:36px}p{max-width:800px}.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:24px}figure{margin:0}img{width:100%;height:auto;border-radius:12px}figcaption{padding:10px 0}small{display:block;color:#b8c9d6}</style><main><a href='../../index.html'>Open NBA board</a><h1>NBA · Spread &amp; Totals</h1><p>" + str(len(week)) + " individual game cards. Open a card and save the image to share. Each keeps its own forecast and quote clocks. Input cutoff: " + html.escape(clock(board["source_as_of_at_utc"])) + ".</p><div class='cards'>"
    for record in images:
        label = record["date"] + " · " + record["away"] + " at " + record["home"]
        gallery += "<figure><a href='" + record["filename"] + "'><img loading='lazy' alt='" + html.escape(label,quote=True) + "' src='" + record["filename"] + "'></a><figcaption>" + html.escape(label) + "<small><a download href='" + record["filename"] + "'>Save PNG</a></small></figcaption></figure>"
    (directory / "index.html").write_text(gallery + "</div></main></html>\n")
    return manifest, directory, False


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data",type=Path,default=DATA)
    parser.add_argument("--output",type=Path,default=OUT)
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    data=json.loads(args.data.read_text())
    manifest,directory,reused=build(data,args.output,args.check)
    mirror=ROOT / "docs/nba/spread-totals/graphics" / directory.name
    if args.check:
        for source in directory.iterdir():
            destination=mirror/source.name
            if not destination.is_file() or digest(source.read_bytes()) != digest(destination.read_bytes()):
                raise ValueError("Standalone phone-card asset differs: " + source.name)
    else:
        shutil.copytree(directory,mirror,dirs_exist_ok=True)
    if not args.check:
        data["frozen_phone_graphics"]={key:manifest[key] for key in ("schema","games","images","source_bundle_sha256","gallery_path")}
        args.data.write_text(json.dumps(data,ensure_ascii=False,indent=2,allow_nan=False)+"\n")
    print(json.dumps({"games":manifest["games"],"images":len(manifest["images"]),"reused_without_redrawing":reused,"directory":str(directory)}))


if __name__ == "__main__":
    main()
