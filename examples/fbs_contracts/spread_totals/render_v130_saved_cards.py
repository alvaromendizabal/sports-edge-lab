"""Render compact iPhone cards from the unchanged reviewed FBS public replay.

This renderer does not access providers, refit models or update any source
clock. The eleven saved forecasts and twenty observed primary contracts retain
their exact input fields. Generated PNGs and SVGs are deterministic graphics.
"""
from __future__ import annotations

import argparse
from datetime import datetime
import hashlib
from html import escape
import io
import json
from pathlib import Path
import re
import sys
from zoneinfo import ZoneInfo

import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["svg.fonttype"] = "none"
matplotlib.rcParams["svg.hashsalt"] = "sports-edge-lab-fbs-saved-cards-v130"
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.patches import FancyBboxPatch, Rectangle
from PIL import Image

SOURCE_SHA256 = "65bfa2aa4a11f721a21d2097a3b37d9dd4cb8c5218c6d84c0f8905a60e57fd22"
SCHEMA = "fbs.v130.saved-replay-phone-cards.v1"
W, H, DPI = 1290, 2796, 200
BG, PANEL, INK = "#08111f", "#111e30", "#f3f7fb"
MUTED, MINT, AMBER, LINE = "#b8c6d7", "#a1ebcb", "#ffd18b", "#293b51"
MAX_ASSET_BYTES = 2 * 1024 * 1024
EXPECTED_IDS = {"401858318", "401862844", "401869532", "401869533", "401869534", "401869535",
                "401869536", "401869542", "401869545", "401869546", "401874049"}
PRIVATE = re.compile(r"/home/|s3://|arn:aws:|AKIA[A-Z0-9]{16}|BEGIN (?:RSA |EC )?PRIVATE KEY|(?:api_key|access_token|password)", re.I)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def clock(value):
    result = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if result.tzinfo is None:
        raise ValueError("UNZONED_SOURCE_CLOCK")
    return result


def stamp(value):
    return clock(value).astimezone(ZoneInfo("UTC")).strftime("%Y-%m-%d %H:%M:%S.%f UTC")


def percent(value):
    return f"{100 * value:.1f}%"


def number(value):
    return f"{value:.2f}"


class Card:
    def __init__(self, title, description):
        self.fig = plt.figure(figsize=(W / DPI, H / DPI), dpi=DPI, facecolor=BG)
        self.fig.canvas.draw()
        self.renderer = self.fig.canvas.get_renderer()
        self.texts = []
        self.title, self.description = title, description

    def panel(self, x, y, width, height, radius=25, color=PANEL, edge=LINE):
        self.fig.add_artist(FancyBboxPatch((x / W, 1 - (y + height) / H), width / W, height / H,
            boxstyle=f"round,pad=0,rounding_size={radius / W}", facecolor=color,
            edgecolor=edge, linewidth=0.7, transform=self.fig.transFigure, zorder=0))

    def rule(self, x, y, width, color=LINE, height=2):
        self.fig.add_artist(Rectangle((x / W, 1 - (y + height) / H), width / W, height / H,
            facecolor=color, edgecolor="none", transform=self.fig.transFigure, zorder=1))

    def wrap(self, value, px, width, bold=False):
        font = FontProperties(family="DejaVu Sans", size=px * 72 / DPI,
                              weight="bold" if bold else "normal")
        output = []
        for line in str(value).split("\n"):
            current = ""
            for word in line.split():
                proposal = (current + " " + word).strip()
                measured = self.renderer.get_text_width_height_descent(proposal, font, ismath=False)[0]
                if current and measured > width:
                    output.append(current); current = word
                else:
                    current = proposal
            output.append(current)
        return "\n".join(output)

    def text(self, x, y, value, px=32, color=INK, bold=False, width=None, align="left", bottom=None):
        value = self.wrap(value, px, width, bold) if width else str(value)
        artist = self.fig.text(x / W, 1 - y / H, value, ha=align, va="top", fontsize=px * 72 / DPI,
            color=color, weight="bold" if bold else "normal", fontfamily="DejaVu Sans", linespacing=1.22)
        self.texts.append((artist, bottom))
        return artist

    def save(self, output, stem):
        self.fig.canvas.draw()
        renderer = self.fig.canvas.get_renderer()
        for text, bottom in self.texts:
            bounds = text.get_window_extent(renderer)
            if bounds.x0 < 0 or bounds.y0 < 0 or bounds.x1 > W or bounds.y1 > H:
                raise ValueError("CARD_TEXT_OUTSIDE_CANVAS: " + text.get_text())
            if bottom is not None and H - bounds.y0 > bottom:
                raise ValueError("CARD_TEXT_EXCEEDS_VERTICAL_SLOT: " + text.get_text())
        png = io.BytesIO()
        self.fig.savefig(png, format="png", dpi=DPI, facecolor=BG,
                         metadata={"Software": "Sports Edge Lab verified replay renderer V130"})
        png.seek(0)
        # Indexed PNG storage keeps the eleven text cards small. The
        # palette affects rendering colors only; source values are immutable.
        with Image.open(png) as image:
            image.convert("RGB").quantize(colors=256, method=Image.Quantize.MEDIANCUT,
                dither=Image.Dither.NONE).save(output / (stem + ".png"), optimize=True)
        self.fig.savefig(output / (stem + ".svg"), format="svg", facecolor=BG,
            metadata={"Title": self.title, "Description": self.description,
                      "Creator": "Sports Edge Lab", "Date": None})
        plt.close(self.fig)
        return [{"file": stem + ext, "bytes": (output / (stem + ext)).stat().st_size,
                 "sha256": digest((output / (stem + ext)).read_bytes()), "width": W, "height": H,
                 "format": ext[1:]} for ext in (".png", ".svg")]


def chosen_score_side(game, contract):
    if contract["operator"] != "GT" or contract["strike"] % 1 != 0.5:
        # The actual contract sentence is still rendered. No invented half
        # point or sportsbook push rule is used for another contract type.
        subject = "Combined score" if contract["market"] == "total" else game[contract["yes_team_side"]]
        return subject + " · " + contract["side"] + " on the proposition below"
    strike = f"{contract['strike']:.1f}"
    if contract["market"] == "total":
        return ("Over " if contract["side"] == "YES" else "Under ") + strike
    yes_side = contract["yes_team_side"]
    if contract["side"] == "YES":
        return game[yes_side] + " −" + strike
    other = "away" if yes_side == "home" else "home"
    return game[other] + " +" + strike


def market_panel(card, top, game, contract, kind):
    card.panel(58, top, 1174, 550)
    label = "KALSHI SPREAD" if kind == "spread" else "KALSHI TOTAL"
    if contract is None:
        card.text(88, top + 28, label, 30, MUTED, True)
        card.text(88, top + 96, "UNAVAILABLE", 66, AMBER, True)
        card.text(88, top + 195, "No observed primary contract", 40, INK, True)
        card.text(88, top + 268,
            "Missing input: an authenticated Kalshi " + kind + " proposition and strike in this saved capture.",
            36, MUTED, width=1080, bottom=top + 405)
        card.text(88, top + 428, "Price and contract-side probability: unavailable", 30, AMBER, width=1090)
        card.text(88, top + 486, "The saved winner and point forecasts remain above.", 28, MUTED)
        return
    card.text(88, top + 28, f"{label}  ·  PRIMARY #{contract['rank']}/10", 30, MUTED, True)
    card.text(1200, top + 30, contract["alias"], 25, MUTED, align="right")
    color = MINT if contract["side"] == "YES" else AMBER
    card.text(88, top + 84, contract["side"], 80, color, True)
    card.text(1200, top + 84, percent(contract["side_probability"]), 80, INK, True, align="right")
    card.text(1200, top + 171, "probability of this side", 24, MUTED, align="right")
    card.text(88, top + 182, chosen_score_side(game, contract), 42, INK, True, width=760, bottom=top + 244)
    card.text(88, top + 252, contract["proposition"], 29, MUTED, width=1090, bottom=top + 375)
    period = "Full game" if contract["period"] == "FULL_GAME" else contract["period"]
    overtime = "OT included" if contract["overtime_included"] else "OT excluded"
    card.text(88, top + 382,
        f"{period} · {overtime} · equality settles {contract['equality_settles']}", 26, MUTED)
    card.text(88, top + 424, "Contract: " + stamp(contract["observed_at"]), 25, MUTED)
    ask = contract["chosen_observed_ask"]
    ask_label = f"{100 * ask:g}¢" if ask is not None else "unavailable"
    card.text(88, top + 463, "Saved ask: " + ask_label + "  ·  stale / not executable", 31, AMBER, True)
    card.text(88, top + 508, "Ask: " + stamp(contract["ask_observed_at"]) if contract["ask_observed_at"] else
              "Ask observation timestamp unavailable", 25, MUTED)


def render_game(data, game, primary, output, index):
    spread, total = primary.get((game["id"], "spread")), primary.get((game["id"], "total"))
    title = f"{game['away']} vs {game['home']} — saved FBS forecast"
    description = (f"Saved replay, not a newly fitted V130 forecast. Winner {game['winner']} "
        f"{percent(game['winner_probability'])}; point favorite {game['favorite']} by {abs(game['home_minus_away']):.2f}, "
        f"total {game['total']:.2f}. Winner calibration unverified. Model-horizon weather unavailable and "
        "player availability absent from saved models. Stale observed asks are not executable.")
    card = Card(title, description)
    card.text(66, 57, "SPORTS EDGE LAB  /  FBS", 35, MINT, True)
    card.text(1224, 60, f"{index:02d} / 11", 31, MUTED, align="right")
    card.text(66, 124, "Spread & Totals", 73, INK, True)
    card.panel(65, 226, 1160, 58, radius=12, color="#172b3b", edge="#2b4a5a")
    card.text(88, 240, "SAVED REPLAY  ·  EXPOSED 2026 SELECTION", 29, MINT, True)
    card.text(66, 318, game["away"], 79, INK, True, bottom=411)
    card.text(66, 415, "vs " + game["home"], 79, INK, True, bottom=508)
    kickoff = clock(game["kickoff_utc"]).astimezone(ZoneInfo("America/Los_Angeles"))
    local = kickoff.strftime("%a %b %-d · %-I:%M %p %Z").upper()
    scope = "THIS WEEK" if game["current_week"] else "NEXT WEEK"
    card.text(66, 524, local + "  /  " + scope, 33, MUTED)

    card.panel(58, 590, 1174, 500)
    card.text(88, 620, "MODEL WINNER", 29, MUTED, True)
    card.text(88, 671, game["winner"], 60, MINT, True, width=735, bottom=748)
    card.text(1200, 657, percent(game["winner_probability"]), 87, INK, True, align="right")
    card.text(88, 752, "Derived probability · winner calibration unverified", 29, MUTED)
    p_home = game["home_win_probability"]
    card.rule(88, 809, 1110, MUTED, 16)
    card.rule(88 + 1110 * (1 - p_home), 809, 1110 * p_home, MINT, 16)
    card.text(88, 845, "AWAY " + percent(1 - p_home), 25, MUTED)
    card.text(1200, 845, "HOME " + percent(p_home), 25, MINT, align="right")
    card.rule(88, 900, 1110)
    card.text(88, 927, "EXPECTED MARGIN", 28, MUTED, True)
    card.text(857, 927, "EXPECTED TOTAL", 28, MUTED, True)
    card.text(88, 976, f"{game['favorite']} by {abs(game['home_minus_away']):.2f}", 45, INK, True,
              width=720, bottom=1035)
    card.text(857, 969, number(game["total"]), 66, INK, True)
    card.text(88, 1042, f"Home − away: {game['home_minus_away']:+.2f}", 27, MUTED)
    if game["winner"] != game["favorite"]:
        card.text(66, 1113, f"Winner / point favorites differ · {game['horizon_minutes'] / 60:.1f} h before kickoff", 28, AMBER)
    else:
        card.text(66, 1113, f"Early forecast: {game['horizon_minutes'] / 60:.1f} h before kickoff · T60-trained models", 28, MUTED)

    market_panel(card, 1160, game, spread, "spread")
    market_panel(card, 1740, game, total, "total")

    card.panel(58, 2320, 1174, 390, radius=24, color="#101c29")
    card.text(88, 2350, "SOURCE STATUS / SAVED FORECAST", 29, MUTED, True)
    weather = "available" if game["weather_available"] else "unavailable"
    card.text(88, 2404, "Weather at model horizon: " + weather, 32, AMBER)
    card.text(88, 2452, "Availability inputs: absent from saved models", 31, AMBER)
    card.text(88, 2503, "Inputs: " + stamp(game["input_as_of"]), 26, MUTED)
    card.text(88, 2545, "Replay: " + stamp(data["snapshot_utc"]), 26, MUTED)
    card.text(88, 2587, f"Models: winner {game['winner_model']} · margin {game['margin_model']} · total {game['total_model']}", 27, MUTED)
    card.text(88, 2630, "Sides: spread M01 · total M02 · most probable side", 27, MUTED)
    card.text(88, 2673, "V130 results: awaiting verified return", 30, MINT, True)
    card.text(66, 2740, "Early horizon unvalidated · no live price or return ranking", 26, MUTED)
    stem = "fbs_v130_saved_" + game["id"]
    assets = card.save(output, stem)
    return {"game_id": game["id"], "title": title, "alt": description, "png": stem + ".png", "svg": stem + ".svg",
        "source_game": dict(game), "primary_spread": spread, "primary_total": total,
        "saved_model_aliases": [game["winner_model"], game["margin_model"], game["total_model"], "M02"],
        "winner_calibration_verified": False, "replay_only": True, "new_v130_forecast": False, "assets": assets}


def gallery(data, cards):
    entries = []
    for card in cards:
        g = card["source_game"]
        entries.append(f'''<article><a class="picture" href="{escape(card['png'])}" aria-label="Open {escape(card['title'])}"><img src="{escape(card['png'])}" width="1290" height="2796" loading="lazy" alt="{escape(card['alt'])}"></a><div class="caption"><h2>{escape(g['away'])} vs {escape(g['home'])}</h2><p>{escape(clock(g['kickoff_utc']).astimezone(ZoneInfo('America/Los_Angeles')).strftime('%a %b %-d · %-I:%M %p %Z'))}</p><nav><a href="{escape(card['png'])}" download>Save PNG</a><a href="{escape(card['svg'])}" download>Save SVG</a><a href="#{escape(g['id'])}-terms">Exact terms</a></nav><details id="{escape(g['id'])}-terms"><summary>Primary contract source records</summary>''')
        for label, contract in (("Spread", card["primary_spread"]), ("Total", card["primary_total"])):
            if contract is None:
                entries.append(f"<h3>{label}</h3><p>No authenticated observed primary contract in this saved capture. Strike, side probability and price are unavailable.</p>")
            else:
                entries.append(f"<h3>{label} · {escape(contract['alias'])}</h3><blockquote>{escape(contract['proposition'])}</blockquote><p>{escape(contract['side'])} · P(side) {contract['side_probability']:.5f}; P(YES) {contract['p_yes']:.5f}; P(NO) {contract['p_no']:.5f}. Contract observed {escape(contract['observed_at'])}. Saved ask {contract['chosen_observed_ask']} at {escape(contract['ask_observed_at'])}. Executable: false. Full game, overtime included; equality settles {escape(contract['equality_settles'])}.</p>")
        entries.append("</details></div></article>")
    model_rows = "".join(f"<tr><td>{escape(m['alias'])}</td><td>{escape(m['family'])}</td><td>{escape(m['description'])}</td></tr>"
                         for m in data["models"] if m["alias"] in {"W01", "M01", "M02", "M04"})
    return '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="dark"><title>FBS saved game cards — Spread &amp; Totals</title><style>
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:#08111f;color:#f3f7fb;font:16px/1.55 system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}header,footer,.notes{max-width:1240px;padding:36px 24px;margin:auto}.brand{color:#a1ebcb;font-size:.8rem;font-weight:750;letter-spacing:.15em;text-transform:uppercase}h1{font-size:clamp(2rem,5vw,3.8rem);line-height:1.05;margin:18px 0}h2{font-size:1.12rem;margin:0 0 8px}h3{font-size:1rem}p{color:#b8c6d7}.status{display:inline-block;border:1px solid #33564d;background:#142c28;border-radius:9px;padding:9px 14px;color:#a1ebcb;font-weight:700}.warning{border-left:3px solid #ffd18b;padding:10px 18px;background:#171f2c;color:#e8d6b9}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,330px),1fr));gap:25px;max-width:1240px;margin:0 auto;padding:0 24px}.picture{display:block}.picture img{display:block;width:100%;height:auto;border-radius:18px;border:1px solid #293b51}.caption{padding:19px 3px 28px}nav{display:flex;gap:20px;flex-wrap:wrap}a{color:#a1ebcb}a:hover{color:#e3fff4}details{margin-top:16px;border-top:1px solid #293b51;padding-top:14px}summary{cursor:pointer;color:#b8c6d7}details p,blockquote{font-size:.9rem;overflow-wrap:anywhere}blockquote{margin:12px 0;border-left:2px solid #33564d;padding-left:12px;color:#dde7ef}table{border-collapse:collapse;width:100%;font-size:.9rem}td,th{text-align:left;padding:12px 10px;border-bottom:1px solid #293b51;vertical-align:top}.hash{font-family:ui-monospace,monospace;overflow-wrap:anywhere;font-size:.8rem;color:#b8c6d7}.notes{padding-top:12px}footer{border-top:1px solid #293b51;margin-top:30px;padding-bottom:60px}@media(max-width:500px){header,.notes,footer{padding-left:18px;padding-right:18px}.grid{padding:0 12px;gap:12px}}
</style></head><body><header><div class="brand">Sports Edge Lab / FBS</div><h1>Spread &amp; Totals<br>Saved game cards</h1><div class="status">11 scheduled games · saved replay · V130 results awaiting verified return</div><p>Ten games on December 4–5 Pacific, plus Army–Navy on December 12. Each card keeps the original saved winner, point forecast and observed primary Kalshi proposition. Download a PNG for a phone or the vector SVG.</p><p class="warning">These are dated early forecasts from saved V125 research. Selection used exposed 2026 results. Winner-target calibration is unverified; the early forecast horizon is unvalidated. The saved asks are stale and are not executable prices. Source preparation for V130 has not updated these probabilities.</p><p><strong>Forecast input cutoff:</strong> '''+escape(data["forecast_input_cutoff_utc"])+'''<br><strong>Market capture completed:</strong> '''+escape(data["market_capture_utc"])+'''<br><strong>Replay generated:</strong> '''+escape(data["snapshot_utc"])+'''</p><nav><a href="../latest.html">Full FBS board</a><a href="cards-source.json" download>Card source data</a><a href="manifest.json">Asset verification</a></nav></header><main><div class="grid">'''+"".join(entries)+'''</div><section class="notes"><h2>How to read the cards</h2><p>The large YES or NO is the most probable side of the exact archived primary proposition. The displayed spread handicap is an equivalent score interpretation of that observed half-point strike. All selections remain binary. No return ranking is shown because fresh executable prices and fee-supported returns are unavailable. All alternative observed strikes remain in the full board's unchanged source replay.</p><p>Winner and expected-margin roles use different saved models, so they can favor different teams. Every card identifies its model aliases. All eleven saved games lack fitted weather inputs at their model horizon, and the displayed models contain no player-availability inputs. Later source coverage repairs do not change those saved model inputs.</p><p>Primary strikes preserve the existing registered rule: nearest two-sided quote midpoint to 0.50, then depth, spread and stable order; without price-qualified quotes, lower median canonical boundary. This renderer does not choose a new strike, model, threshold or probability.</p><table><thead><tr><th>Alias</th><th>Family</th><th>Saved model role</th></tr></thead><tbody>'''+model_rows+'''</tbody></table></section></main><footer><div class="brand">Dated, source-linked research</div><p>Saved forecast source SHA-256:</p><div class="hash">'''+SOURCE_SHA256+'''</div><p>Cards preserve source probabilities and clocks. Prepared as presentation assets; no new fit, market retrieval, model selection or trading action.</p></footer></body></html>'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--validator-dir", required=True, type=Path)
    args = parser.parse_args()
    raw = args.data.read_bytes()
    if digest(raw) != SOURCE_SHA256:
        raise ValueError("REVIEWED_SAVED_FORECAST_BYTES_CHANGED")
    sys.path.insert(0, str(args.validator_dir))
    from build_v126_replay_board import validate
    data = validate(json.loads(raw))
    games = sorted((g for g in data["games"] if not g["completed"]), key=lambda g: (g["kickoff_utc"], g["id"]))
    if {g["id"] for g in games} != EXPECTED_IDS or len(games) != 11:
        raise ValueError("SAVED_UPCOMING_POPULATION_CHANGED")
    primary = {(c["game_id"], c["market"]): c for c in data["contracts"] if c["primary"]}
    if len(primary) != 20 or any(c["executable"] or c["net_return"] is not None for c in primary.values()):
        raise ValueError("SAVED_PRIMARY_CONTRACT_SCOPE_OR_EXECUTION_STATUS_CHANGED")
    args.output.mkdir(parents=True, exist_ok=True)
    cards = [render_game(data, game, primary, args.output, index+1) for index, game in enumerate(games)]
    source = {"schema": SCHEMA, "owner": "FBS", "product": "Spread & Totals", "source_sha256": SOURCE_SHA256,
        "forecast_input_cutoff_utc": data["forecast_input_cutoff_utc"], "market_capture_utc": data["market_capture_utc"],
        "replay_generated_at_utc": data["snapshot_utc"], "saved_source_release": data["release"],
        "new_v130_forecasts": 0, "new_owner_fits_by_renderer": 0, "live_prices": 0,
        "source_preparation_updates_displayed_model_inputs": False,
        "games": games, "contracts": list(primary.values()),
        "model_aliases": [m for m in data["models"] if m["alias"] in {"W01", "M01", "M02", "M04"}],
        "primary_strike_rule": data["notes"]["primary_strike"]}
    (args.output / "cards-source.json").write_text(json.dumps(source, indent=2, ensure_ascii=False) + "\n")
    (args.output / "index.html").write_text(gallery(data, cards))
    public_files = sorted(p for p in args.output.iterdir() if p.suffix in (".png", ".svg", ".html", ".json") and p.name != "manifest.json")
    total_bytes = sum(p.stat().st_size for p in public_files)
    if total_bytes > MAX_ASSET_BYTES:
        raise ValueError(f"CARD_ASSETS_EXCEED_2_MIB_BUDGET:{total_bytes}")
    for p in public_files:
        if p.suffix in (".svg", ".html", ".json") and PRIVATE.search(p.read_text()):
            raise ValueError("PRIVATE_MATERIAL_IN_PUBLIC_CARD_ASSET")
    manifest = {"schema": SCHEMA, "owner": "FBS", "product": "Spread & Totals", "source_sha256": SOURCE_SHA256,
        "cards": [{k: v for k, v in c.items() if k not in ("source_game", "primary_spread", "primary_total")} for c in cards],
        "card_count": len(cards), "games_current_week": sum(g["current_week"] for g in games),
        "games_next_week": sum(not g["current_week"] for g in games), "primary_contracts": len(primary),
        "missing_primary_contract_games": [g["id"] for g in games if not primary.get((g["id"], "spread")) or not primary.get((g["id"], "total"))],
        "new_forecasts": 0, "new_owner_fits_by_renderer": 0, "provider_calls": 0, "executable_quotes": 0,
        "winner_separate_calibration_verified": False, "early_horizon_validated": False,
        "forecast_input_cutoff_utc": data["forecast_input_cutoff_utc"], "market_capture_utc": data["market_capture_utc"],
        "replay_generated_at_utc": data["snapshot_utc"], "V130_results_status": "AWAITING_VERIFIED_RETURN",
        "text_bounds_checked": True, "private_material_scan_passed": True,
        "total_payload_bytes_excluding_manifest": total_bytes,
        "files": [{"file": p.name, "bytes": p.stat().st_size, "sha256": digest(p.read_bytes())} for p in public_files]}
    (args.output / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"cards": len(cards), "assets_bytes": total_bytes, "manifest_bytes": (args.output/"manifest.json").stat().st_size,
        "forecast_source_sha256": SOURCE_SHA256, "new_forecasts": 0, "new_owner_fits_by_renderer": 0}))


if __name__ == "__main__":
    main()
